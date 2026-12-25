import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, patch
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"src/research"))
import fetch

PAGE = """<html><head><title>心跳机制</title></head><body><nav>navigation</nav>
<article><h1>超时检测</h1><p>MQTT 心跳机制用于判断连接是否有效，本文讨论客户端的心跳时间和服务器端的检测策略。</p>
<pre><code>print("heartbeat")</code></pre><table><tr><th>interval</th></tr><tr><td>60</td></tr></table></article></body></html>"""
URL = "https://docs.example.org/guide"
BODY = "# 心跳机制\n" + "客户端的心跳间隔和超时检测策略需要结合网络条件考虑。" * 3


class CrawlOutputTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.out = Path(directory.name)/"本地 采集"
        crawler = AsyncMock()
        crawler.__aenter__.return_value = crawler
        crawler.arun_many.side_effect = lambda urls,config: [
            SimpleNamespace(url=url,success=True,markdown=BODY,metadata={"title":"测试文章"}) for url in urls]
        dependency = SimpleNamespace(AsyncWebCrawler=lambda config: crawler,
                                     BrowserConfig=dict, CrawlerRunConfig=dict,
                                     CacheMode=SimpleNamespace(ENABLED=1,WRITE_ONLY=2))
        with patch.dict(sys.modules,{"crawl4ai":dependency}):
            self.script = runpy.run_path(str(ROOT/".ai/skills/research-collector/scripts/crawl.py"))

    def invoke(self, *params, status=0):
        args = self.script["build_parser"]().parse_args(params)
        stdout, stderr = StringIO(), StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = asyncio.run(self.script["amain"](args))
        self.assertEqual(code,status,stderr.getvalue())
        return stdout.getvalue(),stderr.getvalue()

    def test_legacy_crawl_keeps_stdout_and_existing_files(self):
        plain,_ = self.invoke("--url",URL,"--raw")
        self.assertEqual(plain,BODY+"\n\n<!-- 来源: "+URL+" -->\n")
        self.assertFalse(self.out.exists())
        self.out.mkdir()
        old = self.out/"01_docs_example_org.md"
        old.write_bytes(b"old note")
        output = ["--output-dir",str(self.out),"--fresh"]
        first,_ = self.invoke("--url",URL,*output)
        path = self.out/self.script["out_name"](URL,1)
        self.assertIn(str(path),first)
        self.assertIn('url: "'+URL+'"',path.read_text(encoding="utf-8"))
        path.write_bytes(b"manual edit")
        repeated,_ = self.invoke("--url",URL,*output)
        self.assertNotIn(str(path),repeated)
        other = URL+"?v=2#table"
        self.assertNotEqual(self.script["out_name"](URL,1),self.script["out_name"](other,1))
        self.invoke("--url",other,*output)
        self.assertEqual(len(list(self.out.glob("*.md"))),4)
        self.assertEqual(old.read_bytes(),b"old note")
        self.assertEqual(path.read_bytes(),b"manual edit")

    def test_concurrent_creates_and_output_errors(self):
        self.out.mkdir()
        write = self.script["write_result"]
        with ThreadPoolExecutor(max_workers=6) as pool:
            paths = list(pool.map(lambda i: write(self.out,URL,1,str(i)),range(12)))
        self.assertEqual(len(set(paths)),12)
        self.assertEqual([p.read_text() for p in paths],list(map(str,range(12))))
        self.invoke("--url",URL,"--output-dir",str(paths[0]),status=2)
        original = Path.open
        def busy(path,mode,*args,**kwargs):
            if path.name.startswith("01_"):
                raise PermissionError("busy")
            return original(path,mode,*args,**kwargs)
        with patch.object(Path,"open",busy):
            success,error = self.invoke("--url",URL,"--url",URL+"/other",
                                        "--output-dir",str(self.out),status=1)
        self.assertIn("busy",error)
        self.assertIn(URL+"/other",success)
        self.assertEqual(len(list(self.out.glob("*.md"))),13)


class ResearchTests(unittest.TestCase):
    def setUp(self):
        cache = tempfile.TemporaryDirectory()
        self.addCleanup(cache.cleanup)
        self.cache = Path(cache.name)
        setting = patch.object(fetch,"CACHE",self.cache)
        setting.start()
        self.addCleanup(setting.stop)

    def test_structure_dedup_coverage_and_cache(self):
        with patch.object(fetch,"download",return_value=(PAGE,"text/html","v1")) as get, \
             patch.object(fetch,"trafilatura_text",return_value=BODY), \
             patch.object(fetch,"browser",side_effect=AssertionError("unexpected browser")):
            report = fetch.research([URL,URL+"#h",URL+"2"],["心跳","重连"])
            self.assertEqual(len(report["duplicates"]),1)
            self.assertEqual(report["sources"][1]["status"],"duplicate")
            self.assertEqual(report["gaps"],["重连"])
            self.assertEqual(report["keyword_coverage"]["心跳"][0]["source"],"S1")
            first = report["sources"][0]
            self.assertEqual(first["method"],"html-structure")
            self.assertEqual(first["title"],"心跳机制")
            self.assertIn("代码块",first["failures"][0])
            meta, content = fetch.fetch(URL,reuse=True)
            self.assertIn('print("heartbeat")',content)
            self.assertIn("interval",content)
            self.assertIn("| --- |",content)
            self.assertTrue(meta["cached"])
            self.assertEqual(get.call_count,2)
            self.assertRaises(fetch.InvalidPage,fetch.quality,BODY,0,1)

    def test_source_fallback_dynamic_and_empty(self):
        with patch.object(fetch,"download",return_value=("<div>Loading</div>","text/html",None)), \
             patch.object(fetch,"trafilatura_text",return_value=""), \
             patch.object(fetch,"browser",side_effect=[BODY,"",BODY]) as render:
            self.assertEqual(fetch.fetch(URL)[0]["method"],"crawl4ai")
            failed = fetch.research([URL],[])["sources"][0]
            self.assertEqual(failed["status"],"failed")
            self.assertEqual(failed["method"],"crawl4ai")
            self.assertTrue(failed["failures"])
            self.assertEqual(fetch.fetch(URL,selector="#loaded")[1],BODY)
            render.assert_called_with(URL,"#loaded")
        with patch.object(fetch,"download",return_value=(PAGE,"text/html",None)), \
             patch.object(fetch,"trafilatura_text",return_value=BODY+'\n```js\n1\n```\n|a|b|'):
            self.assertEqual(fetch.fetch(URL)[0]["method"],"trafilatura")

    def test_retry_bound_and_no_retry_on_access_denial(self):
        with patch.object(fetch,"download",side_effect=TimeoutError("timeout")) as get, \
             patch.object(fetch.time,"sleep"), patch.object(fetch,"browser",return_value=BODY) as render:
            self.assertEqual(fetch.fetch(URL)[0]["method"],"crawl4ai")
            self.assertEqual(get.call_count,3)
            self.assertEqual(render.call_count,1)
        with patch.object(fetch,"download",side_effect=HTTPError(URL,403,"denied",{},None)) as get, \
             patch.object(fetch,"browser") as render:
            self.assertEqual(fetch.fetch(URL)[1],"")
            self.assertEqual(get.call_count,1)
            render.assert_not_called()

    def test_github_and_plain_markdown(self):
        with patch.object(fetch,"download",return_value=(BODY,"text/plain","etag")) as get:
            item,_ = fetch.fetch("https://github.com/org/repo/blob/v1/docs/readme.md")
            self.assertEqual(item["method"],"github-api")
            self.assertEqual(item["version"],"v1")
            get.assert_called_once_with("https://api.github.com/repos/org/repo/contents/docs/readme.md?ref=v1", True)
            self.assertEqual(fetch.fetch(URL)[0]["method"],"http")
            self.assertRaises(ValueError,fetch.canonical,"file:///tmp/test")

    def test_legacy_browser_entry_is_preserved(self):
        result = subprocess.CompletedProcess([],0,BODY+"\n<!-- 来源: url -->","")
        with patch.object(fetch,"crawler_python",return_value=Path(sys.executable)), patch.object(fetch.subprocess,"run",return_value=result) as invoke:
            self.assertEqual(fetch.browser(URL,"article"),BODY)
            command = invoke.call_args.args[0]
            self.assertTrue(Path(command[1]).is_file())
            self.assertEqual(command[2:],["--url",URL,"--raw","--wait-for","article"])

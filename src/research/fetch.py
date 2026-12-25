"""Collect public documentation into a local cache and emit a compact evidence report."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.error import HTTPError
from urllib.parse import urlsplit, urlunsplit, urlencode, unquote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
CRAWLER = ROOT / ".ai/skills/research-collector/scripts/crawl.py"
sys.path.insert(0, str(ROOT / "src"))
from study_paths import settings
from research.environment import crawler_python, research_python

CACHE = settings(ROOT)["cache"] / "research"


class InvalidPage(ValueError):
    pass


class Inaccessible(ValueError):
    pass


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def canonical(url):
    parts = urlsplit(url)
    if parts.scheme not in ("http","https") or not parts.hostname or parts.username is not None:
        raise ValueError("仅支持无凭据的公开 HTTP(S) URL")
    return urlunsplit((parts.scheme,parts.netloc.lower(),parts.path or "/",parts.query,""))


def github(url, ref):
    parts = urlsplit(url)
    path = parts.path.strip("/").split("/")
    if parts.hostname != "github.com" or len(path)<2:
        return None
    api = "https://api.github.com/repos/"+"/".join(path[:2])
    if len(path)==2:
        endpoint = "/readme"
    elif len(path)>=5 and path[2]=="blob":
        ref = ref or unquote(path[3])
        endpoint = "/contents/"+"/".join(path[4:])
    else:
        return None
    return api+endpoint+("?"+urlencode({"ref":ref}) if ref else ""), ref


def download(url, raw=False):
    headers = {"User-Agent":"Study-System-Research/2.0"}
    if raw:
        headers["Accept"] = "application/vnd.github.raw+json"
    with urlopen(Request(url,headers=headers),timeout=18) as response:
        data = response.read(8_000_001)
        if len(data)>8_000_000:
            raise Inaccessible("超出单篇 8 MB 限制")
        mime = response.headers.get_content_type()
        if not (mime.startswith("text/") or mime in {"application/xhtml+xml","application/markdown"} or raw):
            raise Inaccessible("不支持的文档类型 "+mime)
        try:
            body = data.decode(response.headers.get_content_charset() or "utf-8",errors="replace")
        except LookupError as error:
            raise InvalidPage("不支持的页面编码") from error
        return body, mime, response.headers.get("ETag") or response.headers.get("Last-Modified")


class Article(HTMLParser):
    """Keep the technical structures lost by some prose-focused extractors."""
    def __init__(self):
        super().__init__()
        self.body, self.main, self.title = [], [], []
        self.depth = self.hidden = 0
        self.in_title = False
        self.codes = self.tables = 0
        self.first_row = False
        self.columns = 0

    def emit(self, text):
        if not self.hidden:
            (self.main if self.depth else self.body).append(text)

    def handle_starttag(self, tag, attrs):
        if tag in {"script","style","nav","aside","footer","noscript","head"}:
            self.hidden += 1
        if tag=="title":
            self.in_title = True
        if tag in {"main","article"}:
            self.depth += 1
        if self.hidden:
            return
        if tag=="pre":
            self.codes += 1
            self.emit("\n```text\n")
        if tag=="table":
            self.tables += 1
            self.first_row = True
        if tag=="tr":
            self.columns = 0
            self.emit("\n|")
        if tag in {"p","br","li","div","section"}:
            self.emit("\n")
        if re.fullmatch("h[1-6]",tag):
            self.emit("\n"+"#"*int(tag[1])+" ")

    def handle_endtag(self, tag):
        if tag in {"script","style","nav","aside","footer","noscript","head"}:
            self.hidden = max(0,self.hidden-1)
        if tag=="title":
            self.in_title=False
        if tag in {"main","article"}:
            self.depth=max(0,self.depth-1)
        if tag=="pre":
            self.emit("\n```\n")
        if tag in {"td","th"}:
            self.columns += 1
            self.emit(" |")
        if tag=="tr" and self.first_row and self.columns:
            self.emit("\n|" + " --- |"*self.columns)
            self.first_row = False
        if tag in {"p","li","div","table","h1","h2","h3","h4","h5","h6"}:
            self.emit("\n")

    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)
        self.emit(data)


def trafilatura_text(html, url):
    from trafilatura import extract
    return extract(html,url=url,output_format="markdown",include_tables=True,
                   include_formatting=True,include_links=True,include_comments=False) or ""


def browser(url, selector):
    args = [str(crawler_python()),str(CRAWLER),"--url",url,"--raw"]
    if selector:
        args += ["--wait-for",selector]
    run = subprocess.run(args,capture_output=True,text=True,timeout=55)
    if run.returncode:
        raise InvalidPage("Crawl4AI 环境不可用" if run.returncode==2 else "浏览器未取得有效正文")
    return run.stdout.rsplit("<!-- 来源:",1)[0].strip()


def quality(text, codes=0, tables=0):
    compact = re.sub(r"\s+", "",text)
    if re.search(r"(?i)^(?:#+\s*)?(?:access denied|403 forbidden|sign in to continue|请先登录|访问受限|请完成验证)",text.strip()):
        raise Inaccessible("页面要求授权或不可访问")
    if len(compact)<40 or re.search(r"(?i)^(?:loading[.…]*|请稍候|enable javascript)$",compact):
        raise InvalidPage("正文为空或过短")
    fences = re.findall(r"(?m)^\s*(?:`{3,}|~{3,})",text)
    if len(fences)%2 or len(fences)<2*codes:
        raise InvalidPage("代码块不完整")
    if tables and len(re.findall(r"(?m)^\s*\|.*\|",text))<tables:
        raise InvalidPage("表格缺失")
    return text.strip()


def collect(url, ref, selector, item):
    special = github(url,ref)
    codes=tables=0
    title, version = "", None
    if not selector:
        item["method"] = "github-api" if special else "http"
        try:
            data,mime,version = download(special[0] if special else url, bool(special))
        except HTTPError as error:
            if error.code in {401,403,404,410,429}:
                raise Inaccessible("HTTP "+str(error.code)) from error
            raise
        item["version"] = (special and special[1]) or version
        if special or mime not in {"text/html","application/xhtml+xml"}:
            return quality(data), item["method"], title, item["version"]
        parsed = Article()
        parsed.feed(data)
        title = item["title"] = "".join(parsed.title).strip()
        codes,tables = parsed.codes,parsed.tables
        for method, extractor in [
            ("trafilatura",lambda:trafilatura_text(data,url)),
            ("html-structure",lambda:"".join(parsed.main or parsed.body))]:
            try:
                return quality(extractor(),codes,tables),method,title,version
            except Inaccessible:
                raise
            except Exception as error:
                item["failures"].append(method+": "+str(error)[:180])
    item["method"] = "crawl4ai"
    return quality(browser(url,selector),codes,tables),"crawl4ai",title,version


def fetch(url, ref=None, selector=None, reuse=False):
    key = digest(json.dumps([url,ref,selector]))
    folder = CACHE/key
    meta, content = folder/"source.json",folder/"body.md"
    if reuse and meta.is_file() and content.is_file():
        item=json.loads(meta.read_text(encoding="utf-8"))
        text=content.read_text(encoding="utf-8")
        if item.get("digest")==digest(text):
            return dict(item,cached=True),text
    item = dict(url=url, version=ref, retrieved_at=datetime.now(timezone.utc).isoformat(),
                title="", method=None, summary="", anchors=[], failures=[], cached=False)
    for attempt in range(3):
        try:
            body,method,title,version = collect(url,ref,selector,item)
            break
        except (Inaccessible,InvalidPage) as e:
            item["failures"].append(str(e))
            return item,""
        except (OSError,subprocess.TimeoutExpired) as e:
            item["failures"].append(str(e)[:160])
            if attempt==2:
                if selector or github(url,ref):
                    return item,""
                try:
                    item["method"] = "crawl4ai"
                    body = quality(browser(url,None))
                    method,title,version = "crawl4ai","",None
                    break
                except (ValueError,OSError,subprocess.TimeoutExpired) as failure:
                    item["failures"].append(str(failure)[:160])
                    return item,""
            time.sleep(2**attempt)
    headings = [(i,line.strip("# ")) for i,line in enumerate(body.splitlines(),1) if re.match(r"^#{1,6} ",line)]
    item.update(method=method,title=title or (headings[0][1] if headings else url),
                summary=" ".join(body.split())[:150], version=version, digest=digest(body),
                anchors=[{"line":i,"heading":h} for i,h in headings[:15]] or [{"line":1}],
                body=str(content.relative_to(CACHE)))
    folder.mkdir(parents=True,exist_ok=True,mode=0o700)
    content.write_text(body,encoding="utf-8")
    meta.write_text(json.dumps(item,ensure_ascii=False),encoding="utf-8")
    return item,body


def research(urls,focus,**options):
    results,seen,hashes = [],{},{}
    coverage = {term:[] for term in focus}
    duplicates = []
    for original in urls:
        url=canonical(original)
        if url in seen:
            duplicates.append({"url":original,"same_as":seen[url]})
            continue
        item,body = fetch(url,**options)
        item["id"] = seen[url] = "S"+str(len(results)+1)
        results.append(item)
        if not body:
            item["status"]="failed"
            continue
        fingerprint=digest(" ".join(body.split()))
        if fingerprint in hashes:
            item.update(status="duplicate",same_as=hashes[fingerprint])
            continue
        hashes[fingerprint]=item["id"]
        item["status"]="ok"
        for term in focus:
            for i,line in enumerate(body.splitlines(),1):
                if term.casefold() in line.casefold():
                    coverage[term].append({"source":item["id"],"line":i,"excerpt":line[:150]})
                    break
    return dict(sources=results,duplicates=duplicates,keyword_coverage=coverage,
                gaps=[term for term,hits in coverage.items() if not hits])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url",action="append",required=True)
    parser.add_argument("--focus",action="append",default=[])
    parser.add_argument("--ref",help="GitHub 版本")
    parser.add_argument("--wait-for",help="动态网页正文 CSS 选择器")
    parser.add_argument("--cache",action="store_true",help="复用本地缓存，默认刷新")
    args=parser.parse_args()
    report=research(args.url,args.focus,ref=args.ref,selector=args.wait_for,reuse=args.cache)
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return int(any(row["status"]=="failed" for row in report["sources"]))


if __name__=="__main__":
    local = research_python()
    if local!=Path(sys.executable):
        sys.exit(subprocess.call([str(local),"-B",*sys.argv]))
    try:
        sys.exit(main())
    except (ValueError,OSError) as error:
        sys.exit(str(error))

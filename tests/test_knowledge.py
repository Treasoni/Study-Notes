import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]/"src/knowledge"


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()
        self.vault = self.base / "授权目录"
        self.vault.mkdir()
        self.a = self.vault/"a.md"
        self.a.write_text("---\ntitle: MQTT\naliases: [心跳]\ntags:\n  - 网络\n---\n## 断线重连\n\n设置心跳间隔\n")
        self.b = self.base/"workspace/example/output/final_note.md"
        self.b.parent.mkdir(parents=True)
        self.b.write_text("# 心跳检测\n\n重试策略")
        (self.base/"workspace/example/00_intent.md").write_text("心跳")
        (self.vault/"templates").mkdir()
        (self.vault/"templates/a.md").write_text("心跳")
        try:
            (self.vault/"link.md").symlink_to(self.b)
        except OSError as exc:
            if getattr(exc,"winerror",None)!=1314:
                raise
            # Junctions do not require the Windows file-symlink privilege.
            subprocess.run(["node","-e","require('fs').symlinkSync(process.argv[1],process.argv[2],'junction')",
                            self.b.parent,self.vault/"link"],check=True)

    def execute(self, *args):
        return subprocess.check_output([sys.executable, ROOT/"index.py",*args,"--json"],cwd=self.base,text=True)

    def query(self,*args):
        return json.loads(self.execute(*args,"--vault",self.vault))

    def test_incremental_scoping_and_cjk(self):
        self.assertEqual(self.query("index")["indexed"],2)
        self.assertEqual(self.query("index")["changed"],0)
        for term in ["心跳","间隔","重连","MQTT","网络"]:
            result = self.query("search",term)
            self.assertIn(str(self.a),[h["path"] for h in result["hits"]])
        self.assertEqual(self.query("search","心跳")["suggestion"],"MERGE")
        result = self.query("search","心跳","--project","example","--stage","intent")
        self.assertEqual(len(result["hits"]),1)
        self.assertIn("心跳间隔",(self.b.parents[1]/"overlap_intent.md").read_text())
        self.a.write_text("全新文档")
        self.assertEqual(self.query("index")["changed"],1)
        self.assertEqual(self.query("search","MQTT")["hits"],[])
        self.assertEqual(json.loads(self.execute("index"))["removed"],1)
        self.a.unlink()
        self.assertEqual(self.query("index")["indexed"],1)

    def test_code_boundaries_preserve_prose_positions_and_note_titles(self):
        self.a.write_text("# 重试策略\n前言\n```text\n示例内容\n```\n退避时间")
        hit = self.query("search","退避")["hits"][0]
        self.assertEqual((hit["line"],hit["excerpt"]),(6,"退避时间"))
        self.a.write_text("# 代码示例\n```text\n示例内容\n```")
        self.assertEqual(self.query("search","代码示例")["hits"][0]["path"],str(self.a))

    def test_heading_only_sections_and_old_index_refresh(self):
        self.a.write_bytes(("---\r\ntitle: 原始标题\r\n---\r\n# 蓝牙配网\r\n"
                            "## 配对窗口\r\n### 设备发现\r\n正文示例\r\n"
                            "## 独立章节\r\n~~~c\r\nvoid restart();\r\n~~~\r\n"
                            "## 功耗估算").encode())
        self.query("index")
        # Simulate an earlier populated index with the same file metadata.
        stat = self.a.stat()
        old = f"{stat.st_mtime_ns}:{stat.st_size}:{stat.st_ctime_ns}"
        db = sqlite3.connect(self.base/".cache/knowledge/notes.sqlite")
        self.addCleanup(db.close)
        with db:
            db.execute("UPDATE files SET stamp=? WHERE path=?",(old,str(self.a)))
            db.execute("DELETE FROM chunks WHERE path=?",(str(self.a),))
            db.execute("DROP TABLE code_ids")
        self.assertEqual(self.query("index")["changed"],1)
        self.assertEqual(self.query("index")["changed"],0)
        for term,line in [("蓝牙配网",4),("配对窗口",5),("独立章节",8),("功耗估算",12)]:
            hits = self.query("search",term)["hits"]
            self.assertEqual([(h["line"],h["section"]) for h in hits],[(line,term)])
        self.assertEqual(self.query("search","原始标题")["hits"][0]["path"],str(self.a))
        self.assertEqual(self.query("search","正文示例")["hits"][0]["line"],7)
        command = [sys.executable,"-B",ROOT/"consolidate.py","group","--vault",self.vault,
                   "--project","group-test","--topic","配对窗口"]
        for changed in (1,0):
            result = json.loads(subprocess.check_output(command,cwd=self.base,text=True))
            self.assertEqual(result["stats"]["changed"],changed)
            self.assertEqual(result["groups"][0]["count"],1)

    def test_explicit_code_identifier_scope_and_cache_invalidation(self):
        identifier = "esp_mqtt_client_start"
        self.a.write_text(f"# 接入\n## 连接\n```c\n{identifier}(client);\n```\n"
                          "~~~js\nsetKeepAlive(10000)\n~~~\n结束")
        self.b.write_text(f"# 私有项目\n```c\n{identifier}();\n```")
        self.assertEqual(self.query("search",identifier)["hits"],[])
        self.query("index","--include-code")
        result = self.query("search",identifier.upper(),"--include-code","--project","example","--stage","outline")
        self.assertEqual(result["changed"],0)
        self.assertEqual(len(result["hits"]),1)
        hit = result["hits"][0]
        self.assertEqual((hit["kind"],hit["path"],hit["line"],hit["section"]),("code",str(self.a),4,"连接"))
        self.assertIn(identifier,hit["excerpt"])
        self.assertIn("代码标识符",(self.b.parents[1]/"overlap_outline.md").read_text())
        self.assertEqual(self.query("search","setKeepAlive","--include-code")["hits"][0]["line"],7)
        self.assertEqual(self.query("search","esp_mqtt_client","--include-code")["hits"],[])
        self.assertEqual(self.query("search",identifier)["hits"],[])
        self.a.write_text("已更新")
        self.assertEqual(self.query("index")["changed"],1)
        self.assertEqual(self.query("search",identifier,"--include-code","--project","example")["hits"],[])
        self.b.unlink()
        removed = self.query("search",identifier,"--include-code")
        self.assertEqual(removed["removed"],1)
        self.assertEqual(removed["hits"],[])

    def test_merge_never_changes_originals(self):
        originals = [file.read_bytes() for file in (self.a,self.b)]
        def merge(*args):
            path = subprocess.check_output([sys.executable,ROOT/"merge.py",self.a,self.b,"--project","merge",*args],
                                           cwd=self.base,text=True)
            return Path(path.strip())
        review = merge()
        self.assertIn("心跳间隔",(review/"merge_draft.md").read_text())
        self.assertIn("重试策略",(review/"changes.diff").read_text())
        revised = merge("--draft", review/"merge_draft.md")
        self.assertNotEqual(review,revised)
        self.assertEqual(originals,[file.read_bytes() for file in (self.a,self.b)])

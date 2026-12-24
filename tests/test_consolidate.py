import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

COMMAND = Path(__file__).resolve().parents[1]/"src/knowledge/consolidate.py"


class ConsolidationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.vault = self.base/"笔记"
        self.vault.mkdir()
        self.folder = self.base/"workspace/mqtt/consolidation"

    def call(self, *args, fail=False):
        run = subprocess.run([sys.executable,"-B",COMMAND,*args],cwd=self.base,
                             env={k:v for k,v in os.environ.items() if k!="WORKSPACE_PATH"},
                             capture_output=True,text=True)
        if fail:
            self.assertNotEqual(run.returncode,0,run.stdout)
            return run.stdout+run.stderr
        self.assertEqual(run.returncode,0,run.stderr+run.stdout)
        return json.loads(run.stdout)

    def notes(self):
        for i,(name,text) in enumerate([
            ("心跳","周期为 30秒，发送探测包。"),
            ("连接保活","周期为 60秒，发送探测包。\n\n独有参数 v2"),
            ("ESP32 实战案例","keepalive 案例 [[失效]] ![](missing.png)")]):
            (self.vault/f"{i}{name}.md").write_text("# MQTT "+name+"\n\n"+text)

    def test_three_sources_evidence_review_drift_and_recovery(self):
        self.notes()
        scan = ("group","--vault",self.vault,"--topic","MQTT")
        result = self.call(*scan)
        self.assertEqual(len(result["groups"]),1)
        key = result["groups"][0]["id"]
        report = (self.folder/"groups.md").read_text()
        for word in ["≈心跳","L3","案例双链","参数差异","独有参数"]:
            self.assertIn(word,report)
        self.call("group","--project","mqtt","--prepare",key)
        check = ("check","--project","mqtt","--group",key)
        old = self.call(*check,fail=True)
        for word in ["失效","missing.png","独有内容","冲突"]:
            self.assertIn(word,old)
        review = self.folder/key
        path = review/"sources.json"
        data = json.loads(path.read_text())
        for s in data["sources"]:
            s.update(action="merge",unique="已保留关键参数")
        data["conflicts"]="30秒和60秒是不同示例，待核实版本"
        path.write_text(json.dumps(data))
        draft = review/"merge_draft.md"
        draft.write_text("```js\n")
        self.call(*check,"--diff")
        self.assertIn("静态检查",self.call(*check,"--approve","--reason","测试",fail=True))
        draft.write_text("# 心跳\n不同版本保活周期分别为 30秒和60秒。")
        self.assertIn("差异已过期",self.call(*check,fail=True))
        self.call(*check,"--diff")
        self.assertIn("尚未确认",self.call("check","--project","mqtt","--final",fail=True))
        self.call(*check,"--approve","--reason","确认本组")
        self.assertEqual(self.call("check","--project","mqtt","--final")["next"],None)
        self.assertTrue(self.call(*scan)["groups"][0]["review"])
        draft.write_text("改动")
        self.assertIn("重新确认",self.call(*check,fail=True))
        data["sources"].pop()
        path.write_text(json.dumps(data))
        self.assertIn("遗漏",self.call(*check,fail=True))
        next(self.vault.glob("*.md")).write_text("原文变化")
        self.assertIn("原文有变化",self.call(*check,fail=True))
        self.assertEqual(self.call(*scan,"--refresh")["stats"]["changed"],1)
        self.assertTrue(draft.is_file())

    def test_crlf_draft_and_diff_keep_the_original_bytes(self):
        self.notes()
        note = self.vault/"0心跳.md"
        original = b"---\r\ntitle: MQTT\r\n---\r\n" + note.read_text().replace("\n","\r\n").encode()
        note.write_bytes(original)
        result = self.call("group","--vault",self.vault,"--topic","MQTT")
        key = result["groups"][0]["id"]
        self.call("group","--project","mqtt","--prepare",key)
        review = self.folder/key
        self.assertNotIn(b"\r",(review/"merge_draft.md").read_bytes())
        self.assertNotIn(b"title: MQTT",(review/"merge_draft.md").read_bytes())
        message = self.call("check","--project","mqtt","--group",key,fail=True)
        self.assertNotIn("差异已过期",message)
        self.assertEqual(note.read_bytes(),original)

    def test_scoped_and_incremental_collections(self):
        for n in (30,300,510):
            with self.subTest(n=n):
                for i in range(len(list(self.vault.glob("*.md"))),n):
                    (self.vault/f"note{i:03}.md").write_text(f"# 主题 topic{i//3}\n\n原理与案例 topic{i//3} 内容{i}")
                scan = ("group","--project","mqtt","--vault",self.vault,"--refresh")
                result = self.call(*scan)
                self.assertEqual(result["stats"]["indexed"],n)
                self.assertEqual(self.call(*scan)["stats"]["changed"],0)
                plan = json.loads((self.folder/"groups.json").read_text())
                self.assertEqual(len(plan["inventory"]),n)
                self.assertTrue(all(1<=len(g["sources"])<=5 for g in plan["groups"]))
                self.assertEqual(len({s["path"] for g in plan["groups"] for s in g["sources"]}),n)

    def test_personal_synonyms_and_data_paths(self):
        (self.vault/"a.md").write_text("# broker\n\n定义")
        (self.vault/"b.md").write_text("# 消息代理\n\n解释")
        (self.vault/"c.md").write_text("# unrelated\n\n不相关")
        (self.base/"study.local.json").write_text(json.dumps({
            "dataDir":"personal","preferences":{"synonyms":[["broker","消息代理"]]}}))
        result = self.call("group","--topic","broker","--vault",self.vault)
        self.assertEqual([g["count"] for g in result["groups"]],[2])
        self.assertTrue((self.base/"personal/workspace/broker/consolidation/groups.md").exists())
        self.assertFalse((self.base/".cache").exists())

    def test_explicit_files_and_user_regroup(self):
        self.notes()
        files = sorted(self.vault.glob("*.md"))[:2]
        args = ("group","--project","mqtt","--files",*files)
        self.assertEqual(self.call(*args)["groups"][0]["count"],2)
        user = self.base/"selection.json"
        user.write_text(json.dumps([[str(files[0])]]))
        self.assertIn("遗漏",self.call(*args,"--groups",user,"--refresh",fail=True))
        user.write_text(json.dumps([[str(path)] for path in files]))
        self.assertEqual(len(self.call(*args,"--groups",user,"--refresh")["groups"]),2)

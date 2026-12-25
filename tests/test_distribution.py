"""Exercise the updater against a disposable local Git origin with no network."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from release_fixture import publish
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


class DistributionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.upstream = self.base/"source"
        self.local = self.base/"study system"
        self.data = self.base/"study-data"
        self.env = {k:v for k,v in os.environ.items() if k!="WORKSPACE_PATH"}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_AUTHOR_NAME="Fixture", GIT_COMMITTER_NAME="Fixture",
                        GIT_AUTHOR_EMAIL="test@example.invalid", GIT_COMMITTER_EMAIL="test@example.invalid")
        self.mirror = self.base/"mirror"
        self.env["STUDY_RELEASE_DIR"] = str(self.mirror)
        self.upstream.mkdir()
        self.git("init","-q","-b","main")
        (self.upstream/"src").mkdir()
        for name in ("study.py","study_paths.py","export.py"):
            shutil.copy2(ROOT/"src"/name,self.upstream/"src"/name)
        shutil.copytree(ROOT/"src/updates",self.upstream/"src/updates",
                        ignore=shutil.ignore_patterns("__pycache__"))
        (self.upstream/"README.md").write_text("style\nline2\nline3\ncheck\n")
        shutil.copy2(ROOT/".gitignore",self.upstream/".gitignore")
        # The independent tool distribution keeps its own workspace private.
        with (self.upstream/".gitignore").open("a") as file:
            file.write("\n/workspace/\n")
        (self.upstream/".learnings").mkdir()
        (self.upstream/".learnings/LEARNINGS.md").write_text("# Template")
        self.release("1.0.0")
        self.git("clone","-q",self.upstream,self.local)
        self.config = self.local/"study.local.json"

    def git(self,*args,cwd=None):
        return subprocess.check_output(["git",*args],cwd=cwd or self.upstream,
                                       text=True,env=self.env).strip()

    def release(self,version,setup="node --version",versions=(1,2),check="node --version"):
        pkg = dict(name="fixture",version=version,private=True,
                   study=dict(workflowVersions=versions,dataVersion=1),
                   scripts={"ai:setup":setup,"ai:check":check})
        (self.upstream/"package.json").write_text(json.dumps(pkg))
        (self.upstream/"CHANGELOG.md").write_text("# Releases\n\n## v"+version+"\n\nChanges\n")
        self.git("add",".")
        self.git("commit","-qm","release "+version)
        self.git("tag","-a","v"+version,"-m","fixture")
        publish(self.upstream,self.mirror)

    def call(self,*args,fail=False):
        result = subprocess.run([sys.executable,"-B","src/study.py",*args],cwd=self.local,
                                capture_output=True,text=True,env=self.env)
        message = result.stdout+result.stderr
        self.assertEqual(result.returncode!=0,fail,message)
        return message

    def preview(self,*args):
        return json.loads(self.call("update","--preview","--json",*args))

    def install(self,*args,fail=False):
        key = self.preview(*args)["preview"]
        return self.call("update","--apply",key,fail=fail)

    def test_study_notes_checks_main_without_install_or_personal_data(self):
        pin = self.local/"tools/study-system.commit"
        pin.parent.mkdir()
        pin.write_text(self.git("rev-parse", "HEAD")+"\n")
        self.env.update(GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0=f"url.{self.upstream.as_uri()}.insteadOf",
                        GIT_CONFIG_VALUE_0="https://github.com/Treasoni/study-system.git",
                        GIT_ALLOW_PROTOCOL="file")
        before = self.git("status", "--porcelain", cwd=self.local)
        self.assertEqual(self.preview()["status"], "current")
        self.release("1.0.1")
        result = self.preview()
        self.assertEqual(result["status"], "different")
        self.assertEqual(result["current"], pin.read_text().strip())
        self.assertEqual(result["target"], self.git("rev-parse", "HEAD"))
        self.assertIn(result["target"], self.call("update"))
        self.assertIn("只读", self.call("update", "--apply", "P123", fail=True))
        self.assertEqual(before, self.git("status", "--porcelain", cwd=self.local))
        self.assertFalse(self.config.exists() or self.data.exists())

    def test_init_paths_and_private_learnings(self):
        old = self.local/"workspace/old/output"
        old.mkdir(parents=True)
        (old/"final_note.md").write_text("旧成稿")
        (self.data/"workspace/old/output").mkdir(parents=True)
        (self.data/"workspace/workflow-runs/.locks").mkdir(parents=True)
        self.call("init")
        self.assertEqual((self.data/"workspace/old/output/final_note.md").read_text(),"旧成稿")
        conf = json.loads(self.config.read_text())
        conf.update(vault=str(self.base/"private vault"),preferences={"depth":"简明"})
        self.config.write_text(json.dumps(conf))
        log = self.data/"learnings/LEARNINGS.md"
        log.write_text("个人复盘")
        (self.data/"preferences/writing.json").write_text('{"depth":"深入","style":"先给结论"}')
        self.call("init")
        self.assertEqual(json.loads(self.config.read_text()),conf)
        self.assertEqual(log.read_text(),"个人复盘")
        self.assertFalse((self.base/"private vault").exists())
        def python(file,*args):
            return subprocess.check_output([sys.executable,"-B",ROOT/file,*args],cwd=self.local,
                                           env=self.env,text=True)
        self.assertIn("个人复盘",python(".ai/hooks/read_learnings.py","--project-root",self.local))
        paths = json.loads(python("src/study_paths.py"))
        self.assertEqual(paths["workspace"],str(self.data/"workspace"))
        self.assertEqual(paths["migrations"],str(self.data/"migrations"))
        self.assertTrue((self.data/"migrations").is_dir())
        self.assertEqual(paths["preferences"],{"depth":"简明","style":"先给结论"})
        self.assertIn("旧成稿",python("src/knowledge/index.py","search","成稿"))
        self.assertTrue((self.data/"cache/knowledge/notes.sqlite").is_file())
        self.assertFalse(self.git("status","--porcelain",cwd=self.local))

    def test_first_init_rejects_same_slug_before_touching_either_workspace(self):
        old = self.local/"workspace"
        target = self.data/"workspace"
        for workspace,run in [(old,"first"),(target,"other")]:
            (workspace/"workflow-runs").mkdir(parents=True)
            (workspace/"topic").mkdir()
            (workspace/"topic"/(run+".md")).write_text(run)
            (workspace/"workflow-runs"/(run+".workflow.md")).write_text(
                f"---\nproject_slug: topic\nrun_id: {run}\n---\n")
        (old/"topic/.workflow-owner.json").write_text('{"run_id":"first"}')
        # The older target has no ownership file and no filenames in common.
        def snapshot(folder):
            return {f.relative_to(folder):f.read_bytes() if f.is_file() else None
                    for f in folder.rglob("*")}
        before = (snapshot(old),snapshot(self.data))
        self.assertIn("不能自动合并",self.call("init",fail=True))
        self.assertEqual((snapshot(old),snapshot(self.data)),before)
        self.assertFalse(self.config.exists())

    def test_first_init_preflights_all_files_and_rechecks_after_setup(self):
        old = self.local/"workspace/notes"
        target = self.data/"workspace/notes"
        old.mkdir(parents=True)
        (old/"a.md").write_text("original")
        (old/"b.md").write_text("also original")
        (target/"b.md").mkdir(parents=True)
        self.assertIn("目标目录",self.call("init",fail=True))
        self.assertFalse((target/"a.md").exists())
        self.assertFalse(self.config.exists())
        (target/"b.md").rmdir()
        package = self.local/"package.json"
        data = json.loads(package.read_text())
        data["scripts"]["ai:setup"] = (
            'node -e "require(\'fs\').writeFileSync(\'../study-data/workspace/notes/c.md\',\'other\')"')
        package.write_text(json.dumps(data))
        self.assertIn("不能自动合并",self.call("init",fail=True))
        self.assertEqual(list(target.iterdir()),[target/"c.md"])
        self.assertEqual((target/"c.md").read_text(),"other")
        self.assertFalse(self.config.exists())

    def test_init_preserves_partial_delivery_or_unowned_run(self):
        workspace = self.local/"workspace"
        for name in ["workflow-runs/old.workflow.md","topic/delivery_plan.json",
                     "topic/publication-"+"1"*64+".json","topic/output/moc-publication.json",
                     "topic/consolidation/groups.json"]:
            with self.subTest(name=name):
                file = workspace/name
                file.parent.mkdir(parents=True,exist_ok=True)
                if name.endswith(".md"):
                    content = "---\nworkflow_version: 2\ndelivery_contract: 1\ncurrent_phase: P5\n---\n"
                else:
                    content = json.dumps({"draft":str(workspace/"topic/note.md")})
                file.write_bytes(content.encode())
                self.call("init")
                self.assertEqual(json.loads(self.config.read_bytes())["workspace"],str(workspace))
                self.assertEqual(file.read_bytes(),content.encode())
                self.assertFalse(any((self.data/"workspace").iterdir()))
                file.unlink()
                self.config.unlink()

    def test_init_retains_absolute_publication_and_upgrade_backup(self):
        # This v2 run predates delivery_contract. Its P6 review includes the absolute draft path.
        workspace = self.local/"workspace"
        output = workspace/"topic/output"
        output.mkdir(parents=True)
        state = workspace/"workflow-runs/pub.workflow.md"
        state.parent.mkdir()
        draft = output/"final_note.md"
        target = self.base/"published.md"
        for file in [draft,target]:
            file.write_bytes(b"# Example\n")
        receipt = output/"publication.json"
        subprocess.run(["node","--input-type=module","-e","""
            import {readFileSync} from 'node:fs'
            import {recordPublication, reviewPlan} from './src/publishing/receipt.mjs'
            const [draft,target,file] = process.argv.slice(1)
            const body = readFileSync(draft,'utf8')
            const plan = reviewPlan('pub',draft,body,target,undefined,{body,assets:[],dependencies:[]})
            recordPublication({file},plan)
        """,draft,target,receipt],cwd=ROOT,env=self.env,check=True)
        published = json.loads(receipt.read_bytes())
        for name,sections in [("00_intent.md","核心问题 已有基础 重点深度 排除内容 期望篇幅 验收要求"),
                              ("01_explore_result.md","候选来源 方向选择"),
                              ("02_deep_research.md","来源清单 结论与来源 覆盖与缺口")]:
            (output.parent/name).write_bytes("".join(f"## {s}\n说明\n" for s in sections.split()).encode())
        for name in ["overlap_intent.md","overlap_outline.md","output/moc-report.md"]:
            (output.parent/name).write_bytes(b"ok")
        sample = b"a"*320
        (output.parent/"writing_sample.md").write_bytes(sample)
        meta = dict(workflow_id="learning-note-flow",workflow_version=2,review_contract=1,
                    run_id="pub",project_slug="topic",mode="freeform",current_phase="P7",
                    current_status="in_progress",confirmed_phases="P0,P1,P2,P5,P6",
                    approved_sample=hashlib.sha256(sample).hexdigest(),
                    published_draft=published["plan"]["draftHash"],approved_publication=published["review"])
        statuses = ["✅"]*3+["⏭"]*2+["✅"]*2+["🔲 进行中"]
        header = "".join(f"{k}: {json.dumps(v)}\n" for k,v in meta.items())
        body = "".join(f"> [P{i}] {status}\n" for i,status in enumerate(statuses))
        state.write_bytes(("---\n"+header+"---\n"+body).encode())
        files = [state,receipt,draft,target]
        before = [f.read_bytes() for f in files]
        def check():
            live = Path(subprocess.check_output([sys.executable,"-B","src/study_paths.py","workspace"],
                        cwd=self.local,env=self.env,text=True).strip())
            subprocess.run(["node",ROOT/"src/workflow/check.mjs",live/"workflow-runs"/state.name,"P7"],
                           cwd=self.local,env=self.env,check=True)
            self.assertEqual(live,workspace)
            self.assertEqual([f.read_bytes() for f in files],before)
        check()
        self.call("init")
        self.call("init")
        check()
        self.assertFalse(any((self.data/"workspace").iterdir()))
        self.release("1.1.0")
        self.install()
        check()
        backup = next((self.data/"backups").iterdir())
        self.assertEqual((backup/"workflow-runs"/state.name).read_bytes(),state.read_bytes())
        self.assertEqual((backup/self.config.name).read_bytes(),self.config.read_bytes())

    def test_init_preserves_preexisting_migrations_by_id(self):
        source = self.base/"旧资料"
        source.mkdir()
        (source/"a.md").write_bytes(b"# A\n![](img.png)")
        (source/"img.png").write_bytes(b"image")
        def migrate(*args, fail=False):
            result = subprocess.run(["node",ROOT/"src/migration/cli.mjs",*args],cwd=self.local,
                                    capture_output=True,text=True,env=self.env)
            self.assertEqual(result.returncode!=0,fail,result.stderr)
            return result.stderr if fail else json.loads(result.stdout)
        plan = migrate("plan","--source",source)
        run = plan["run"]
        migrate("apply","--run",run,"--confirm",plan["confirm"],"--batch-size","1")
        self.call("init")
        self.call("init")
        self.assertFalse((self.data/"workspace/.migrations").exists())
        self.assertEqual(migrate("status")[0]["plan"],plan["plan"])
        self.assertEqual(migrate("status","--run",run)["completed"],1)
        first = self.data/"migrations"/run
        first.mkdir()
        self.assertIn("多个记录",migrate("resume","--run",run,fail=True))
        first.rmdir()
        self.assertEqual(migrate("resume","--run",run)["phase"],"verified")
        self.assertEqual(migrate("verify","--run",run)["verified"],plan["total"])
        undo = migrate("rollback","--run",run)
        self.assertEqual(migrate("rollback","--run",run,"--confirm",undo["rollbackConfirm"])["phase"],"rolled-back")
        self.assertEqual((source/"img.png").read_bytes(),b"image")
        fresh = migrate("plan","--source",source)
        self.assertEqual(Path(fresh["plan"]).parent.parent,self.data/"migrations")
        self.assertEqual(len(migrate("status")),2)

    def test_workflow_migration_keeps_original_workspace(self):
        workspace = self.local/"workspace"
        journal = workspace/".migrations"/("a"*32)
        journal.mkdir(parents=True)
        (journal/"migration-plan.json").write_text(json.dumps({"workflow":str(workspace/"workflow-runs/a.workflow.md")}))
        self.call("init")
        config = json.loads(self.config.read_text())
        self.assertEqual(Path(config["workspace"]),workspace)
        self.assertEqual(config["migrationRoots"],[str(workspace/".migrations")])

    def test_first_install_distinguishes_custom_and_managed_names(self):
        source = self.local/".ai/skills/core/SKILL.md"
        source.parent.mkdir(parents=True)
        source.write_text("managed")
        personal = self.local/".agents/skills/mine/SKILL.md"
        personal.parent.mkdir(parents=True)
        personal.write_text("keep")
        package = self.local/"package.json"
        data = json.loads(package.read_text())
        data["scripts"]["ai:check"] = "node -e \"process.exit(1)\""
        package.write_text(json.dumps(data))
        dep = self.local/"node_modules/rulesync/package.json"
        dep.parent.mkdir(parents=True)
        dep.write_text("{}")
        self.call("init")
        self.assertEqual(personal.read_text(),"keep")
        conflict = self.local/".claude/skills/core/SKILL.md"
        conflict.parent.mkdir(parents=True)
        conflict.write_text("my own")
        self.call("init",fail=True)
        self.assertEqual(conflict.read_text(),"my own")

    def test_tag_upgrade_preserves_private_data_and_runs(self):
        self.call("init")
        original = self.config.read_bytes()
        run = self.data/"workspace/workflow-runs/test.workflow.md"
        run.parent.mkdir()
        run.write_text("---\nworkflow_version: 2\ncurrent_phase: P2\ncurrent_status: in_progress\n---\n")
        self.release("1.1.0")
        self.git("tag","v3.0.0-rc.1")
        old = self.git("rev-parse","HEAD",cwd=self.local)
        self.assertIn("仅预览",self.call("update","--preview"))
        self.assertEqual(old,self.git("rev-parse","HEAD",cwd=self.local))
        self.assertIn("升级完成",self.install())
        self.assertEqual(self.git("rev-parse","HEAD"),self.git("rev-parse","HEAD",cwd=self.local))
        self.assertEqual(original,self.config.read_bytes())
        backup = next((self.data/"backups").iterdir())
        self.assertEqual((backup/"workflow-runs"/run.name).read_bytes(),run.read_bytes())
        self.assertIn("最新稳定版",self.call("update"))
        self.release("1.2.0",versions=[1])
        self.assertIn("不兼容",self.call("update",fail=True))

    def test_failures_leave_original_checkout_intact(self):
        self.call("init")
        self.release("1.1.0",setup='node -e "process.exit(1)"')
        before = self.git("rev-parse","HEAD",cwd=self.local)
        self.install(fail=True)
        self.assertEqual(before,self.git("rev-parse","HEAD",cwd=self.local))
        self.release("1.2.0")
        (self.local/"local.md").write_text("uncommitted")
        self.assertEqual(self.preview()["mode"],"files")
        self.git("add","local.md",cwd=self.local)
        self.git("commit","-qm","local edit",cwd=self.local)
        self.assertEqual(self.preview()["mode"],"files")
        self.assertEqual((self.local/"local.md").read_text(),"uncommitted")

    def test_new_skill_is_never_allowed_to_take_a_private_name(self):
        self.call("init")
        path = self.local/".agents/skills/extra/SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text("my own")
        self.release("1.0.1",setup="node -e \"require('fs').mkdirSync('.agents/skills/extra',{recursive:true})\"" )
        self.assertIn("个人扩展同名",self.install(fail=True))
        self.assertEqual(path.read_text(),"my own")

    def test_manual_only_and_pinned_preview(self):
        self.call("init")
        self.release("1.1.0")
        current = self.git("rev-parse","HEAD",cwd=self.local)
        self.assertIn("未确认",self.call("update",fail=True))
        self.assertEqual(self.git("rev-parse","HEAD",cwd=self.local),current)
        preview = self.preview()
        self.release("1.2.0")
        self.call("update","--apply",preview["preview"])
        self.assertEqual(json.loads((self.local/"package.json").read_bytes())["version"],"1.1.0")
        self.assertIn("重新预览",self.call("update","--apply",preview["preview"],fail=True))

    def test_zip_merge_conflict_and_restore(self):
        shutil.rmtree(self.local/".git")
        self.call("init")
        doc = self.local/"README.md"
        doc.write_bytes(b"mine\nline2\nline3\ncheck\n")
        (self.upstream/"README.md").write_bytes(b"style\nline2\nline3\nnew check\n")
        self.release("1.1.0")
        plan = self.preview()
        self.assertEqual(plan["actions"]["README.md"],"merge")
        self.call("update","--apply",plan["preview"])
        self.assertEqual(doc.read_bytes(),b"mine\nline2\nline3\nnew check\n")
        (self.upstream/"README.md").write_bytes(b"official\nline2\nline3\nnew check\n")
        self.release("1.2.0")
        plan = self.preview()
        self.assertEqual(plan["conflicts"],["README.md"])
        self.assertIn("未解决",self.call("update","--apply",plan["preview"],fail=True))
        reviewed = json.loads(self.call("update","--resolve",plan["preview"],
                                       "--choose","remote:README.md","--json"))
        applied = json.loads(self.call("update","--apply",reviewed["preview"],"--json"))
        self.assertTrue(doc.read_bytes().startswith(b"official"))
        doc.write_bytes(b"later\n")
        restore = self.preview("--restore",applied["backup"])
        self.assertEqual(restore["conflicts"],["README.md"])
        decision = json.loads(self.call("update","--resolve",restore["preview"],
                                       "--choose","local:README.md","--json"))
        self.call("update","--apply",decision["preview"])
        self.assertEqual(doc.read_bytes(),b"later\n")
        self.assertEqual(json.loads((self.local/"package.json").read_bytes())["version"],"1.1.0")
        self.assertFalse((self.local/".git").exists())

    def test_template_personal_history_and_stale_file(self):
        self.call("init")
        self.git("remote","set-url","origin","https://example.invalid/own",cwd=self.local)
        note = self.local/"README.md"
        note.write_bytes(b"personal")
        self.git("commit","-qam","custom",cwd=self.local)
        personal = self.git("rev-parse","HEAD",cwd=self.local)
        self.release("1.1.0")
        plan = self.preview()
        self.assertEqual(plan["mode"],"files")
        note.write_bytes(b"later")
        self.assertIn("重新预览",self.call("update","--apply",plan["preview"],fail=True))
        self.install()
        self.assertEqual(note.read_bytes(),b"later")
        self.assertEqual(self.git("rev-parse","HEAD",cwd=self.local),personal)
        self.assertEqual(self.git("remote","get-url","origin",cwd=self.local),"https://example.invalid/own")

    def test_unknown_legacy_and_verified_adoption(self):
        self.call("init")
        shutil.rmtree(self.local/".git")
        shutil.rmtree(self.data/"updates")
        (self.local/"README.md").write_bytes(b"personal")
        self.release("1.1.0")
        old = self.local
        self.assertIn("无法核实",self.call("update","--preview",fail=True))
        self.local = self.upstream
        args = ("--adopt",str(old))
        self.assertEqual(self.preview(*args)["mode"],"separate")
        plan = self.preview(*args,"--base","v1.0.0")
        self.call("update",*args,"--apply",plan["preview"])
        self.local = old
        self.release("1.2.0")
        self.install()
        self.assertEqual((old/"README.md").read_bytes(),b"personal")

    def test_ignore_unpublished_and_reject_bad_package(self):
        self.call("init")
        self.release("1.1.0")
        index = self.mirror/"releases.json"
        records = json.loads(index.read_bytes())
        for flags in [dict(draft=True),dict(prerelease=True),dict(published_at=None)]:
            index.write_text(json.dumps([records[0],dict(records[1],**flags)]))
            self.assertEqual(self.preview()["status"],"current")
        index.write_text(json.dumps(records))
        (self.mirror/"v1.1.0/study-system.zip").write_bytes(b"corrupt")
        self.assertIn("摘要不匹配",self.call("update","--preview",fail=True))

    def test_failed_check_rolls_back_only_touched_files(self):
        self.call("init")
        shutil.rmtree(self.local/".git")
        package = self.local/"package.json"
        before = package.read_bytes()
        script = """node -e "if(require('fs').existsSync('study.local.json'))process.exit(1)" """
        self.release("1.1.0",check=script)
        self.assertIn("更新中断",self.install(fail=True))
        self.assertEqual(before,package.read_bytes())
        self.assertFalse((next((self.data/"updates").iterdir())/"installed.json").exists())

    def test_legacy_side_copy_without_config(self):
        shutil.rmtree(self.local/".git")
        old = self.local
        (old/"README.md").write_bytes(b"mine\n")
        self.local = self.upstream
        args = ("--adopt",str(old))
        preview = self.preview(*args)
        self.assertEqual(preview["mode"],"separate")
        choices = [item for name in preview["conflicts"] for item in ("--choose","remote:"+name)]
        ready = json.loads(self.call("update",*args,"--resolve",preview["preview"],*choices,"--json"))
        result = json.loads(self.call("update",*args,"--apply",ready["preview"],"--json"))
        self.assertEqual((old/"README.md").read_bytes(),b"mine\n")
        self.assertFalse((old/"study.local.json").exists())
        self.local = Path(result["directory"])
        self.assertEqual(self.preview()["status"],"current")
        self.assertEqual(Path(json.loads((self.local/"study.local.json").read_bytes())["workspace"]),old/"workspace")

    def test_tty_confirmation_and_default_cancel(self):
        self.call("init")
        self.release("1.1.0")
        script = """import runpy,sys
sys.path.insert(0,'src')
sys.argv=['src/study.py','update']
sys.stdin.isatty=lambda:True
sys.stdout.isatty=lambda:True
runpy.run_path('src/study.py',run_name='__main__')
"""
        def interactive(answers):
            return subprocess.run([sys.executable,"-B","-c",script],cwd=self.local,
                                  capture_output=True,text=True,env=self.env,input=answers,check=True).stdout
        self.assertIn("已取消",interactive("\n\n"))
        self.assertIn("已取消",interactive(""))
        self.assertEqual(self.preview()["current"],"v1.0.0")
        self.assertIn("升级完成",interactive("n\ny\n"))

    def test_clean_own_origin_uses_files_and_preserves_history(self):
        self.call("init")
        self.git("remote","set-url","origin","https://example.invalid/own",cwd=self.local)
        self.release("1.1.0")
        self.assertEqual(self.preview()["mode"],"files")
        self.install()

    def test_changed_preview_contents_and_path_collisions(self):
        from updates.releases import unique
        for paths in [["src/../notes"],["src/.git/config"],["src/CON"],["src/a","src/A"],
                      ["study.local.json"],["workspace/a.md"],["src/ab\\x"]]:
            with self.assertRaises(ValueError):
                unique(paths)
        self.call("init")
        self.release("1.1.0")
        plan = self.preview()
        path = next((self.data/"updates").iterdir())/(plan["preview"]+".json")
        path.write_bytes(path.read_bytes()+b" ")
        self.assertIn("内容已变化",self.call("update","--apply",plan["preview"],fail=True))

    def test_github_published_assets_and_annotated_tag(self):
        from updates.releases import Catalog, ZIP, INFO
        fixture = self.mirror/"v1.0.0"
        info = json.loads((fixture/INFO).read_bytes())
        url = "https://github.com/example/study/releases/download/v1.0.0/"
        record = dict(tag_name="v1.0.0",draft=False,prerelease=False,published_at="2026-01-01",
                      assets=[dict(name=k,browser_download_url=url+k) for k in (INFO,ZIP)])
        def fetch(address,*args):
            if address.startswith("https://api.github.com/repos/example/study/releases?"):
                return json.dumps([record,dict(record,tag_name="v2.0.0",draft=True)]).encode()
            return (fixture/address.split("/")[-1]).read_bytes()
        refs = "a"*40+"\trefs/tags/v1.0.0\n"+info["commit"]+"\trefs/tags/v1.0.0^{}\n"
        with patch.dict(os.environ,STUDY_RELEASE_DIR="",STUDY_RELEASE_REPOSITORY="example/study"), \
             patch("updates.releases.download",side_effect=fetch), \
             patch("updates.releases.subprocess.check_output",return_value=refs) as remote:
            catalog = Catalog(self.local)
            self.assertEqual(list(catalog.records),["v1.0.0"])
            self.assertEqual(catalog.load("v1.0.0")[0],info)
            remote.return_value = refs.replace(info["commit"],"f"*40)
            with self.assertRaisesRegex(ValueError,"提交不符"):
                Catalog(self.local).load("v1.0.0")

    def test_symlinked_target_is_not_read_or_replaced(self):
        if os.name=="nt":
            self.skipTest("Windows requires additional symlink rights")
        self.call("init")
        self.release("1.1.0")
        path = self.local/"README.md"
        other = self.base/"personal.md"
        path.rename(other)
        before = other.read_bytes()
        path.symlink_to(other)
        self.assertIn("拒绝链接",self.call("update","--preview",fail=True))
        self.assertEqual(other.read_bytes(),before)

    def test_lock_and_modified_during_preview(self):
        from updates.apply import lock
        self.call("init")
        self.release("1.1.0")
        key = self.preview()["preview"]
        with lock(next((self.data/"updates").iterdir())):
            self.assertIn("正在更新",self.call("update","--apply",key,fail=True))
        (self.data/"preferences/writing.json").write_bytes(b'{"style":"short"}')
        self.assertIn("重新预览",self.call("update","--apply",key,fail=True))

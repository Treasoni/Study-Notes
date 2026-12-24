"""Check public export against a synthetic origin, never the developer's branch."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]


class ExportTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name).resolve()
        self.repo=self.base/"private"
        self.repo.mkdir()
        self.output=self.base/"发布 目录"
        self.env=dict(os.environ,GIT_CONFIG_GLOBAL=os.devnull,GIT_CONFIG_NOSYSTEM="1",
                      GIT_AUTHOR_NAME="Fixture",GIT_COMMITTER_NAME="Fixture",
                      GIT_AUTHOR_EMAIL="test@example.invalid",GIT_COMMITTER_EMAIL="test@example.invalid")
        self.git("init","-q","-b","main")
        for name in ("LICENSE","THIRD_PARTY.md","README.md","AGENTS.md","CLAUDE.md","CHANGELOG.md",
                     "package.json","package-lock.json","src/study.py","src/study_paths.py",
                     "docs/ai/architecture.md","docs/ai/overview.md"):
            (self.repo/name).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/name,self.repo/name)
        for name in ("workspace/a.md",".workbuddy/memory/private.md",".learnings/LEARNINGS.md",
                     "study.local.json","docs/ai/tasks.md","docs/superpowers/plan.md",".env",".cache/notes.sqlite"):
            (self.repo/name).parent.mkdir(parents=True,exist_ok=True)
            (self.repo/name).write_text("private-marker",encoding="utf-8")
        self.git("add","--all")
        self.git("commit","-qm","fixture")

    def git(self,*args):
        return subprocess.check_output(["git",*args],env=self.env,cwd=self.repo,text=True).strip()

    def export(self,*args,success=True):
        result=subprocess.run([sys.executable,ROOT/"src/export.py","--output",self.output,*args],
                              env=self.env,cwd=self.repo,capture_output=True,text=True)
        self.assertEqual(result.returncode==0,success,result.stderr)
        if success:
            return json.loads(result.stdout)

    def test_only_selected_commit_reaches_clean_release(self):
        original=self.git("rev-parse","HEAD")
        (self.repo/"README.md").write_text("private-marker",encoding="utf-8")
        self.git("commit","-qam","later")
        (self.repo/"LICENSE").write_text("private-marker",encoding="utf-8")
        before=self.git("status","--porcelain")
        manifest=self.export("--ref",original)
        self.assertEqual(before,self.git("status","--porcelain"))
        self.assertNotIn(original,json.dumps(manifest))
        paths={p["path"] for p in manifest["files"]}
        self.assertEqual(paths,{p.relative_to(self.output).as_posix() for p in self.output.rglob("*") if p.is_file()})
        self.assertFalse((self.output/".git").exists())
        for p in paths:
            self.assertNotIn(b"private-marker",(self.output/p).read_bytes())
        self.export(success=False)
        self.assertTrue((self.output/"LICENSE").is_file())

    def test_missing_ref_or_unsafe_nested_file_stops_before_writing(self):
        self.export("--ref","missing",success=False)
        (self.repo/"src/study.local.json").write_text("private-marker")
        self.git("add","src/study.local.json")
        self.git("commit","-qm","misplaced config")
        self.export(success=False)
        self.assertFalse(self.output.exists())

    def test_temporary_directory_alias_and_linked_descendants(self):
        if sys.platform=="darwin":
            self.output=Path(tempfile.gettempdir())/self.base.name/"public"
            self.export()
        alias=self.base/"link"
        if os.name=="nt":
            subprocess.run(["node","-e","require('fs').symlinkSync(process.argv[1],process.argv[2],'junction')",
                            self.repo,alias],check=True)
        else:
            alias.symlink_to(self.repo,target_is_directory=True)
        self.output=alias/"public"
        self.export(success=False)
        self.assertFalse(self.output.exists())

    def test_private_history_still_blocks_public_release_after_file_deletion(self):
        self.git("rm","-qr",".workbuddy","workspace","study.local.json",".cache",".env")
        self.git("commit","-qm","removed from tree")
        result=subprocess.run([sys.executable,"src/study.py","release","--public"],
                              cwd=self.repo,env=self.env,text=True,capture_output=True)
        self.assertNotEqual(result.returncode,0)
        self.assertIn(".workbuddy/memory",result.stdout)

"""Exercise the committed export as a clean, independent local origin on each OS."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile

ROOT=Path(__file__).resolve().parents[1]
ENV={k:v for k,v in os.environ.items() if k not in ("WORKSPACE_PATH","GIT_DIR","GIT_WORK_TREE","GIT_INDEX_FILE")}
ENV.update(GIT_CONFIG_GLOBAL=os.devnull,GIT_CONFIG_NOSYSTEM="1",
           GIT_AUTHOR_NAME="Fixture",GIT_COMMITTER_NAME="Fixture",
           GIT_AUTHOR_EMAIL="test@example.invalid",GIT_COMMITTER_EMAIL="test@example.invalid",
           PYTHONUTF8="1",PYTHONIOENCODING="utf-8")
NODE=shutil.which("node")
NPM=[NODE,os.environ["npm_execpath"]] if os.environ.get("npm_execpath") else [shutil.which("npm")]


def run(root,*args,capture=False):
    result=subprocess.run(args,cwd=root,env=ENV,stdout=subprocess.PIPE if capture else None,
                          check=True,text=True,encoding="utf-8")
    return result.stdout.strip() if capture else None


def exercise(scratch):
    origin=scratch/"公开仓库"
    install=scratch/"study system"
    def git(*args,cwd=origin):
        return run(cwd,"git",*args,capture=True)

    def npm(*args,cwd=install,capture=False):
        return run(cwd,*NPM,"--silent","run",*args,capture=capture)

    manifest=json.loads(npm("study:export","--","--output",origin,cwd=ROOT,capture=True))
    assert manifest["count"]==len(manifest["files"]) and len(manifest["sha256"])==64
    assert not any((origin/p).exists() for p in (".git",".workbuddy","workspace","study.local.json","docs/superpowers"))
    assert "AI-08" not in (origin/"docs/ai/tasks.md").read_text(encoding="utf-8")
    git("init","-q","-b","main")
    git("add","--all")
    git("commit","-qm","Public fixture")
    npm("study:release","--","--public",cwd=origin)
    mirror=scratch/"mirror"
    ENV["STUDY_RELEASE_DIR"]=str(mirror)
    def publish():
        npm("study:release","--","--bundle",mirror/("v"+json.loads((origin/"package.json").read_bytes())["version"]),cwd=origin)
        (mirror/"releases.json").write_text(json.dumps([dict(tag_name=p.name,fixture_origin=str(origin),published_at="2026-01-01",
             prerelease=False,draft=False) for p in mirror.iterdir() if p.is_dir()]))
    publish()
    git("clone","-q",origin,install)
    personal=install/".agents/skills/my-local-skill/SKILL.md"
    personal.parent.mkdir(parents=True)
    personal.write_bytes(b"---\nname: my-local-skill\ndescription: Personal\n---\nKeep me\n")
    before_init=personal.read_bytes()
    npm("study:init")
    assert personal.read_bytes()==before_init
    npm("study:init")
    # Public memory templates have their own links. Exercise those in the
    # same isolated Rulesync fixtures as the development checkout.
    run(install,NODE,"--test","tests/rulesync.test.mjs")
    data=scratch/"study-data"
    paths=json.loads(npm("study:paths",capture=True))
    assert Path(paths["dataDir"])==data
    notes=scratch/"旧 笔记"
    notes.mkdir()
    (notes/"a.md").write_bytes("# 图片\n![](pic.png)\n".encode())
    (notes/"pic.png").write_bytes(b"image\x00data")
    def migrate(*args):
        return json.loads(npm("study:migrate","--",*args,capture=True))
    plan=migrate("plan","--source",notes)
    migrate("apply","--run",plan["run"],"--confirm",plan["confirm"],"--batch-size","1")
    state=Path(run(install,NODE,"src/workflow/create.mjs","learning-note-flow","未完成","old",capture=True))
    npm("workflow:state","--",state,"start","P0")
    npm("workflow:state","--",state,"block","P0","等待回复")
    private=install/".agents/skills/local-only/SKILL.md"
    private.parent.mkdir()
    private.write_bytes(b"personal")
    learn=data/"learnings/LEARNINGS.md"
    learn.write_bytes("保留".encode())
    files=[state,private,personal,learn,install/"study.local.json",data/"preferences/writing.json"]
    before=[f.read_bytes() for f in files]
    pkg=origin/"package.json"
    old=json.loads(pkg.read_text(encoding="utf-8"))["version"]
    major,minor,patch=old.split(".")
    new=f"{major}.{minor}.{int(patch)+1}"
    for file in [pkg,origin/"package-lock.json"]:
        content=json.loads(file.read_text(encoding="utf-8"))
        content["version"]=new
        if file!=pkg:
            content["packages"][""]["version"]=new
        file.write_bytes((json.dumps(content,indent=2,ensure_ascii=False)+"\n").encode())
    (origin/"CHANGELOG.md").write_bytes(f"# Releases\n\n## v{new}\n\nLocal smoke test\n".encode())
    role = ".ai/subagents/chapter-writer.md"
    with (origin/role).open("ab") as stream:
        stream.write(b"\nOfficial fixture change.\n")
    git("add","package.json","package-lock.json","CHANGELOG.md",role)
    git("commit","-qm","Candidate")
    git("tag","-a","v"+new,"-m","Fixture only")
    publish()
    proposal=json.loads(npm("study:update","--","--preview","--json",capture=True))
    assert proposal["mode"]=="fast-forward",proposal["mode"]
    npm("study:update","--","--apply",proposal["preview"])
    assert git("rev-parse","HEAD",cwd=install)==git("rev-parse","HEAD")
    assert before==[f.read_bytes() for f in files]
    migrate("resume","--run",plan["run"])
    migrate("verify","--run",plan["run"])
    assert (Path(plan["target"])/"vault/90-Assets/pic.png").read_bytes()==(notes/"pic.png").read_bytes()
    npm("workflow:state","--",state,"resume","P0","恢复")
    assert "current_status: in_progress" in state.read_text(encoding="utf-8")
    assert not git("status","--porcelain",cwd=install)
    npm("ai:check")
    print("Clean public snapshot, install and local stable upgrade passed.")
    # Exercise the actual release ZIP without any checkout or local origin.
    unpacked = scratch/"zip install"
    with zipfile.ZipFile(mirror/("v"+old)/"study-system.zip") as archive:
        archive.extractall(unpacked)
    npm("study:init","--","--data-dir",scratch/"zip data",cwd=unpacked)
    custom = unpacked/role
    custom.write_bytes(custom.read_bytes().replace(b"## Your Role", b"## Your Role\n\nLocal preference."))
    npm("ai:sync",cwd=unpacked)
    proposal = json.loads(npm("study:update","--","--preview","--json",cwd=unpacked,capture=True))
    assert proposal["mode"]=="files" and proposal["actions"][role]=="merge"
    result = json.loads(npm("study:update","--","--apply",proposal["preview"],"--json",cwd=unpacked,capture=True))
    assert result["status"]=="applied" and not (unpacked/".git").exists()
    assert b"Local preference." in custom.read_bytes() and b"Official fixture" in custom.read_bytes()
    restore = json.loads(npm("study:update","--","--restore",result["backup"],"--preview","--json",
                             cwd=unpacked,capture=True))
    npm("study:update","--","--apply",restore["preview"],cwd=unpacked)
    assert b"Local preference." in custom.read_bytes() and b"Official fixture" not in custom.read_bytes()
    print("Release ZIP merge and backup restore passed.")


if __name__=="__main__":
    with tempfile.TemporaryDirectory(prefix="study-release-") as folder:
        exercise(Path(folder).resolve())

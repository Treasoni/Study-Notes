"""Local installation, reviewed template updates and release validation."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys

from study_paths import settings, linked

ROOT = Path.cwd().resolve()
CONFIG = ROOT / "study.local.json"
SEMVER = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")
RUNTIME = (".agents/skills", ".claude/skills", ".claude/agents", ".codex/agents",
           ".claude/settings.json", ".codex/hooks.json", ".codex/config.toml", ".mcp.json")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def output(*args, cwd=ROOT):
    return subprocess.check_output(args, cwd=cwd, text=True).strip()


def git(*args, cwd=ROOT):
    return output("git", *args, cwd=cwd)


def npm_command(*args):
    cli = os.getenv("npm_execpath")
    if cli and Path(cli).is_file():
        return [os.environ.get("npm_node_execpath","node"),cli,*args]
    return [shutil.which("npm") or "npm",*args]


def npm(script, root=ROOT):
    subprocess.run(npm_command("run",script), cwd=root, check=True)


def environment():
    require(sys.version_info >= (3, 9), "需要 Python 3.9+")
    for exe in ("node","npm","git"):
        require(shutil.which(exe), "缺少命令："+exe)
    version = tuple(map(int, output("node","-p","process.versions.node").split(".")))
    require(version >= (26,) or (24,15,0) <= version < (25,) or (22,22,2) <= version < (23,),
            "需要 Node.js 22.22.2+（22.x）、24.15+（24.x）或 26+")
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE VIRTUAL TABLE probe USING fts5(body)")


def snapshot_copy(source, destination, exclude=()):
    """Copy missing files only. Never follow links into a vault or replace personal data."""
    if not source.exists() or source.resolve()==destination.resolve():
        return
    require(not linked(source), "拒绝复制链接目录："+str(source))
    for path in source.iterdir():
        if path.name in exclude:
            continue
        target = destination / path.name
        require(not linked(path) and not linked(target) and target.resolve()==target, "迁移路径包含链接："+str(path))
        if path.is_dir():
            snapshot_copy(path,target)
        elif path.is_file():
            target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            if target.exists():
                require(target.read_bytes()==path.read_bytes(), "数据已有不同版本，保留两份并停止："+str(target))
            else:
                with target.open("xb") as stream, path.open("rb") as src:
                    shutil.copyfileobj(src, stream)


def managed_runtime():
    """Personal skills alone do not mean a managed installation exists."""
    found = False
    for name in RUNTIME:
        folder = ROOT/name
        require(not linked(folder) and folder.resolve()==folder, "生成路径含链接："+name)
        if not folder.exists():
            continue
        if name.endswith("/skills"):
            entries = [p.parent.name for p in (ROOT/".ai/skills").glob("*/SKILL.md")]
        elif name.endswith("/agents"):
            ext = ".toml" if name.startswith(".codex") else ".md"
            entries = [p.stem+ext for p in (ROOT/".ai/subagents").glob("*.md")]
        else:
            found = True
            continue
        require(folder.is_dir(),"生成目录被占用："+name)
        for entry in entries:
            candidate = folder/entry
            require(not linked(candidate),"与个人链接同名："+str(candidate))
            if candidate.exists():
                found = True
    return found


def preserve_runs(previous, raw):
    """Journals must stay with the files and workflow they were created for."""
    records = previous["migrations"]
    require(not linked(records) and records.resolve()==records,"迁移记录目录不能是链接")
    if not records.exists():
        return False
    bound = False
    for folder in records.iterdir():
        if not re.fullmatch("[a-f0-9]{32}",folder.name):
            continue
        plan = folder/"migration-plan.json"
        require(not linked(folder) and not linked(plan),"迁移记录不能是链接")
        raw["migrationRoots"] = [str(records)]
        if plan.is_file() and json.loads(plan.read_text(encoding="utf-8")).get("workflow"):
            bound = True
    return bound


def workspace_files(folder, exclude=()):
    """Check directory entries without descending into links or migration archives."""
    require(not linked(folder), "工作区包含链接："+str(folder))
    if not folder.exists():
        return
    for entry in folder.iterdir():
        if entry.name in exclude:
            continue
        require(not linked(entry), "工作区包含链接："+str(entry))
        if entry.is_dir():
            yield from workspace_files(entry)
        else:
            require(entry.is_file(), "工作区包含非常规文件："+str(entry))
            yield entry


def initial_workspace(previous, data):
    """Decide where runs will live before writing configuration or copying files."""
    raw = dict(dataVersion=1, dataDir=str(data), preferences={})
    original = previous["workspace"]
    destination = data/"workspace"
    require(not linked(destination), "数据子目录不能是链接：workspace")
    explicit = bool(os.getenv("WORKSPACE_PATH"))
    if not explicit:
        require(not linked(ROOT/"workspace"), "原工作区不能是链接")
    bound = preserve_runs(previous,raw)
    files = []
    if not explicit:
        files = list(workspace_files(original,exclude=(".migrations",".DS_Store")))
        if files or bound:
            # Different run IDs can own the same project even if no files collide.
            # Older runs may not have a .workflow-owner.json to signal that conflict.
            require(not any(workspace_files(destination,exclude=(".DS_Store",))),
                    "原工作区和目标工作区均有内容，不能自动合并。请用 --data-dir 另选空目录")
        # Rewriting an absolute path in an approved plan would invalidate its review code.
        bound = bound or any(
            entry.name.endswith(".workflow.md") or
            entry.name in {".workflow-owner.json","migration.json","delivery_plan.json",
                           "publication.json","moc-publication.json"} or
            re.fullmatch(r"publication-[a-f0-9]{64}\.json",entry.name) or
            (entry.name=="groups.json" and entry.parent.name=="consolidation")
            for entry in files)
    if bound:
        raw["workspace"] = str(original)
    elif destination.exists():
        for entry in files:
            target = destination/entry.relative_to(original)
            require(not target.is_dir(), "目标目录与原文件同名，请用 --data-dir 另选空目录："+str(target))
    return raw, bool(files) and not bound


def init(args):
    previous = settings()
    raw = json.loads(CONFIG.read_text(encoding="utf-8")) if CONFIG.exists() else {}
    data = Path(raw.get("dataDir",args.data_dir or "../study-data")).expanduser().resolve()
    require(not args.data_dir or data==args.data_dir.expanduser().resolve(), "已有不同 dataDir，未修改个人配置")
    require(not ROOT.is_relative_to(data) and not data.is_relative_to(ROOT),
            "请选择工具仓库以外的独立数据目录")
    vault = previous["vault"]
    require(not vault or not (vault.is_relative_to(data) or data.is_relative_to(vault)), "数据与笔记库不可嵌套")
    first = not CONFIG.exists()
    require(first or "dataDir" in raw, "请在已有 study.local.json 指定 dataDir")
    for name in ("workspace","learnings","preferences","backups","cache","migrations"):
        require(not linked(data/name), "数据子目录不能是链接："+name)
    if first:
        raw, copy_workspace = initial_workspace(previous,data)
    # Check existing managed resources before regenerating, so hand edits are never silently reset.
    if managed_runtime():
        if not (ROOT/"node_modules/rulesync/package.json").exists():
            subprocess.run(npm_command("ci","--ignore-scripts","--no-audit","--no-fund"),check=True)
        npm("ai:check")
    npm("ai:setup")
    if first:
        require(not CONFIG.exists() and not linked(CONFIG) and
                initial_workspace(previous,data)==(raw,copy_workspace),
                "初始化期间工作区或配置发生变化，请重新检查后重试")
    data.mkdir(mode=0o700, parents=True, exist_ok=True)
    for name in ("workspace","learnings","preferences","backups","cache","migrations"):
        (data/name).mkdir(mode=0o700, exist_ok=True)
    writing = data/"preferences"/"writing.json"
    if not writing.exists():
        with writing.open("x",encoding="utf-8") as stream:
            stream.write("{}\n")
    if first:
        if copy_workspace:
            snapshot_copy(previous["workspace"], data/"workspace",exclude=(".migrations",".DS_Store"))
        if not any((data/"learnings").iterdir()):
            snapshot_copy(ROOT/".learnings", data/"learnings")
        with CONFIG.open("x",encoding="utf-8") as file:
            file.write(json.dumps(raw,ensure_ascii=False,indent=2)+"\n")
        if "migrationRoots" in raw:
            print("保留原迁移记录和副本，请勿移除",previous["migrations"])
        if "workspace" in raw:
            print("运行或计划绑定原路径，继续使用原工作区，请勿搬动",raw["workspace"])
        from updates.plan import remember_install
        remember_install(ROOT)
    print("初始化完成，当前工作区", settings()["workspace"])
    print("个人经验目录", settings()["learnings"])


def version(text):
    m = SEMVER.fullmatch(text)
    require(m, "需要稳定的主版本.次版本.修订号："+text)
    return tuple(map(int,m.groups()))


def release(tag, public):
    package = json.loads((ROOT/"package.json").read_text())
    lock = json.loads((ROOT/"package-lock.json").read_text())
    current = package["version"]
    version(current)
    require(current==lock["version"]==lock["packages"][""]["version"], "版本与锁文件不一致")
    require(not tag or tag=="v"+current, "标签与版本不一致")
    require("\n## v"+current+"\n" in (ROOT/"CHANGELOG.md").read_text(encoding="utf-8"), "缺少发布说明")
    require(not git("ls-files","study.local.json","workspace",".cache",".env","study-data"),"个人数据被跟踪")
    risks = []
    if not (ROOT/"LICENSE").is_file() or package.get("license")!="MIT" or lock["packages"][""].get("license")!="MIT":
        risks.append("尚未选择许可证")
    if git("ls-files",".workbuddy") or git("log","--all","-1","--format=%h","--",".workbuddy/memory"):
        risks.append("当前版本或 Git 历史含 .workbuddy/memory，公开前请在干净的发布仓库核对")
    for risk in risks:
        print("发布提示："+risk)
    require(not (public and risks), "公开发布条件未满足")
    print("版本检查通过 v"+current+"。没有创建标签或上传文件。")


def active_runs(workspace, capabilities):
    runs = workspace/"workflow-runs"
    require(not linked(runs), "运行目录不能是链接")
    pending = []
    for path in sorted(runs.glob("*.workflow.md")):
        require(not linked(path), "运行文件不能是链接")
        text = path.read_text(encoding="utf-8")
        header = re.match(r"^---\n(.*?)\n---(?:\n|$)",text,re.S)
        require(header, "无法识别运行："+path.name)
        def field(key, default=""):
            match = re.search(r"^"+key+r":[ \t]*(.*)$",header[1],re.M)
            return match[1].strip(" '\"") if match else default
        if field("current_status")=="complete" and field("current_phase")=="done":
            continue
        number = field("workflow_version","1")
        require(number.isdigit() and int(number) in capabilities["workflowVersions"],
                "未完成运行与目标版本不兼容："+path.name)
        pending.append(path.name)
    return pending


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command",required=True)
    sub.add_parser("init").add_argument("--data-dir",type=Path)
    update = sub.add_parser("update")
    if sys.argv[1:2] == ["update"]:
        from updates.cli import arguments
        arguments(update)
    check = sub.add_parser("release")
    check.add_argument("--tag")
    check.add_argument("--public",action="store_true")
    check.add_argument("--bundle",type=Path)
    args = parser.parse_args()
    if args.command=="release":
        release(args.tag,args.public or args.bundle)
        if args.bundle:
            from updates.releases import bundle
            info = bundle(ROOT,args.bundle)
            print("已生成发行附件",info["tag"],info["commit"],args.bundle)
    else:
        environment()
        if args.command=="init":
            init(args)
        else:
            from updates.cli import execute
            execute(args)


if __name__=="__main__":
    try:
        main()
    except (KeyError,OSError,ValueError,TypeError,sqlite3.Error,subprocess.SubprocessError) as error:
        if "--json" in sys.argv:
            print(json.dumps(dict(status="error",message=str(error)),ensure_ascii=False))
            sys.exit(1)
        sys.exit("操作停止："+str(error))

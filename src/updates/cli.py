"""One preview contract for terminals, scripts and assistants."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from .apply import apply, restore_plan
from .plan import context, load, preview, read, report, resolve, safe
from .releases import check


def arguments(parser):
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--preview",action="store_true")
    modes.add_argument("--apply",metavar="PLAN")
    modes.add_argument("--resolve",metavar="PLAN")
    parser.add_argument("--choose",action="append",default=[],metavar="local|remote|manual:PATH")
    parser.add_argument("--json",action="store_true")
    parser.add_argument("--restore",metavar="BACKUP")
    parser.add_argument("--adopt",type=Path)
    parser.add_argument("--base",metavar="vX.Y.Z")


def output(result, machine):
    if machine:
        print(json.dumps(result,ensure_ascii=False))
    elif "preview" in result:
        print(result["current"],"→",result["target"],"预览编号",result["preview"])
        print(*result["notes"],sep="\n")
        if result["mode"]=="separate":
            print("无法核实原版，只在旁边生成独立副本，保留旧安装。")
        for name, action in result["actions"].items():
            print(action, name)
        print("仅预览，尚未写入安装目录")
    else:
        print(result["message"],result.get("target",""),result.get("directory",""))
        if result.get("backup"):
            print("升级备份",result["backup"],"请重新加载客户端")


def integrated_preview(pin, args):
    """Study-Notes integrates source commits on a separate branch, outside the release installer."""
    check(not any((args.adopt, args.apply, args.resolve, args.choose, args.restore, args.base)),
          "Study-Notes 集成版仅支持只读检查。请按 docs/study-notes.md 在新分支比较和集成上游改动。")
    current = pin.decode("ascii").strip()
    check(re.fullmatch("[0-9a-f]{40}", current), "tools/study-system.commit 中的提交号无效")
    repo = "https://github.com/Treasoni/study-system"
    refs = subprocess.check_output(
        ["git", "ls-remote", "--exit-code", repo+".git", "refs/heads/main"],
        env=dict(os.environ, GIT_TERMINAL_PROMPT="0"), text=True, timeout=45)
    match = re.fullmatch(r"([0-9a-f]{40})\s+refs/heads/main", refs.strip())
    check(match, "无法识别上游 main 分支")
    target = match[1]
    same = current == target
    message = ("集成基线与上游 main 一致" if same else
               f"上游 main 与集成基线 {current[:7]} 不同，请在新分支核对差异。上游提交")
    result = dict(mode="integrated", status="current" if same else "different",
                  current=current, target=target, message=message)
    if not same:
        result["compare"] = f"{repo}/compare/{current}...{target}"
    output(result, args.json)


def execute(args):
    pin = read(Path.cwd().resolve(), "tools/study-system.commit")
    if pin is not None:
        return integrated_preview(pin, args)
    root = args.adopt.expanduser().resolve() if args.adopt else Path.cwd().resolve()
    check(not args.adopt or (not root.is_relative_to(Path.cwd()) and not Path.cwd().is_relative_to(root)
          and (root/"package.json").is_file() and ((root/"src/study.py").is_file() or (root/".ai").is_dir())),
          "请从新版目录指定独立的旧安装路径")
    check(not args.choose or args.resolve, "--choose 必须配合 --resolve")
    check(not args.restore or not (args.resolve or args.apply or args.base), "恢复请先生成预览")
    check(not args.base or not (args.resolve or args.apply), "--base 只用于首次比对")
    _, cache = context(root)
    if args.apply:
        return output(apply(root,args.apply,load(cache,args.apply)),args.json)
    if args.resolve:
        plan = load(cache,args.resolve)
        check(args.choose,"请用 --choose local:文件、remote:文件或 manual:文件解决冲突")
        key = resolve(cache,plan,args.choose)
    elif args.restore:
        key, plan = restore_plan(root,args.restore)
    else:
        key, plan = preview(root,args)
    result = report(key,plan)
    if result.get("conflicts"):
        result["manualDirectory"] = str(safe(cache,"manual"))
    output(result,args.json)
    if not args.json and key and (args.preview or args.resolve):
        for name, patch in result["diffs"].items():
            print(name,patch)
    if not key or args.preview or args.resolve:
        return
    if args.json or not (sys.stdin.isatty() and sys.stdout.isatty()):
        if not args.json:
            print("未确认，未安装。审核后使用 --apply",key)
        raise SystemExit(2)
    try:
        if input("查看详细差异？[y/N] ").lower()=="y":
            for name, patch in result["diffs"].items():
                print(name,patch)
        if result["conflicts"]:
            for name in result["conflicts"]:
                print("冲突",name,result["diffs"][name])
                print("手工编辑时将结果放在",safe(cache,"manual/"+name))
                mode = input("保留本地 l / 采用目标 r / 已手工编辑 m / 取消 [默认] ").lower()
                if mode not in ("l","r","m"):
                    print("已取消")
                    return
                key = resolve(cache,plan,[dict(l="local",r="remote",m="manual")[mode]+":"+name])
            result = report(key,plan)
            output(result,False)
            for patch in result["diffs"].values():
                print(patch)
        if input("确认应用以上变更？[y/N] ").strip().lower() in ("y","yes","是"):
            output(apply(root,key,plan),False)
        else:
            print("已取消")
    except (EOFError,KeyboardInterrupt):
        print("已取消")

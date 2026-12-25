"""Generate or verify the routing table, and validate active workflow instructions."""
import argparse
from pathlib import Path
import difflib
import re
import sys


def health(base):
    roots = ["subagents","skills/research-collector","skills/note-beautifier",
             "skills/workflow-orchestrator","workflows"]
    for name in roots:
        for path in (base/name).rglob("*"):
            if path.is_file() and path.suffix in {".md",".py",".yaml",".sh",".json",".toml"}:
                if re.search(r"\$(?:\{PROJECT_DIR\}|PROJECT_DIR)/todo\.md|sed -i .*\[P[0-9]",
                             path.read_text(encoding="utf-8")):
                    raise ValueError("旧状态路径或手工阶段替换 "+str(path))
    if list((base/"skills/workflow-orchestrator/templates").rglob("*-todo.md")):
        raise ValueError("发现旧运行模板")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument("--agent-dir",default=".ai")
    parser.add_argument("--workflows-dir")
    parser.add_argument("--rules-dir")
    parser.add_argument("--health",action="store_true")
    group = parser.add_mutually_exclusive_group()
    for mode in ("check","preview","apply"):
        group.add_argument("--"+mode,action="store_true")
    args = parser.parse_args()
    base = args.root/args.agent_dir
    workflows = args.root/args.workflows_dir if args.workflows_dir else base/"workflows"
    rules = args.root/args.rules_dir if args.rules_dir else base/("guides" if args.agent_dir==".ai" else "rules")
    path = rules/"workflow-routing.md"
    if args.health:
        health(base)
    rows = ["| Workflow ID | Required | When To Use | Positive Triggers | Excludes | Definition | State File Pattern |",
            "| --- | --- | --- | --- | --- | --- | --- |"]
    for directory in sorted(workflows.iterdir()):
        if not directory.is_dir():
            continue
        for name in ("routing.yaml","workflow.md","state-template.md"):
            if not (directory/name).is_file():
                raise ValueError("missing workflow file: "+str(directory/name))
        fields = {}
        for line in (directory/"routing.yaml").read_text(encoding="utf-8").splitlines():
            key,sep,value=line.partition(":")
            if sep:
                fields[key.strip()]=value.strip().strip("'\"").replace("|",r"\|")
        if fields["workflow_id"]!=directory.name:
            raise ValueError("workflow_id must match the directory: "+str(directory))
        required = "yes" if fields["required"].lower() in {"true","yes","y","1","required"} else "no"
        definition=(directory/"workflow.md").relative_to(args.root).as_posix()
        rows.append("| `{}` | {} | {} | {} | {} | `{}` | `{}` |".format(
            directory.name,required,fields["when_to_use"],fields["triggers"],fields["excludes"],
            definition,fields["state_file_pattern"]))
    text=path.read_text(encoding="utf-8")
    before,_,body=text.partition("<!-- workflow-routing:generated:start -->")
    _,end,after=body.partition("<!-- workflow-routing:generated:end -->")
    if not end:
        raise ValueError("missing generated markers")
    result=before+"<!-- workflow-routing:generated:start -->\n"+"\n".join(rows)+"\n"+end+after
    if text!=result:
        if args.check or args.preview:
            print("".join(difflib.unified_diff(text.splitlines(True),result.splitlines(True))))
            if args.check:
                raise ValueError("stale routing table")
        else:
            path.write_bytes(result.encode())
    print("Workflow health check passed." if args.health else "Workflow routing verified.")


if __name__=="__main__":
    try:
        main()
    except (OSError,KeyError,ValueError) as err:
        sys.exit("sync-workflow-routing: "+str(err))

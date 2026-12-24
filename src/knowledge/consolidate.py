"""Local, resumable group reviews. All writes stay under the selected project."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
from tempfile import NamedTemporaryFile
from urllib.parse import unquote

from grouping import SYNONYMS, build, digest, report
from index import settings, sources
from study_paths import linked, valid_slug
from workflow.state import field
from merge import combined, differences


def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2)+"\n"


def safe(path):
    if path.resolve()!=path:
        raise ValueError(f"整合目录不能经过符号链接：{path}")
    return path


def write(path, body):
    safe(path)
    with NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", newline="\n", delete=False) as tmp:
        tmp.write(body)
    Path(tmp.name).replace(path)


def read(path):
    return safe(path).read_text(encoding="utf-8")


def scan(args, folder, config):
    if any(linked(root) for root in args.vault):
        raise ValueError("笔记库目录不能是链接")
    vaults = [p.resolve() for p in args.vault]
    files = args.files or []
    if files and vaults:
        raise ValueError("--files 和 --vault 请选择一种范围")
    if any(linked(p) or not p.is_file() or p.suffix.lower()!=".md" for p in files):
        raise ValueError("仅接受指定的普通 Markdown 文件")
    if any(folder.is_relative_to(p) or p.is_relative_to(folder) for p in vaults):
        raise ValueError("来源与整合目录不能嵌套")
    if any(p.resolve().is_relative_to(folder) for p in files):
        raise ValueError("整合草稿不能用作原文")
    aliases = config["preferences"].get("synonyms", [])
    if not isinstance(aliases,list) or any(not isinstance(g,list) or len(g)<2 or
            not all(isinstance(w,str) and w.strip() for w in g) for g in aliases):
        raise ValueError("preferences.synonyms 应为同义词数组的列表")
    paths = [p.resolve() for p in files] if files else sources(None if vaults else args.workspace, vaults)
    scope = sorted(map(str, vaults or files)) or [str(args.workspace)]
    cache = config["cache"] / "knowledge" / ("groups-"+digest(encode(scope).encode())[:16]+".sqlite")
    selection = json.loads(args.groups.read_text(encoding="utf-8")) if args.groups else None
    stats, plan = build(cache, paths, args.topic, SYNONYMS+aliases, args.size, bool(files), selection)
    plan["roots"] = list(map(str,vaults))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder/"groups.json"
    evidence = folder/"groups.md"
    if evidence.exists() and (not target.exists() or read(evidence)!=report(json.loads(read(target)))):
        raise ValueError("分组报告含手工修改，请先保留副本，不能覆盖")
    if target.exists() and read(target)!=encode(plan):
        if not args.refresh:
            raise ValueError("已有其他计划，使用 --refresh 重新提案，已确认的运行请另建项目")
        old = read(target)
        write(folder/("previous-"+digest(old.encode())[:16]+".json"), old)
    write(target,encode(plan))
    write(folder/"groups.md",report(plan))
    return dict(stats=stats,report=str(folder/"groups.md"),groups=[
        dict(id=g["id"],count=len(g["sources"]),review=(folder/g["id"]/"approval.json").is_file())
        for g in plan["groups"]])


def originals(group):
    result = {}
    for source in group["sources"]:
        path = safe(Path(source["path"]))
        if not path.is_file() or path.suffix.lower()!=".md":
            raise ValueError(f"原文缺失：{path}")
        data = path.read_bytes()
        if digest(data)!=source["sha256"]:
            raise ValueError(f"原文有变化，需重新分组：{path}")
        # Fingerprint original bytes above, then use the same line endings as read_text.
        result[path] = data.decode("utf-8-sig").replace("\r\n","\n").replace("\r","\n")
    return result


def prepare(folder, group):
    inputs = originals(group)
    review = safe(folder/group["id"])
    review.mkdir(exist_ok=False)
    body = combined(inputs)
    mapping = {"sources":[dict(path=str(p), action="", unique="") for p in inputs],
               "conflicts":"", "risks":group["risks"]}
    write(review/"sources.json",encode(mapping))
    write(review/"merge_draft.md",body)
    write(review/"changes.diff",differences(inputs,body))
    return {"review":str(review), "next":"修订草稿和来源映射，再生成差异并交给用户审阅"}


def link_risks(text, base, roots, names):
    warnings = []
    text = re.sub(r"(?ms)^(```|~~~).*?^\1[^\n]*", "", text)
    for wiki, md in re.findall(r"\[\[([^\]]+)\]\]|\[[^\]]*\]\(([^)]+)\)", text):
        name = unquote((wiki or md).split("#")[0].split("|")[0].strip().strip("<>"))
        if not name or re.match(r"^(?:https?://|mailto:|data:)", name, re.I):
            continue
        if wiki and names[Path(name).stem] == 1 and "/" not in name:
            continue
        possible = [(base/name).resolve()] + [(root/name).resolve() for root in roots]
        if not any(any(p.is_relative_to(root) for root in roots) and
                   (p.is_file() or (wiki and Path(str(p)+".md").is_file())) for p in possible):
            warnings.append("链接或附件未核实："+name)
    return warnings


def inspect(folder, plan, group, args, names):
    inputs = originals(group)
    review = safe(folder/group["id"])
    result = {"id":group["id"],"approved":False,"errors":[],"warnings":list(group["risks"])}
    errors, warnings = result["errors"], result["warnings"]
    roots = [Path(p) for p in plan["roots"]]
    for p, body in inputs.items():
        warnings.extend(link_risks(body,p.parent,roots,names))
    if not review.exists():
        errors.append("尚未准备草稿")
        return result
    draft = read(review/"merge_draft.md")
    raw = read(review/"sources.json")
    mapping = json.loads(raw)
    records = mapping["sources"]
    if sorted(x["path"] for x in records)!=sorted(str(p) for p in inputs):
        errors.append("来源映射遗漏、重复或越界")
    for source in records:
        if source.get("action") not in {"merge","supplement","link","keep"} or not str(source.get("unique") or "").strip():
            errors.append("未标明独有内容及处理方式："+source["path"])
    if not str(mapping.get("conflicts") or "").strip():
        errors.append("请保留冲突、版本差异与待核实项，无冲突时明确说明")
    if not draft.strip() or draft==combined(inputs):
        errors.append("尚未将原始摘录整理成独立主笔记或链接索引")
    warnings.extend(link_risks(draft,review,roots,names))
    diff = differences(inputs,draft)
    if args.diff:
        write(review/"changes.diff",diff)
    if read(review/"changes.diff")!=diff:
        errors.append("差异已过期，先使用 --diff 生成并展示")
    fingerprint = digest(encode([group,raw,draft,diff,warnings]).encode())
    approval = review/"approval.json"
    if (args.approve or args.auto_review) and not errors:
        check = Path(__file__).resolve().parents[1]/"quality/check.mjs"
        quality = subprocess.run(["node", check, review/"merge_draft.md", "--json"],
                                text=True, capture_output=True)
        if quality.returncode:
            errors.append("草稿未通过静态检查："+(quality.stdout or quality.stderr))
        elif read(review/"merge_draft.md")!=draft or read(review/"sources.json")!=raw:
            errors.append("审阅时文件内容发生变化")
    if (args.approve or args.auto_review) and not errors:
        record = {"review":fingerprint,"reason":args.reason,"warnings":warnings,
                  "review_mode":"auto" if args.auto_review else "manual"}
        if args.auto_review:
            record["run_id"] = args.run_id
        write(approval,encode(record))
    if approval.is_file():
        record = json.loads(read(approval))
        kind = record.get("review_mode","manual")
        if kind!="manual" and not (kind=="auto" and args.run_id and record.get("run_id")==args.run_id):
            errors.append("自动审阅须绑定本次自动整合运行，请传 --state")
        valid = bool(not errors and record["review"]==fingerprint and record["reason"].strip())
        result["approved"] = valid and kind=="manual"
        result["auto_reviewed"] = valid and kind=="auto"
        if not valid:
            errors.append("审阅后内容有变化，需重新确认")
    if args.final and not (result["approved"] or result.get("auto_reviewed")):
        errors.append("尚未确认本组")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=["group","check"])
    parser.add_argument("--workspace", type=Path)
    parser.add_argument("--project")
    parser.add_argument("--vault",type=Path,action="append",default=[])
    parser.add_argument("--files",type=Path,nargs="+")
    parser.add_argument("--topic",default="")
    parser.add_argument("--size",type=int,default=5,choices=range(2,6))
    parser.add_argument("--groups", type=Path, help="用户调整好的分组 JSON，包含每组的来源路径数组")
    parser.add_argument("--refresh",action="store_true")
    parser.add_argument("--group",help="只检查指定组")
    parser.add_argument("--reason")
    parser.add_argument("--state",type=Path,help="自动整合运行文件")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--prepare",metavar="ID")
    modes.add_argument("--diff",action="store_true")
    modes.add_argument("--approve",action="store_true")
    modes.add_argument("--auto-review",action="store_true")
    modes.add_argument("--final",action="store_true")
    args = parser.parse_args()
    config = settings()
    args.workspace = (args.workspace or config["workspace"]).resolve()
    slug = args.project or re.sub(r"[^\w-]+","-",args.topic.lower()).strip("-") or "consolidate"
    if not valid_slug(slug):
        parser.error("项目名称无效")
    folder = safe(args.workspace/slug/"consolidation")
    if args.action=="group" and not args.prepare:
        if args.diff or args.approve or args.auto_review or args.final or args.group:
            parser.error("请使用 knowledge:check")
        print(encode(dict(project=slug,**scan(args,folder,config))))
        return 0
    if args.prepare and args.action!="group":
        parser.error("--prepare 仅用于 knowledge:group")
    if (args.approve or args.auto_review) and not (args.group and (args.reason or "").strip()):
        parser.error("逐组记录需要 --group ID --reason 审阅依据")
    args.run_id = None
    if args.auto_review and not args.state:
        parser.error("自动审阅需要 --state")
    if args.state:
        state = args.state.resolve()
        header = read(state)
        args.run_id = field(header,"run_id")
        expected = dict(workflow_id="legacy-note-import-flow",workflow_version="2",review_contract="1",
                        delivery_contract="1",mode="consolidate",review_mode="auto",project_slug=slug)
        if args.auto_review:
            expected.update(current_phase="P3",current_status="in_progress")
        if (not valid_slug(args.run_id) or state!=args.workspace/"workflow-runs"/(args.run_id+".workflow.md")
                or any(field(header,k)!=v for k,v in expected.items())):
            parser.error("请指定当前项目的自动整合运行，仅在 P3 记录自动审阅")
    if args.final and args.group:
        parser.error("--final 必须检查全量分组")
    plan = json.loads(read(folder/"groups.json"))
    groups = plan["groups"]
    ids = [group["id"] for group in groups]
    if not ids or len(set(ids))!=len(ids) or not all(re.fullmatch("[a-f0-9]{16}",i) for i in ids):
        raise ValueError("分组编号无效或重复")
    inventory = [s["path"] for group in groups for s in group["sources"]]
    if not inventory or sorted(inventory)!=plan["inventory"] or len(set(inventory))!=len(inventory):
        raise ValueError("分组与来源清单不符")
    selected = args.prepare or args.group
    if selected and selected not in ids:
        raise ValueError("找不到指定分组")
    if args.prepare:
        print(encode(prepare(folder,groups[ids.index(selected)])))
        return 0
    names = Counter(Path(p).stem for p in inventory)
    results = [inspect(folder,plan,g,args,names) for g in groups if not selected or g["id"]==selected]
    print(encode({"groups":results,"next":next((r["id"] for r in results
          if not (r["approved"] or r.get("auto_reviewed"))),None)}))
    return int(any(row["errors"] for row in results))


if __name__=="__main__":
    try:
        sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError,sqlite3.Error) as error:
        sys.exit("整合失败："+str(error))

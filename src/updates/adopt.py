"""Handle legacy installations without a verified original in a separate directory."""
import json
import shutil

from .plan import atomic, context, safe
from .releases import encode, check


def separate(root, stage, config, plan, key):
    destination = root.with_name(root.name+"-updated-"+key)
    check(not destination.exists() and not destination.is_symlink(), "接入目标已存在")
    destination.mkdir(mode=0o700)
    shutil.copytree(stage,destination,dirs_exist_ok=True,symlinks=True)
    raw = json.loads((root/"study.local.json").read_bytes()) if (root/"study.local.json").exists() else {}
    raw["dataVersion"] = 1
    if config.get("legacy"):
        from study import snapshot_copy
        for name in ("preferences","learnings","migrations","backups","cache"):
            safe(config["dataDir"],name).mkdir(exist_ok=True)
        snapshot_copy(root/".learnings",config["dataDir"]/"learnings")
    raw.update(dataDir=str(config["dataDir"]),workspace=str(config["workspace"]),
               migrationRoots=list(map(str,config["migrationRoots"])))
    if config["vault"]:
        raw["vault"] = str(config["vault"])
    atomic(destination/"study.local.json",encode(raw))
    _, cache = context(destination)
    atomic(safe(cache,"installed.json"),encode(plan["new"]))
    return dict(status="separate", directory=str(destination),
                message="已生成独立副本，保留原目录和个人扩展，请核对后再使用")

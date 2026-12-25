"""Shared path resolution. A saved vault is a suggestion, never search authorization."""
import json
import os
from pathlib import Path
import sys
import stat
import re


def linked(path):
    """Reject symlinks and Windows reparse points, including junctions on Python 3.9."""
    try:
        meta = path.lstat()
    except FileNotFoundError:
        return False
    return stat.S_ISLNK(meta.st_mode) or bool(getattr(meta, "st_file_attributes", 0) & 0x400)


def valid_slug(slug):
    return (re.fullmatch(r"[\w-]+",slug) and slug.casefold()!="workflow-runs"
            and not re.fullmatch(r"aux|prn|con|nul|(?:com|lpt)[0-9¹²³]",slug,re.I))


def settings(root=None):
    root = Path(root or Path.cwd()).resolve()
    config = root / "study.local.json"
    if linked(config):
        raise ValueError("study.local.json 不能是符号链接")
    raw = json.loads(config.read_text(encoding="utf-8")) if config.exists() else {}
    if not isinstance(raw, dict) or raw.get("dataVersion", 1) != 1:
        raise ValueError("个人配置格式或版本不支持")
    for name in ("dataDir", "workspace", "vault"):
        if name in raw and (not isinstance(raw[name], str) or not raw[name].strip()):
            raise ValueError(f"配置 {name} 应为非空路径")
    if not isinstance(raw.get("preferences", {}), dict):
        raise ValueError("preferences 应为对象")

    def path(value):
        return (root / Path(value).expanduser()).resolve()

    data = path(raw["dataDir"]) if "dataDir" in raw else None
    preferences = {}
    if data:
        file = data/"preferences"/"writing.json"
        if file.exists():
            if file.resolve()!=file:
                raise ValueError("个人偏好文件不能是链接")
            preferences = json.loads(file.read_text(encoding="utf-8"))
            if not isinstance(preferences,dict):
                raise ValueError("writing.json 应为对象")
    preferences.update(raw.get("preferences", {}))
    workspace = os.getenv("WORKSPACE_PATH") or raw.get("workspace") or (data or root) / "workspace"
    migrations = data/"migrations" if data else path(workspace)/".migrations"
    legacy = raw.get("migrationRoots", [])
    if not isinstance(legacy,list) or not all(isinstance(p,str) and p.strip() for p in legacy):
        raise ValueError("migrationRoots 应为路径数组")
    # Earlier installations copied journals under data/workspace. They contain
    # absolute paths and file identities, so consult the original journals only.
    if data and not legacy and (data/"workspace/.migrations").is_dir():
        legacy = [str(root/"workspace/.migrations")]
    roots = [migrations]
    for name in legacy:
        folder = (root / Path(name).expanduser()).absolute()
        if folder not in roots:
            roots.append(folder)
    return dict(workspace=path(workspace), dataDir=data,
                learnings=data/"learnings" if data else root/".learnings",
                migrations=migrations, migrationRoots=roots,
                cache=data/"cache" if data else root/".cache",
                vault=path(raw["vault"]) if raw.get("vault") else None,
                preferences=preferences)


if __name__ == "__main__":
    try:
        values = settings()
        if len(sys.argv) == 1:
            print(json.dumps(values, default=str, ensure_ascii=False, indent=2))
        elif sys.argv[1]=="migrationRoots":
            print(json.dumps(values["migrationRoots"],default=str))
        else:
            print(values[sys.argv[1]] or "")
    except (KeyError, OSError, ValueError) as error:
        sys.exit(f"无法读取个人配置：{error}")

"""Persist reviewed content outside the installation. An ID pins the entire plan."""
from __future__ import annotations

import base64
import json
import os
import re
import tempfile
from pathlib import Path

from study_paths import settings, linked
from .releases import check, digest, encode, git, number, Catalog, unpack, unique
from .merge import diff, merge


def pack(files):
    return {k: base64.b64encode(v).decode() if v is not None else None
            for k, v in files.items()}


def decode(files):
    return {k: base64.b64decode(v, validate=True) if v is not None else None
            for k, v in files.items()}


def safe(root, name):
    path = root
    for part in name.split("/"):
        check(part not in ("", ".", "..") and "/" not in part and "\\" not in part
              and ":" not in part, "路径异常 " + name)
        path = path / part
        check(not linked(path), "拒绝链接 " + name)
    check(path.resolve() == path and path.is_relative_to(root), "路径越界 " + name)
    return path


def read(root, name):
    path = safe(root, name)
    check(not path.exists() or path.is_file(), "文件位置被占用 " + name)
    return path.read_bytes() if path.exists() else None


def atomic(path, data):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
        stream.write(data)
    try:
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def context(root):
    config = settings(root)
    data = config["dataDir"]
    if not data and root != Path.cwd().resolve():
        # A pre-init legacy project may only be copied into a separate installation.
        data = safe(root.parent, root.name+"-adoption-data")
        config["dataDir"] = data
        config["legacy"] = True
    else:
        check(data and data.is_dir(), "请先执行 npm run study:init 或从新版目录接入旧项目")
    check(not root.is_relative_to(data) and not data.is_relative_to(root), "个人目录与安装目录重叠")
    cache = safe(data, "updates/"+digest(os.fsencode(root))[:24])
    for directory in (cache, safe(data, "backups")):
        for other in (config["workspace"], config["vault"]):
            if other:
                check(not directory.is_relative_to(other) and not other.is_relative_to(directory),
                      "更新目录与工作区或笔记库重叠")
    return config, cache


def snapshot(root, names):
    return {name: read(root, name) for name in names}


def head(root):
    if not (root/".git").exists():
        return None
    return git(root, "rev-parse", "--verify", "HEAD").decode().strip()


def git_state(root):
    current = head(root)
    if not current:
        return None
    remotes = git(root,"remote").decode().splitlines()
    origin = git(root,"remote","get-url","origin").strip() if "origin" in remotes else b""
    return dict(head=current, remote=digest(origin), branch=git(root,"branch","--show-current").decode().strip(),
                status=digest(git(root,"status","--porcelain","-z")),
                index=digest(git(root,"ls-files","-s","-z")))


def run_state(config, study):
    from study import active_runs
    check(study["dataVersion"] == 1, "个人数据版本不兼容")
    workspace = config["workspace"]
    names = active_runs(workspace, study)
    return {name:digest(read(workspace,"workflow-runs/"+name)) for name in names}


def freeze(root, config, study):
    return dict(git=git_state(root), vault=str(config["vault"]),
                preferences=digest(encode(config["preferences"])),config=digest(read(root,"study.local.json")),
                workspace=str(config["workspace"]), runs=run_state(config, study))


def release_state(info, raw):
    return dict(info=info, archive=base64.b64encode(raw).decode())


def original(state):
    info = state["info"]
    return unpack(info, base64.b64decode(state["archive"],validate=True), info["tag"])


def remember_install(root):
    """Record initial hashes offline. A version string alone is not a baseline."""
    from export import ROOT_FILES, TREES, TEMPLATES
    _, cache = context(root)
    names = set(ROOT_FILES) | set(TEMPLATES)
    for folder in TREES:
        directory = root/folder
        if directory.is_dir() and not linked(directory):
            for file in directory.rglob("*"):
                if not linked(file) and file.is_file() and file.resolve() == file:
                    names.add(file.relative_to(root).as_posix())
    hashes = {name:digest(read(root,name)) for name in names if (root/name).is_file()
              and (root/name).resolve() == root/name and name not in TEMPLATES}
    atomic(safe(cache,"initial.json"), encode(hashes))


def baseline(root, cache, catalog, current, base):
    saved = read(cache,"installed.json")
    if saved:
        state = json.loads(saved)
        check(not base, "已有可信原版，无需指定 --base")
        return state, original(state)
    tag = base or current
    if tag not in catalog.records or not catalog.has_assets(tag):
        check(not base, "指定的旧版未正式发布")
        return None, {}
    info, raw, files = catalog.load(tag)
    initial = json.loads(read(cache,"initial.json") or b"{}")
    from export import TEMPLATES
    matches = all(k in TEMPLATES or initial.get(k) == digest(v) for k,v in files.items())
    if (base or head(root) == info["commit"] or matches or
            all(k in TEMPLATES or read(root,k) == v for k,v in files.items())):
        return release_state(info,raw), files
    return None, {}


def save(cache, plan, prefix="P"):
    data = encode(plan)
    key = prefix+digest(data)[:24]
    atomic(safe(cache,key+".json"), data)
    return key


def load(cache, key, prefix="P"):
    check(re.fullmatch(prefix+"[0-9a-f]{24}", key), "编号格式错误")
    data = read(cache,key+".json")
    check(data and prefix+digest(data)[:24] == key, "预览不存在或内容已变化")
    return json.loads(data)


def preview(root, args):
    config, cache = context(root)
    catalog = Catalog(Path.cwd() if args.adopt else root)
    target = max(catalog.records, key=number)
    current = "v"+json.loads(read(root,"package.json"))["version"]
    old, before = baseline(root, cache, catalog, current, args.base)
    if old:
        current = old["info"]["tag"]
    check(number(target) >= number(current), "拒绝降级")
    if not old and not args.adopt:
        raise ValueError("无法核实旧版原文。请从新版目录用 --adopt 接入，或指定已核实的 --base vX.Y.Z")
    info, raw, incoming = catalog.load(target)
    if old and target == current:
        check(old["info"]["commit"] == info["commit"] and before == incoming, "同版本发布内容已变化")
        if not args.adopt:
            return None, {"status":"current","target":target,"message":"已是最新稳定版"}
    names = sorted(set(before) | set(incoming))
    unique(names)
    for name in names:
        for private in (config["workspace"], config["vault"]):
            check(not private or not (root/name).is_relative_to(private), "模板路径与私人目录重叠")
    local = snapshot(root, names)
    actions, proposed = {}, {}
    for k in names:
        action, proposed[k] = merge(k,before.get(k),local[k],incoming.get(k),bool(old))
        if action != "same":
            actions[k] = action
    anchor = freeze(root,config,info["study"])
    fast = False
    if anchor["git"]:
        staged = git(root,"diff","--cached","--name-only","-z").decode().split("\0")
        check(not set(staged).intersection(actions), "更新涉及已暂存文件，请先保存暂存区改动")
        expected = catalog.records[target].get("fixture_origin") if catalog.folder else None
        urls = ([expected,Path(expected).as_posix()] if expected else []) if catalog.folder else [
            f"https://github.com/{catalog.repo}", f"https://github.com/{catalog.repo}.git",
            f"git@github.com:{catalog.repo}.git"]
        fast = bool(old and target != current and anchor["git"]["remote"] in [digest(os.fsencode(url)) for url in urls]
                    and anchor["git"]["branch"] == "main"
                    and anchor["git"]["head"] == old["info"]["commit"]
                    and not git(root,"status","--porcelain")
                    and all(proposed[k] == incoming.get(k) for k in names)
                    and git(root,"for-each-ref","--format=%(upstream:short)","refs/heads/main").strip()==b"origin/main")
    notes = incoming["CHANGELOG.md"].decode("utf-8")
    changes = [f"{t}\n{body.strip()}" for t,body in re.findall(
        r"^## (v[0-9.]+)\n(.*?)(?=^## |\Z)",notes,re.M|re.S)
        if number(current) < number(t) <= number(target)]
    plan = dict(root=str(root), action="install", source=catalog.repo, current=current,
                target=target, anchor=anchor, fast=fast, old=old, new=release_state(info,raw),
                notes=changes, before=pack(local), after=pack(proposed), actions=actions,
                baseline=digest(read(cache,"installed.json")), side=not old or bool(config.get("legacy")))
    return save(cache,plan), plan


def resolve(cache, plan, choices):
    remote = original(plan["new"]) if plan["action"]=="install" else decode(plan["restore"])
    for choice in choices:
        mode, sep, name = choice.partition(":")
        check(sep and plan["actions"].get(name) == "conflict", "请选择冲突文件 "+name)
        if mode == "local":
            value = plan["before"][name]
        elif mode == "remote":
            value = pack({name:remote.get(name)})[name]
        elif mode == "manual":
            path = safe(cache,"manual/"+name)
            check(path.is_file(), "请先编辑 "+str(path))
            value = pack({name:path.read_bytes()})[name]
        else:
            raise ValueError("选择 local、remote 或 manual")
        plan["actions"][name] = "resolved-"+mode
        plan["after"][name] = value
    return save(cache,plan)


def report(key, plan):
    if not key:
        return plan
    conflicts = [k for k,v in plan["actions"].items() if v=="conflict"]
    before, after = decode(plan["before"]), decode(plan["after"])
    remote = original(plan["new"]) if plan["action"]=="install" else decode(plan["restore"])
    diffs = {k:diff(k,before[k],remote.get(k) if k in conflicts else after[k])
             for k in plan["actions"] if k in conflicts or before[k]!=after[k]}
    return dict(status="conflict" if conflicts else "preview", preview=key,
                current=plan["current"],target=plan["target"],notes=plan["notes"],
                mode="separate" if plan["side"] else "fast-forward" if plan["fast"] else "files",
                actions=plan["actions"],conflicts=conflicts,diffs=diffs)

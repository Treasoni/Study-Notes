"""Stage and validate a candidate before touching the installation."""
from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import tempfile
import uuid
from contextlib import contextmanager
from pathlib import Path

from study import npm_command, snapshot_copy, RUNTIME
from study_paths import linked
from .plan import (atomic, context, decode, freeze, pack, read, safe,
                   save, snapshot, original, run_state)
from .releases import check, digest, encode, git, listing, tree, unique


@contextmanager
def lock(cache):
    path = safe(cache, "update.lock")
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with path.open("a+b") as handle:
        try:
            if os.name == "nt":
                import msvcrt
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise ValueError("正在更新，请等待后重新预览") from None
        yield


def npm(root, *args):
    env = {k:v for k,v in os.environ.items() if k not in ("WORKSPACE_PATH","GIT_DIR",
           "GIT_INDEX_FILE","GIT_WORK_TREE","STUDY_RELEASE_DIR")}
    result = subprocess.run(npm_command(*args), cwd=root, env=env, capture_output=True)
    check(not result.returncode, "npm "+" ".join(args)+" 失败\n"+
          (result.stdout+result.stderr)[-2000:].decode("utf8","replace"))


def write(root, name, value, mode=None):
    path = safe(root,name)
    if value is None:
        path.unlink(missing_ok=True)
    else:
        atomic(path, value)
        if mode is not None:
            path.chmod(mode)


def permission(root, name):
    path = safe(root,name)
    return stat.S_IMODE(path.stat().st_mode) if path.is_file() else None


def permissions(info):
    return {item["path"]:0o755 if item["executable"] else 0o644 for item in info["files"]}


def runtime(root, sources):
    """Only examine client entries owned by this installation, never unrelated extensions."""
    state = {}
    for folder in (*RUNTIME, ".claude/.rulesync-hooks-lock.json",".codex/.rulesync-hooks-lock.json"):
        if folder.endswith("/skills"):
            paths = {folder+"/"+k.split("/")[2] for k in sources
                     if k.startswith(".ai/skills/") and k.endswith("/SKILL.md")}
        elif folder.endswith("/agents"):
            ext = ".toml" if folder.startswith(".codex") else ".md"
            paths = {folder+"/"+Path(k).stem+ext for k in sources
                     if k.startswith(".ai/subagents/") and k.endswith(".md")}
        else:
            paths = {folder}
        for name in paths:
            path = safe(root,name)
            if path.is_dir():
                for sub in path.rglob("*"):
                    check(not linked(sub), "生成目录包含链接")
                    if sub.is_file():
                        child = sub.relative_to(root).as_posix()
                        state[child] = read(root,child)
            elif path.exists():
                state[name] = read(root,name)
    return state


def protection(root, before, after):
    existing = runtime(root, {k for k,v in before.items() if v is not None})
    all_files = runtime(root, set(before)|set(after))
    check(existing == all_files, "新增资源与个人扩展同名，请先处理冲突")
    return existing


def guard_generated(root, stage, before):
    for folder in RUNTIME:
        if not folder.endswith(("/skills", "/agents")) or not (stage/folder).is_dir():
            continue
        for child in (stage/folder).iterdir():
            local = safe(root, folder+"/"+child.name)
            if not local.exists():
                continue
            source = (".ai/skills/"+child.name+"/SKILL.md" if folder.endswith("/skills")
                      else ".ai/subagents/"+child.stem+".md")
            check(before.get(source) is not None, "新增资源与个人扩展同名 "+child.name)


def restore_plan(root, key):
    import re
    check(re.fullmatch("B[0-9a-f]{24}",key), "无效备份编号")
    config, cache = context(root)
    directory = safe(config["dataDir"], "backups/"+key)
    data = read(directory,"upgrade.json")
    check(data and digest(data)==(read(cache,key+".sha256") or b"").decode(), "备份损坏或归属不符")
    record = json.loads(data)
    check(record["root"]==str(root), "备份归属不符")
    backup = decode(record["before"])
    unique(backup)
    local = snapshot(root, backup)
    written = decode(record["written"])
    actions, after = {}, dict(local)
    for name, value in backup.items():
        if local[name] == value or value == written[name]:
            continue
        if local[name] == written[name]:
            actions[name] = "restore"
            after[name] = value
        else:
            actions[name] = "conflict"
    old = record["old"]
    check(old, "没有已核实的原版，请使用保留的原安装")
    original(old)
    current = json.loads(read(root,"package.json"))["version"]
    saved = read(cache,"installed.json")
    plan = dict(root=str(root), action="restore", target=old["info"]["tag"], current="v"+current,
                anchor=freeze(root,config,old["info"]["study"]), before=pack(local),after=pack(after),
                restore=record["before"], actions=actions, notes=["恢复备份 "+key],
                new=old, old=json.loads(saved) if saved else record["new"],
                baseline=digest(saved), side=False, fast=False, modes=record["modes"])
    return save(cache,plan), plan


def verify(root, config, cache, plan):
    check(plan["root"]==str(root) and digest(read(cache,"installed.json"))==plan["baseline"]
          and freeze(root,config,plan["new"]["info"]["study"])==plan["anchor"]
          and snapshot(root,plan["before"])==decode(plan["before"]),
          "预览后安装、运行或文件已变化，请重新预览")
    if plan["anchor"]["git"]:
        staged = git(root,"diff","--cached","--name-only","-z").decode().split("\0")
        check(not set(staged).intersection(plan["actions"]), "更新涉及已暂存文件")
    check("conflict" not in plan["actions"].values(), "仍有未解决冲突")


def backup(root, config, cache, plan, after, generated):
    key = "B"+uuid.uuid4().hex[:24]
    folder = safe(config["dataDir"],"backups/"+key)
    folder.mkdir(mode=0o700,parents=True)
    for name in ("learnings","preferences"):
        snapshot_copy(config["dataDir"]/name,folder/name)
    snapshot_copy(config["workspace"]/"workflow-runs",folder/"workflow-runs")
    if (root/"study.local.json").exists():
        shutil.copy2(root/"study.local.json", folder/"study.local.json")
    modes = {k:permission(root,k) for k in after}
    data = encode(dict(root=str(root), previous=plan["anchor"]["git"], target=plan["target"],
                       before=plan["before"], written=pack(after), generated=pack(generated),
                       modes=modes, old=plan["old"], new=plan["new"]))
    atomic(folder/"upgrade.json",data)
    atomic(safe(cache,key+".sha256"),digest(data).encode())
    return key, modes


def stage_files(stage, files, modes):
    for name, value in files.items():
        if value is not None:
            write(stage,name,value,modes.get(name))


def prepare_fast(root, plan, after):
    info = plan["new"]["info"]
    commit = info["commit"]
    git(root,"fetch","--no-tags","origin","refs/tags/"+info["tag"])
    check(git(root,"rev-parse","FETCH_HEAD^{commit}").decode().strip()==commit,
          "origin 目标与正式发布不一致")
    git(root,"merge-base","--is-ancestor","HEAD",commit)
    files, modes = tree(root,commit)
    check(listing(files,modes)==info["files"] and
          files=={k:v for k,v in after.items() if v is not None}, "Git 树与发行包不一致")


def apply(root, key, plan):
    config, cache = context(root)
    unique(plan["before"])
    check(plan["after"].keys()==plan["before"].keys(), "预览文件范围异常")
    original(plan["new"])
    before, after = decode(plan["before"]), decode(plan["after"])
    info = plan["new"]["info"]
    pkg = json.loads(after["package.json"])
    check("v"+pkg["version"]==plan["target"] and pkg["study"]==info["study"],
          "合并后的版本或兼容说明与目标不符")
    modes = plan.get("modes",permissions(info))
    with lock(cache), tempfile.TemporaryDirectory(prefix="study-stage-") as tmp:
        verify(root,config,cache,plan)
        stage = Path(tmp).resolve()
        generated = protection(root,before,after) if not plan["side"] else {}
        if generated:
            check((root/"node_modules/rulesync/package.json").exists(),
                  "缺少本地依赖，无法核对客户端手工修改。请先安装锁定依赖")
            npm(root,"run","ai:check")
        stage_files(stage,after,modes)
        stage_files(stage,generated,{})
        npm(stage,"run","ai:setup")
        for name in ("AGENTS.md","CLAUDE.md"):
            if name in after and read(stage,name)!=after[name]:
                check(before[name] in (None, read(stage,name)) or
                      (plan["old"] and before[name]==original(plan["old"]).get(name))
                      or plan["actions"].get(name)=="resolved-remote",
                      "检测到手改生成入口，请先将修改保留到公共源 "+name)
                after[name] = read(stage,name)
        check(snapshot(stage,after)==after, "生成后公共源发生额外变更，请先核对索引或路由")
        verify(root,config,cache,plan)
        if plan["side"]:
            from .adopt import separate
            return separate(root,stage,config,plan,key)
        check(generated==protection(root,before,after), "客户端文件已变化，请重新预览")
        guard_generated(root,stage,before)
        candidate = runtime(stage, {k for k,v in after.items() if v is not None})
        for name in set(generated)-set(candidate):
            # Never delete extra personal files stored beside a retired skill.
            if name.startswith((".agents/skills/",".claude/skills/")):
                source = ".ai/skills/"+name.split("/",2)[2]
                check(before.get(source) is not None and generated[name]==before[source],
                      "退役技能含个人修改，请先备份并移出 "+name)
        if plan["fast"]:
            prepare_fast(root,plan,after)
        backup_id, previous_modes = backup(root,config,cache,plan,after,generated)
        verify(root,config,cache,plan)
        changed = {k for k in after if after[k]!=before[k]}
        dependencies = (stage/"node_modules/rulesync/package.json").is_file()
        done = {}
        fast_applied = False
        try:
            if plan["fast"]:
                git(root,"merge","--ff-only","--no-overwrite-ignore",info["commit"])
                fast_applied = True
            else:
                for name in sorted(changed):
                    check(read(root,name)==before[name], "文件刚刚发生变化 "+name)
                    write(root,name,after[name],modes.get(name) or previous_modes[name])
                    done[name] = (before[name],after[name],previous_modes[name])
            for name in sorted(set(candidate)|set(generated)):
                old, new = generated.get(name), candidate.get(name)
                if old == new:
                    continue
                check(read(root,name)==old, "客户端文件发生变化 "+name)
                mode = permission(root,name)
                write(root,name,new,mode)
                done[name] = (old,new,mode)
            if dependencies and (not (root/"node_modules/rulesync/package.json").exists()
                                 or "package-lock.json" in changed):
                npm(root,"ci","--ignore-scripts","--no-audit","--no-fund")
            npm(root,"run","ai:check")
            check(snapshot(root,after)==after and run_state(config,info["study"])==plan["anchor"]["runs"],
                  "写入后文件或运行变化")
            atomic(safe(cache,"installed.json"),encode(plan["new"]))
        except (Exception, KeyboardInterrupt) as exc:
            pending = []
            for name,(old,new,mode) in reversed(list(done.items())):
                try:
                    if read(root,name)==new:
                        write(root,name,old,mode)
                    else:
                        pending.append(name)
                except (ValueError, OSError):
                    pending.append(name)
            if fast_applied:
                recovery = safe(config["dataDir"],"backups/"+backup_id+"/previous")
                stage_files(recovery,before,previous_modes)
                pending.append("Git 已快进，原版文件已另存至 "+str(recovery))
            raise ValueError(f"更新中断，备份 {backup_id}，请检查依赖并运行 ai:setup。"
                             f"需复核 {pending}。{exc}") from exc
        return dict(status="applied", target=plan["target"], backup=backup_id,
                    message="恢复完成" if plan["action"]=="restore" else "升级完成")

"""Serialize project mutations. Only the final successful state replaces the live file."""
from contextlib import contextmanager
import hashlib
import unicodedata
import json
import os
from pathlib import Path
import re
import sys
import tempfile

from state import change, field, require

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from study_paths import linked, valid_slug

OWNER = ".workflow-owner.json"


@contextmanager
def exclusive(runs, name=""):
    # Keep the lock file stable across atomic state replacements. The OS
    # releases the byte lock on process exit, including abnormal exits.
    directory = runs/".locks"
    require(not linked(directory),"锁目录不能是链接")
    directory.mkdir(mode=0o700,exist_ok=True)
    key = unicodedata.normalize("NFC",name).casefold()
    path = directory/(hashlib.sha256(key.encode()).hexdigest()+".lock")
    require(not linked(path),"运行锁不能是链接")
    fd = os.open(path,os.O_CREAT | os.O_RDWR | getattr(os,"O_NOFOLLOW",0),0o600)
    try:
        try:
            if os.name=="nt":
                import msvcrt
                msvcrt.locking(fd,msvcrt.LK_NBLCK,1)
            else:
                import fcntl
                fcntl.flock(fd,fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise ValueError("项目正在写入或文件系统不支持文件锁，请重新读取运行状态后重试") from None
        yield
    finally:
        os.close(fd)


def check_claim(runs, slug, state):
    for other in runs.glob("*.workflow.md"):
        if other == state:
            continue
        require(other.is_file() and not linked(other), "无效的命名运行文件")
        owner = field(other.read_text(encoding="utf-8"), "project_slug")
        require(owner.casefold()!=slug.casefold(), f"项目已有运行 {other.name}，请恢复原运行或另选项目标识")


def create(state, body):
    runs = state.parent
    slug = field(body,"project_slug")
    require(valid_slug(slug),"项目标识无效")
    project = runs.parent / slug
    owner = project / OWNER
    with exclusive(runs):
        require(not state.exists() and not linked(state), "已有同名运行")
        check_claim(runs,slug,state)
        require(not linked(project), "项目目录不能是链接")
        project.mkdir(mode=0o700,exist_ok=True)
        with exclusive(runs,slug):
            require(not any(project.iterdir()), "项目目录已被占用，请使用独立项目标识")
            record = {k:field(body,k) for k in ("run_id","project_slug","workflow_id","created_at")}
            record["state"] = state.name
            with owner.open("x",encoding="utf-8") as stream:
                json.dump(record,stream,ensure_ascii=False,indent=2)
            try:
                with tempfile.TemporaryDirectory(dir=runs) as folder:
                    tmp = Path(folder)/"state"
                    tmp.write_bytes(body.encode("utf-8"))
                    try:
                        os.link(tmp,state)
                    except OSError as exc:
                        raise ValueError("工作区无法创建硬链接，请改用支持硬链接的本地目录") from exc
            except BaseException:
                owner.unlink()
                raise


def validate_owner(state, project, text, slug):
    runs = state.parent
    owner = project / OWNER
    require(not linked(owner), "归属记录不能是链接")
    if owner.exists():
        record = json.loads(owner.read_text(encoding="utf-8"))
        require(record.get("state")==state.name and all(
            record.get(k)==field(text,k) for k in ("run_id","project_slug","workflow_id")),
            "状态文件与项目归属不符，拒绝更新")
    else:
        check_claim(runs,slug,state)


def transition(state, args, hold=False):
    require(state.is_file() and not linked(state), "状态文件缺失或为链接")
    runs = state.parent
    data = state.read_bytes()
    text = data.decode("utf-8").replace("\r\n","\n")
    slug = field(text,"project_slug")
    named = runs.name=="workflow-runs" and re.fullmatch(r"[\w-]+",slug)
    project = runs.parent/slug if named else runs
    require(not linked(project), "项目目录不能是链接")
    with exclusive(runs,slug if named else state.name):
        if named:
            validate_owner(state,project,text,slug)
        require(state.read_bytes()==data, "状态已变化，请重新读取")
        if hold:
            require(named and project.is_dir(), "工作区归属已变化")
            print("locked",flush=True)
            sys.stdin.buffer.read(1)
            return
        updated = change(state,text,args)
        with tempfile.TemporaryDirectory(dir=runs,prefix=".transition-") as folder:
            copy = Path(folder)/state.name
            copy.write_bytes(updated.encode("utf-8"))
            require(not linked(state) and state.read_bytes()==data,"运行状态在写入期间变化，已停止")
            copy.chmod(state.stat().st_mode & 0o777)
            os.replace(copy,state)


if __name__ == "__main__":
    try:
        action, name, *params = sys.argv[1:]
        path = Path(name).absolute()
        require(not linked(path.parent),"运行目录不能是链接")
        if action=="create":
            create(path,sys.stdin.read())
        elif action=="acquire":
            transition(path,params,hold=True)
        elif action=="transition":
            transition(path,params)
        else:
            raise ValueError("未知操作")
    except (ValueError,OSError) as err:
        sys.exit(f"workflow: {err}")

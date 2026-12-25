"""Compare original distribution, local copy and proposed distribution."""
from __future__ import annotations

import difflib
import subprocess
import tempfile
from pathlib import Path

from export import TEMPLATES
from .releases import check

ENTRIES = {"AGENTS.md", "CLAUDE.md"}


def text(data):
    if data is None:
        return ""
    if b"\0" in data or len(data) > 2_000_000:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def diff(name, old, new):
    a, b = text(old), text(new)
    if a is None or b is None:
        return "二进制或大文件，请单独比对"
    return "\n".join(difflib.unified_diff(a.splitlines(), b.splitlines(),
                    "local/"+name, "candidate/"+name, lineterm=""))


def merge(name, base, local, remote, known=True):
    if local == remote:
        return "same", local
    if name in TEMPLATES and local is not None:
        return "personal", local
    if not known and local is not None:
        return "conflict", local
    if local == base:
        return ("delete" if remote is None else "add" if base is None else "update"), remote
    if remote == base:
        return "local", local
    if (name in ENTRIES or name == "package-lock.json" or
            any(data is None or text(data) is None for data in (local, base, remote))):
        return "conflict", local
    with tempfile.TemporaryDirectory() as folder:
        for key, data in zip(("local","base","remote"), (local,base,remote)):
            (Path(folder)/key).write_bytes(data)
        result = subprocess.run(["git","merge-file","-p","local","base","remote"],
                                cwd=folder, capture_output=True)
        check(0 <= result.returncode <= 127, "无法比对 " + name)
        if result.returncode == 0:
            return "merge", result.stdout
    return "conflict", local

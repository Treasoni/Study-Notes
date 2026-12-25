"""Build and read release assets. Never unpack archive paths on the filesystem."""
from __future__ import annotations

import io
import json
import os
import re
import stat
import subprocess
import unicodedata
import zipfile
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen

from export import ROOT_FILES, TREES, TEMPLATES

LIMIT = 96 * 1024 * 1024
TAG = re.compile(r"v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")
ZIP = "study-system.zip"
INFO = "study-release.json"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest() if data is not None else None


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2).encode()


def number(tag):
    match = TAG.fullmatch(tag)
    check(match, "无效稳定版本号 " + tag)
    return tuple(map(int, match.groups()))


def valid_path(name):
    parts = name.split("/")
    check(name in ROOT_FILES or name in TEMPLATES or name.startswith(TREES),
          "清单包含非模板路径 " + name)
    for i, part in enumerate(parts):
        check(part and part not in (".", "..") and part.rstrip(" .") == part
              and not re.search(r'[<>:"|?*\\\x00-\x1f]', part)
              and not re.fullmatch(r"(con|prn|nul|aux|com\d|lpt\d)(\..*)?", part, re.I)
              and not (i and part.startswith(".") and name not in ROOT_FILES)
              and part.casefold() not in {"study.local.json", "node_modules", "workspace",
                                         ".git", "study-data", "__pycache__"},
              "不安全的模板路径 " + name)


def unique(names):
    keys = set()
    for name in names:
        valid_path(name)
        key = unicodedata.normalize("NFC", name).casefold()
        check(key not in keys, "重复或大小写冲突 " + name)
        keys.add(key)


def listing(files, executables):
    return [dict(path=k, sha256=digest(v), executable=k in executables)
            for k, v in sorted(files.items())]


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)


def tree(root, ref):
    files, executables = {}, set()
    for row in git(root, "ls-tree", "-rz", ref).split(b"\0"):
        if not row:
            continue
        meta, path = row.split(b"\t", 1)
        mode, kind, oid = meta.decode().split()
        name = path.decode()
        valid_path(name)
        check(kind == "blob" and mode in ("100644", "100755"), "非普通文件 " + name)
        files[name] = git(root, "cat-file", "blob", oid)
        if mode == "100755":
            executables.add(name)
    unique(files)
    return files, executables


def bundle(root, folder):
    """Run only in the separate public repository after committing the reviewed snapshot."""
    folder = folder.expanduser().resolve()
    check(not folder.is_relative_to(root), "请将发行附件保存到仓库外")
    check(not git(root, "status", "--porcelain"), "发行仓库有未提交的修改")
    commit = git(root, "rev-parse", "HEAD").decode().strip()
    files, modes = tree(root, commit)
    pkg = json.loads(files["package.json"])
    tag = "v" + pkg["version"]
    number(tag)
    check(("\n## " + tag + "\n").encode() in files["CHANGELOG.md"], "缺少版本说明")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, body in sorted(files.items()):
            archive.writestr(name, body)
    raw = buf.getvalue()
    info = dict(schema=1, tag=tag, commit=commit, archive=digest(raw),
                files=listing(files, modes), study=pkg["study"])
    unpack(info, raw, tag)
    folder.mkdir(parents=True, exist_ok=True)
    check(not any(folder.iterdir()), "发行附件目录必须为空")
    (folder/ZIP).write_bytes(raw)
    (folder/INFO).write_bytes(encode(info))
    return info


def unpack(info, raw, tag):
    number(tag)
    check(info["schema"] == 1 and info["tag"] == tag and
          re.fullmatch("[a-f0-9]{40,64}", info["commit"]), "版本或提交不匹配")
    check(len(raw) <= LIMIT and digest(raw) == info["archive"], "发行包摘要不匹配")
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            rows = archive.infolist()
            check(len(rows) <= 10000 and sum(f.file_size for f in rows) <= LIMIT,
                  "发行包超出限制")
            unique(f.filename for f in rows)
            check(all(stat.S_IFMT(f.external_attr >> 16) in (0, stat.S_IFREG)
                      and not f.flag_bits & 1 for f in rows), "发行包包含链接或加密文件")
            files = {f.filename: archive.read(f) for f in rows}
    except zipfile.BadZipFile as exc:
        raise ValueError("发行包损坏") from exc
    modes = {f["path"] for f in info["files"] if f["executable"]}
    check(listing(files, modes) == info["files"], "逐文件清单验证失败")
    pkg = json.loads(files["package.json"])
    check("v"+pkg["version"] == tag and pkg["study"] == info["study"]
          and ("\n## "+tag+"\n").encode() in files["CHANGELOG.md"], "版本与发行说明不符")
    return files


def download(url, limit=LIMIT):
    request = Request(url, headers={"User-Agent": "study-system-updater"})
    with urlopen(request, timeout=20) as response:
        check(response.url.startswith("https://"), "拒绝不安全的发行地址")
        data = response.read(limit+1)
        check(len(data) <= limit, "下载内容过大")
        return data


class Catalog:
    """Local mirrors use the same published Release records and assets as GitHub."""
    def __init__(self, root):
        local = os.getenv("STUDY_RELEASE_DIR")
        self.folder = Path(local).expanduser().resolve() if local else None
        self.records = {}
        self.loaded = {}
        if self.folder:
            records = json.loads((self.folder/"releases.json").read_bytes())
            self.repo = str(self.folder)
        else:
            pkg = json.loads((root/"package.json").read_bytes())
            self.repo = os.getenv("STUDY_RELEASE_REPOSITORY") or pkg["study"].get("releaseRepository")
            check(self.repo and re.fullmatch(r"[\w-]+/[\w.-]+", self.repo)
                  and self.repo.split("/")[1] not in (".",".."),
                  "尚未配置正式发布仓库。请设置 STUDY_RELEASE_REPOSITORY=组织名/仓库名")
            records = []
            for page in range(1, 101):
                url = f"https://api.github.com/repos/{self.repo}/releases?per_page=100&page={page}"
                batch = json.loads(download(url, 8*1024*1024))
                records.extend(batch)
                if len(batch) < 100:
                    break
        for record in records:
            check(isinstance(record,dict),"发布记录格式错误")
            tag = record["tag_name"]
            if TAG.fullmatch(tag) and record.get("published_at") and not (
                    record["draft"] or record["prerelease"]):
                self.records[tag] = record
        check(self.records, "暂无正式稳定版，未修改安装")

    def has_assets(self, tag):
        if self.folder:
            return all((self.folder/tag/k).is_file() for k in (INFO,ZIP))
        names = {item["name"] for item in self.records[tag]["assets"]}
        return {INFO,ZIP}.issubset(names)

    def load(self, tag):
        number(tag)
        if tag in self.loaded:
            return self.loaded[tag]
        check(tag in self.records, "找不到正式版本 " + tag)
        check(self.has_assets(tag), "缺少正式发行附件 "+tag)
        if self.folder:
            info = json.loads((self.folder/tag/INFO).read_bytes())
            raw = (self.folder/tag/ZIP).read_bytes()
        else:
            assets = {item["name"]: item for item in self.records[tag]["assets"]}
            url = f"https://github.com/{self.repo}/releases/download/{tag}/"
            for name in (INFO, ZIP):
                check(name in assets and assets[name]["browser_download_url"] == url+name,
                      "缺少正式发行附件 " + name)
            info = json.loads(download(url+INFO, 8*1024*1024))
            raw = download(url+ZIP)
            ref = "refs/tags/" + tag
            refs = subprocess.check_output(["git","ls-remote","--tags",
                    f"https://github.com/{self.repo}.git",ref,ref+"^{}"],
                    text=True, timeout=30, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
            refs = {line.split()[1]:line.split()[0] for line in refs.splitlines()}
            check(refs.get(ref+"^{}", refs.get(ref)) == info["commit"], "发布标签与提交不符")
        self.loaded[tag] = info, raw, unpack(info, raw, tag)
        return self.loaded[tag]

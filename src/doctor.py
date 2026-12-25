"""Offline preflight. Test locks and hard links in disposable files on the data volume."""
import argparse
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from study_paths import settings
from research.environment import crawler_python

sys.path.insert(0,str(Path(__file__).resolve().parent/"workflow"))
from guard import exclusive


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json",action="store_true")
    parser.add_argument("--init",action="store_true")
    parser.add_argument("--data-dir",type=Path)
    args = parser.parse_args()
    checks = {}
    def check(name,ok,detail,optional=False):
        checks[name] = {"status":"PASS" if ok else ("OPTIONAL" if optional else "FAIL"),
                        "detail":str(detail)}
    node=subprocess.check_output([os.environ.get("STUDY_NODE","node"),"-p","process.versions.node"],text=True).strip()
    version=tuple(map(int,node.split(".")))
    check("Node.js",version >= (26,) or (24,15,0)<=version<(25,) or (22,22,2)<=version<(23,),node)
    check("Python",sys.version_info>=(3,9),platform.python_version())
    for name in ("git","npm"):
        check(name,shutil.which(name),"PATH")
    try:
        import sqlite3
        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE VIRTUAL TABLE probe USING fts5(body)")
        check("SQLite FTS5",True,sqlite3.sqlite_version)
    except ImportError as error:
        check("SQLite FTS5",False,error)
    except sqlite3.Error as error:
        check("SQLite FTS5",False,error)
    try:
        import ssl
        check("OpenSSL",ssl.OPENSSL_VERSION.startswith("OpenSSL ") and ssl.OPENSSL_VERSION_INFO>=(1,1,1),
              ssl.OPENSSL_VERSION,True)
    except ImportError as error:
        check("OpenSSL",False,error,True)
    try:
        stage="File Lock"
        config=settings()
        target=(args.data_dir or config["dataDir"] or Path("../study-data")).expanduser().resolve()
        if config["vault"] and target.is_relative_to(config["vault"]):
            raise ValueError("数据目录不能位于正式库内")
        locations={target}
        if os.getenv("WORKSPACE_PATH") or config["dataDir"]:
            locations.add(config["workspace"])
        for folder in locations:
            if config["vault"] and folder.is_relative_to(config["vault"]):
                raise ValueError("诊断不会在正式笔记库内写入")
            while not folder.exists():
                if folder.parent==folder:
                    raise ValueError("数据盘不可用")
                folder=folder.parent
            stage="File Lock"
            with TemporaryDirectory(dir=folder,prefix=".study-probe-") as tmp:
                root=Path(tmp)
                with exclusive(root):
                    try:
                        with exclusive(root):
                            raise RuntimeError("文件系统未阻止重复加锁")
                    except ValueError:
                        pass
                check("File Lock",True,"exclusive")
                stage="Hard Link"
                first=root/"source"
                first.touch()
                os.link(first,root/"copy")
        check("File Lock",True,"exclusive")
        check("Hard Link",True,"supported")
    except (ValueError,RuntimeError,OSError) as error:
        check(stage,False,error)
        if stage=="File Lock":
            check("Hard Link",False,"未探测，请选择本地可写且支持文件锁及硬链接的磁盘")
    lib=Path("node_modules/rulesync")
    expected=json.loads(Path("package.json").read_text(encoding="utf-8"))["devDependencies"]["rulesync"]
    actual=None
    metadata=lib/"package.json"
    if metadata.is_file():
        try:
            package=json.loads(metadata.read_text(encoding="utf-8"))
            entry=package.get("bin",{})
            entry=entry.get("rulesync") if isinstance(entry,dict) else entry
            if entry and (lib/entry).is_file():
                actual=package["version"]
        except (ValueError,KeyError,OSError,TypeError):
            pass
    check("Rulesync",actual==expected,actual or "study:init 自动安装 "+expected,True)
    check("Obsidian CLI",shutil.which("Obsidian.com" if os.name=="nt" else "obsidian"),"PATH，需客户端授权",True)
    try:
        crawler=crawler_python()
        ok=subprocess.run([crawler,"-B","-c","import importlib.util as u;assert u.find_spec('crawl4ai')"],
            capture_output=True,timeout=8).returncode==0
        check("Crawl4AI",ok,"可选动态采集",True)
    except (OSError,subprocess.SubprocessError) as err:
        check("Crawl4AI",False,err,True)
    ready=all(check["status"]!="FAIL" for check in checks.values())
    system=platform.system()+" "+platform.release()
    if args.json:
        print(json.dumps(dict(platform=system,checks=checks,ready=ready),ensure_ascii=False))
    else:
        print("Study System Environment Check ·",system)
        for name,entry in checks.items():
            print(f"{name:16} {entry['status']:10} {entry['detail']}")
        print("Core environment ready." if ready else "请修复 FAIL 项再运行初始化。")
    return 0 if ready else 1


if __name__=="__main__":
    sys.exit(main())

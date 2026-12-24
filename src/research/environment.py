"""Locate optional collectors without activating a shell or changing global Python."""
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def venv_python(folder):
    return folder/("Scripts/python.exe" if os.name=="nt" else "bin/python")


def research_python():
    for name in (".venv-research-openssl",".venv-research"):
        binary=venv_python(ROOT/name)
        if binary.is_file():
            return binary
    return Path(sys.executable)


def crawler_python():
    explicit=os.environ.get("STUDY_CRAWL_PYTHON")
    if explicit:
        if not Path(explicit).is_file():
            raise FileNotFoundError("STUDY_CRAWL_PYTHON 指向的解释器不存在")
        return Path(explicit)
    local=venv_python(ROOT/".venv-crawl")
    if local.is_file():
        return local
    if importlib.util.find_spec("crawl4ai"):
        return Path(sys.executable)
    bases=[Path.home()/name for name in ("miniconda3","anaconda3","miniforge3","mambaforge")]
    bases.extend([Path("/opt/miniconda3"),Path("/opt/anaconda3")])
    conda=os.getenv("CONDA_EXE") or shutil.which("conda")
    if conda:
        bases.insert(0,Path(conda).parent.parent)
    for base in bases:
        binary=base/"envs/crawl4ai"/("python.exe" if os.name=="nt" else "bin/python")
        if binary.is_file():
            return binary
    if conda:
        result=subprocess.run([conda,"info","--base"],capture_output=True,text=True,timeout=12)
        if result.returncode==0:
            binary=Path(result.stdout.strip())/"envs/crawl4ai"/("python.exe" if os.name=="nt" else "bin/python")
            if binary.is_file():
                return binary
    raise FileNotFoundError("缺少 Crawl4AI，请运行 npm run research:setup -- --dynamic")


def run(*args):
    subprocess.run(args,check=True,cwd=ROOT)


def install(folder,*packages):
    python=venv_python(folder)
    if folder.is_symlink() or folder.resolve()!=folder:
        raise ValueError("虚拟环境路径不能是链接")
    if not python.is_file():
        if folder.exists() and any(folder.iterdir()) and not (folder/"pyvenv.cfg").exists():
            raise ValueError("目录已被占用 "+str(folder))
        run(sys.executable,"-m","venv",folder)
    run(python,"-m","pip","install",*packages)
    return python


def main(action,*args):
    if action=="setup":
        if args not in ((),("--dynamic",)):
            raise ValueError("用法：npm run research:setup [-- --dynamic]")
        install(ROOT/".venv-research-openssl","-r","src/research/requirements.txt")
        if args:
            try:
                binary=crawler_python()
                run(binary,"-c","import crawl4ai, playwright")
                print("保留已有 Crawl4AI 环境",binary)
            except FileNotFoundError:
                if os.environ.get("STUDY_CRAWL_PYTHON"):
                    raise
                binary=install(ROOT/".venv-crawl","crawl4ai==0.9.2")
                run(binary,"-m","playwright","install","chromium")
    elif action=="test":
        run(research_python(),"-B","tests/research_local.py",*args)
    elif action=="crawl":
        run(crawler_python(),"-B",".ai/skills/research-collector/scripts/crawl.py",*args)
    else:
        raise ValueError("未知采集操作")


if __name__=="__main__":
    try:
        main(*sys.argv[1:])
    except (OSError,ValueError,subprocess.SubprocessError) as err:
        sys.exit(str(err))

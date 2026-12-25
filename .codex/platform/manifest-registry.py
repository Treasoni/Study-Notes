"""Compatibility entry for Study-Notes installations prior to Rulesync."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[2] / ".ai/platform/manifest-registry.py"), run_name="__main__")

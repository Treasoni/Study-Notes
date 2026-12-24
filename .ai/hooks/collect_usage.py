"""Run the existing local usage collector once at Claude Code session end."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    runpy.run_path(str(root / ".llm/prompt-cache/collect-usage.py"), run_name="__main__")

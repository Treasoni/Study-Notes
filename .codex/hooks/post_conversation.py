"""Forward the Stop command cached by pre-Rulesync Codex sessions."""

from pathlib import Path
from runpy import run_path


if __name__ == "__main__":
    run_path(str(Path(__file__).resolve().parents[2] / ".ai/hooks/post_conversation.py"), run_name="__main__")

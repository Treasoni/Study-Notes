#!/usr/bin/env python3
"""Report the current Git worktree without modifying it."""

import subprocess
from pathlib import Path


def main() -> int:
    status = subprocess.run(
        ["git", "--no-optional-locks", "status", "--short"],
        cwd=Path(__file__).resolve().parents[2],
        capture_output=True,
        text=True,
    )
    if status.returncode:
        print("Study System: git status unavailable.")
    elif status.stdout:
        print("Study System: project changes detected:")
        print(status.stdout, end="")
    else:
        print("Study System: no project changes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

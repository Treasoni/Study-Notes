#!/usr/bin/env python3
"""Validate the shared Markdown handoff without requiring a running client."""

import re
import sys
from pathlib import Path

SECTIONS = {
    "overview": ("用途", "使用入口"),
    "architecture": ("配置生成", "工作流与状态", "扩展与验证"),
    "progress": ("已完成", "正在进行", "验证记录", "当前问题", "下一步"),
    "decisions": ("已采纳",),
    "tasks": ("任务表", "交接约定"),
    "issues": ("待验证", "已处理"),
    "changelog": (),
}


def validate(root: Path) -> list[str]:
    folder = root / "docs/ai"
    errors = []
    for name, required in SECTIONS.items():
        path = folder / f"{name}.md"
        if not path.is_file():
            errors.append(f"missing docs/ai/{path.name}")
            continue
        text = path.read_text(encoding="utf-8")
        if not text.startswith("# ") or not re.search(r"^## .+\n\s*\S", text, re.M):
            errors.append(f"{path.name}: expected a title and at least one section")
        parts = re.split(r"^## (.+)$", text, flags=re.M)
        sections = dict(zip(parts[1::2], parts[2::2]))
        for title in required:
            if not sections.get(title, "").strip() or parts[1::2].count(title) != 1:
                errors.append(f"{path.name}: missing, empty or repeated section {title}")
        for link in re.findall(r"\]\(([^\s)#]+)", text):
            if "://" not in link and not (folder / link).is_file():
                errors.append(f"{path.name}: broken link {link}")
        if name == "tasks":
            rows = [line for line in sections.get("任务表", "").splitlines() if line.strip()]
            if len(rows) < 3 or rows[0] != "| 编号 | 任务 | 负责人 | 状态 | 修改范围 |":
                errors.append("tasks.md: missing task table or tasks")
            if len(rows) < 2 or not re.fullmatch(r"(?:\|\s*:?-{3,}:?\s*){5}\|", rows[1]):
                errors.append("tasks.md: invalid table separator")
            ids = set()
            for line in rows[2:]:
                fields = [field.strip() for field in line.strip("|").split("|")]
                if (len(fields) != 5 or not all(fields) or fields[0] in ids
                        or fields[3] not in {"待处理", "进行中", "阻塞", "已完成"}):
                    errors.append(f"tasks.md: invalid or duplicated task {fields[0]}")
                ids.add(fields[0])

    for filename in ("AGENTS.md", "CLAUDE.md"):
        path = root / filename
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        for name in SECTIONS:
            if f"docs/ai/{name}.md" not in text:
                errors.append(f"{filename}: missing docs/ai/{name}.md reference")
    return errors


if __name__ == "__main__":
    problems = validate(Path(__file__).resolve().parents[2])
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(1)
    print("Project memory validated (7 documents, 2 entry points).")

"""Generate a review copy and a per-source diff. Never touch the source notes."""
import argparse
import difflib
from pathlib import Path
import re
import sys
from tempfile import mkdtemp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from study_paths import linked, settings, valid_slug


def combined(originals):
    parts = ["# 合并草稿\n\n> 以下片段按来源排列，待核对重复、冲突与链接。"]
    seen = set()
    for source, body in originals.items():
        body = re.sub(r"\A---\n.*?\n---\n", "", body, flags=re.S).strip()
        if body and body not in seen:
            seen.add(body)
            parts.append(f"## 来源 · {source.stem}\n\n{body}")
    return "\n\n".join(parts)+"\n"


def differences(originals, draft):
    return "".join("".join(difflib.unified_diff(body.splitlines(True), draft.splitlines(True),
                    fromfile=str(source), tofile="merge_draft.md")) for source, body in originals.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", type=Path, nargs="+")
    parser.add_argument("--project", required=True)
    parser.add_argument("--workspace", type=Path, default=settings()["workspace"])
    parser.add_argument("--draft", type=Path, help="use the Agent's revised draft to regenerate comparisons")
    args = parser.parse_args()
    if len({p.resolve() for p in args.sources}) < 2 or not valid_slug(args.project):
        parser.error("请指定至少两篇不同笔记和有效的项目名称")
    originals = {}
    for source in args.sources:
        if source.suffix.lower() != ".md" or linked(source):
            parser.error("仅接受用户选定的 Markdown 普通文件")
        originals[source.resolve()] = source.read_text(encoding="utf-8")
    project = args.workspace.resolve()/args.project
    out = project/"output"
    if linked(project) or linked(out):
        parser.error("工作区不能是链接")
    out.mkdir(parents=True, exist_ok=True)
    if args.draft:
        draft = args.draft.read_text(encoding="utf-8")
    else:
        draft = combined(originals)
    diff = differences(originals, draft)
    # Each invocation creates a new review directory; retain all previous revisions.
    review = Path(mkdtemp(prefix="merge-",dir=out))
    (review/"merge_draft.md").write_text(draft,encoding="utf-8")
    (review/"changes.diff").write_text(diff,encoding="utf-8")
    print(review)


if __name__ == "__main__":
    try:
        main()
    except OSError as e:
        sys.exit(str(e))

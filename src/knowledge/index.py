"""Incremental, local-only paragraph search over opted-in Markdown sources."""
from __future__ import annotations

import argparse
from itertools import chain
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import unicodedata

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from study_paths import settings, linked, valid_slug

CJK = r"\u3400-\u9fff"
SKIP = {".obsidian", "templates", "assets", "attachments", "模板", "附件", "node_modules"}
# Version the parser along with file metadata so existing search and grouping
# caches refresh once, including documents whose bytes have not changed.
INDEX_VERSION = "2"


def tokens(text: str, query=False):
    """Use overlapping Chinese bigrams; index individual characters for short queries."""
    words = re.findall(fr"[{CJK}]+|[a-z0-9_]+", unicodedata.normalize("NFKC", text).lower())
    for word in words:
        if not re.match(fr"[{CJK}]", word):
            yield word
            continue
        if not query or len(word) == 1:
            yield from word
        for i in range(len(word)-1):
            yield word[i:i+2]


def sources(workspace, vaults):
    for file in workspace.glob("*/output/final_note.md") if workspace else ():
        if not any(linked(p) for p in (file, file.parent, file.parent.parent)) and file.is_file():
            yield file
    for root in vaults:
        if not root.is_dir():
            raise ValueError(f"指定目录不存在：{root}")
        for base, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if not d.startswith(".") and d.lower() not in SKIP and not linked(Path(base)/d)]
            for name in files:
                file = Path(base) / name
                if name.lower().endswith(".md") and not name.startswith(".") and not linked(file) and file.is_file():
                    yield file


def paragraphs(file, code_rows=None):
    lines = file.read_text(encoding="utf-8-sig").splitlines()
    title = file.stem
    tags = []
    start = 0
    if lines and lines[0] == "---" and "---" in lines[1:]:
        start = lines.index("---", 1) + 1
        # Keep unknown and private YAML fields out of the index.
        capture = False
        for line in lines[1:start-1]:
            if line.startswith("title:"):
                title = line[6:].strip(" '\"") or title
            if re.match(r"^(tags|aliases):", line):
                tags.append(line.partition(":")[2])
                capture = True
            elif capture and line.lstrip().startswith("- "):
                tags.append(line)
            else:
                capture = False
    heading, paragraph, fence = "", [], None
    pending_heading = None
    metadata_title = title
    tags = " ".join(tags)
    emitted = False
    for i, line in enumerate(lines[start:], start+1):
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence:
            if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
                fence = None
            elif code_rows is not None:
                # Retain searchable identifier spellings and positions only.
                names = re.findall(r"\b[A-Za-z_][A-Za-z_0-9]*\b", unicodedata.normalize("NFKC", line))
                if names:
                    code_rows.append((" ".join(dict.fromkeys(names)),heading,i))
            continue
        header = re.match(r"^ {0,3}(#{1,6})[ \t]+(.+)", line)
        if marker or header or not line.strip():
            if paragraph:
                body = "\n".join(paragraph)
                yield title, heading, tags, first, body
                emitted = True
                paragraph = []
            if marker:
                fence = marker[1]
            elif header:
                if pending_heading is not None:
                    yield title, heading, tags, pending_heading, heading
                    emitted = True
                heading = re.sub(r"[ \t]+#+[ \t]*$", "", header[2]).strip()
                pending_heading = i
                # Give each H1 title weight without returning every unrelated
                # subsection as a separate match for the document heading.
                title = metadata_title + " " + heading if header[1] == "#" else metadata_title
        else:
            pending_heading = None
            if not paragraph:
                first = i
            paragraph.append(line)
    if paragraph:
        yield title, heading, tags, first, "\n".join(paragraph)
    elif pending_heading is not None:
        yield title, heading, tags, pending_heading, heading
    elif not emitted:
        yield title, heading, tags, start+1, heading or title


def refresh(db, files, include_code=False):
    db.execute("CREATE TABLE IF NOT EXISTS files(path TEXT PRIMARY KEY, stamp TEXT NOT NULL)")
    db.execute("""CREATE VIRTUAL TABLE IF NOT EXISTS chunks USING fts5(
        title,heading,tags,body,path UNINDEXED,section UNINDEXED,line UNINDEXED,excerpt UNINDEXED)""")
    db.execute("""CREATE VIRTUAL TABLE IF NOT EXISTS code_ids USING fts5(
        names, path UNINDEXED, section UNINDEXED, line UNINDEXED, tokenize="unicode61 tokenchars '_'")""")
    old = dict(db.execute("SELECT path, stamp FROM files"))
    changed = 0
    for path in sorted(set(files)):
        key = str(path)
        stat = path.stat()
        stamp = f"{INDEX_VERSION}:{stat.st_mtime_ns}:{stat.st_size}:{stat.st_ctime_ns}"
        previous = old.pop(key, None)
        if previous == stamp+":code" or (not include_code and previous == stamp):
            continue
        # path is unindexed in FTS5. Avoid scanning the growing index for each new file.
        if previous is not None:
            db.execute("DELETE FROM chunks WHERE path=?", (key,))
            db.execute("DELETE FROM code_ids WHERE path=?", (key,))
        code_rows = [] if include_code else None
        for title, heading, tags, line, body in paragraphs(path,code_rows):
            fields = [" ".join(tokens(s)) for s in (title+" "+path.stem, heading, tags, body)]
            db.execute("INSERT INTO chunks VALUES(?,?,?,?,?,?,?,?)", (*fields,key,heading,line,body))
        if include_code:
            db.executemany("INSERT INTO code_ids VALUES(?,?,?,?)",
                           ((names,key,heading,line) for names,heading,line in code_rows))
            stamp += ":code"
        db.execute("INSERT OR REPLACE INTO files VALUES(?,?)", (key,stamp))
        changed += 1
    for key in old:
        db.execute("DELETE FROM chunks WHERE path=?", (key,))
        db.execute("DELETE FROM code_ids WHERE path=?", (key,))
        db.execute("DELETE FROM files WHERE path=?", (key,))
    return {"indexed": db.execute("SELECT count(*) FROM files").fetchone()[0],
            "changed": changed, "removed": len(old)}


def search(db, query, exclude, limit, include_code=False):
    terms = list(dict.fromkeys(tokens(query, True)))[:80]
    if not terms:
        raise ValueError("请提供核心问题或主题词")
    expression = " OR ".join('"'+term+'"' for term in terms)
    rows = db.execute("""SELECT path,section,line,excerpt,0,title,heading,tags,body
        FROM chunks WHERE chunks MATCH ? AND path != ?
        ORDER BY bm25(chunks,4,3,2,1),path,line LIMIT ?""", (expression,exclude,limit*8))
    if include_code:
        code = db.execute("""SELECT path,section,line,names,1,lower(names)
            FROM code_ids WHERE code_ids MATCH ? AND path != ?
            ORDER BY bm25(code_ids),path,line LIMIT ?""", (expression,exclude,limit*8))
        rows = chain(rows,code)
    hits = []
    for path,section,line,body,is_code,*fields in rows:
        shared = set(terms).intersection(" ".join(fields).split())
        coverage = len(shared)/len(terms)
        if coverage < .2:
            continue
        offset = max(0, min((body.lower().find(s) for s in shared if s in body.lower()),default=0)-60)
        hits.append(dict(path=path,section=section,line=line,excerpt=body[offset:offset+260],
                         terms=sorted(shared),coverage=round(coverage,2)))
        if is_code:
            hits[-1]["kind"] = "code"
    hits.sort(key=lambda row:-row["coverage"])
    return hits[:limit]


def report(result):
    lines = ["# 笔记重合检查", "", result["query"], "", "建议 "+result["suggestion"]+"，请用户选择新建、补旧文、链接或合并。", ""]
    for hit in result["hits"]:
        label = " · 代码标识符" if hit.get("kind")=="code" else ""
        lines.extend([f"## {hit['path']}:{hit['line']} · {hit['section']}"+label,
                      "匹配词：" + "、".join(hit["terms"]), "", "> "+hit["excerpt"].replace("\n","\n> "), ""])
    if not result["hits"]:
        lines.append("在本次范围内未检出匹配段落。关键词检索可能遗漏同义表达。")
    return "\n".join(lines)+"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["index","search"])
    parser.add_argument("query", nargs="?")
    parser.add_argument("--workspace", type=Path, default=settings()["workspace"])
    parser.add_argument("--vault", action="append", type=Path, default=[])
    parser.add_argument("--project", help="当前项目 slug，排除本篇并保存分阶段报告")
    parser.add_argument("--stage", choices=["intent","outline"])
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--include-code", action="store_true", help="同时检索围栏代码块内的标识符")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if any(linked(root) for root in args.vault):
        parser.error("笔记库目录不能是链接")
    workspace = args.workspace.resolve()
    if not 1 <= args.limit <= 100:
        parser.error("limit 需在 1–100 之间")
    if args.project and (not valid_slug(args.project) or linked(workspace/args.project)):
        parser.error("项目名称无效")
    if args.stage and (not args.project or args.action != "search"):
        parser.error("--stage 需要 search 和 --project")
    if args.action == "search" and not args.query:
        parser.error("请指定检索问题，结合本阶段的关键概念")
    cache = settings()["cache"] / "knowledge"
    cache.mkdir(parents=True,exist_ok=True,mode=0o700)
    with sqlite3.connect(cache/"notes.sqlite") as db:
        db.execute("PRAGMA secure_delete=ON")
        result = refresh(db, sources(workspace,[v.resolve() for v in args.vault]),args.include_code)
        if args.action == "search":
            exclude = str(workspace/args.project/"output/final_note.md") if args.project else ""
            hits = search(db,args.query,exclude,args.limit,args.include_code)
            strong = {hit["path"] for hit in hits if hit["coverage"] >= .65}
            suggestion = "MERGE" if len(strong)>1 else "UPDATE" if strong else "LINK" if hits else "CREATE"
            result.update(query=args.query,hits=hits,suggestion=suggestion)
            if args.stage:
                dest = workspace/args.project/("overlap_"+args.stage+".md")
                if linked(dest) or (dest.exists() and not dest.read_text(encoding="utf-8").startswith("# 笔记重合检查\n")):
                    raise ValueError("报告路径已被占用")
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_text(report(result),encoding="utf-8")
    print(report(result) if args.action=="search" and not args.json else json.dumps(result,ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, sqlite3.Error) as e:
        sys.exit("知识索引失败（需 SQLite FTS5）: "+str(e))

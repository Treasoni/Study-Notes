"""Suggest small reading sets from a scoped FTS index. Never decide which notes to discard."""
from bisect import bisect_right
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import re
import sqlite3

from index import refresh, tokens

SYNONYMS = [
    ("心跳", "连接保活", "保活", "keepalive", "keep alive"),
    ("断线", "掉线", "掉网", "断网"),
    ("重连", "重新连接", "reconnect"),
    ("异步", "async"), ("并发", "concurrency"), ("缓存", "cache"),
    ("配置", "设置"), ("故障", "排错", "排障", "排查"),
]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def terms(text, synonyms):
    text = text.casefold()
    result = set(tokens(text, True))
    for family in synonyms:
        if any(word.casefold() in text for word in family):
            result.add("≈" + family[0])
    return result


def load_notes(db, paths, topic, synonyms):
    stats = refresh(db, paths)
    db.execute("CREATE TABLE IF NOT EXISTS fingerprints(path TEXT PRIMARY KEY, stamp TEXT, digest TEXT)")
    db.execute("DELETE FROM fingerprints WHERE path NOT IN (SELECT path FROM files)")
    fingerprints = {}
    for path, stamp, previous, value in db.execute(
            "SELECT path, files.stamp, fingerprints.stamp, digest FROM files LEFT JOIN fingerprints USING(path)"):
        if stamp != previous:
            value = digest(Path(path).read_bytes())
            db.execute("INSERT OR REPLACE INTO fingerprints VALUES(?,?,?)", (path, stamp, value))
        fingerprints[path] = value

    # Expand labels and prose, including titles that occur only in the YAML.
    notes = {}
    for path, title, tags, section, line, excerpt in db.execute(
            "SELECT path,title,tags,section,line,excerpt FROM chunks ORDER BY path,line"):
        note = notes.setdefault(path, {"features": {}, "passages": [], "sha256": fingerprints[path]})
        labels = set((title+" "+tags).split())
        labels.update(terms(section+" "+Path(path).stem, synonyms))
        body = terms(excerpt, synonyms)
        note["passages"].append((line, section, excerpt, body))
        for word in labels | body:
            if len(word) < 2 and not word.isascii():
                continue
            weight = 5 if word.startswith("≈") else 3 if word in labels else 1
            note["features"][word] = max(weight, note["features"].get(word, 0))
    if topic:
        query = terms(topic, synonyms)
        notes = {p: n for p, n in notes.items() if query.intersection(n["features"])
                 or topic.casefold() in p.casefold()}
    return stats, notes


def candidates(notes, topic, synonyms, size):
    # Find nearest neighbours through an inverted list. Suppress ubiquitous subject words.
    neighbours = defaultdict(list)
    for path, note in notes.items():
        for term in note["features"]:
            neighbours[term].append(path)
    stop = terms(topic, synonyms) if topic else set()
    free = set(notes)
    for anchor in notes:
        if anchor not in free:
            continue
        free.remove(anchor)
        scores = Counter()
        left = notes[anchor]["features"]
        for word in sorted(left):
            hits = neighbours[word]
            if (word in stop and len(hits) == len(notes) and not word.startswith("≈")) or len(hits) < 2:
                continue
            inverse = 1 + math.log(len(notes)/len(hits))
            # Limit work on broad labels, even on very large collections.
            if len(hits) > 200:
                if not word.startswith("≈"):
                    continue
                offset = bisect_right(hits, anchor)
                hits = hits[offset:offset+200]
            for other in hits:
                if other in free:
                    scores[other] += min(left[word], notes[other]["features"][word]) * inverse
        group = [anchor]
        for other, score in scores.most_common(size-1):
            if score < 3:
                break
            group.append(other)
            free.remove(other)
        yield group


def make_group(paths, notes):
    counts = Counter(word for p in paths for word in notes[p]["features"])
    shared = {word for word, n in counts.items() if n > 1}
    common = sorted(shared, key=lambda w: (-sum(notes[p]["features"].get(w,0) for p in paths), w))
    sources, numbers = [], set()
    case, negative = False, False
    for p in paths:
        note = notes[p]
        passages = note["passages"]
        overlap = max(passages, key=lambda row: len(shared & row[3]))
        unique = max(passages, key=lambda row: len(row[3] - shared))
        def describe(row):
            return {"line":row[0], "heading":row[1], "excerpt":" ".join(row[2].split())[:180]}
        sources.append(dict(path=p, sha256=note["sha256"], evidence=describe(overlap),
                            distinct=describe(unique), terms=sorted(unique[3]-shared)[:12]))
        case |= bool(re.search("案例|实践|故障|日志|实战|排查", Path(p).stem+" "+overlap[1]))
        for _, _, text, _ in passages:
            numbers.update(re.findall(r"(?:[vV]\d+(?:\.\d+)*|\d+(?:\.\d+)?\s*(?:秒|毫秒|分钟|ms|%))",text))
            negative |= bool(re.search("不可|不应|禁止|不能|不支持|无需",text))
    risks = []
    if len(numbers)>1:
        risks.append("版本或参数差异待核实："+"、".join(sorted(numbers)[:12]))
    if negative:
        risks.append("含否定或限制条件，核对是否存在冲突")
    action = "独立保留" if len(paths)==1 else "主笔记与案例双链" if case else "对照原文，评估合并或补充"
    key = digest(json.dumps([(s["path"],s["sha256"]) for s in sources]).encode())[:16]
    return dict(id=key, shared=common[:12], suggestion=action, risks=risks, sources=sources)


def build(cache, paths, topic, synonyms, size, explicit, selection):
    cache.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with sqlite3.connect(cache) as db:
        stats, notes = load_notes(db, paths, topic, synonyms)
    if not notes:
        raise ValueError("指定范围未找到匹配笔记，请核对主题和路径")
    if selection is not None:
        if not isinstance(selection,list) or any(not isinstance(g,list) or not 1<=len(g)<=size for g in selection):
            raise ValueError("分组应为路径数组的列表，不能有空组或超员")
        groups = [[str(Path(p).resolve()) for p in group] for group in selection]
        if sorted(p for group in groups for p in group)!=sorted(notes):
            raise ValueError("分组遗漏、重复或包含范围外的来源")
    elif explicit and len(notes)<=size:
        groups = [sorted(notes)]
    else:
        groups = candidates(notes, topic, synonyms, size)
    return stats, dict(topic=topic, inventory=sorted(notes),
                       groups=[make_group(group, notes) for group in groups])


def report(plan):
    lines = ["# 候选知识分组", "", "仅供评审。逐组核对原文、独有内容与冲突，无需合并的来源可单独保留。"]
    for group in plan["groups"]:
        lines.extend(["", f"## {group['id']} · {group['suggestion']}",
                      "共同线索：" + ("、".join(group["shared"]) or "无可靠词项"),
                      "风险：" + ("；".join(group["risks"]) or "未自动发现，仍需人工核实")])
        for source in group["sources"]:
            lines.extend(["","### "+source["path"]])
            for field, name in [("evidence", "重合候选"), ("distinct", "独有内容候选")]:
                item = source[field]
                lines.append(f"- {name} · L{item['line']} {item['heading']} · {item['excerpt']}")
    return "\n".join(lines)+"\n"

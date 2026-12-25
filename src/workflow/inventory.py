"""Read the two planners' CSV format, including quoted and multiline titles."""
import csv
import json
import sys

try:
    rows = csv.reader(sys.stdin, strict=True)
    header = next(rows, [])
    if header:
        header[0] = header[0].lstrip("\ufeff")
    if not header or header[0] != "id" or header.count("relative_path") != 1:
        raise ValueError("清单 CSV 首列须为 id，另需 relative_path")
    if header.count('id') != 1 or header.count('source_root') > 1:
        raise ValueError('清单 CSV 存在重复列')
    index = header.index("relative_path")
    entries = []
    root = header.index("source_root") if "source_root" in header else None
    paths = set()
    for row in rows:
        if not row:
            continue
        if len(row) != len(header) or not row[index].strip():
            raise ValueError(f"清单第 {rows.line_num} 行列数不匹配或路径为空")
        source = row[root] if root is not None else ""
        if (source, row[index]) in paths:
            raise ValueError(f"清单第 {rows.line_num} 行路径重复")
        paths.add((source, row[index]))
        entries.append(dict(id=row[0], path=row[index], root=source))
    print(json.dumps(entries))
except (csv.Error, ValueError) as exc:
    sys.exit(str(exc))

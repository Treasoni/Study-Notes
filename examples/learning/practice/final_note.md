# 为什么“心跳”检索不到“连接保活”？

先准备两篇很短的笔记。一篇讨论心跳间隔，另一篇描述连接保活。你知道这两个概念在当前语境下有关联，但检索器看到的首先是字符。想知道是哪一步漏掉了第二篇，可以先只改变检索词，保持文件、目录和检索程序都不变。

下面的实验在仓库根目录运行。它借助临时目录创建两篇测试笔记，使用项目的实际检索脚本，把返回的路径缩短成文件名。缓存也留在临时目录，退出后自动清理。先预测两次输出，再运行代码核对，尤其注意第二次查询是否仍然能找到第一篇。

第一次只给一个词，检索器需要找到“心跳”这个连续片段。第二次同时提供“心跳”和“保活”，查询允许其中一个词项命中。假设两篇各命中一个，两者的覆盖率都是一半。这样可以找回遗漏的候选，代价是要多读几段文字，确认它们是否真正相关。

## 运行实验

```python
import json
from pathlib import Path
import subprocess
import sys
import tempfile

script = Path("src/knowledge/index.py").resolve()
with tempfile.TemporaryDirectory() as tmp:
    vault = Path(tmp) / "notes"
    vault.mkdir()
    (vault / "a.md").write_text("# 心跳间隔\n\n定时发送探测包。", encoding="utf-8")
    (vault / "b.md").write_text("# 连接保活\n\n空闲时如何维持会话？", encoding="utf-8")
    for query in ("心跳", "心跳 保活"):
        result = subprocess.check_output(
            [sys.executable, "-B", script, "search", query, "--vault", vault,
             "--workspace", Path(tmp) / "workspace", "--json"],
            cwd=tmp, text=True,
        )
        print(query, sorted(Path(hit["path"]).name for hit in json.loads(result)["hits"]))
```

## 预期观察

```text
心跳 ['a.md']
心跳 保活 ['a.md', 'b.md']
```

如果换成自己的材料，先分开检索缩写和全称。记录只被第二个词找回的笔记，核对正文后再决定是否把两者加入个人分组同义词。

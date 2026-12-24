# Agent 调用规范

## Agent 列表

| Agent | 用途 | 前置依赖 |
|-------|------|----------|
| `outline-generator` | 生成学习笔记大纲 | `00_intent.md` + `02_deep_research.md` |
| `chapter-writer` | 逐章写作，每次一章 | `00_intent.md` + `02_deep_research.md` + `03_outline.md` |
| `note-assembler` | 组装章节成完整笔记 | `00_intent.md` 和章节，随性模式改用 `02_deep_research.md` |

## 状态与交接

主 Agent 读取运行状态，确认前置阶段并调用 `npm run workflow:state --` 启动当前阶段。向原生角色传入状态文件路径、工作区、输入文件、目标产物及本次范围。宿主不支持或未获准委派时，主 Agent 读取 `.ai/subagents/<name>.md` 正文，按同一职责在当前线程执行。

角色只写分配的产物，返回路径、检查结果及待确认事项。主 Agent 向用户展示结果，收到明确确认后记录章节清单并运行 confirm、complete。中断后从命名状态文件恢复，不从对话猜测阶段。随性模式按工作流跳过 P3、P4 时，组装直接使用研究资料。

在 P3 由主 Agent 根据大纲进行第二次查重，按 `.ai/guides/note-quality.md` 展示重合段落、建议和样稿。写作与组装时传入 `writing_sample.md`、确认的重点和复用选择。旧运行缺少样稿时沿用原意图和确认记录。

## 调用流程

```
research-collector → outline-generator → chapter-writer → note-assembler → note-beautifier
       ↓                    ↓                  ↓                 ↓
02_deep_research.md   03_outline.md    chapters/*.md    output/final_note.md
```

## 核心规则

1. **前置检查**：调用 agent 前必须确认依赖文件已就绪
2. **逐章确认**：chapter-writer 每次只写一章，写完后等用户确认再继续
3. **不跳步**：不可跳过前置阶段直接调用下游 agent
4. **大纲确认**：outline-generator 生成大纲后等待用户确认

## 错误处理

| 情况 | 处理 |
|------|------|
| 缺少前置文件 | 提示用户先完成上游阶段 |
| 大纲未确认 | 等待确认后再继续 |

## 关联技能

- `research-collector` — 提供 `02_deep_research.md`
- `note-beautifier` — 处理 `final_note.md` 发布到 Obsidian
- `workflow-orchestrator` — 编排完整流程

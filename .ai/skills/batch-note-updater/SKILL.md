---
name: batch-note-updater
description: 多篇既有学习笔记的批量更新编排。用于用户想一次更新一个目录、文件列表、Obsidian vault 子目录或多篇旧笔记，例如“批量更新笔记”“批量更新这些笔记”“多篇笔记过时了”“把一组笔记更新到新版本”“refresh multiple notes”。先生成更新清单和批量计划，按审阅模式核对后逐篇调用 note-updater 融合改写，避免全文重写和批量误覆盖。
codexcli:
  interface:
    display_name: "Batch Note Updater"
    short_description: "Update multiple notes with per-note patch plans"
    default_prompt: "Use $batch-note-updater to plan and update multiple existing notes safely."
---

# Batch Note Updater

请先读取 .ai/guides/obsidian/note-style.md。教程和概念稿采用入门优先，命令清单与速查表按参考类精简。验收时同时复核该文档的写作清单和本阶段交付要求。

含 `delivery_contract: 1` 的批量更新运行在 P2 逐稿核对 `delivery_plan.json`。P5 启动后按 `.ai/guides/obsidian/note-system.md` 按本次审阅模式取得各项写入授权，外部发布带 `--state`，核实回执和报告后再审阅 P5。

状态含 `review_contract: 1` 时，按 `.ai/guides/note-quality.md` 的逐篇核对约定，在 P2 同时交付 `batch_plan.json`，对照 CSV 逐项确认草稿路径和处置原因。逐篇更新后在 P4 日志核对全部结果。

草稿和发布遵循 `.ai/guides/obsidian/note-system.md`。所有写入先在工作区准备副本，逐份执行 `npm run note:check -- <草稿>`，先展示结果和差异并获得用户确认，再用 `npm run note:publish` 发布。自动模式集中列出每项目标、差异及覆盖操作，逐步模式另行确认覆盖。在 `03_batch_update_log.md` 逐行写 `- 草稿：updates/笔记ID/updated_note.md`，每个目录同时保存 `update_report.md`。全部跳过时记录“无待处理笔记”及原因。

为多篇旧笔记做批量更新编排。本技能不直接重写每篇笔记正文；它负责筛选、排序、共享资料收集、批次控制和汇总报告，单篇内容更新必须交给 `note-updater`。

## Boundary

- 不把整目录笔记全文一次性读入上下文。
- 不直接批量覆盖原文件，除非用户明确选择 `patch-in-place` 并确认批量计划。
- 每篇笔记必须有独立 stale map、更新计划和更新报告。
- 多篇笔记共享同一更新目标时，先建立共享资料包，再让单篇 `note-updater` 只读取相关片段。
- 如果用户只是想统一格式或导入旧库，改用 `legacy-note-importer`。
- 文件夹去重或减少篇数交 legacy-note-importer 的 consolidate 模式。仅要求整理结构时不执行时效更新。
- 如果用户只指定一篇笔记，改用 `note-updater`。

## Inputs

启动时确认或从用户消息中提取：

```yaml
source_path: "目录、单个文件，或文件列表"
source_scope: all | glob | selected | inventory
source_glob: "*.md"
update_goal: "更新原因，如 React 19、Python 3.14、补充最新案例"
destination_mode: patch-in-place | copy-updated | project-output-only
batch_size: 3
shared_research: auto | yes | no
moc_path: ""
stale_threshold: "可选，如 older-than:2025-01-01 或 contains:旧 API"
```

如果缺少 `source_path` 或 `update_goal`，先询问用户。未指定 `destination_mode` 时默认 `project-output-only`。

## Workflow

### Step 0: 创建批量更新项目

使用 `workflow-orchestrator` 的 `batch-note-update-flow` 创建项目目录和命名 workflow state file：

```text
${WORKSPACE_PATH:-./workspace}/{project_slug}/
```

写入 `00_batch_update_intent.md`：

```yaml
source_path:
source_scope:
source_glob:
update_goal:
destination_mode:
batch_size:
shared_research:
moc_path:
```

创建后读取 workflow state file，确认当前阶段是 `[P0]`。

### Step 1: 建立更新清单

只扫描轻量信息：frontmatter、标题、目录、更新时间、关键词命中、文件大小和路径。输出：

- `01_update_inventory.md`
- `update_inventory.csv`

CSV 字段：

```csv
id,relative_path,title,updated,status,reason,priority,size_bytes
```

`status` 可取：

- `candidate`：可能需要更新。
- `ready`：可进入更新计划。
- `needs-review`：范围不清、标题缺失、太大或结构异常。
- `skip`：不属于本次更新目标。

### Step 2: 生成批量更新计划并审阅

输出 `02_batch_update_plan.md`，不要开始改正文。计划必须包含：

- 本次更新目标和判断依据。
- 笔记分组：按主题、版本、依赖、目录或优先级。
- 每篇笔记动作：`update`、`flag-only`、`skip`、`needs-review`。
- 是否需要共享资料包。
- 第一批处理列表，默认不超过 `batch_size`。
- 目标输出模式和覆盖风险。

计划未通过本次模式的审阅前不能进入批量更新。

### Step 3: 共享资料收集（可选）

当多篇笔记使用同一更新目标，如同一框架版本、同一 API 变化时，创建：

- `shared_research/research_plan.md`
- `shared_research/source_bank.md`

资料规则：

- 只收集与 `update_goal` 相关的最小资料。
- 每条资料保留 URL、日期、适用笔记范围和 100-200 字摘要。
- 高时效或技术版本信息必须尽量使用官方文档或一手来源。
- 不保存网页全文。

如果每篇更新目标差异很大，跳过共享资料，让 `note-updater` 逐篇收集。

### Step 4: 按批次逐篇更新

每批开始前读取 workflow state file 和 `02_batch_update_plan.md`。对每篇 `update` 笔记调用 `note-updater`，传入：

```yaml
edit_mode: integrate
existing_note_path: "{源笔记路径}"
update_goal: "{本篇具体更新目标}"
destination_mode: "{patch-in-place | copy-updated | project-output-only}"
moc_path: "{可选}"
shared_source_bank: "shared_research/source_bank.md（如适用）"
```

每篇输出目录：

```text
updates/{note_id}/
├── original.md
├── stale_map.md
├── update_plan.md
├── updated_note.md
└── update_report.md
```

每批追加 `03_batch_update_log.md`：

```markdown
| 时间 | 批次 | 笔记 | 动作 | 输出 | 风险 |
| --- | --- | --- | --- | --- | --- |
```

### Step 5: 汇总与 MOC 同步

输出 `04_batch_update_report.md`：

- 更新总数、跳过数、失败数、需复核数。
- 每篇笔记的更新摘要和输出路径。
- 共享资料来源清单。
- 未处理风险和下一批建议。

如果提供 `moc_path`，调用 `moc-organizer` 更新索引项；不要把正文复制到 MOC。

## Status Rules

- 每阶段开始前读取 `${WORKFLOW_STATE_FILE}`。
- 使用 `npm run workflow:state -- "<状态文件>" start PN` 将当前阶段改为 `[PN] 🔲 进行中`。
- 按 .ai/guides/note-quality.md 集中确定目标与范围。自动模式逐项核查后 review，逐步模式用户确认后 confirm，再 complete。子任务只准备草稿，原地更新保留 original.md，P5 统一发布。
- 可选阶段不执行时，使用 `npm run workflow:state -- "<状态文件>" skip PN "原因"` 明确跳过。
- 批量更新中遇到覆盖冲突、来源不可信或更新目标不明确时，记录到异常记录并暂停该笔记。

## User-Facing Start

当用户说“批量更新多篇笔记”时，给出最短入口：

```text
给我 source_path 和 update_goal。
我会先生成更新清单和批量计划，不会直接改原文件；按选定模式审阅计划后逐篇更新。
```

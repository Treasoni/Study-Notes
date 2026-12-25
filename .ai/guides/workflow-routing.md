# Workflow Routing

Use this rule file to decide which named workflow to use and where to find active run state.

## Workflow Directory Layout

```text
.ai/workflows/{workflow-id}/workflow.md        # workflow definition
.ai/workflows/{workflow-id}/state-template.md # state file template
workspace/workflow-runs/*.workflow.md                   # active run state
```

## 固定入口优先

先取原始请求首个非空字段，按全角 `｜` 或半角 `|` 切分并去掉两端空白。首字段完整匹配下表时优先使用该入口，正文、引用、示例及开发讨论中的词不触发。缺少入口时沿用自然语言规则。

| 固定入口 | 怎么用 | 对应技能 |
| --- | --- | --- |
| `写笔记` | 从一个新主题开始学习 | `research-planner` |
| `整理笔记` | 按要求修改原笔记，文件夹去重时按阅读需求合并 | `note-updater` |
| `更新笔记` | 全面核查时效，局部替换过时内容并衔接上下文 | `note-updater` |
| `批量更新笔记` | 按同一目标更新多篇笔记或一个目录 | `batch-note-updater` |
| `整合笔记` | 按问题合并多篇笔记，保留原件 | `legacy-note-importer` |
| `导入笔记` | 接入和规范化旧笔记 | `legacy-note-importer` |
| `美化笔记` | 改善排版和 Obsidian 阅读体验 | `note-beautifier` |
| `整理目录` | 创建或更新 MOC 目录笔记 | `moc-organizer` |
| `继续笔记` | 按主题或运行编号恢复未完成的任务 | `workflow-orchestrator` |

写笔记走 learning-note-flow，批量更新笔记走 batch-note-update-flow，整合笔记和导入笔记分别走 legacy-note-import-flow 的 consolidate 和 normalize。明确要求迁移旧项目时选 migrate。继续笔记只恢复匹配的未完成运行，核对原 workflow_id、阶段及审阅模式，多个候选先澄清，找不到时报告，不新建。单篇整理、更新、美化和独立目录操作直接用表中技能，不创建命名运行。更新目标实际为多篇时转批量，整理多篇时区分逐篇整改和跨篇整合，意图不清一次问清。

`整理笔记` 指定文件夹并希望合并、去重、减少篇数或整合零散内容时，由 note-updater 转 Required 的 legacy-note-import-flow，使用 legacy-note-importer 的 consolidate 模式。按[文件夹整理](consolidation.md#整理文件夹并减少笔记数量)完成工作区审阅，再预览全库链接修复和库外归档。只要求逐篇整改时各自按单篇规则处理。独立的 `整合笔记` 默认保留原件。

## Available Workflows

<!-- workflow-routing:generated:start -->
| Workflow ID | Required | When To Use | Positive Triggers | Excludes | Definition | State File Pattern |
| --- | --- | --- | --- | --- | --- | --- |
| `batch-note-update-flow` | yes | 多篇既有笔记批量更新、逐篇融合修订 | 批量更新笔记；批量更新旧笔记；多篇笔记过时；更新一个目录的笔记；refresh multiple notes | 只更新单篇笔记；仅生成 MOC | `.ai/workflows/batch-note-update-flow/workflow.md` | `workspace/workflow-runs/update-{scope}.workflow.md` |
| `learning-note-flow` | yes | 新主题学习笔记生产、资料收集、逐章写作、Obsidian 发布 | 写笔记；开始写笔记；启动写笔记；创建学习笔记；想学；帮我整理；研究一下；了解一下；不知道从哪开始；research planning；explore topic | 仅回答一般知识问题；导入旧笔记；仅整理或更新既有笔记；仅生成 MOC | `.ai/workflows/learning-note-flow/workflow.md` | `workspace/workflow-runs/{topic}.workflow.md` |
| `legacy-note-import-flow` | yes | 旧笔记批量导入、盘点、旧项目迁移、知识整合、文件夹去重、规范化、可选更新 | 整合笔记；整理文件夹去重；合并相似笔记；减少笔记数量；导入笔记；迁移旧项目；旧版本项目迁移；批量规范化笔记；迁移笔记库；migrate notes；笔记整合；合并笔记；整合旧笔记；知识整合；consolidate notes；旧笔记导入；已有笔记；一堆笔记；批量整理；迁移到这个项目；按项目规范；import existing notes；normalize notes | 仅更新已有笔记内容；单篇或逐篇整改且不合并；仅生成 MOC；开发或测试迁移工具 | `.ai/workflows/legacy-note-import-flow/workflow.md` | `workspace/workflow-runs/import-{source}.workflow.md` |
<!-- workflow-routing:generated:end -->

## Routing Rules

- Before any action that changes project files, runs project commands, or calls external services, choose the matching `workflow_id` from the table.
- Match the user's original request against positive triggers and exclusions. A matching `Required: yes` workflow cannot use the ordinary execution path.
- If multiple workflows match, choose the more specific workflow; if the route remains ambiguous, ask the user before acting.
- If a matching run already exists under `workspace/workflow-runs/`, resume it instead of creating a duplicate.
- Completed run states follow the repository retention policy; use changelogs, release notes, or ADRs for durable history.
- If no run exists, create a named state file from the workflow's `state-template.md`.
- Name state files after the task or feature, not `todo.md`, unless the project has exactly one workflow.
- Every phase must read the active state file before acting.
- Phase state must be changed only through `npm run workflow:state --`.
- Each workflow directory must have a `routing.yaml`; it is the source of truth for the generated table above.
- After creating, changing, renaming, or deleting a workflow, run `npm run workflow:routing --`. Use `npm run workflow:routing -- --check` in pre-commit or CI.

## Active Runs

Read the named files under `${WORKSPACE_PATH:-./workspace}/workflow-runs/` directly.
Use the workflow_id and recovery fields even when created_from refers to an older template path.
Requests outside the routes above do not create note workflow state.

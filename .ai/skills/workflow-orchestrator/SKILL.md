---
name: workflow-orchestrator
description: 继续笔记时按主题或编号恢复未完成的运行。新任务使用工作流实例化器。由 planner 技能调用，接收 workflow_id、topic、project_slug 等参数，按 .ai/workflows/{workflow-id}/state-template.md 生成 workspace/workflow-runs/{run-id}.workflow.md。阶段推进使用 npm run workflow:state --。触发词：继续笔记。
---

# Workflow Orchestrator - 工作流实例化器

收到“继续笔记”时先按指定编号或主题查找未完成的命名运行，唯一匹配才恢复，核对归属、模式、阶段和前置产物。存在多个候选时一次列出供选择。无匹配时报告，不创建新运行。将当前阶段交给原技能继续。

新任务把“已选择的业务工作流”实例化成一次可恢复的运行状态文件。运行状态统一使用项目增强版 `npm run workflow:state --` 维护。

## 边界

| 组件 | 职责 |
| --- | --- |
| planner | 理解用户意图，选择 `workflow_id`，准备参数 |
| `.ai/guides/workflow-routing.md` | 汇总可用工作流和适用场景 |
| `workflow-orchestrator` | 根据 `workflow_id` 生成命名 workflow state file |
| `npm run workflow:state --` | 检查前置条件、用户确认和阶段流转 |

本技能不要重新定义状态机格式，不要手写阶段状态流转规则，不要把所有运行文件统一命名为 `todo.md`。

恢复时保留运行原有的版本和协议标记。大纲模式 P5 或 P6 阻塞时若已确认章节有改动，按 `.ai/guides/note-quality.md` 自动模式逐章执行 `recheck`，逐步模式逐章取得用户确认后执行 `reconfirm` 后仍须 `resume`。

## 输入

planner 传入结构化参数：

```yaml
required:
  workflow_id: "learning-note-flow"
  topic: "React Server Components"

recommended:
  project_slug: "react-server-components"
  run_id: "react-server-components"

optional:
  depth: "上手"
  level: "有了解"
  purpose: "实战"
  output_target: "project-output" # or obsidian
  vault_path: ""
  note_folder: ""
  moc_path: ""
```

兼容旧 planner 时，也接受 `workflow`，并映射为 `workflow_id`。

## 输出

生成一次运行状态文件：

```text
workspace/workflow-runs/{run_id}.workflow.md
```

同时返回：

- `workflow_id`
- workflow 定义文件路径
- state template 路径
- run state file 路径
- 下一步应执行的阶段

## 目录约定

用 `npm run --silent study:paths -- workspace` 获取以下 WORKSPACE_PATH 的有效值。脚本自动读取配置。不要在已初始化后改回仓库内工作区。

```text
.ai/workflows/{workflow-id}/workflow.md
.ai/workflows/{workflow-id}/state-template.md
.ai/guides/workflow-routing.md
workspace/workflow-runs/{run-id}.workflow.md
```

`workflow-orchestrator` 只使用 `.ai/workflows/{workflow-id}/state-template.md`。旧的 `templates/*-todo.md` 结构已经废弃，不再作为回退来源。

新模板固定 `workflow_version: 2`，不得为绕过校验改为 1。创建后主 Agent 在各阶段调用 `npm run workflow:check -- <运行文件>`，修复产物再展示。恢复旧运行时保留原始版本、路径和已有产物。状态文件固定在工作区的 workflow-runs 下，与项目产物目录同级。

## 实例化流程

1. 读取 `.ai/guides/workflow-routing.md`，确认 `workflow_id` 存在。
2. 定位 `.ai/workflows/{workflow-id}/workflow.md` 和 `state-template.md`。
3. 生成或接收 `run_id`。默认从 `project_slug` 或 `topic` 派生，只使用小写字母、数字和连字符。
4. 检查 `${WORKSPACE_PATH:-./workspace}/workflow-runs/{run_id}.workflow.md` 是否已存在。
5. 如果已存在，核对 workflow_id 和任务。匹配则返回路径并恢复当前阶段，冲突时先澄清，禁止覆盖。
6. 如果不存在，检查其他命名运行的 `project_slug`。同一项目继续使用原运行。新任务或修订另选空目录及新编号。
7. 调用下方创建脚本，由脚本渲染模板、创建项目目录和 `.workflow-owner.json` 归属记录。不要手工复制状态、删除归属记录或在已有产物的目录中重建运行。
8. 返回 run state file 路径，后续阶段必须通过 `npm run workflow:state --` 更新状态。

## 渲染规则

在仓库根目录调用项目创建脚本。主题使用单行原文，保留斜杠、引号和特殊字符。项目和运行标识只用字母、数字、下划线或连字符，使用路由约定的前缀。创建前核实项目目录归属，独立修订用新的项目和运行标识。脚本只创建新文件，发现同名运行时读取原状态并核对，禁止覆盖。

```bash
node src/workflow/create.mjs "<workflow_id>" "<topic>" "<project_slug>" "<run_id>"
```

需要覆盖个人偏好时在 run_id 后追加 `auto` 或 `manual`。不指定时创建脚本读取 preferences.review_mode，默认 auto。实际迁移在 P0 选 migrate 后强制 manual。审阅模式和工作流 mode 相互独立。

保存标准输出的命名状态路径，替换命令中的 `<状态文件>`。创建失败时停止，并核对已有运行。

## 可用工作流

以 `.ai/guides/workflow-routing.md` 为准。当前项目内的主要工作流：

| Workflow ID | Definition | State Template |
| --- | --- | --- |
| `learning-note-flow` | `.ai/workflows/learning-note-flow/workflow.md` | `.ai/workflows/learning-note-flow/state-template.md` |
| `legacy-note-import-flow` | `.ai/workflows/legacy-note-import-flow/workflow.md` | `.ai/workflows/legacy-note-import-flow/state-template.md` |
| `batch-note-update-flow` | `.ai/workflows/batch-note-update-flow/workflow.md` | `.ai/workflows/batch-note-update-flow/state-template.md` |

## 交接状态管理

主 Agent 按 .ai/guides/note-quality.md 推进。以下 confirm 示例仅限逐步模式下的实际确认。自动模式改用 `review P1 "候选已去重，方向覆盖核心问题"`，通过后 complete，继续下一阶段。

```bash
npm run workflow:state -- "<状态文件>" start P1
npm run workflow:state -- "<状态文件>" confirm P1 "用户确认探测结果"
npm run workflow:state -- "<状态文件>" complete P1
npm run workflow:state -- "<状态文件>" skip P3 "原因"
npm run workflow:state -- "<状态文件>" block P2 "原因"
npm run workflow:state -- "<状态文件>" resume P2 "阻塞已解除，已核实前置材料"
```

状态含 `review_contract: 1` 时，按 `.ai/guides/note-quality.md` 核对逐章变动、P6 审阅码或 workspace-only 选择，以及批量计划和结果。不可对历史运行手工添加标记或补造确认。

新版 blocked 只能恢复当前进行中的阶段。恢复不会批准当前产物。操作遇到写入冲突时停止，重新读取状态及项目产物，与当前负责人协调后再继续。

如果状态文件结构需要调整，更新项目的 `state-template.md` 和 `npm run workflow:state --`，验证现有运行仍能恢复。

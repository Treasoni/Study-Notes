---
name: research-planner
description: 启动或恢复新主题学习笔记，澄清学习目标，调用 workflow-orchestrator 建立运行。触发词：写笔记、开始写笔记、启动写笔记、创建学习笔记、想学、帮我整理、研究一下、了解一下、不知道从哪开始、research planning、explore topic。
codexcli:
  interface:
    display_name: "Research Planner"
    short_description: "Start or resume a learning note and plan the research"
    default_prompt: "Use $research-planner to start or resume a learning note about a new topic."
---

# Research Planner - 学习笔记需求澄清与引导

请先读取 .ai/guides/obsidian/note-style.md。教程和概念稿采用入门优先，命令清单与速查表按参考类精简。验收时同时复核该文档的写作清单和本阶段交付要求。

分析用户学习需求，引导明确学习目标和方向。

## 核心职责

1. **意图澄清**: 通过提问和探测，帮用户明确学习方向
2. **调用编排器**: 调用 workflow-orchestrator 生成项目结构和命名 workflow state file

## 触发条件

当用户提出以下类型的请求时，调用此技能:

- "我想学 XX"
- "帮我研究一下 XX"
- "不知道从哪开始学"
- "帮我整理 XX 相关的知识"
- 任何涉及学习新主题的请求

## 工作流程

### 先检查路由和已有运行

从 `npm run --silent study:paths` 读取工作区和 preferences，作为默认写作偏好。已提供的意图优先，vault 设置不代表授权。

1. 先读 `.ai/guides/workflow-routing.md`。导入和整合旧笔记交给 `legacy-note-importer`，单篇更新交给 `note-updater`，批量更新交给 `batch-note-updater`。一般知识问答无需新建笔记。
2. 确认命中 `learning-note-flow` 后读取 `.ai/workflows/learning-note-flow/workflow.md`。没有主题且未指定已有运行时，只询问学习主题，不创建文件或开始研究。
3. 优先使用用户指定的运行。否则按 `workflow-orchestrator` 的小写字母、数字与连字符规则派生 `run_id`，在 `${WORKSPACE_PATH:-./workspace}/workflow-runs/` 查找 `{run_id}.workflow.md` 和同主题已有运行。
4. 已有运行先核对 YAML 的 `workflow_id`、主题、当前阶段和前置状态，报告路径并从该阶段恢复。若标识冲突或存在多个候选，先澄清。不得覆盖运行或重写已完成的意图文件。
5. 只有新运行进入下列流程。保留已提供的深度、基础、目的、输出位置、`vault_path`、`note_folder` 和 `moc_path`，只集中询问影响方向的缺项。按本次指令、preferences.review_mode、默认 auto 确定审阅方式，记录写作模式和交付选择。

### Step 1: 分析用户需求

**收集关键信息**:

```yaml
必填信息:
  - 学习主题: 要学什么？

可选信息 (可结合已有信息和偏好判断):
  - 学习深度: 入门/上手/精通
  - 现有基础: 零基础/有了解/熟悉
  - 学习目的: 实战/概念/心得/对比
  - 时间限制: 期望多久完成
  - 输出位置: 项目 output / 用户指定 Obsidian vault
  - MOC 目录: 是否需要同步到某个 MOC 文件
```

**需求分类**:
- 本 planner 专用于 **learning-note-flow** 工作流
- 其他类型需求（项目类/阅读类/调研类）由对应的 planner 处理
- orchestrator 根据 planner 传入的 `workflow_id` 参数决定使用哪个 `.ai/workflows/{workflow-id}` 模板，无需在本 planner 内分类

---

### Step 2: 确定学习方向

本阶段只集中询问影响学习方向的缺项。下列探测方案写入研究计划，待 P0 审阅后由 `research-collector` 在 P1 执行。支持且获准委派时可并行探测，否则在当前线程依次执行。

- 主题、深度和目的已明确时，直接进入 Step 3。
- 已有主题但方向模糊时，先给出入门、实践、常见问题等方向供用户选择。在研究计划中列出 P1 可并行探测的 2–3 个角度。
- 只有宽泛兴趣时，把主题和学习方向选项合并为一次提问。

---

### Step 3: 调用 workflow-orchestrator

**调用方式**:

```yaml
调用 /workflow-orchestrator 传入:
  workflow_id: "learning-note-flow"    # 本 planner 专用于此工作流
  topic: "{用户学习主题}"
  project_slug: "{主题 slug}"
  run_id: "{主题 slug}"
  review_mode: "auto 或 manual"
  depth: "{学习深度}"
  level: "{用户基础}"
  purpose: "{学习目的}"
  output_target: "{project-output 或 obsidian}"
  vault_path: "{用户指定 vault 路径，可后续补}"
  note_folder: "{vault 内相对目录，可后续补}"
  moc_path: "{MOC 路径，可后续补}"
```

orchestrator 将根据 `workflow_id` 定位 `.ai/workflows/learning-note-flow/workflow.md` 和 `state-template.md`，生成 `${WORKSPACE_PATH:-./workspace}/workflow-runs/{run_id}.workflow.md`。

---

### Step 4: 生成意图文件

读取返回的状态文件。新运行通过 `npm run workflow:state -- "<状态文件>" start P0` 开始。若编排器返回了已有运行，依照其实际阶段恢复。

基于开头确定的方向，生成意图文件:

```bash
# 文件路径
${WORKSPACE_PATH:-./workspace}/${PROJECT_SLUG}/00_intent.md
```

**意图文件格式**:

```markdown
# {主题} - 意图文件

## 基本信息

- **主题**: {topic}
- **项目标识**: {project_slug}
- **创建时间**: {date}
- **当前阶段**: 阶段 0
- **输出目标**: {project-output/obsidian}
- **Vault 路径**: {vault_path 或 待指定}
- **笔记目录**: {note_folder 或 待指定}
- **MOC 路径**: {moc_path 或 待指定}

## 核心问题
{这次要解决的具体问题，逐项列出}

## 已有基础
{已掌握的知识与仍需解释的前置知识}

## 重点深度
{每个知识点标明深入、适中或简述，明确需要的示例、推导或操作}

## 排除内容
{不展开的内容，无则填无}

## 期望篇幅
{目标字数范围与写作偏好}

## 验收要求
{读完后能独立回答或完成的事项}

## 学习目标

### 笔记类型
{实战笔记/概念笔记/心得笔记/对比笔记}

### 学习深度
{入门/上手/精通}

### 用户基础
{零基础/有了解/熟悉}

## 研究计划

### 探索方向
1. {方向 1}
2. {方向 2}
3. {方向 3}

### 重点收集
- **核心概念**: {列出需要理解的核心概念}
- **实战代码**: {列出需要的代码示例}
- **常见坑**: {列出需要避免的问题}
- **工具链**: {列出相关工具和生态}

### 信源偏好
- 官方文档: {是/否}
- 技术博客: {是/否}
- 社区讨论: {是/否}
- 学术论文: {是/否}

## 备注

{其他需要注意的事项}
```

---

### Step 5: 输出结果

先结合当前问题和基础，给出可调整的重点、排除项与篇幅建议。核对可验证的学习目标。按 `.ai/guides/note-quality.md` 运行首次查重（`--stage intent`）。自动模式按既定目标新建或引用，在范围内记录复用理由，主 Agent 执行 review 和 complete 后立即交接 P1。逐步模式展示相关段落和意图，等用户选择后 confirm 和 complete。不得自行收集资料、写正文、发布或更新 MOC。

**返回信息**:

```markdown
## ✅ 意图澄清完成

### 项目信息
- 主题: {topic}
- 目录: ${WORKSPACE_PATH:-./workspace}/{project_slug}/
- 工作流: learning-note-flow

### 意图文件
已生成: `${WORKSPACE_PATH:-./workspace}/{project_slug}/00_intent.md`

### Workflow State
已生成: `${WORKSPACE_PATH:-./workspace}/workflow-runs/{run_id}.workflow.md`

### 后续步骤
1. 逐步模式请确认意图文件和研究计划，自动模式审阅后由 `/research-collector` 收集资料
2. 按照 workflow state file 执行各阶段任务
3. 逐步模式每阶段完成后需要用户确认
```

## 与其他技能的关系

本技能负责新主题启动、恢复检查和意图澄清，由 workflow-orchestrator 创建命名运行。完整编排流程见 `.ai/skills/workflow-orchestrator/SKILL.md`，阶段定义见 `.ai/workflows/learning-note-flow/workflow.md`。

核心链路：
```
research-planner → workflow-orchestrator → research-collector
→ outline-generator → chapter-writer → note-assembler → note-beautifier
```

## 调用示例

### 示例 1: 明确需求

```markdown
用户：我想学习 React Server Components，帮我整理一下

助手：
1. 分析用户需求
   - 学习主题: React Server Components
   - 学习深度: 待确认
   - 学习目的: 学习笔记

2. 调用 workflow-orchestrator
   - 选择 learning-note-flow 工作流
   - 生成 ./workspace/workflow-runs/react-server-components.workflow.md

3. 生成意图文件
   - ./workspace/react-server-components/00_intent.md

4. 返回后续步骤
```

### 示例 2: 模糊需求

```markdown
用户：我想学 React，不知道从哪开始

助手：
1. 分析用户需求
   - 学习主题: React
   - 学习深度: 不明确
   - 学习目的: 不明确

2. 确定学习方向
   - 计划在 P1 探测不同方向
   - 展示方向菜单:
     A. React 基础入门
     B. React 状态管理
     C. React 性能优化
     D. React 项目实战

3. 等待用户选择后，继续执行 Step 3-5
```

## 注意事项

1. **必须调用 workflow-orchestrator**: 不要手动创建 workflow state file
2. **保持意图文件简洁**: 只记录关键信息，不要过度详细
3. **等待用户确认**: 仅在逐步模式或出现关键阻塞时等待
4. **支持中断恢复**: 如果用户中途退出，下次可以继续

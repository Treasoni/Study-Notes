# 学习笔记工作流

遵循 `.ai/guides/note-quality.md` 的审阅方式。新运行默认 auto，开头集中明确目标和范围，随后逐项自检、review、complete，连续推进。manual、迁移及无 review_mode 的旧运行逐阶段等待用户确认后 confirm、complete。外发或覆盖须取得实际授权，自动模式集中展示差异。

## 工作流描述

完整的学习笔记生产流程，从意图澄清到 Obsidian 发布和 MOC 整理。适用于系统学习某个技术、概念或工具。

## 阶段定义

### 阶段 0: 意图澄清
- **负责技能**: /research-planner
- **前置条件**: 无
- **检查项**:
  - [ ] 用户输入已分析
  - [ ] 核心问题、已有基础、重点深度、排除内容、期望篇幅与验收要求已确认，首次查重保存到 `overlap_intent.md`
  - [ ] 笔记类型已确定（实战/概念/心得/对比）
  - [ ] 学习深度已确定（入门/上手/精通）
  - [ ] 用户基础已确定（零基础/有了解/熟悉）
  - [ ] 输出位置策略已确定（项目 output / 用户指定 Obsidian vault）
  - [ ] 如发布到 Obsidian，已记录 vault_path、note_folder、moc_path（可后续补）
  - [ ] 意图文件已生成：`./00_intent.md`
- **输出文件**: `00_intent.md`、`overlap_intent.md`
- **状态**: [P0] ⬜ 未开始

### 阶段 1: 探测式收集
- **负责技能**: /research-collector
- **前置条件**: 阶段 0 完成
- **检查项**:
  - [ ] 按用户目标选取探测方向，获准委派时可并行，否则由当前 Agent 执行
  - [ ] 探测结果已汇总
  - [ ] 方向菜单已生成，逐步模式已展示
  - [ ] 学习方向已选定并说明理由
  - [ ] 探测结果已保存：`./01_explore_result.md`
- **输出文件**: `01_explore_result.md`
- **状态**: [P1] ⬜ 未开始

### 阶段 2: 深度收集
- **负责技能**: /research-collector
- **前置条件**: 阶段 1 完成
- **检查项**:
  - [ ] 已根据用户选择的方向启动深度收集
  - [ ] 对照核心问题和学习基础筛选资料，按需保留推导、案例和常见误区
  - [ ] 每个重点有对应来源和锚点，标明证据缺口与冲突
  - [ ] 随性模式须复核 `overlap_outline.md` 和 `writing_sample.md` 并确认后才能完成 P2
  - [ ] 素材质量已确认（官方文档数、教程数、深度文章数）
  - [ ] 深度素材已保存：`./02_deep_research.md`
- **输出文件**: `02_deep_research.md`
- **状态**: [P2] ⬜ 未开始

### 阶段 3: 大纲生成
- **负责技能**: outline-generator agent
- **前置条件**: 阶段 2 完成
- **检查项**:
  - [ ] 已读取意图文件和深度素材
  - [ ] 已根据笔记类型选择大纲结构
  - [ ] 大纲已生成（≤3级层级）
  - [ ] 每章已标注：篇幅、素材引用、代码示例
  - [ ] 大纲、`overlap_outline.md`、300–500 字 `writing_sample.md` 已按模式审阅
  - [ ] 大纲已保存：`./03_outline.md`
- **输出文件**: `03_outline.md`、`overlap_outline.md`、`writing_sample.md`
- **状态**: [P3] ⬜ 未开始

### 阶段 4: 逐章写作
- **负责技能**: chapter-writer agent
- **前置条件**: 阶段 3 完成
- **检查项**:
  - [ ] 按大纲逐章核对连贯性、样稿深度和证据，自动记录到 `chapters/reviewed.md`，逐步模式由用户批准后记入 `chapters/confirmed.md`
- **输出文件**: `chapters/{N}_{章节名}.md`
- **状态**: [P4] ⬜ 未开始

### 阶段 5: 收尾组装
- **负责技能**: note-assembler agent
- **前置条件**: 阶段 4 完成，或随性模式已显式跳过 P3 和 P4
- **检查项**:
  - [ ] 已核对章节清单或随性模式的资料与样稿
  - [ ] 组装方式已确认（A: 按顺序拼接 / B: 重新排序 / C: 保持零散）
  - [ ] 按需添加过渡语
  - [ ] 按需生成目录
  - [ ] 标题层级已统一
  - [ ] 引用已检查
  - [ ] 完整笔记已保存：`./output/final_note.md`
  - [ ] 新模板单独生成 `output/learning_review.md`。按目标选择自测、可执行实验或知识关联，核对重点和缺口后复用 P5 确认。
- **输出文件**: `output/final_note.md`
- **状态**: [P5] ⬜ 未开始

### 阶段 6: Obsidian 美化与发布
- **负责技能**: /note-beautifier
- **前置条件**: 阶段 5 完成
- **检查项**:
  - [ ] 已读取 Obsidian 输出规则
  - [ ] 最终保存位置已确定（vault_path + note_folder，或仅项目 output）
  - [ ] frontmatter、标签、Callout、双链已按 Obsidian 规则处理
  - [ ] 工作区草稿已通过 note:check。按 `.ai/guides/obsidian/note-system.md` 确认审阅码并用 `--state` 发布、核对回执，或记录 `workspace-only`
- **输出文件**: 用户指定的 Obsidian 笔记路径，或 `output/final_note.md`
- **状态**: [P6] ⬜ 未开始

### 阶段 7: MOC 同步
- **负责技能**: /moc-organizer
- **前置条件**: 阶段 6 完成，且用户提供或确认 MOC 路径
- **检查项**:
  - [ ] 已定位 MOC 并在工作区准备 `output/moc_draft.md`，新交付协议按发布规范带 `--state` 和 `--moc` 确认写入，核验独立回执
  - [ ] 新笔记双链已加入 MOC
  - [ ] 已去重并更新摘要/标签
  - [ ] MOC 只保留索引，不复制正文，核对结果写入 `output/moc-report.md`
- **输出文件**: 用户指定的 MOC 文件
- **状态**: [P7] ⬜ 未开始

## 目录结构

```
${WORKSPACE_PATH:-./workspace}/${PROJECT_SLUG}/
├── 00_intent.md              # 意图文件（阶段 0）
├── 01_explore_result.md      # 探测结果（阶段 1）
├── 02_deep_research.md       # 深度素材（阶段 2）
├── 03_outline.md             # 大纲文件（阶段 3）
├── overlap_intent.md         # 首次查重
├── overlap_outline.md        # 写作前查重
├── writing_sample.md         # 获批样稿
├── chapters/                 # 章节目录（阶段 4）
│   ├── 01_xxx.md
│   ├── 02_xxx.md
│   └── ...
└── output/                   # 项目内暂存产物（阶段 5-6）
    ├── final_note.md
    └── final_note.{format}
```

## 状态流转

状态通过 `[PN]` 阶段标记和 YAML frontmatter 共同记录。每次阶段切换都调用 `npm run workflow:state --`，避免各 skill 手写 `sed` 导致状态漂移：

```
[PN] ⬜ 未开始  →  [PN] 🔲 进行中  →  [PN] ✅ 已完成
                  └── [PN] ⏭️ 跳过
```

每个阶段的状态行由唯一的 `[P0]`～`[P7]` 前缀标识。状态脚本会同时更新阶段行、`current_phase`、`current_status`、`last_updated`、`blocked_reason` 和确认记录。阶段只有在对应模式审阅通过后才能完成；跳过阶段必须先启动并记录原因。下例为逐步模式，自动模式把 confirm 替换为 review，说明实际核查依据。
```bash
npm run workflow:state -- "<状态文件>" start P2
npm run workflow:state -- "<状态文件>" mode P2 freeform "用户选择随性模式"
npm run workflow:state -- "<状态文件>" confirm P2 "用户确认资料、查重、样稿与随性模式"
npm run workflow:state -- "<状态文件>" complete P2
npm run workflow:state -- "<状态文件>" start P3
npm run workflow:state -- "<状态文件>" skip P3 "随性模式不生成大纲"
```

## 执行模式

工作流支持两种执行模式，在**阶段 2（深度收集）完成前**选择分支：

### 大纲模式（默认）
适用场景：需要结构化笔记输出的场景。流程：
```
阶段 0-2（资料收集）→ 阶段 3（生成大纲）→ 按模式审阅大纲
→ 阶段 4（逐章写作）→ 阶段 5（组装）→ 阶段 6（Obsidian 美化发布）→ 阶段 7（MOC 同步）
```

**触发规则**：阶段 3 正常执行完毕后，workflow state file 中阶段 3 状态标记为 ✅，阶段 4 开始执行。

### 随性模式（跳过阶段 3-4）
适用场景：快速笔记、心得、或用户明确表示"不需要大纲"。

**触发规则**：
1. 根据开头决定或在逐步模式阶段 2 选择"跳过，直接出笔记"。
2. 调用状态脚本将运行模式持久化为 `freeform`，按模式审阅并完成阶段 2。以下为逐步模式示例。
   ```bash
   npm run workflow:state -- "<状态文件>" mode P2 freeform "用户选择随性模式"
   npm run workflow:state -- "<状态文件>" confirm P2 "用户确认资料、查重、样稿与直接组装"
   npm run workflow:state -- "<状态文件>" complete P2
   ```
3. 依次启动并跳过阶段 3 和阶段 4；脚本会把选择写入方向调整记录和跳过记录：
   ```bash
   npm run workflow:state -- "<状态文件>" start P3
   npm run workflow:state -- "<状态文件>" skip P3 "随性模式不生成大纲"
   npm run workflow:state -- "<状态文件>" start P4
   npm run workflow:state -- "<状态文件>" skip P4 "随性模式不逐章写作"
   ```
4. 直接跳入阶段 5（使用自由组装模式 C：保持零散片段）。

**逐步模式未指定写法时**：阶段 2 进行中，`research-collector` 询问用户："是进入大纲模式（逐章写），还是随性模式（直接出笔记）？"

### 新版产物与确认

遵循 `.ai/guides/note-quality.md`。大纲写明 `> 章节数：2` 等实际数值。主 Agent 按模式维护章节清单，角色不改运行状态。随性模式以 P2 已批准的研究重点做第二次查重和样稿，不要求生成大纲或章节。

## 阶段完成检查点

逐步模式每阶段结束都必须让用户确认后才进入下一阶段:

| 阶段 | 检查点内容 |
|------|-----------|
| 0 → 1 | 用户确认意图文件和研究计划 |
| 1 → 2 | 用户选择研究方向 |
| 2 → 3 | 用户确认资料与模式，随性模式同时确认查重和样稿 |
| 3 → 4 | 按模式审阅大纲、查重与样稿（大纲模式） |
| 4 → 5 | 所有章节写作完成 |
| 5 → 6 | 用户确认组装结果和 Obsidian 输出位置 |
| 6 → 7 | 用户确认是否同步 MOC |

## 错误处理

| 情况 | 处理方式 |
|------|---------|
| 缺少意图文件 | 重新调用 `/research-planner` |
| 缺少素材文件 | 重新调用 `/research-collector` |
| 缺少大纲文件 | 重新调用 `outline-generator` |
| 缺少章节文件 | 重新调用 `chapter-writer` |
| 缺少输出位置 | 保存到项目 `output/`，按工作区交付完成 |
| 旧笔记过时 | 调用 `note-updater`，不要重跑完整新笔记流程 |

## 技能依赖关系

```
research-planner (阶段 0)
    │
    ▼
research-collector (阶段 1-2)
    │
    ▼
outline-generator (阶段 3)
    │
    ▼
chapter-writer (阶段 4)
    │
    ▼
note-assembler (阶段 5)
    │
    ▼
note-beautifier (阶段 6: Obsidian)
    │
    ▼
moc-organizer (阶段 7)
```

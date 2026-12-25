---
workflow_id: learning-note-flow
workflow_name: 学习笔记工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "github-actions"
task: "GitHub Actions"
created_from: ".ai/workflows/learning-note-flow/state-template.md"
topic: "GitHub Actions"
project_slug: "github-actions"
created_at: "2026-12-25"
last_updated: "2026-12-25"
current_phase: done
current_status: complete
mode: outline
learning_review: true
review_mode: auto
auto_reviewed_phases: "P0,P1,P2,P3,P4,P5,P6"
confirmed_phases: ""
skippable_phases: "P7"
mode_dependent_skips: "P3,P4"
allowed_modes: "outline,freeform"
mode_change_phase: "P2"
blocked_reason: ""
reviewed_snapshot: "b425bed6774a937613c2dd16cad8edb99ec0b5b9678451408c745edbbc16fa00"
approved_sample: "90a4f78ba4fec0c17163de4ef838d80ec19c488e4896f670911594ea1539fd3b"
approved_outline: "99fe3843054da81f2303d6aa5568d1c5877a82f603d8ebe774124f2bc4916e44"
approved_chapters: "{\"01_GitHub Actions 是什么，它和 GitHub 平台什么关系.md\":\"578b9ecec5bf9507de455a1c34c04b4b721af4de1243a9fe6475e1f60b2493c9\",\"02_它能干什么，六类典型用途与具体例子.md\":\"cd6366520c7186c91f79ae9662db4d07f0ac76df3094ac30a287bb20173e6243\",\"03_七个核心概念如何配合，把一次运行串起来.md\":\"62e317c9096d4bbab0c57ea776634adfcc66ec8d5bcfbc46b16e6fcb2c937779\",\"04_一个最小 workflow 文件，逐段读懂官方示例.md\":\"ce7209181495900ca4041079379cdb5103b3597b6ac712bd167b4e2330a44a1c\",\"05_免费额度、硬限制与常见误区，什么情况不适合用.md\":\"5f5c2da7f58b082caeece4627ac77df0317a352fea0b161e47a3a9f1b8048252\"}"
approved_publication: "workspace-only"
published_draft: "84522feea16ca7259715b960f5ada508f9c56c4f7cb336942847674191b444e9"
---

# 学习笔记工作流 - 执行检查清单

> 工作流：learning-note-flow
> 主题：GitHub Actions
> 运行标识：github-actions
> 项目标识：github-actions
> 创建时间：2026-12-25
> 当前阶段：完成
> 状态图例：⬜ 未开始 | 🔲 进行中 | ✅ 已完成 | ⏭️ 跳过

---

遵循 `.ai/guides/note-quality.md` 的审阅方式。新运行默认 auto，开头集中明确目标和范围，随后逐项自检、review、complete，连续推进。manual、迁移及无 review_mode 的旧运行逐阶段等待用户确认后 confirm、complete。外发或覆盖须取得实际授权，自动模式集中展示差异。

## 阶段 0：意图澄清
- [ ] 用户输入已分析
- [ ] 核心问题、已有基础、重点深度、排除内容、期望篇幅与验收要求已确认，首次查重保存到 `overlap_intent.md`
- [ ] 笔记类型已确定（实战/概念/心得/对比）
- [ ] 学习深度已确定（入门/上手/精通）
- [ ] 用户基础已确定（零基础/有了解/熟悉）
- [ ] 输出位置策略已确定（项目 output / 用户指定 Obsidian vault）
- [ ] 如发布到 Obsidian，vault_path、note_folder、moc_path 已确认或标记待补
- [ ] 意图文件已生成：`./00_intent.md`

> [P0] ✅ 已完成

---

## 阶段 1：探测式收集
- [ ] 按用户目标选取探测方向，获准委派时可并行，否则由当前 Agent 执行
- [ ] 探测结果已汇总
- [ ] 方向菜单已生成，逐步模式已展示
- [ ] 学习方向已选定并说明理由
- [ ] 探测结果已保存：`./01_explore_result.md`

> [P1] ✅ 已完成

---

## 阶段 2：深度收集
- [ ] 已根据用户选择的方向启动深度收集
- [ ] 对照核心问题和学习基础筛选资料，按需保留推导、案例和常见误区
- [ ] 每个重点有对应来源和锚点，标明证据缺口与冲突
- [ ] 随性模式须复核 `overlap_outline.md` 和 `writing_sample.md` 并确认后才能完成 P2
- [ ] 素材质量已确认（官方文档数、教程数、深度文章数）
- [ ] 深度素材已保存：`./02_deep_research.md`

> [P2] ✅ 已完成

---

## 阶段 3：大纲生成（大纲模式）
- [ ] 已读取意图文件和深度素材
- [ ] 已根据笔记类型选择大纲结构
- [ ] 大纲已生成（≤3级层级）
- [ ] 每章已标注：篇幅、素材引用、代码示例
- [ ] 大纲、`overlap_outline.md`、300–500 字 `writing_sample.md` 已按模式审阅
- [ ] 大纲已保存：`./03_outline.md`

> [P3] ✅ 已完成

---

## 阶段 4：逐章写作
- [ ] 按大纲逐章核对连贯性、样稿深度和证据，自动记录到 `chapters/reviewed.md`，逐步模式由用户批准后记入 `chapters/confirmed.md`

**进度**：见本模式的章节清单，总数来自已确认的大纲。

> [P4] ✅ 已完成

---

## 阶段 5：收尾组装
- [ ] 已核对章节清单或随性模式的资料与样稿
- [ ] 组装方式已确认（A: 按顺序拼接 / B: 重新排序 / C: 保持零散）
- [ ] 按需添加过渡语
- [ ] 按需生成目录
- [ ] 标题层级已统一
- [ ] 引用已检查
- [ ] 完整笔记已保存：`./output/final_note.md`

- [ ] 单独保存 `output/learning_review.md` 并请用户核对核心问题与知识缺口

> [P5] ✅ 已完成

---

## 阶段 6：Obsidian 美化与发布
- [ ] 已读取 Obsidian 输出规则
- [ ] 最终保存位置已确定（vault_path + note_folder，或仅项目 output）
- [ ] frontmatter、标签、Callout、双链已按 Obsidian 规则处理
- [ ] 工作区草稿已通过 note:check。按 `.ai/guides/obsidian/note-system.md` 确认审阅码并用 `--state` 发布、核对回执，或记录 `workspace-only`

> [P6] ✅ 已完成

---

## 阶段 7：MOC 同步
- [ ] 已定位 MOC 并在工作区准备 `output/moc_draft.md`，新交付协议按发布规范带 `--state` 和 `--moc` 确认写入，核验独立回执
- [ ] 新笔记双链已加入 MOC
- [ ] 已去重并更新摘要/标签
- [ ] MOC 只保留索引，不复制正文，核对结果写入 `output/moc-report.md`

> [P7] ⏭️ 跳过

---

## 自动审阅记录

| 阶段 | 复核依据 | 时间 |
|------|----------|------|
| P6 | 工作区交付：final_note.md 已加 frontmatter 与标签，统一 summary/tip/warning Callout，目录改为本页锚点双链，note:check 0 错误 0 警告，未指定发布位置不写入 vault (workspace-only) | 2026-12-25 20:42 |
| P5 | 成稿按大纲顺序保留五章正文并合并参考来源，全文4709汉字在4000-6000内；learning_review含核心问题回顾、知识缺口与四条验收映射，字数经脚本复核，PR页面检查说法已按来源修正 | 2026-12-25 20:42 |
| P4 | 5章按大纲顺序写完并逐章回源复核，reviewed.md 登记齐全，标题与大纲逐字一致，数字标注检索日，workflow:check P4 通过 | 2026-12-25 20:38 |
| P3 | 已核对5章覆盖5个核心问题、篇幅5550在区间内、素材ID可回查、样稿382字符合入门风格，二次查重维持CREATE | 2026-12-25 20:30 |
| P2 | 已核对5个核心问题均有官方锚点与来源ID，数字标注检索日期，缺口与推断单独标明，模式选定大纲 | 2026-12-25 20:28 |
| P1 | 候选来源覆盖三个视角，官方 T1 为主，方向按 P0 选定概念+用途并用边界补充 | 2026-12-25 20:27 |
| P0 | 已明确概念笔记/入门/零基础/工作区成稿，核心问题、排除项、篇幅与验收齐全，首次查重记录 CREATE | 2026-12-25 20:27 |

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
| | | |

---

## 跳过记录

| 阶段 | 确认内容 | 原因 | 时间 |
|------|----------|------|------|
| P7 | 按自动模式跳过 | 用户未要求同步 MOC，且未指定 Obsidian 发布位置；本次仅交付工作区成稿 | 2026-12-25 20:42 |
| | | | |

---

## 异常记录

| 时间 | 阶段 | 问题描述 | 处理方式 |
|------|------|---------|---------|
| 2026-12-25 20:42 | P7 | 跳过阶段：用户未要求同步 MOC，且未指定 Obsidian 发布位置；本次仅交付工作区成稿 | 继续推进到下一未完成阶段 |
| | | | |

---

## 方向调整记录

| 时间 | 原方向 | 新方向 | 是否需要补充收集 |
|------|--------|--------|-----------------|
| | | | |

---

## 最终产出

- **笔记类型**：
- **总字数**：
- **章节数**：
- **输出格式**：
- **文件路径**：
- **Obsidian Vault**：
- **MOC 路径**：

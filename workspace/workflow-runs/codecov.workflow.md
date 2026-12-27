---
workflow_id: learning-note-flow
workflow_name: 学习笔记工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "codecov"
task: "Codecov 是什么、有什么用、什么时候用"
created_from: ".ai/workflows/learning-note-flow/state-template.md"
topic: "Codecov 是什么、有什么用、什么时候用"
project_slug: "codecov"
created_at: "2026-12-27"
last_updated: "2026-12-27"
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
reviewed_snapshot: "938dc5f6d9effb4c00e354abaf90a82c55524dd4f563ea0d58925966f31d926f"
approved_sample: "59a4146ed258ab3bc62d3568c1ea8765bb3f1e788480569dee08f7622caf8157"
approved_outline: "2616042a5a02dfadee12a057f4c78b0147e89976c389b32a96e5ec64c63f916d"
approved_chapters: "{\"01_Codecov 是干嘛的——给覆盖率报告安一个展示台.md\":\"6538c65b705c3759bee6cbc1f8eb07924cb3cbdc40dd057cae57ac1a089de0e8\",\"02_Codecov 有什么用——四个看得见的价值.md\":\"1428de5493eb5fabc39eb02471da61bd81dc3d27075e5e98a789496e58f47ef4\",\"03_怎么把 Codecov 接进项目——最小流程与可照抄的配置（新手可跳过）.md\":\"31230458c545712f15acf10e78051192e836e4751665218cec57f3cef8ad4bbf\",\"04_什么时候用、什么时候不用——场景清单、成本与常见坑.md\":\"f8f66165b99786e2fc73327dddff8fbd6fae8dfc58f1f8410bda1f93813c4734\"}"
approved_publication: "workspace-only"
published_draft: "bc67eb5ab8b3499284cb78353b1da7ba4b02e3d5fe817ac8c0b064d673f0c7d8"
---

# 学习笔记工作流 - 执行检查清单

> 工作流：learning-note-flow
> 主题：Codecov 是什么、有什么用、什么时候用
> 运行标识：codecov
> 项目标识：codecov
> 创建时间：2026-12-27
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
| P6 | 工作区交付：final_note.md 已加 frontmatter 与标签，补 [!summary] 一句话看懂、[!warning] 价格有时效，沿用 [!tip] 大白话，目录为本页锚点双链；note:check 0 错误 0 警告（仅静态检查，未做真实渲染）；用户未指定 vault 位置，不写入 vault (workspace-only) (workspace-only) | 2026-12-27 19:25 |
| P5 | auto：已按 reviewed.md 顺序 A 拼接 4 章；主标题+导语+目录；章节标题降为 H2、小节 H3，代码块内 # 注释未受影响；脚注 cN-Sx 无重复定义、无缺失；正文 2835 汉字（全文 3025 汉字），落在 2000–3000 字；output/learning_review.md 含核心问题回顾、验收要求覆盖、知识缺口、理解自测、实战验证、知识关联；正文内容未改写 | 2026-12-27 19:24 |
| P4 | auto：4 章全部完成并写入 reviewed.md；字数与大纲预算基本一致（ch1 645/ch2 824/ch3 598/ch4 ~715 中文字符）；脚注均为 cN-Sx 前缀且引用与定义一一对应；来源与 02_deep_research.md 一致；代码示例含文件路径注释与预期结果；概念边界、套餐数值、常见坑均覆盖 | 2026-12-27 19:23 |
| P3 | 已核对大纲覆盖用户三问并符合 2000–3000 字与四章预算；样稿 351 个非空白字符，含类比与 PR 评论数字示例；二次查重无同主题成稿，保持 CREATE | 2026-12-27 19:21 |
| P2 | 已核对三问均有来源锚点，官方文档为主，冲突与缺口已记录；auto 默认保持大纲模式 | 2026-12-27 19:21 |
| P1 | 已核对三个视角候选来源、覆盖缺口与自动选定的方向，候选去重且证据来自官方文档 | 2026-12-27 19:19 |
| P0 | 已核对用户三个核心问题、入门定位与可验证验收要求，首次查重已记录 CREATE 新建依据 | 2026-12-27 19:18 |

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
| | | |

---

## 跳过记录

| 阶段 | 确认内容 | 原因 | 时间 |
|------|----------|------|------|
| P7 | 按自动模式跳过 | 用户未指定 MOC 路径，且为工作区交付，无需同步 MOC | 2026-12-27 19:25 |
| | | | |

---

## 异常记录

| 时间 | 阶段 | 问题描述 | 处理方式 |
|------|------|---------|---------|
| 2026-12-27 19:25 | P7 | 跳过阶段：用户未指定 MOC 路径，且为工作区交付，无需同步 MOC | 继续推进到下一未完成阶段 |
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

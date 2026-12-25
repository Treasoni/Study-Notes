---
workflow_id: learning-note-flow
workflow_name: 学习笔记工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "personal-blog-astro"
task: "从零搭建个人博客：Astro、Fuwari 与腾讯云部署"
created_from: ".ai/workflows/learning-note-flow/state-template.md"
topic: "从零搭建个人博客：Astro、Fuwari 与腾讯云部署"
project_slug: "personal-blog-astro"
created_at: "2026-12-24"
last_updated: "2026-12-24"
current_phase: P7
current_status: ready
mode: freeform
learning_review: true
confirmed_phases: "P0,P1,P2,P5,P6"
skippable_phases: "P7"
mode_dependent_skips: "P3,P4"
allowed_modes: "outline,freeform"
mode_change_phase: "P2"
blocked_reason: ""
confirmed_snapshot: "57d11d1f0f451687dafafaa1b0e74f761938f67c6efe2b57c75be4040948a643"
approved_sample: "966c6bd2859e1b0c5d9e48d677b90dc66dcf5e9aac715c719543e43b16877945"
approved_publication: "48c60e5e96c10c69fa4bac8ef2c8237c60ce4abff1e2ce7408fbf1fa067c7ee6"
published_draft: "bddbf58ab147cb45b67dc45a612bbef6e8356aa87faf7abc6cd0794ab4f26035"
---

# 学习笔记工作流 - 执行检查清单

> 工作流：learning-note-flow
> 主题：从零搭建个人博客：Astro、Fuwari 与腾讯云部署
> 运行标识：personal-blog-astro
> 项目标识：personal-blog-astro
> 创建时间：2026-12-24
> 当前阶段：阶段 7
> 状态图例：⬜ 未开始 | 🔲 进行中 | ✅ 已完成 | ⏭️ 跳过

---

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
- [ ] 方向菜单已展示给用户
- [ ] 用户已选择学习方向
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
- [ ] 大纲、`overlap_outline.md`、300–500 字 `writing_sample.md` 已展示并确认
- [ ] 大纲已保存：`./03_outline.md`

> [P3] ⏭️ 跳过

---

## 阶段 4：逐章写作
- [ ] `chapters/confirmed.md` 按大纲顺序逐章记录用户批准的文件名

**进度**：见 `chapters/confirmed.md`，总数来自已确认的大纲。

> [P4] ⏭️ 跳过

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
- [ ] 用户已确认最终保存位置（vault_path + note_folder，或仅项目 output）
- [ ] frontmatter、标签、Callout、双链已按 Obsidian 规则处理
- [ ] 工作区草稿已通过 note:check。按 `.ai/guides/obsidian/note-system.md` 确认审阅码并用 `--state` 发布、核对回执，或明确确认 `workspace-only`

> [P6] ✅ 已完成

---

## 阶段 7：MOC 同步
- [ ] 已定位 MOC 并在工作区准备 `output/moc_draft.md`，新交付协议按发布规范带 `--state` 和 `--moc` 确认写入，核验独立回执
- [ ] 新笔记双链已加入 MOC
- [ ] 已去重并更新摘要/标签
- [ ] MOC 只保留索引，不复制正文，核对结果写入 `output/moc-report.md`

> [P7] ⬜ 未开始

---

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
| P6 | 用户确认发布预览中的草稿和已选正式目录；新建，不覆盖。 (48c60e5e96c10c69fa4bac8ef2c8237c60ce4abff1e2ce7408fbf1fa067c7ee6) | 2026-12-24 20:41 |
| P5 | 用户选择归入 Obsidian 正式目录，并回复「可以」同意将成稿送审至网络与部署/从零部署个人博客到腾讯云.md。 | 2026-12-24 20:38 |
| P2 | 用户回复「确认」，接受部署路线 A 的资料、二次查重后新建、样稿及直接出手册模式。 | 2026-12-24 20:33 |
| P1 | 用户选择 A：首次上线全流程，含本地构建、上传、Caddy、域名 HTTPS、验证与回滚。 | 2026-12-24 20:27 |
| P0 | 用户回复「按通用 Linux 方案继续」：部署为主，新建工作区教程，以 Ubuntu/Debian 为发行版示例，未指定正式发布位置。 | 2026-12-24 20:24 |
| | | |

---

## 跳过记录

| 阶段 | 确认内容 | 原因 | 时间 |
|------|----------|------|------|
| P4 | user approved skip | 用户选择直接出部署手册，不逐章写作。 | 2026-12-24 20:33 |
| P3 | user approved skip | 用户选择直接出部署手册，不单独审大纲。 | 2026-12-24 20:33 |
| | | | |

---

## 异常记录

| 时间 | 阶段 | 问题描述 | 处理方式 |
|------|------|---------|---------|
| 2026-12-24 20:33 | P4 | 跳过阶段：用户选择直接出部署手册，不逐章写作。 | 继续推进到下一未完成阶段 |
| 2026-12-24 20:33 | P3 | 跳过阶段：用户选择直接出部署手册，不单独审大纲。 | 继续推进到下一未完成阶段 |
| | | | |

---

## 方向调整记录

| 时间 | 原方向 | 新方向 | 是否需要补充收集 |
|------|--------|--------|-----------------|
| 2026-12-24 20:30 | outline | freeform | 用户选择「直接出手册」，确认样稿后直接组装，不单独审大纲或逐章写作。 |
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

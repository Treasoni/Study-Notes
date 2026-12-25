---
workflow_id: batch-note-update-flow
workflow_name: 批量旧笔记更新工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "update-git-originals"
task: "原地整理 Git 总览、入门和速查"
created_from: ".ai/workflows/batch-note-update-flow/state-template.md"
topic: "原地整理 Git 总览、入门和速查"
project_slug: "git-originals-update"
created_at: "2026-12-24"
last_updated: "2026-12-24"
current_phase: P5
current_status: in_progress
mode: standard
confirmed_phases: "P0,P1,P2,P4"
skippable_phases: "P3"
mode_dependent_skips: ""
allowed_modes: ""
mode_change_phase: ""
blocked_reason: ""
confirmed_snapshot: "10bbc523fd1f2f1c198d9be7b1c9bc497df0c2dd5b192196d54e43e809b819ec"
approved_inventory: "51fa87a5a12b1ab6d41b10d8796ed23af3da21955b0d49053e636bb4e4324f3e"
approved_plan: "ebf49227e52f07e476b989d4af88e3db259693404b9bd37f620c835710c21a9b"
approved_results_p4: "b40586f9e571851c55305fefb7303b8c83255cbbd1010563330997e7dabbe4d6"
---

# 批量旧笔记更新工作流 - 执行检查清单

> 工作流：batch-note-update-flow
> 主题：原地整理 Git 总览、入门和速查
> 运行标识：update-git-originals
> 项目标识：git-originals-update
> 创建时间：2026-12-24
> 当前阶段：阶段 5
> 状态图例：⬜ 未开始 | 🔲 进行中 | ✅ 已完成 | ⏭️ 跳过

---

## 阶段 0：批量更新意图确认
- [ ] source_path/source_scope/source_glob 已确认
- [ ] update_goal 已确认
- [ ] destination_mode 已确认
- [ ] batch_size 已确认
- [ ] shared_research 策略已确认
- [ ] 批量更新意图已保存：`./00_batch_update_intent.md`

> [P0] ✅ 已完成

---

## 阶段 1：更新清单
- [ ] 已扫描目标范围内的 Markdown 笔记
- [ ] 已记录 frontmatter、标题、目录、更新时间和关键词命中
- [ ] 已标记 candidate/ready/needs-review/skip
- [ ] 更新清单已保存：`./01_update_inventory.md`
- [ ] 机器清单已保存：`./update_inventory.csv`

> [P1] ✅ 已完成

---

## 阶段 2：批量更新计划
- [ ] 已按主题、版本、目录或优先级分组
- [ ] 每篇笔记已标注动作：update/flag-only/skip/needs-review
- [ ] 第一批处理列表已生成
- [ ] 覆盖风险和需用户确认项已列出
- [ ] 批量更新计划已保存：`./02_batch_update_plan.md`
- [ ] 用户已确认计划后才进入下一阶段

- [ ] 状态含 `review_contract: 1` 时，按 `.ai/guides/note-quality.md` 的逐篇核对约定，在 P2 同时交付 `batch_plan.json`，对照 CSV 逐项确认草稿路径和处置原因。逐篇更新后在 P4 日志核对全部结果。

- [ ] 含 `delivery_contract: 1` 的批量更新运行在 P2 逐稿确认 `delivery_plan.json`。P5 启动后按 `.ai/guides/obsidian/note-system.md` 逐份授权，外部发布带 `--state`，核实回执和报告后再确认 P5。

> [P2] ✅ 已完成

---

## 阶段 3：共享资料收集（可选）
- [ ] 已确定共享资料适用的笔记范围
- [ ] 已收集最小必要资料
- [ ] 每条资料已记录 URL、日期、适用范围和摘要
- [ ] 来源库已保存：`./shared_research/source_bank.md`

> [P3] ⏭️ 跳过

---

## 阶段 4：逐篇局部更新
- [ ] 已按 batch_size 分批处理
- [ ] 每篇笔记已生成 stale map
- [ ] 每篇笔记已局部更新或标记需复核
- [ ] 原文未被覆盖，除非 destination_mode 为 patch-in-place 且用户已确认
- [ ] 批处理日志已追加：`./03_batch_update_log.md`

> [P4] ✅ 已完成

---

## 阶段 5：汇总与 MOC 同步
- [ ] 已汇总更新、跳过、失败和需复核数量
- [ ] 已汇总每篇输出路径和风险
- [ ] 如提供 MOC，已同步索引且未复制正文
- [ ] 批量更新报告已保存：`./04_batch_update_report.md`

- [ ] 已按确认的交付计划核验每份外发笔记和附件

> [P5] 🔲 进行中

---

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
| P4 | 用户看过三篇逐篇差异后明确回复「写回这三篇原文件」，单独授权覆盖 Git 入门教程、Git 命令速查与 Git MOC 原文件；只允许已展示的差异 | 2026-12-24 20:26 |
| P2 | 用户回复「确认」，同意三份补丁及逐一写回对应原文件的计划，不新增正式笔记；明确同意跳过外部资料收集，先核对实际差异 | 2026-12-24 20:21 |
| P1 | 用户回复「开始执行」，确认以核对无变化的三份原文件清单继续；不扩大目标范围 | 2026-12-24 20:20 |
| P0 | 用户回复「可以」，同意仅原地局部更新 Git MOC、Git 入门教程、Git 命令速查，保留原文件名和路径、不新增正式笔记；复用已审定的三个方向，写回前另核对差异和授权 | 2026-12-24 20:18 |
| | | |

---

## 跳过记录

| 阶段 | 确认内容 | 原因 | 时间 |
|------|----------|------|------|
| P3 | user approved skip | 用户已明确确认跳过外部资料收集；仅复用已有笔记和核验过的本地草稿 | 2026-12-24 20:21 |
| | | | |

---

## 异常记录

| 时间 | 阶段 | 问题描述 | 处理方式 |
|------|------|---------|---------|
| 2026-12-24 20:21 | P3 | 跳过阶段：用户已明确确认跳过外部资料收集；仅复用已有笔记和核验过的本地草稿 | 继续推进到下一未完成阶段 |
| | | | |

---

## 批处理记录

| 时间 | 批次 | 文件数 | 成功 | 需复核 | 输出位置 |
|------|------|--------|------|--------|----------|
| | | | | | |

---

## 最终产出

- **源路径**：
- **更新目标**：
- **处理文件数**：
- **更新文件数**：
- **跳过文件数**：
- **需复核文件数**：
- **输出模式**：
- **文件路径**：
- **Obsidian Vault**：
- **MOC 路径**：

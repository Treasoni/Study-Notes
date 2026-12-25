---
workflow_id: batch-note-update-flow
workflow_name: 批量旧笔记更新工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "update-claude-code-tutorial-writeback"
task: "Claude Code 教程：将已审阅整合稿原位写回"
created_from: ".ai/workflows/batch-note-update-flow/state-template.md"
topic: "Claude Code 教程：将已审阅整合稿原位写回"
project_slug: "claude-code-tutorial-writeback"
created_at: "2026-12-24"
last_updated: "2026-12-24"
current_phase: P5
current_status: in_progress
mode: standard
confirmed_phases: "P0,P1,P2,P3,P4"
skippable_phases: "P3"
mode_dependent_skips: ""
allowed_modes: ""
mode_change_phase: ""
blocked_reason: ""
confirmed_snapshot: "4c50c65c50a73c9c306d010c7a2dab53c2810de704107fafa38440a09e433068"
approved_inventory: "637203187d79b1a179e1584c449b7106c67b6b1852089f5234a4af59e2fa5ac6"
approved_plan: "4603952d974c5d94fb19ac08a178daf2dffd63ede733db6cc1cb6d240f948d7b"
approved_results_p4: "1f89df012c1399d0ca4d2d1c6f3a75e537698d6c7fafb2c6e6c0dca9b08b0999"
---

# 批量旧笔记更新工作流 - 执行检查清单

> 工作流：batch-note-update-flow
> 主题：Claude Code 教程：将已审阅整合稿原位写回
> 运行标识：update-claude-code-tutorial-writeback
> 项目标识：claude-code-tutorial-writeback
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

> [P3] ✅ 已完成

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
| P4 | 用户在 10 份逐篇实际差异、原位预览及各目标、22 条旧引用保留说明后回复“确认学回”（依上下文确认写回），明确授权 9 篇教程和 1 份 MOC 原位写入，并保留这些旧引用，不改其他文件 | 2026-12-24 20:43 |
| P3 | 用户已明确按计划原位更新，并在共享来源阶段要求“你动原文件啊”，同意沿用已确认的官方资料推进实际差异制作；尚未展示差异，不登记覆盖已经确认 | 2026-12-24 20:38 |
| P2 | 用户回复“按计划”，确认 9 篇原教程及 1 份原 MOC 的原位更新范围、逐稿交付路径、批次和先展示实际覆盖差异的安排 | 2026-12-24 20:35 |
| P1 | 用户在逐篇展示九篇原教程与现有 MOC 的写回目标清单后回复“好啦”，确认目标盘点无误，可以出批量写回计划 | 2026-12-24 20:34 |
| P0 | 用户回复“直接写回”，确认按当前清单原位更新目标，包括九篇教程和原 MOC；最终写入须对照待交付的实际差异另行确认 | 2026-12-24 20:33 |
| | | |

---

## 跳过记录

| 阶段 | 确认内容 | 原因 | 时间 |
|------|----------|------|------|
| | | | |

---

## 异常记录

| 时间 | 阶段 | 问题描述 | 处理方式 |
|------|------|---------|---------|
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

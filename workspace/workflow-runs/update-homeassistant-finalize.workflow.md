---
workflow_id: batch-note-update-flow
workflow_name: 批量旧笔记更新工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "update-homeassistant-finalize"
task: "Home Assistant 合并旧细节并清理旧稿"
created_from: ".ai/workflows/batch-note-update-flow/state-template.md"
topic: "Home Assistant 合并旧细节并清理旧稿"
project_slug: "homeassistant-finalize"
created_at: "2026-12-25"
last_updated: "2026-12-25"
current_phase: P4
current_status: blocked
mode: standard
review_mode: auto
auto_reviewed_phases: "P0,P1,P2"
confirmed_phases: ""
skippable_phases: "P3"
mode_dependent_skips: ""
allowed_modes: ""
mode_change_phase: ""
blocked_reason: "用户回复算了，就这样，停止本次收尾；未写正式笔记、未下架旧稿、未改目录外链接"
reviewed_snapshot: "a154fc5647aee8cf3e013e6390049a75aa79cd58fcd4986fe4569bee89fb4c29"
approved_inventory: "5fa5b1b73bf9e94fa88b707a5c3a4839a81d65a04743984984274786f40ec1d6"
approved_plan: "8a985a16c672499a305045890803a7faab92e3e21b2e754668e8edf467ae52a3"
---

# 批量旧笔记更新工作流 - 执行检查清单

> 工作流：batch-note-update-flow
> 主题：Home Assistant 合并旧细节并清理旧稿
> 运行标识：update-homeassistant-finalize
> 项目标识：homeassistant-finalize
> 创建时间：2026-12-25
> 当前阶段：阶段 4
> 状态图例：⬜ 未开始 | 🔲 进行中 | ✅ 已完成 | ⏭️ 跳过

---

遵循 `.ai/guides/note-quality.md` 的审阅方式。新运行默认 auto，开头集中明确目标和范围，随后逐项自检、review、complete，连续推进。manual、迁移及无 review_mode 的旧运行逐阶段等待用户确认后 confirm、complete。外发或覆盖须取得实际授权，自动模式集中展示差异。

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
- [ ] 计划按模式审阅通过后才进入下一阶段

- [ ] 状态含 `review_contract: 1` 时，按 `.ai/guides/note-quality.md` 的逐篇核对约定，在 P2 同时交付 `batch_plan.json`，对照 CSV 逐项确认草稿路径和处置原因。逐篇更新后在 P4 日志核对全部结果。

- [ ] 含 `delivery_contract: 1` 的批量更新运行在 P2 逐稿核对 `delivery_plan.json`。P5 启动后按 `.ai/guides/obsidian/note-system.md` 按模式取得各项授权，外部发布带 `--state`，核实回执和报告后再审阅 P5。

> [P2] ✅ 已完成

---

## 阶段 3：共享资料收集（可选）
- [ ] 已确定共享资料适用的笔记范围
- [ ] 已收集最小必要资料
- [ ] 每条资料已记录 URL、日期、适用范围和摘要
- [ ] 来源库已保存：`./shared_research/source_bank.md`

> [P3] ⏭️ 跳过

---

## 阶段 4：逐篇融合更新
- [ ] 已按 batch_size 分批处理
- [ ] 每篇笔记已生成 stale map
- [ ] 每篇笔记已融合更新或标记需复核
- [ ] 原文未被覆盖，除非 destination_mode 为 patch-in-place 且用户已确认
- [ ] 批处理日志已追加：`./03_batch_update_log.md`

> [P4] 🔲 进行中

---

## 阶段 5：汇总与 MOC 同步
- [ ] 已汇总更新、跳过、失败和需复核数量
- [ ] 已汇总每篇输出路径和风险
- [ ] 如提供 MOC，已同步索引且未复制正文
- [ ] 批量更新报告已保存：`./04_batch_update_report.md`

- [ ] 已按确认的交付计划核验每份外发笔记和附件

> [P5] ⬜ 未开始

---

## 自动审阅记录

| 阶段 | 复核依据 | 时间 |
|------|----------|------|
| P2 | 5个更新条目逐一与清单、原位发布路径匹配；先备份、先发布并核验，再下架59旧稿 | 2026-12-25 17:21 |
| P1 | 确认 5 份目标、59 篇旧稿、1 张图片；旧稿逐篇原字节摘要一致 | 2026-12-25 17:18 |
| P0 | 用户确认仅保留四主篇一索引和图片；分清五份更新目标与59份阅读后下架的旧稿，不永久删除 | 2026-12-25 17:18 |

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
| | | |

---

## 跳过记录

| 阶段 | 确认内容 | 原因 | 时间 |
|------|----------|------|------|
| P3 | 按自动模式跳过 | 不引入新版本、使用上次的官方出处和本地旧章节，避免重复研究 | 2026-12-25 17:21 |
| | | | |

---

## 异常记录

| 时间 | 阶段 | 问题描述 | 处理方式 |
|------|------|---------|---------|
| 2026-12-25 17:22 | P4 | 阻塞：用户回复算了，就这样，停止本次收尾；未写正式笔记、未下架旧稿、未改目录外链接 | 停在当前阶段，等待用户确认或补充资料 |
| 2026-12-25 17:21 | P3 | 跳过阶段：不引入新版本、使用上次的官方出处和本地旧章节，避免重复研究 | 继续推进到下一未完成阶段 |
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

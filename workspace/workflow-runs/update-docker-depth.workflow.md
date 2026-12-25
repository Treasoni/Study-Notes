---
workflow_id: batch-note-update-flow
workflow_name: 批量旧笔记更新工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "update-docker-depth"
task: "Docker 笔记补回原理、步骤与排错细节"
created_from: ".ai/workflows/batch-note-update-flow/state-template.md"
topic: "Docker 笔记补回原理、步骤与排错细节"
project_slug: "docker-depth"
created_at: "2026-12-25"
last_updated: "2026-12-25"
current_phase: done
current_status: complete
mode: standard
review_mode: auto
auto_reviewed_phases: "P0,P1,P2,P3,P4,P5"
confirmed_phases: ""
skippable_phases: "P3"
mode_dependent_skips: ""
allowed_modes: ""
mode_change_phase: ""
blocked_reason: ""
reviewed_snapshot: "eb1917677b8d2c710f809a51a94b8c05a53f2a84aa4763b3ea764d91932a78a2"
approved_inventory: "71407141c545bbfb562dc49d66396494f0c76bf66a0eb1ff63d386db1ea43308"
approved_plan: "04189817f9dd11e12084916719bee2307d15ae5f88c41f19cad5031f08c51645"
approved_results_p4: "86ff6ee2b15a99bf67cd6411005bb72610b85d8558e1c23ee126f891826d2039"
---

# 批量旧笔记更新工作流 - 执行检查清单

> 工作流：batch-note-update-flow
> 主题：Docker 笔记补回原理、步骤与排错细节
> 运行标识：update-docker-depth
> 项目标识：docker-depth
> 创建时间：2026-12-25
> 当前阶段：完成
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

> [P3] ✅ 已完成

---

## 阶段 4：逐篇融合更新
- [ ] 已按 batch_size 分批处理
- [ ] 每篇笔记已生成 stale map
- [ ] 每篇笔记已融合更新或标记需复核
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

> [P5] ✅ 已完成

---

## 自动审阅记录

| 阶段 | 复核依据 | 时间 |
|------|----------|------|
| P5 | 用户审阅预览后明确授权操作；9项覆盖回执、原始副本与目标字节已验证；索引不变 | 2026-12-25 17:17 |
| P4 | 九篇逐篇保存orig、增补、对比与报告，静态检查通过；不补无依据默认值，导航不变 | 2026-12-25 17:14 |
| P3 | 手册与历史同目录材料已按主题映射，区分当前 API 说明、历史例子和未实测项 | 2026-12-25 17:11 |
| P2 | 逐篇核对9项更新和同名目标，导航不动，覆盖需审阅新版差异之后授权 | 2026-12-25 17:10 |
| P1 | 核对9篇正文和1篇导航，记录基线摘要及原路径，不扩大范围 | 2026-12-25 17:10 |
| P0 | 维持10篇结构，仅给正文加回动手与排错深度，保留原件及新差异 | 2026-12-25 17:10 |

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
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

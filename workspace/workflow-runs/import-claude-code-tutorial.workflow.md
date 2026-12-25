---
workflow_id: legacy-note-import-flow
workflow_name: 旧笔记导入工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "import-claude-code-tutorial"
task: "Claude Code 教程：现有笔记整合与更新"
created_from: ".ai/workflows/legacy-note-import-flow/state-template.md"
topic: "Claude Code 教程：现有笔记整合与更新"
project_slug: "claude-code-tutorial-consolidation"
created_at: "2026-12-24"
last_updated: "2026-12-24"
current_phase: P5
current_status: in_progress
mode: consolidate
confirmed_phases: "P0,P1,P2,P3,P4"
skippable_phases: "P4"
mode_dependent_skips: ""
allowed_modes: "normalize,consolidate,migrate"
mode_change_phase: "P0"
blocked_reason: ""
confirmed_snapshot: "f2f35ee90ee6c05129909f7ca01e35d772505eb7e3f73d073f236638d9428966"
approved_inventory: "776b7db3c5fa2b53253f13e30f2f5e85b67f88b69539310e04defc4160e444a7"
approved_plan: "490e704c8341234d73ee30dddc3d8846067b06465698b28768934c3bbd9273cf"
---

# 旧笔记导入工作流 - 执行检查清单

> 工作流：legacy-note-import-flow
> 主题：Claude Code 教程：现有笔记整合与更新
> 运行标识：import-claude-code-tutorial
> 项目标识：claude-code-tutorial-consolidation
> 创建时间：2026-12-24
> 当前阶段：阶段 5
> 状态图例：⬜ 未开始 | 🔲 进行中 | ✅ 已完成 | ⏭️ 跳过

---

## 阶段 0：导入意图确认
- [ ] 已选 normalize、migrate 或 consolidate。迁移模式执行 `.ai/guides/migration.md` 的 P0–P5 检查项。整合模式执行 `.ai/guides/consolidation.md` 对应检查项
- [ ] source_path 已确认
- [ ] source_scope/source_glob 已确认
- [ ] 输出策略已确认（项目 output / Obsidian vault / 原地 patch）
- [ ] stale_policy 已确认（skip / flag-only / update-with-note-updater）
- [ ] 覆盖策略已确认
- [ ] 导入意图已保存：`./00_import_intent.md`

> [P0] ✅ 已完成

---

## 阶段 1：旧笔记盘点
- [ ] 已扫描目标范围内的笔记文件
- [ ] 已记录标题、路径、大小、修改时间和格式特征
- [ ] 已标记非 Markdown、重复标题、附件风险
- [ ] 清单已保存：`./01_inventory.md`
- [ ] 机器清单已保存：`./inventory.csv`

> [P1] ✅ 已完成

---

## 阶段 2：迁移计划确认
- [ ] 整合模式需核对 consolidation/groups.json 和 groups.md 中每个候选分组及证据
- [ ] 已按主题/目录/状态分组
- [ ] 每篇笔记已标注动作：normalize/update/merge/split/skip
- [ ] 第一批处理列表已生成
- [ ] 风险和需要用户确认的问题已列出
- [ ] 迁移计划已保存：`./02_migration_plan.md`
- [ ] 用户已确认计划后才进入下一阶段

- [ ] 状态含 `review_contract: 1` 时，按 `.ai/guides/note-quality.md` 的逐篇核对约定，在 P2 同时交付 `batch_plan.json`，对照 CSV 逐项确认草稿路径和处置原因。仅 normalize 模式执行，migrate 和 consolidate 仍用各自的计划。含 update 的计划不可跳过 P4。

- [ ] 含 `delivery_contract: 1` 的规范化和整合运行在 P2 逐稿确认 `delivery_plan.json`。P5 启动后按 `.ai/guides/obsidian/note-system.md` 逐份授权，外部发布带 `--state`，核实回执和报告后再确认 P5。整合时按 `.ai/guides/consolidation.md` 核对 P1 清单与分组，用户明确排除的项单列原因。

> [P2] ✅ 已完成

---

## 阶段 3：批量规范化或逐组整合
- [ ] consolidate 逐组确认主笔记、来源映射、差异及冲突，执行 knowledge:check --final，替代以下规范化步骤
- [ ] 已按 batch_size 分批读取源文件
- [ ] frontmatter、标签、Callout、双链已按 Obsidian 规则处理
- [ ] 原始文件未被覆盖，除非用户确认
- [ ] 规范化结果已保存到 `./normalized/` 或用户指定位置
- [ ] 批处理日志已追加：`./03_batch_log.md`

> [P3] ✅ 已完成

---

## 阶段 4：过时内容处理（可选）
- [ ] 已读取 update 项和最小上下文
- [ ] 已生成 stale map
- [ ] 已按用户确认的策略局部更新
- [ ] 更新报告已保存：`./updates/update_report.md`

> [P4] ✅ 已完成

---

## 阶段 5：发布与 MOC 同步
- [ ] 已保存到项目 output 或用户指定 vault
- [ ] 已处理同名文件和覆盖确认
- [ ] 如提供 MOC，已同步索引且未复制正文
- [ ] 导入报告已保存：`./04_import_report.md`

- [ ] 已按确认的交付计划核验每份外发笔记和附件，迁移模式核对独立副本

> [P5] 🔲 进行中

---

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
| P4 | 用户在展示版本核验报告和未实测边界后回复“你交付吧”，确认版本核验结果并授权按已确认计划仅从工作区交付 | 2026-12-24 20:26 |
| P3 | 用户回复“可以”，确认十组整合成果、原文不变与本地链接验收，可进入版本核验 | 2026-12-24 20:24 |
| P2 | 用户回复“可以”，批准十组提案及仅工作区交付，先写从安装到完成第一个任务并逐组审阅 | 2026-12-24 19:35 |
| P1 | 用户回复“可以”，认可 19 篇教程与索引、排序配置和图片附件的只读盘点，可进入分组提案 | 2026-12-24 19:25 |
| P0 | 用户回复“可以”，确认仅盘点 Claude Code 教程目录及子目录、按需用官方资料核验、仅工作区出草稿且不改原文或 MOC | 2026-12-24 19:23 |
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
- **处理文件数**：
- **规范化文件数**：
- **跳过文件数**：
- **更新文件数**：
- **输出模式**：
- **文件路径**：
- **Obsidian Vault**：
- **MOC 路径**：

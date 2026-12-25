---
workflow_id: legacy-note-import-flow
workflow_name: 旧笔记导入工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "import-homeassistant-folder-plan"
task: "Home Assistant 文件夹合并计划（只出方案）"
created_from: ".ai/workflows/legacy-note-import-flow/state-template.md"
topic: "Home Assistant 文件夹合并计划（只出方案）"
project_slug: "homeassistant-folder-plan"
created_at: "2026-12-25"
last_updated: "2026-12-25"
current_phase: done
current_status: complete
mode: consolidate
review_mode: auto
auto_reviewed_phases: "P0,P1,P2,P3,P5"
confirmed_phases: ""
skippable_phases: "P4"
mode_dependent_skips: ""
allowed_modes: "normalize,consolidate,migrate"
mode_change_phase: "P0"
blocked_reason: ""
reviewed_snapshot: "e00d4bd02cfef5875215204bac4a3f9c977a29c65cbe9bc18ba297d5f706c652"
approved_inventory: "674bb81d3f3df453f90846ae448e86d98724bef79e1c7fcbb3f8b65a7e02a7f1"
approved_plan: "6672a6e18c1013faca3ff09deafe62dd449efad869547df239d5d8e5db92b93b"
---

# 旧笔记导入工作流 - 执行检查清单

> 工作流：legacy-note-import-flow
> 主题：Home Assistant 文件夹合并计划（只出方案）
> 运行标识：import-homeassistant-folder-plan
> 项目标识：homeassistant-folder-plan
> 创建时间：2026-12-25
> 当前阶段：完成
> 状态图例：⬜ 未开始 | 🔲 进行中 | ✅ 已完成 | ⏭️ 跳过

---

遵循 `.ai/guides/note-quality.md` 的审阅方式。新运行默认 auto，开头集中明确目标和范围，随后逐项自检、review、complete，连续推进。manual、迁移及无 review_mode 的旧运行逐阶段等待用户确认后 confirm、complete。外发或覆盖须取得实际授权，自动模式集中展示差异。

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
- [ ] 计划按模式审阅通过后才进入下一阶段

- [ ] 状态含 `review_contract: 1` 时，按 `.ai/guides/note-quality.md` 的逐篇核对约定，在 P2 同时交付 `batch_plan.json`，对照 CSV 逐项确认草稿路径和处置原因。仅 normalize 模式执行，migrate 和 consolidate 仍用各自的计划。含 update 的计划不可跳过 P4。

- [ ] 含 `delivery_contract: 1` 的规范化和整合运行在 P2 逐稿核对 `delivery_plan.json`。P5 启动后按 `.ai/guides/obsidian/note-system.md` 按模式取得各项授权，外部发布带 `--state`，核实回执和报告后再审阅 P5。整合时按 `.ai/guides/consolidation.md` 核对 P1 清单与分组，用户明确排除的项单列原因。

> [P2] ✅ 已完成

---

## 阶段 3：批量规范化或逐组整合
- [ ] consolidate 逐组审阅主笔记、来源映射、差异及冲突，执行 knowledge:check --final，替代以下规范化步骤
- [ ] 已按 batch_size 分批读取源文件
- [ ] frontmatter、标签、Callout、双链已按 Obsidian 规则处理
- [ ] 原始文件未被覆盖，除非用户确认
- [ ] 规范化结果已保存到 `./normalized/` 或用户指定位置
- [ ] 批处理日志已追加：`./03_batch_log.md`

> [P3] ✅ 已完成

---

## 阶段 4：过时内容处理（可选）
- [ ] 已读取 update 项和原文结构和相关上下文
- [ ] 已生成 stale map
- [ ] 已按本次目标和范围融合更新
- [ ] 更新报告已保存：`./updates/update_report.md`

> [P4] ⏭️ 跳过

---

## 阶段 5：发布与 MOC 同步
- [ ] 已保存到项目 output 或用户指定 vault
- [ ] 已处理同名文件和覆盖确认
- [ ] 如提供 MOC，已同步索引且未复制正文
- [ ] 导入报告已保存：`./04_import_report.md`

- [ ] 已按确认的交付计划核验每份外发笔记和附件，迁移模式核对独立副本

> [P5] ✅ 已完成

---

## 自动审阅记录

| 阶段 | 复核依据 | 时间 |
|------|----------|------|
| P5 | 五份工作区成稿与差异、59 份拟归档清单和全库引链诊断已核对；全量正式写入未放行，保留原目录和客户栏目。 | 2026-12-25 19:35 |
| P3 | 16 组自动复核通过，64 篇原文摘要一致，四主篇与目录成稿位于工作区；已做首批只读工具检查和全范围诊断，目录既有缺失链接不得自动处理。 | 2026-12-25 19:34 |
| P2 | 核对 64 篇逐项覆盖、16 个编辑单元、四主篇及目录和首批试做范围；仅工作区方案 | 2026-12-25 19:09 |
| P1 | 实扫全部 64 篇与一张附件；59 篇旧章对照前案逐文件字节一致，已区分同名历史文件 | 2026-12-25 19:07 |
| P0 | 本次明确只出方案，读取指定目录及既有工作区材料，不越权查链或写回 | 2026-12-25 19:07 |

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
| | | |

---

## 跳过记录

| 阶段 | 确认内容 | 原因 | 时间 |
|------|----------|------|------|
| P4 | 按自动模式跳过 | 只整理不做版本巡检，疑似过时与版本差异另列入工作区交付说明。 | 2026-12-25 19:34 |
| | | | |

---

## 异常记录

| 时间 | 阶段 | 问题描述 | 处理方式 |
|------|------|---------|---------|
| 2026-12-25 19:34 | P4 | 跳过阶段：只整理不做版本巡检，疑似过时与版本差异另列入工作区交付说明。 | 继续推进到下一未完成阶段 |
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

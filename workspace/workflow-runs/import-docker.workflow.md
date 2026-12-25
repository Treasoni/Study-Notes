---
workflow_id: legacy-note-import-flow
workflow_name: 旧笔记导入工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "import-docker"
task: "Docker 笔记恢复与精简更新"
created_from: ".ai/workflows/legacy-note-import-flow/state-template.md"
topic: "Docker 笔记恢复与精简更新"
project_slug: "docker-consolidation"
created_at: "2026-12-25"
last_updated: "2026-12-25"
current_phase: done
current_status: complete
mode: consolidate
review_mode: auto
auto_reviewed_phases: "P0,P1,P2,P3,P4,P5"
confirmed_phases: ""
skippable_phases: "P4"
mode_dependent_skips: ""
allowed_modes: "normalize,consolidate,migrate"
mode_change_phase: "P0"
blocked_reason: ""
reviewed_snapshot: "c4aac2187ced8a4d66655d3289056830eaf5bd6cb8719b3c1f26f167874dc116"
approved_inventory: "8b571632c00a86dc67452f478e85e593c16f3dbe07f3c05e07e5ad3ce0cd3405"
approved_plan: "2bfac06610e56b758db296a8cf885dcf10c49f976a394ad5a3f261c1dad31f38"
---

# 旧笔记导入工作流 - 执行检查清单

> 工作流：legacy-note-import-flow
> 主题：Docker 笔记恢复与精简更新
> 运行标识：import-docker
> 项目标识：docker-consolidation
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

> [P4] ✅ 已完成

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
| P5 | 10份工作区交付与审阅稿逐字匹配，45份历史文件已逐一校验，报告链接无错误，正式docker目录未改动 | 2026-12-25 17:03 |
| P4 | 已根据官方文档核证命令行为、镜像代理分层与挂载权限，未核实的应用默认值留作旧资料或按版本复核 | 2026-12-25 17:02 |
| P3 | 40篇均有去向，10份草稿已逐份校验本地引用并绑定自动复核；旧链接警告仅保留在历史来源 | 2026-12-25 17:02 |
| P2 | 40个清单文件逐项与10组、原文位置及工作区交付计划相符；重配置与独立案例均留历史来源 | 2026-12-25 16:59 |
| P1 | 核对删除前快照共40篇笔记与5张图片，恢复位置隔离，空MOC未动 | 2026-12-25 16:57 |
| P0 | 原目录仅有空索引；以删除前的同路径快照为来源，精简更新仅在工作区 | 2026-12-25 16:57 |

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
- **处理文件数**：
- **规范化文件数**：
- **跳过文件数**：
- **更新文件数**：
- **输出模式**：
- **文件路径**：
- **Obsidian Vault**：
- **MOC 路径**：

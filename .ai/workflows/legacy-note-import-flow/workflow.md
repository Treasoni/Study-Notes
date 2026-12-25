# 旧笔记导入工作流

遵循 `.ai/guides/note-quality.md` 的审阅方式。新运行默认 auto，开头集中明确目标和范围，随后逐项自检、review、complete，连续推进。manual、迁移及无 review_mode 的旧运行逐阶段等待用户确认后 confirm、complete。外发或覆盖须取得实际授权，自动模式集中展示差异。

## 工作流描述

将已有 Markdown/Obsidian 笔记批量接入 Study System。流程先盘点旧笔记，再生成迁移计划，按模式审阅后按批次规范化、可选更新过时内容，最后发布到项目 output 或 Obsidian vault 并同步 MOC。

## 三种执行模式

旧版项目迁移、批量规范化并要求可回滚时，P0 选择 `migrate`。遵循 `.ai/guides/migration.md`。P1 只读扫描，P2 生成并确认逐文件计划，P3 只写入独立副本并验证原件、附件和运行记录，P4 可选核对，P5 确认交付。P1、P2 传当前 `--state`。迁移计划与批次记录由命令生成，禁止手工替换。恢复前先核对迁移编号和当前状态。

默认 normalize，旧状态 standard 保持兼容。用户指定主题、目录或文件要做知识整合时，P0 选择 consolidate。遵循 `.ai/guides/consolidation.md`，用候选分组评审替换 P2 的规范化计划，P3 逐组审阅草稿、来源映射与差异，P4 按需核验，P5 另行确认发布及目录。以下规范化专用路径仅适用于 normalize。

整理文件夹并减少篇数时，使用[文件夹整理](../../guides/consolidation.md#整理文件夹并减少笔记数量)。P0 确认内容范围和全库查链范围，P2 仅选 workspace-only。P3 将各来源去向写入受审阅保护的 sources.json，逐组复核后先 inspect。P4 仅整理时另行提醒过时项。P5 仍验收工作区成果，完成后单独用 knowledge:organize 预览、获准后写回并验证。普通整合仍保留来源。

## 阶段定义

### 阶段 0: 导入意图确认
- **负责技能**: /legacy-note-importer
- **前置条件**: 用户提供旧笔记目录或文件
- **检查项**:
  - [ ] source_path 已确认
  - [ ] source_scope/source_glob 已确认
  - [ ] 输出策略已确认（项目 output / Obsidian vault / 原地 patch）
  - [ ] stale_policy 已确认（skip / flag-only / update-with-note-updater）
  - [ ] 覆盖策略已确认
  - [ ] 导入意图已保存：`./00_import_intent.md`
- **输出文件**: `00_import_intent.md`
- **状态**: [P0] ⬜ 未开始

### 阶段 1: 旧笔记盘点
- **负责技能**: /legacy-note-importer
- **前置条件**: 阶段 0 完成
- **检查项**:
  - [ ] 已扫描目标范围内的笔记文件
  - [ ] 已记录标题、路径、大小、修改时间和格式特征
  - [ ] 已标记非 Markdown、重复标题、附件风险
  - [ ] 清单已保存：`./01_inventory.md`
  - [ ] 机器清单已保存：`./inventory.csv`
- **输出文件**: `01_inventory.md`, `inventory.csv`
- **状态**: [P1] ⬜ 未开始

### 阶段 2: 迁移计划确认
- **负责技能**: /legacy-note-importer
- **前置条件**: 阶段 1 完成
- **检查项**:
  - [ ] 已按主题/目录/状态分组
  - [ ] 每篇笔记已标注动作：normalize/update/merge/split/skip
  - [ ] 第一批处理列表已生成
  - [ ] 风险和需要用户确认的问题已列出
  - [ ] 迁移计划已保存：`./02_migration_plan.md`
  - [ ] 计划按模式审阅通过后才进入下一阶段
- **输出文件**: `02_migration_plan.md`
- **状态**: [P2] ⬜ 未开始

### 阶段 3: 批量规范化
- **负责技能**: /legacy-note-importer + /note-beautifier
- **前置条件**: 阶段 2 完成
- **检查项**:
  - [ ] 已按 batch_size 分批读取源文件
  - [ ] frontmatter、标签、Callout、双链已按 Obsidian 规则处理
  - [ ] 原始文件未被覆盖，除非用户确认
  - [ ] 规范化结果已保存到 `./normalized/` 或用户指定位置
  - [ ] 批处理日志已追加：`./03_batch_log.md`
- **输出文件**: `normalized/*.md`, `03_batch_log.md`
- **状态**: [P3] ⬜ 未开始

### 阶段 4: 过时内容处理（可选）
- **负责技能**: /note-updater
- **前置条件**: 阶段 3 完成，且迁移计划存在 update 项
- **检查项**:
  - [ ] 已读取 update 项和原文结构和相关上下文
  - [ ] 已生成 stale map
  - [ ] 已按本次目标和范围融合更新
  - [ ] 更新报告已保存：`./updates/update_report.md`
- **输出文件**: `updates/update_report.md`
- **状态**: [P4] ⬜ 未开始（如无 update 项，先启动 P4，再用 `npm run workflow:state -- "<状态文件>" skip P4 "无 update 项"` 按审阅方式记录后跳过）

### 阶段 5: 发布与 MOC 同步
- **负责技能**: /legacy-note-importer + /moc-organizer
- **前置条件**: 阶段 3 完成，阶段 4 完成或跳过
- **检查项**:
  - [ ] 已保存到项目 output 或用户指定 vault
  - [ ] 已处理同名文件和覆盖确认
  - [ ] 如提供 MOC，已同步索引且未复制正文
  - [ ] 导入报告已保存：`./04_import_report.md`
- **输出文件**: `04_import_report.md`, 可选 MOC 文件
- **状态**: [P5] ⬜ 未开始

## 目录结构

```text
${WORKSPACE_PATH:-./workspace}/${PROJECT_SLUG}/
├── 00_import_intent.md
├── 01_inventory.md
├── inventory.csv
├── 02_migration_plan.md
├── 03_batch_log.md
├── 04_import_report.md
├── workflow-runs/import-{source}.workflow.md
├── normalized/
└── updates/
```

含 `delivery_contract: 1` 的规范化和整合运行在 P2 逐稿核对 `delivery_plan.json`。P5 启动后按 `.ai/guides/obsidian/note-system.md` 按模式取得各项授权，外部发布带 `--state`，核实回执和报告后再审阅 P5。整合时按 `.ai/guides/consolidation.md` 核对 P1 清单与分组，用户明确排除的项单列原因。

状态含 `review_contract: 1` 时，按 `.ai/guides/note-quality.md` 的逐篇核对约定，在 P2 同时交付 `batch_plan.json`，对照 CSV 逐项确认草稿路径和处置原因。仅 normalize 模式执行，migrate 和 consolidate 仍用各自的计划。含 update 的计划不可跳过 P4。

## 阶段完成检查点

逐步模式每阶段结束都必须让用户确认后才进入下一阶段：

| 阶段 | 检查点内容 |
| --- | --- |
| 0 → 1 | 用户确认导入范围、输出位置和覆盖策略 |
| 1 → 2 | 用户确认盘点结果可信 |
| 2 → 3 | 用户确认迁移计划和第一批处理列表 |
| 3 → 4 | 用户确认规范化样例符合预期 |
| 4 → 5 | 用户确认过时内容处理结果，或确认跳过 |
| 5 | 用户确认发布位置和 MOC |

## 错误处理

| 情况 | 处理方式 |
| --- | --- |
| source_path 不存在 | 停在阶段 0，请用户提供有效路径 |
| 大量非 Markdown 文件 | 阶段 1 标记为 non-markdown，等待转换策略 |
| 重复标题 | 阶段 2 给出重命名或目录分组方案 |
| 附件缺失 | 阶段 2 标记风险，不自动删除链接 |
| 同名目标文件已存在 | 阶段 5 等待用户确认 copy/overwrite/patch |
| 笔记内容过时 | 阶段 4 调用 note-updater，不在导入阶段整篇重写 |

## 导入草稿与确认

新版运行按 `.ai/guides/note-quality.md` 在批处理日志登记草稿及报告。先在工作区检查每份草稿，取得实际写入及覆盖授权后发布。修改原文另需明确授权。遵循本工作流原阶段号。

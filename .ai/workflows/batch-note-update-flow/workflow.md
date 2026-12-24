# 批量旧笔记更新工作流

遵循 `.ai/guides/note-quality.md` 的审阅方式。新运行默认 auto，开头集中明确目标和范围，随后逐项自检、review、complete，连续推进。manual、迁移及无 review_mode 的旧运行逐阶段等待用户确认后 confirm、complete。外发或覆盖须取得实际授权，自动模式集中展示差异。

## 工作流描述

对一个目录、文件列表或 Obsidian vault 子目录中的多篇既有笔记进行批量更新。流程先建立更新清单，再生成批量计划，按模式审阅后逐篇调用 `note-updater` 做融合更新，最后汇总报告并可选同步 MOC。

## 阶段定义

### 阶段 0: 批量更新意图确认
- **负责技能**: /batch-note-updater
- **前置条件**: 用户提供 source_path 和 update_goal
- **检查项**:
  - [ ] source_path/source_scope/source_glob 已确认
  - [ ] update_goal 已确认
  - [ ] destination_mode 已确认
  - [ ] batch_size 已确认
  - [ ] shared_research 策略已确认
  - [ ] 批量更新意图已保存：`./00_batch_update_intent.md`
- **输出文件**: `00_batch_update_intent.md`
- **状态**: [P0] ⬜ 未开始

### 阶段 1: 更新清单
- **负责技能**: /batch-note-updater
- **前置条件**: 阶段 0 完成
- **检查项**:
  - [ ] 已扫描目标范围内的 Markdown 笔记
  - [ ] 已记录 frontmatter、标题、目录、更新时间和关键词命中
  - [ ] 已标记 candidate/ready/needs-review/skip
  - [ ] 更新清单已保存：`./01_update_inventory.md`
  - [ ] 机器清单已保存：`./update_inventory.csv`
- **输出文件**: `01_update_inventory.md`, `update_inventory.csv`
- **状态**: [P1] ⬜ 未开始

### 阶段 2: 批量更新计划
- **负责技能**: /batch-note-updater
- **前置条件**: 阶段 1 完成
- **检查项**:
  - [ ] 已按主题、版本、目录或优先级分组
  - [ ] 每篇笔记已标注动作：update/flag-only/skip/needs-review
  - [ ] 第一批处理列表已生成
  - [ ] 覆盖风险和需用户确认项已列出
  - [ ] 批量更新计划已保存：`./02_batch_update_plan.md`
  - [ ] 计划按模式审阅通过后才进入下一阶段
- **输出文件**: `02_batch_update_plan.md`
- **状态**: [P2] ⬜ 未开始

### 阶段 3: 共享资料收集（可选）
- **负责技能**: /batch-note-updater 或 /research-collector
- **前置条件**: 阶段 2 完成，且 shared_research 为 yes/auto 并判定需要
- **检查项**:
  - [ ] 已确定共享资料适用的笔记范围
  - [ ] 已收集最小必要资料
  - [ ] 每条资料已记录 URL、日期、适用范围和摘要
  - [ ] 来源库已保存：`./shared_research/source_bank.md`
- **输出文件**: `shared_research/source_bank.md`
- **状态**: [P3] ⬜ 未开始（如无需共享资料，先启动 P3，再用 `npm run workflow:state -- "<状态文件>" skip P3 "无需共享资料"` 按审阅方式记录后跳过）

### 阶段 4: 逐篇融合更新
- **负责技能**: /note-updater
- **前置条件**: 阶段 2 完成，阶段 3 完成或跳过
- **检查项**:
  - [ ] 已按 batch_size 分批处理
  - [ ] 每篇笔记已生成 stale map
  - [ ] 每篇笔记已融合更新或标记需复核
  - [ ] 原文未被覆盖，除非 destination_mode 为 patch-in-place 且用户已确认
  - [ ] 批处理日志已追加：`./03_batch_update_log.md`
- **输出文件**: `updates/*/update_report.md`, `03_batch_update_log.md`
- **状态**: [P4] ⬜ 未开始

### 阶段 5: 汇总与 MOC 同步
- **负责技能**: /batch-note-updater + /moc-organizer
- **前置条件**: 阶段 4 完成
- **检查项**:
  - [ ] 已汇总更新、跳过、失败和需复核数量
  - [ ] 已汇总每篇输出路径和风险
  - [ ] 如提供 MOC，已同步索引且未复制正文
  - [ ] 批量更新报告已保存：`./04_batch_update_report.md`
- **输出文件**: `04_batch_update_report.md`, 可选 MOC 文件
- **状态**: [P5] ⬜ 未开始

## 目录结构

```text
${WORKSPACE_PATH:-./workspace}/${PROJECT_SLUG}/
├── 00_batch_update_intent.md
├── 01_update_inventory.md
├── update_inventory.csv
├── 02_batch_update_plan.md
├── 03_batch_update_log.md
├── 04_batch_update_report.md
├── workflow-runs/update-{scope}.workflow.md
├── shared_research/
│   └── source_bank.md
└── updates/
    └── {note_id}/
        ├── stale_map.md
        ├── update_plan.md
        ├── updated_note.md
        └── update_report.md
```

含 `delivery_contract: 1` 的批量更新运行在 P2 逐稿核对 `delivery_plan.json`。P5 启动后按 `.ai/guides/obsidian/note-system.md` 按模式取得各项授权，外部发布带 `--state`，核实回执和报告后再审阅 P5。

状态含 `review_contract: 1` 时，按 `.ai/guides/note-quality.md` 的逐篇核对约定，在 P2 同时交付 `batch_plan.json`，对照 CSV 逐项确认草稿路径和处置原因。逐篇更新后在 P4 日志核对全部结果。

## 阶段完成检查点

逐步模式每阶段结束都必须让用户确认后才进入下一阶段：

| 阶段 | 检查点内容 |
| --- | --- |
| 0 → 1 | 用户确认更新范围、目标、输出模式和批大小 |
| 1 → 2 | 用户确认更新清单可信 |
| 2 → 3/4 | 用户确认批量计划和第一批处理列表 |
| 3 → 4 | 用户确认共享资料足够且来源可信 |
| 4 → 5 | 用户确认逐篇更新结果或需复核项 |
| 5 | 用户确认汇总报告和 MOC |

## 错误处理

| 情况 | 处理方式 |
| --- | --- |
| source_path 不存在 | 停在阶段 0，请用户提供有效路径 |
| update_goal 不清楚 | 停在阶段 0，请用户明确版本、主题或修正目标 |
| 大量笔记不相关 | 阶段 1 标记 skip，不进入更新 |
| 共享资料来源不可靠 | 阶段 3 等待用户确认或补充资料 |
| 单篇结构异常 | 阶段 4 标记 needs-review，不强行 patch |
| 同名目标文件已存在 | 等待用户确认 copy/overwrite/patch 策略 |

## 批量更新草稿与确认

新版运行按 `.ai/guides/note-quality.md` 在批处理日志登记草稿及报告。先在工作区检查每份草稿，取得实际写入及覆盖授权后发布。修改原文另需明确授权。遵循本工作流原阶段号。

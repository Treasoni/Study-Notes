# 按问题整合已有笔记

沿用 legacy-note-import-flow 的 P0–P5 和[审阅方式](note-quality.md)。默认保留原件原位置。目标是一个问题对应一篇主笔记，独立案例、不同前提、不同版本和深层推导按需链接。任何移动、归档、覆盖另行询问。不得根据相似度直接删并。

## P0 选定范围

调用 legacy-note-importer 创建或恢复运行。新运行启动 P0 后执行 `npm run workflow:state -- "<状态文件>" mode P0 consolidate "用户指定整合范围"`。在 `00_import_intent.md` 写明具体问题、文件或目录、检索范围、输出约定和原文保护。未经指定不使用默认 vault。旧 standard 运行沿用规范化流程。

## P1 只读盘点

按授权范围生成 `01_inventory.md` 和 `inventory.csv`，记录路径、标题、修改时间和风险。新交付协议的 CSV 首列为 `id`，`relative_path` 使用绝对文件路径，或用额外的 `source_root` 列给出绝对根目录并填写相对文件路径。省略根目录时相对仓库解析。每个实际文件只列一次。直接指定 2–5 个文件时逐篇阅读，不扩展到相邻文档。大目录按目录、标题、标签列清单，按需运行 `npm run knowledge:index -- --vault "指定目录"`。整合命令另用隔离索引，默认排除隐藏目录、附件和模板。

## P2 提案

从仓库根执行下面任一示例，项目名必须使用当前运行的 project_slug。

```bash
npm run knowledge:group -- --project mqtt --files "心跳.md" "保活.md"
npm run knowledge:group -- --project mqtt --vault "指定目录" --topic MQTT
```

只指定目录时扫描该目录的全部候选。只指定主题时从项目已有成稿检索。每次指定相同范围可复用索引。多目录重复传 --vault。显式文件不传主题，避免误过滤。可以用 --size 2 至 5 限制每组篇数。

查看项目下 `consolidation/groups.md` 和 `groups.json`。向用户展示每组编号、相对位置、原文行号、重合和独有段落、版本或参数风险。共同词和自动提取的片段只能辅助定位，需回读上下文。缺少线索时先标独立保留。遇到误分，在本地另存二维 JSON 路径数组，每个来源出现一次，例如 `[["a.md","b.md"],["c.md"]]`，路径相对仓库或用报告中的绝对路径。原命令追加 `--groups 调整.json --refresh` 重建提案。单项组可生成仅含索引的草稿。

将所有分组编号、核心问题、建议操作、先后顺序、用户调整写入 `02_migration_plan.md`。新交付协议下，每份 P1 原文必须被一个分组覆盖。筛选未命中的原文也应展示，经用户明确排除后才写入 `consolidation/exclusions.json`，格式为 `{"items":[{"id":"C","reason":"用户要求案例独立保留"}]}`。无排除时省略该文件。清单不符、重复分组、未知或重复排除、缺少理由都会阻止推进。按[批量交付计划](note-quality.md)保存 `delivery_plan.json`，三者一并展示，auto 按初始范围 review，manual 经用户批准后 confirm，再 complete。计划已批准又需改变时，保留旧运行，改用新项目重新提案。

## P3 逐组完成

自动模式的所有 knowledge:check 命令追加 `--state "<状态文件>"`。逐组完成下方材料核验和差异检查后，用 `--auto-review --reason "复核依据及风险处置"` 替代 --approve，不等逐组确认。自动记录绑定本次运行，返回 auto_reviewed，不能算作用户 approved。核心冲突、需要扩大范围或额外排除原文时暂停。未明确排除的独立项保留为单项组。

1. 先执行 `npm run knowledge:check -- --project mqtt`。读取 next 和每组状态。尚未生成草稿或有问题时会返回非零。已批准且内容未变的组可跳过。同组已有目录时直接恢复，禁止重复创建或覆盖。
2. 仅为当前组运行 `npm run knowledge:group -- --project mqtt --prepare 组编号`。目录包含 `merge_draft.md`、`sources.json`、`changes.diff`。逐篇核对原始 Markdown 和代码块，独有内容不能只看自动摘要。
3. 修订草稿并逐来源填写 action（merge 合并、supplement 补充、link 关联、keep 保留）和 unique（独有知识及其去向，无则说明）。在 conflicts 中记录每个冲突、版本条件、证据和仍待核验的内容。未核实的观点原样保留出处，禁止编造统一结论。多组同主题可先处理主笔记，后续小组写成关联案例或索引。
4. 运行 `npm run note:check -- 草稿路径` 和 `npm run knowledge:check -- --project mqtt --group 组编号 --diff`。展示草稿、真实差异、来源映射、冲突和链接风险，逐步模式经用户明确认可后执行 `npm run knowledge:check -- --project mqtt --group 组编号 --approve --reason "实际确认内容及风险决定"`。这只记录本组审阅，不能替代实际用户确认或阶段确认。
5. 在 `03_batch_log.md` 逐组追加编号、决定、产物和风险。按 next 继续，最后 `npm run knowledge:check -- --project mqtt --final` 必须通过。旧原文变动时停下重评，修订草稿后重新生成差异并重新确认。禁止手改 approval.json 或运行标记。

## P4 核验和 P5 发布

有过时或冲突内容时按需交给 note-updater 核验，在 `updates/update_report.md` 中明确核实结果及未解决问题。需要改稿时重新审阅对应组，保留原文。无需核验时按状态脚本启动 P4 再记录原因并跳过。

P5 先检查全组与发布目标，遵循[草稿发布规范](obsidian/note-system.md)。正式保存与更新 MOC 前按审阅方式集中或分项确认。默认只输出独立新文档，不在同一次导入中改动来源。保存 `04_import_report.md`，记录每组输出、保留原件、未解决冲突、双链与附件的核对结果。

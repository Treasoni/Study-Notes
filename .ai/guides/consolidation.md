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

## 整理文件夹并减少笔记数量

适用于“整理笔记｜Docker/｜把零散、重合的内容合在一起，方便查找”。只需逐篇调整时沿用单篇整理。普通“整合笔记”继续保留来源。所有目录和文件名均用本次真实路径替换，三平台的命令一致。

### 从范围到主笔记

1. **P0–P1。** 在意图中记录要整理的文件夹、是否包含子目录、允许检查引用的整个 Obsidian 库、工作区和库外归档位置。核对授权后才检索。用指定文件夹生成候选，按需用准确文件清单限制层级。禁止将全库查链扩大为全库内容整理。
2. **P2。** 按知识关联性与阅读需求逐篇核对候选。常一起读的步骤和补充合并，独立查阅的排查、推导或不同适用条件的笔记可以保留。列出分组依据、主笔记、去向及前后篇数，不设压缩比例。沿用上文覆盖检查和排除规则，交付计划用 `{"mode":"workspace-only"}`，P0–P5 不移动来源。
3. **P3。** 优先在现有文件中选一篇主笔记。用它的语气和结构重写 `merge_draft.md`，同一知识讲一次，互补内容放回相关段落。逐项核对独有经验、条件、例子、出处、标题、块和附件，连读过渡段，不能逐篇拼接或只改标题。链接按主笔记最终位置编写。图片可用明确的库内路径双链，附件留在原位。按下表在 `sources.json` 的原有 sources 记录上增加字段，再逐组执行上文的差异与审阅检查。
4. **P4–P5。** 只整理时将过时之处单列在报告和回复中，按规则启动再跳过不需要的 P4。完成工作区交付，写明准备写回的范围。正式修改单独执行下节命令，不把审阅当作写入授权。

| role | action | 原件去向和必填说明 |
| --- | --- | --- |
| `main` | `merge` | 每个拟合并组恰好一篇，保留原路径并使用审阅后的主稿 |
| `archive` | `merge` 或 `supplement` | 至少一篇，核对后归档。用 `section` 填原整篇链接对应的目标标题，不加井号。明确指向整篇才填空字符串 |
| `keep` | `keep` 或 `link` | 保留独立笔记，仍修复指向合并内容的链接 |

每个来源保留 `path`、`action` 和 `unique`。标题或块改名时，用可选的 `anchors` 指定旧名到新名的映射，块 ID 保留 `^`。相同的锚点原样保留。例子中把验证步骤移到主笔记“安装后验证”一节，可对该来源补充以下字段。

```json
{
  "role": "archive",
  "section": "安装后验证",
  "anchors": {"检查结果": "安装后验证", "^old": "^check"}
}
```

不参与合并的组沿用原审阅材料，不加角色或全标 keep。无合适的合并组时只交盘点报告。各组差异、角色及映射受原审阅记录保护，审阅后有改动须重新核对。

### 查链、写回和恢复

每条命令都传同一状态文件、库根和内容目录。独立版的整合项目必须在库外。Study-Notes 以仓库根为库根时，项目与状态沿用根下的 `workspace/`。查链跳过该目录、工具目录（`tools/`、`src/`、`docs/`、`examples/`、`tests/`）与根目录的项目说明文件。仅在已获准查链的范围内执行。P3 完成所有分组审阅并写好批次日志后、阶段完成前先做只读核对。修订后重新生成差异并复核受影响组。

```bash
npm run knowledge:organize -- inspect --state "<状态文件>" --vault "<库根>" --scope "<整理目录>"
```

在全库的可见 .md 和 .markdown 文件中查找指向待归档笔记和主笔记受影响标题或块的引用。核对 Markdown 链接、双链、别名、嵌入、目录页、属性中的独立引号双链及附件。保留显示文字、代码示例和其他正文。例如 `[[安装后验证]]` 改为 `[[Docker/Docker 安装#安装后验证|安装后验证]]`。同名目标不明确、引用未能定位、遗漏附件或检测到相关 Canvas、Bases 引用时先解决风险。隐藏目录、插件动态查询及其他非标准语法不自动改写，需人工复核。含歧义的来源先独立保留，调整已确认分组须另建修订运行。

P5 完成后执行预览。向用户集中展示实际差异、写回和归档清单、受影响的链接以及核实不了的事项。获得用户明确覆盖、查链修复和移出旧稿的授权后，只用本次预览返回的 confirm 值应用。未确认时停在预览。

```bash
npm run knowledge:organize -- preview --state "<状态文件>" --vault "<库根>" --scope "<整理目录>"
npm run knowledge:organize -- apply --state "<状态文件>" --vault "<库根>" --scope "<整理目录>" --confirm "<预览码>"
npm run knowledge:organize -- verify --state "<状态文件>" --vault "<库根>" --scope "<整理目录>"
```

写入前重新核实整合审阅、原件和受影响的文件。以预览返回的 `archive` 为归档根。Study-Notes 库内运行使用库根旁的 `Study-Notes-archive-<状态路径摘要>/`，独立运行使用项目的 `consolidation/archive/`。明确展示并获得该位置的写入授权后，在归档根的 `originals/` 按库内相对路径备份所有将改动的文件，核对后写回主笔记、修复链接。再次查链和校验附件后才从库中移出已合并的旧稿。核对归档根下的 `receipt.json`、实际篇数、链接跳转和备份位置后向用户报告。已归档的原路径不再满足原始整合检查，此时用 verify 验收，不重跑 P0–P5 或重复应用。

中断或撤销时先运行恢复预览。核对 restore 清单，获得恢复授权后使用恢复预览给出的新码。先恢复旧笔记，再还原主笔记和反向链接。文件与备份或写入记录均不一致时保护人工修改。单独复核冲突，不强行覆盖。

```bash
npm run knowledge:organize -- restore --state "<状态文件>" --vault "<库根>" --scope "<整理目录>"
npm run knowledge:organize -- restore --state "<状态文件>" --vault "<库根>" --scope "<整理目录>" --confirm "<恢复码>"
npm run knowledge:organize -- verify --state "<状态文件>" --vault "<库根>" --scope "<整理目录>"
```

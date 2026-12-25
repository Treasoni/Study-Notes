# 批量规范化和旧版项目迁移

适用于一批 Markdown、一个 Obsidian 库，或旧版 Study System 项目。所有改动写到**全新目录**，原件留在原位置。迁移过程中保持来源稳定，先备份重要资料。首次建议用一小批副本试跑。目标和记录目录使用支持硬链接的本地文件系统。

## 直接使用

在已安装依赖的工具仓库根运行。先只读扫描，核对类型、相对路径、文件数量和排除项。没有指定 `--state` 的扫描只向终端输出 JSON。

```bash
npm run study:migrate -- scan --source "../旧笔记"
npm run study:migrate -- plan --source "../旧笔记"
```

旧项目请把来源指向旧工具根目录。保留现有笔记目录结构时选 `preserve`。以下是两个独立示例。

```bash
npm run study:migrate -- plan --source "../旧版工具" --type legacy-project
npm run study:migrate -- plan --source "../原有库" --type vault --layout preserve --target "../新副本"
```

打开返回的 `plan` 路径查看 `migration-plan.json`。逐项核对 `from`、`to`、`kind`、`risks` 以及 `skipped`，确认后使用对应的 `run` 和 `confirm`。运行编号与工作流的 run_id 分开保存。也可以用 `--plan "计划文件路径"` 代替 `--run "编号"`。

```bash
npm run study:migrate -- apply --run "编号" --confirm "计划审阅码" --batch-size 5
npm run study:migrate -- status --run "编号"
npm run study:migrate -- resume --run "编号"
npm run study:migrate -- verify --run "编号"
```

- `--batch-size` 限制本次最多生成多少个文件，包括附件、工作区副本和索引。每次 `resume` 可重新指定，省略时处理全部剩余文件。每个文件单独记录进度。`status` 不带编号时列出所有运行。
- `planned` 等待批准，`running` 可恢复，`verified` 表示已完成完整性和静态格式检查。查看同目录 `verify.json` 的警告和待复核项。原件、清单或完成的副本发生变化时会停止，请保留当前成果，按新来源重新规划。不得手工改写迁移记录。
- 默认使用 `study:paths` 的 `migrations` 路径，个人安装为 `dataDir/migrations`，开发副本为 `workspace/.migrations`。初始化前已经启动的迁移保留在原位置，`study:paths` 的 `migrationRoots` 列出新旧记录目录。按编号继续操作，编号冲突时用 `--plan` 指定原计划。绑定工作流的记录仍依赖原工作区，不得单独搬动或删除。每次运行独占一个目录，默认目标为其中的 `output/`。自选 `--target` 必须尚不存在，父目录已存在，与来源及记录目录分开。记录目录不能在来源里。如要迁移当前仓库本身，请另用新安装的工具或传仓库外的 `--runs-dir`，后续命令沿用相同路径。记录和报告含个人路径、标题、摘要信息，私下保存。
- `target/vault/` 是待核对的笔记库副本。静态检查不等于 Obsidian 实际渲染，需在测试库核对插件、附件、双链和公式。需要检索时，用户指定范围后运行 `npm run knowledge:index -- --vault "目标目录/vault"`。不会自动扫描配置中的库。

## 如何安排目录和内容

标准布局根据来源路径和标题建议归类到 `00-Inbox`、`01-Knowledge`、`02-Practice`、`03-Projects`、`04-MOC` 或 `99-Archive`，附件放 `90-Assets`。按需创建目录，有成稿时生成迁移索引。`--layout preserve` 沿用原相对路径，不增设索引。修改分类可另存 JSON 文件，重新 `plan` 时传 `--map "分类.json"`。键是来源相对路径，值相对新库 `vault/`，需保留扩展名。

```json
{
  "网络/心跳.md": "01-Knowledge/MQTT/连接保活.md",
  "图/时序.png": "90-Assets/MQTT/时序.png"
}
```

规范化补齐缺失的标题和 YAML 属性。已有属性保留，常规分行属性保留注释，行内对象会重新序列化，缺失日期取来源文件最后修改日期，缺失状态标为 draft。无语言的围栏代码补 text。保留原文中的解释、案例和代码，不自动合并同名文章。自动安排的同名文件加序号，固定映射冲突则停止。常用本地双链、别名、嵌入和 Markdown 相对链接按目标更新，保留锚点、显示名和网络 URL。无法确定的引用保留原文并标记风险。复杂插件语法、HTML 内嵌路径、跨库反向链接需要人工核对。编码、YAML、正文或静态检查存在阻断错误的原文件放在 `review/` 复核，禁止直接发布。

## 旧项目的边界

- 来源指向包含 `workspace/` 的旧工具或个人数据根目录。运行记录、探索结果、样稿、批次清单、交付计划和发布凭据等都可用来识别不完整的旧项目。个人经验和偏好目录也是识别依据。直接选中带这些标记的工作区或单个课题时，自动扫描会停止并建议改选上级目录。缺少标记的旧项目请显式选 `--type legacy-project`。确认是普通笔记库后可用 `--type vault`，该选项会将范围内的普通文件视为库内容。
- 旧项目根目录只接纳 workspace、.learnings、learnings、notes、vault、output、assets、attachments 和 todo.md。偏好、备份、迁移记录和缓存目录保留在原位置。自定义位置单独指定来源。
- 附件核对按正文实际引用处理嵌套标签、可点击徽章、引用式图片和双链。注释、代码示例和未使用的引用定义不会触发旧项目附件入库。`verify` 重新解析原文和副本的引用目标，核对已定位的附件有无遗漏、多带或指向变化。
- `target/workspace/` 保留原工作区文件，包括研究材料、章节、旧 todo、批次记录、附件和成稿。默认只为 `workspace/<项目>/output/final_note.md`、`workspace/output/final_note.md`、`output/final_note.md` 和根目录 `notes/`、`vault/` 中的 Markdown 生成规范化副本。研究材料、清单、章节、验收报告和中间稿留在工作区。其他成稿在 scan 和 plan 使用相同的 `--include-note "workspace/项目/output/专题.md"`，多个文件重复该参数。只将成稿实际引用且可定位的常见图片、文档和音视频等附件带入新库。核对未定位和有歧义的引用。`target/learnings/` 仅供复核，不激活旧经验。跳过符号链接、隐藏项（旧经验目录除外）、依赖缓存和常见凭据文件。查看排除清单，勿把输出当成整机备份。
- 已有命名运行按原样保留。能确认工作流类型、项目、阶段顺序和当前状态的旧 `todo.md` 在 `workspace/workflow-runs/` 另建命名运行。早期格式转换为 v1，补空确认表，沿用已记录的进度，不补造用户批准。冲突、无法识别的运行只留原件并列入待核对项。先核实运行依赖和旧绝对路径。需要接续时，在独立会话把 `WORKSPACE_PATH` 指向核对过的 `target/workspace`，读取命名状态并按原版本恢复。切换前保存迁移编号和计划绝对路径。
- 切勿直接运行旧项目的脚本或加载旧客户端配置。工具升级另用 `study:update`。核对完成后如需长期使用副本，单独备份到永久位置，避免日后回滚清除仍在依赖的文件。

## 回滚

先看本次预览的 `remove` 和 `keep`。确认范围后使用单独的 `rollbackConfirm`。副本或批次变化后重新预览。

```bash
npm run study:migrate -- rollback --run "编号"
npm run study:migrate -- rollback --run "编号" --confirm "回滚码"
```

只清理本次创建、文件标识和校验值都未变化的文件，以及本次创建且已经为空的目录。保留操作记录和原件，保留手动改过、替换或另外新增的文件，查看 `kept`。回滚中断后重新预览并继续。`rolled-back` 为终态。已另行发布的笔记、手工复制的内容、索引及工作流历史不在回滚范围内。丢失运行记录时不能可靠识别归属，请勿批量删除。

## Agent 使用同一条导入工作流

每阶段先读命名状态，用 `npm run workflow:state --` 启动。交付阶段产物后通过 `workflow:check`，等待用户真实确认，再 confirm 和 complete。审阅码只绑定版本。命令不能代替用户决定。

| 阶段 | 迁移模式操作 |
| --- | --- |
| P0 | 用 legacy-note-importer 和 workflow-orchestrator 创建或恢复 legacy-note-import-flow。新项目启动 P0 后运行 `npm run workflow:state -- "<状态文件>" mode P0 migrate "用户指定迁移范围"`。将目录、类型、目标、批次、原件保护写入 00_import_intent.md。 |
| P1 | scan 命令追加 `--state "<状态文件>"`，写出 01_inventory.md、inventory.csv。核对排除项和风险。 |
| P2 | plan 使用相同来源并追加同一个 `--state`，生成 02_migration_plan.md 和 migration.json。需要讨论分类时，先用独立计划试排，确定后再绑定状态。已有工作流产物不覆盖。展示逐项映射、风险和首批范围。用户确认后状态脚本绑定计划。 |
| P3 | 仅对已批准的编号执行 apply，分批时先 status 再 resume。完成自动校验后生成 03_batch_log.md。展示原文对照、附件、复核项和检查结果。阶段检查会重新核实原件和实际输出。 |
| P4 | 需要内容更新时另做工作区草稿，保持已验证副本稳定。用户同意跳过时先启动 P4 再按规则 skip。 |
| P5 | 明确交付位置，写 04_import_report.md，记录运行编号、清单、待复核项、索引与回滚范围。需要正式发布时按 [Obsidian 规范](obsidian/note-system.md)检查、确认目标与差异，再发布并核对附件与 MOC。 |

如果 P3 已被 block，先用 `npm run workflow:state -- "<状态文件>" resume P3 "阻塞解除依据"` 核实计划、原件和已有副本。再查 `status`，planned 使用首次 apply 流程，running 用 `study:migrate -- resume --run "编号"` 续批。仅中断未 block 时无需恢复工作流。

回滚需要另行取得用户明确确认。回滚后保留原工作流记录，未完成的工作流记录阻塞原因，重新规划使用独立项目。

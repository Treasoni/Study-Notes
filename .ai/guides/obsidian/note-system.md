# Obsidian Note System Rules

请先读取 .ai/guides/obsidian/note-style.md。教程和概念稿采用入门优先，命令清单与速查表按参考类精简。验收时同时复核该文档的写作清单和本阶段交付要求。

本项目最终笔记面向 Obsidian。美化、发布、更新、MOC 都应以 Obsidian 可用性为第一目标。

## User-Specified Destination

每次创建或发布笔记前必须确认目标位置：

```yaml
vault_path: "{用户指定的 Obsidian vault 根目录}"
note_folder: "{vault 内相对目录，如 Notes/Tech/React}"
asset_folder: "{可选，附件目录，如 Assets}"
moc_path: "{可选，MOC 文件，如 Maps/React MOC.md}"
publish_mode: copy | overwrite | patch
```

不要硬编码 Obsidian vault 路径。未提供时，先把最终笔记保存在项目工作区 `output/final_note.md`，并等待用户指定。

## Obsidian Formatting

1. 使用 YAML frontmatter 管理 `title`、`tags`、`created`、`updated`、`status`、`source_project`。
2. 双链只添加高价值概念，不要把每个名词都变成链接。
3. Callout 用于结构意义，不作为装饰：
   - `[!summary]` 总结
   - `[!note]` 核心概念
   - `[!tip]` 实践建议
   - `[!warning]` 易错点
   - `[!example]` 示例
4. 代码块必须带语言标识。
5. Dataview/Bases 只在用户 vault 支持时加入；不确定时保持普通 Markdown。

## MOC Rules

MOC 是目录型笔记，不应该复制正文。每次新增或更新笔记后，只追加或更新一条索引项：

```markdown
- [[笔记标题]] - 一句话说明 #tag
```

按主题分组，保持可扫描。不要在 MOC 中写长摘要。

## 草稿检查与发布顺序

1. 新建、合并、导入、更新、MOC 都先在工作区生成草稿。逐份运行 `npm run note:check -- <草稿> --report <报告.md>`。错误必须修复，警告需复核。需要实际预览时另加 `--preview-vault <已注册的测试库目录> --screenshot <新截图.png>`，只用用户指定的测试库，避免在正式库创建预览文件。若 CLI 不可用，明确告知未做真实渲染验证。
2. 展示草稿、验收要求对应的段落、未覆盖项及预览结果。未指定发布位置时保留工作区成稿。需要发布时先运行 `npm run note:publish -- <草稿> --to <目标.md>` 预览，目标父目录须已存在。若目标存在先展示差异。
3. 等用户明确确认草稿和目标，覆盖原文另需单独确认。新版学习 P6 须先记录阶段确认。其他场景逐项获得授权，在预览命令后追加 `--confirm <审阅码>`。仅覆盖时同时追加 `--replace <原文码>`。审阅码绑定目标和内容，无法代替实际用户同意。内容变化须重新检查并确认，写入失败不能推进阶段。
4. 发布后核对结果再 complete。新笔记仅在 P7 执行 MOC，保存 `output/moc-report.md` 记录路径及核对结果，用户不需要时按规则跳过 P7。

### 新版学习工作流 P6

状态包含 `review_contract: 1` 时，用同一状态文件和工作区成稿完成下列步骤。每次写入都等待用户实际确认。仅需保留工作区成稿时，单独执行 `npm run workflow:state -- "<状态文件>" confirm P6 "用户决定仅保留成稿" workspace-only`，核实后完成阶段。发布失败时停留在 P6，不能自行改为仅保留成稿。

```bash
npm run workflow:check -- "<状态文件>" P6 --draft
npm run note:publish -- "<项目>/output/final_note.md" --state "<状态文件>" --to "<目标.md>"
npm run workflow:state -- "<状态文件>" confirm P6 "用户确认草稿与目标" "<审阅码>"
npm run note:publish -- "<项目>/output/final_note.md" --state "<状态文件>" --to "<目标.md>" --confirm "<审阅码>"
npm run workflow:state -- "<状态文件>" complete P6
```

覆盖时仍需 `--replace`。写入成功后工具自动保存 `output/publication.json`，其中含本地路径和摘要，请勿提交。完成或继续后续阶段须能访问目标、附件和引用文件。若写入后未能保存回执，先核对实际文件，重新预览和确认，严禁手工填写回执。

### 批量 P5 和学习 P7

以下适用于 `delivery_contract: 1`。P5 和 P7 在逐项预览、授权、写入、复核和报告全部完成后，才做本阶段 confirm 和 complete。预览和写入都用同一状态文件。覆盖另加 `--replace <原文码>`，不可自行切换交付方式。

- 批量 P5 按[交付计划](../note-quality.md)逐份外发。示例为 `npm run note:publish -- "<项目>/normalized/A.md" --state "<状态文件>" --to "<目标.md>" --vault "<库根目录>"`。预览后向用户确认，原命令追加 `--confirm <审阅码>`。每次成功自动写入项目根目录下的 `publication-<摘要>.json`。中断时核对既有回执，继续未完成项。外部发布失败时禁止用汇总报告代替实际交付。
- 学习 P7 只在 P6 外部发布后按用户要求同步。先在 `output/moc_draft.md` 准备索引草稿，包含能解析到已交付笔记的普通链接或双链。用 `npm run note:publish -- "<项目>/output/moc_draft.md" --to "<目录笔记.md>" --vault "<与 P6 相同的库根目录>" --state "<状态文件>" --moc` 预览。获得授权后沿用原命令追加确认参数。程序写入 `output/moc-publication.json`，只承认本次审阅过的目录变化，其余关联文件仍需与 P6 一致。核对实际文件并写 `output/moc-report.md`。仅保留工作区或无需同步时，启动 P7 并按用户决定记录原因后跳过。

## 跨目录发布

预览默认以草稿和目标各自的父目录为范围。附件在上层、双链跨目录时明确指定已获授权的两个根目录。示例使用单独的测试库。

```bash
npm run note:publish -- "工作区/output/final_note.md" --to "测试库/网络/保活.md" \
  --source-root "工作区" --vault "测试库"
```

- 核对 Markdown 相对链接、双链嵌入、附件清单和正文差异。可复用相同内容，需复制的常见附件写到目标笔记旁的 `assets/`。同名不同内容时改用带摘要的文件名。正式写入使用支持硬链接的本地目录，附件校验通过后再写正文。
- 来源和目标库中同名笔记内容不同时，先向用户展示两条路径，改写链接消除歧义。用户明确选择目标库版本时，两次命令均加 `--use-target "保活原理"`，参数按引用路径逐项指定，可重复，省略标题锚点。`--allow-missing` 不能接受同名冲突。
- 关联笔记须单独审阅发布。多义目标请写明路径。缺失引用默认阻断，优先修复。用户明确同意保留未解析引用时，用 `--allow-missing` 重新预览并展示逐项警告。草稿检查中的阻断错误仍需先修复。
- 确认时沿用预览参数。草稿、附件、引用目标或原文发生变化需要重新预览。发布后在测试库核对阅读视图，特别是插件、HTML 内嵌和跨库路径。

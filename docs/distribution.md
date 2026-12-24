# 安装、升级与发布

## 个人安装

从可信的稳定仓库克隆，保留 main 跟踪 origin/main。在仓库根目录运行 `npm run study:doctor`，解决 FAIL 项后执行 `npm run study:init`。Windows 使用 PowerShell，macOS 和 Linux 使用终端。安装要求见 [README](../README.md)，可选采集环境另行安装。初始化不会打开任何 Obsidian 库。已有独立个人技能可保留。若占用了项目同名技能、角色或修改过受管配置，初始化会先检查差异，请先备份并解决冲突。

无配置时会在工具目录旁新建 `study-data`，并创建 Git 忽略的 `study.local.json`。个人经验目录为空时用仓库 `.learnings` 的内容初始化。不要在共享电脑上复用别人的数据目录。

首次初始化会先检查工作区。运行 `npm run --silent study:paths` 可查看安装后实际使用的位置。

- 仓库内的默认 `workspace` 只有普通文件时，会复制到数据目录下的空工作区，原件保留。目标已有空的目录结构也可使用。
- 已有命名运行、项目归属记录、交付计划或发布回执、整合计划或绑定工作流的迁移时，本地配置中的 `workspace` 会指向原工作区。请保留原目录及所在工具仓库的位置并单独备份。发布审阅码和回执包含绝对路径，移动后可能无法继续 P5、P6 或 P7。
- 若原工作区和目标工作区均有内容，即使运行编号或文件名不同也会停止，防止同一项目混入其他任务。核对两处数据后可用 `npm run study:init -- --data-dir "../study-data-new"` 另选空目录。
- 显式设置了 `WORKSPACE_PATH` 时沿用该路径，不自动复制。已有本地配置时重复执行初始化会沿用原配置，不再迁移文件。

下面的本地配置展示可选字段。相对路径以仓库为起点。

```json
{
  "dataVersion": 1,
  "dataDir": "../study-data",
  "vault": "../ObsidianVault",
  "preferences": {
    "review_mode": "auto",
    "style": "先给结论，再给一个实例",
    "synonyms": [["连接保活", "心跳", "keepalive"], ["消息代理", "broker"]]
  }
}
```

- 仓库外 `preferences/writing.json` 是私人偏好对象。当前任务的要求优先，然后依次为本地配置 preferences 和 writing.json。同义词用于候选分组，普通搜索保留原有查询含义。
- 显式工作区参数优先，其次为 WORKSPACE_PATH 环境变量、配置中的 workspace、dataDir/workspace。未初始化的开发副本继续读仓库内的 workspace 和 .learnings。使用 `npm run --silent study:paths` 检查，输出可能包含私人信息。
- vault 只作位置建议。仅从用户指定的目录读取笔记，不因配置过路径自动扫描。旧的绝对链接和自定义工作区不会被自动改写。
- `review_mode` 默认 `auto`，设为 `manual` 可逐阶段、逐章确认。任务中的“自动模式”或“逐步模式”优先于偏好。仅新任务读取默认值，恢复时使用运行中的记录，缺少字段的旧运行保持原流程。迁移模式保留人工计划确认。
- 正式库、工作区、偏好及经验需要自行定期备份。外部 cache 可以重建，升级备份不能代替整库备份。外部目录需要客户端拥有相应的读写权限。

## 从旧项目迁入

建议在独立的新安装中执行 `npm run study:migrate -- plan --source "../旧项目" --type legacy-project`。按[迁移指南](../.ai/guides/migration.md)确认后分批写入新目录，核对工作区、旧运行、经验和笔记库副本。不会替换当前使用者的数据或自动启用旧配置。新迁移记录位于个人目录的 migrations。初始化前已运行的迁移按原编号保留在原位置，若已绑定工作流则继续使用原工作区。升级前查看 `npm run study:paths`，备份列出的所有 `migrationRoots` 和另选的迁移目标。不要把私人迁移计划放入 Git。

## 接收更新

```bash
npm run study:update -- --preview
npm run study:update
```

更新器检查 Git 状态，从 origin 选择最高的稳定 vX.Y.Z 标签，忽略预发布标签。目标必须在远端 main 历史中并能从本地快进，包含版本说明和兼容的运行版本。预览只获取 Git 对象并显示摘要，不切换代码。当前没有标签时保持原版本。早于此命令的版本请参阅[兼容说明](../CHANGELOG.md)。

更新器先检查当前客户端配置，在独立克隆安装目标版本，遇到个人扩展同名时停止。切换前备份本地配置、经验、偏好、运行文件和原提交号到 dataDir/backups。只快进工具仓库，重新执行 ai:setup 和校验，并比对未结束的运行。数据格式不兼容时停止，等对应迁移工具和说明发布后再升级。已安装的可选采集环境仅在版本说明要求时手动更新。

若工作区有改动，先保存自己的开发工作，检查手改的生成文件和个人扩展。若预检安装失败，原检出不切换。快进后的本机安装失败，可检查环境后重试 `npm run ai:setup`。需要恢复时，在另一目录克隆可信仓库并检出备份 upgrade.json 的 previous 提交，保留当前数据和备份，先用独立副本核对运行。禁止强制重置或用旧备份覆盖新笔记。重新打开客户端后按运行文件恢复。

## 维护者如何升级 Rulesync

`package.json` 固定 Rulesync 的精确版本，`package-lock.json` 固定依赖树。安装使用 `npm ci`，启动器从本地包声明的 `bin.rulesync` 读取入口，版本不符时拒绝生成。`rulesync.jsonc` 的 `latest` 仅用于编辑器配置提示，遵循上游严格诊断要求。普通使用者按上面的 `study:update` 获取已验证的组合，无需单独更新全局工具。

1. 查看 [Rulesync 发布说明](https://github.com/dyoshikawa/rulesync/releases)，检查 Node.js 版本、CLI 参数、目标名称、生成目录和清理策略。用干净的独立开发分支试升级。用确切版本号代替下方的 X.Y.Z。
2. 安装候选依赖并先预览。`ai:setup` 会立即生成，首次比较前请先用以下命令。

```sh
npm install --save-dev --save-exact --ignore-scripts rulesync@X.Y.Z
npm run ai:preview
```

3. 确认差异后运行 `npm run ai:sync`、`npm run ai:check`、`npm test`。再生成一次，核对 Git 差异和 `tests/rulesync.test.mjs` 的结果。重点复核两个入口、九个技能、三个原生角色、Hook 触发次数、MCP 和私人扩展保留。提交候选后在隔离副本验证 `test:distribution`，等待三平台 CI。
4. 若不兼容，保持原发布版，用旧版依赖清单和锁文件在干净副本执行 `npm run ai:setup`，保留原副本差异供排查。不要手改 node_modules 或生成目录来修复上游行为。

学习流程放在 `.ai/` 和 `src/`。客户端差异优先用 Rulesync 已支持的配置字段，额外的校验和适配放在项目命令入口。遇到通用缺陷，先用不含任何真实笔记的最小样例编写失败测试，再按[上游贡献说明](https://github.com/dyoshikawa/rulesync#contributing)反馈。确有阻塞时再维护最小补丁或 Fork，记录基线版本、固定提交、许可声明、测试和移除条件。待上游发布修复后切回官方包并重跑相同测试。

## 维护者发布清单

1. 本项目采用 [MIT](../LICENSE)，仓库保持 `private: true`。更新 package.json、锁文件和 [CHANGELOG](../CHANGELOG.md)，校对[第三方条款](../THIRD_PARTY.md)。在干净开发副本执行 `npm run ai:setup`、`npm test`、`npm run study:release`、`npm run test:distribution`。最后一项在本地隔离仓库试装、重复初始化、模拟带标签升级及恢复运行。
2. 选择通过审查的已提交版本并导出到仓库外空目录。默认引用为 HEAD，允许指定标签或提交号。命令只读取相应 Git 对象，工作区和暂存区改动不会进入快照。`--silent` 可让标准输出仅含 JSON。

```sh
npm run --silent study:export -- --ref HEAD --output "../study-system-release"
```

3. 检查输出的路径清单、逐文件 SHA-256、执行权限、总摘要和检查结果。导出限于允许的源码、文档、示例和测试目录。个人工作区、客户端生成副本、缓存、历史方案与 Git 目录排除，经验及交接记录用公开模板替换。检查清单不能识别源码中所有私人文字，仍需人工核对公开内容、链接、授权和提交署名。
4. 私人开发历史曾包含 WorkBuddy 记录和作者邮箱。删除文件不会改变历史，开发仓库的 `--public` 检查会继续阻止公开。首次发布仅用核对过的快照建立独立 main 历史，采用适合公开的作者身份及 noreply 邮箱。后续先导出到新空目录，对比并同步到公开仓库的工作树，保留其 .git 及原有历史，审查删除项。切勿将开发仓库分支或标签复制到公开仓库。
5. 在独立发布仓库提交候选后重新执行安装、回归及本地升级验证。在 Linux 上另跑 `bash tests/distribution.sh` 和 `.ai/scripts/audit-secrets.sh --history`。用 `npm run study:release -- --public --tag v1.0.0` 核对拟发布的实际版本号。检查全部分支、标签和三平台 CI，按 README 单独验证 Obsidian 截图。只有维护者明确批准后才创建标签和 GitHub Release。CI 只做校验。

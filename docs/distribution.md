# 安装、升级与发布

本文适用于独立发行版。Study-Notes 集成版在原仓库运行 `npm run study:update` 仅检查上游提交，升级方法见[本库说明](study-notes.md#版本与回退)。

## 个人安装

从可信的稳定仓库克隆、解压正式发行包或通过 GitHub 模板建立个人仓库。在仓库根目录运行 `npm run study:doctor`，解决 FAIL 项后执行 `npm run study:init`。Windows 使用 PowerShell，macOS 和 Linux 使用终端。安装要求见 [README](../README.md)，可选采集环境另行安装。初始化不会打开任何 Obsidian 库。已有独立个人技能可保留。若占用了项目同名技能、角色或修改过受管配置，初始化会先检查差异，请先备份并解决冲突。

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

直接克隆、从正式版 ZIP 解压、用 GitHub 模板创建个人仓库，都在项目根目录执行相同命令。三种方式都要安装 Git 命令。解压目录无需初始化 Git 仓库。更新器只在你主动检查时查询维护者指定的公开仓库。日常笔记任务不会检查版本。

```sh
npm run study:update
```

先看目标版本、更新说明和文件列表，按提示查看详细差异。有冲突时逐项选本地、新版、手工编辑或取消。最后确认才会安装，直接回车、关闭输入或中断确认都会取消。成功后保存备份编号，重新加载 Codex 或 Claude Code。

### 助手和脚本

对助手说「检查更新」只会生成预览。脚本使用以下命令，把示例中的 P 编号替换为最新预览的 `preview` 值。编号保存在个人数据目录下的 updates 中。预览包含本地差异，请勿对外分享或提交。

```sh
npm run --silent study:update -- --preview --json
npm run --silent study:update -- --resolve P编号 --choose "local:README.md" --choose "remote:src/study.py" --json
npm run --silent study:update -- --apply P编号 --json
```

没有冲突时跳过第二条。出现冲突时，按 `conflicts` 和 `diffs` 逐项核对。`local` 保留本地，`remote` 使用目标版本。手工编辑请在返回的 `manualDirectory` 中按同一相对路径保存结果，再用 `--choose "manual:README.md"`。每次解决冲突后请使用返回的新编号。恢复场景的目标版本是备份。未解决的冲突会阻止写入。

`--preview` 和 `--resolve` 不安装，`--apply` 表示已审阅并确认指定预览。无终端输入时，无参数命令遇到待确认更新会退出并返回 2，原来直接调用升级的脚本需改为显式确认。检查或写入发生错误时返回非零状态。助手只在用户确认最终差异后执行应用命令。

预览固定目标版本、提交、内容和本地状态。即使后来发布新版也不会自动改装。文件、配置、分支或未完成运行变化后须重新预览。只选择正式发布的最高稳定版本，不降级。网络失败、未配置来源、附件不完整或版本不兼容时保留当前安装。

### 文件合并和个人内容

首次初始化在本机记录模板摘要。首次手动更新时按可信原版、初始摘要或原始提交核实基线。后续使用上次成功安装的官方原文比对。官方仓库的干净 main 可以快进，其他安装逐文件更新，不改个人仓库远端、不提交、不推送。涉及已暂存的修改时先保存自己的工作。

- 本地未改的文件跟随正式版。仅本地修改的文件保留。双方都修改的文本先做三方合并，无法自动解决时显示冲突。请检查自动合并的语义。
- 同名新增、删除与修改并存、双方改过二进制文件等需人工选择。公共规则和角色维护在 `.ai/`，客户端输出由 Rulesync 生成。发现手改生成物或同名个人扩展时先处理差异。
- 保留个人配置、工作区、正式笔记库、经验和自己的扩展。发布快照中的开发交接及经验模板只用于初始安装。升级备份无法代替个人数据和整库备份。

### 旧安装一次性接入

从可信的新正式发行包解压到独立目录，进入新版根目录运行。将示例相对路径换成旧安装目录。

```sh
npm run study:update -- --adopt "../旧项目"
```

如果能核实最初使用的正式版本，可以追加 `--base v1.0.0` 指明原版，必须与实际起点一致。同一版本号可能对应多个开发快照，请勿猜测。脚本先在命令末尾加 `--preview --json`，后续保留同一 `--adopt` 路径，用 `--resolve` 或 `--apply` 和预览编号操作。

无法核实旧版时，逐项处理差异后在旧目录旁建立新副本。尚无个人数据配置的旧安装也使用独立副本。旧目录和原有工作区绑定保留，请核对输出目录、独立个人扩展与工作区后再使用。不要同时编辑两份安装共享的笔记。之后可以直接运行普通更新命令。

### 恢复

写入前在个人数据目录的 backups 下保存配置、经验、偏好、运行记录、受管文件和权限。将 B 编号替换为实际备份编号，核对差异后按提示确认。

```sh
npm run study:update -- --restore B编号
```

恢复只处理本次升级涉及的模板变更，之后的修改会提示冲突。客户端输出重新生成，个人笔记和 Git 历史不回退。快进后恢复旧文件会在当前分支留下文件差异。安装中断时先检查备份和 Git 状态。若当前工具无法启动，可以在独立新版目录对原安装使用 `--adopt "../旧项目" --restore B编号`。依赖异常时核对文件和锁文件后重跑 `npm run ai:setup`。避免强制重置或用旧备份覆盖新笔记。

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

在首次导出前，将独立公开仓库的 `组织名/仓库名` 写入 `package.json` 的 `study.releaseRepository`，后续版本保持一致。也可通过环境变量 `STUDY_RELEASE_REPOSITORY` 显式指定可信源。尚未确定仓库时保留空值，更新器会提示配置。测试专用的 `STUDY_RELEASE_DIR` 优先级最高，仅用于可信本地模拟目录，正常使用时请勿设置。

1. 本项目采用 [MIT](../LICENSE)，仓库保持 `private: true`。更新 package.json、锁文件和 [CHANGELOG](../CHANGELOG.md)，校对[第三方条款](../THIRD_PARTY.md)。在干净开发副本执行 `npm run ai:setup`、`npm test`、`npm run study:release`、`npm run test:distribution`。最后一项在本地隔离仓库试装、重复初始化、模拟带标签升级及恢复运行。
2. 选择通过审查的已提交版本并导出到仓库外空目录。默认引用为 HEAD，允许指定标签或提交号。命令只读取相应 Git 对象，工作区和暂存区改动不会进入快照。`--silent` 可让标准输出仅含 JSON。

```sh
npm run --silent study:export -- --ref HEAD --output "../study-system-release"
```

3. 检查输出的路径清单、逐文件 SHA-256、执行权限、总摘要和检查结果。导出限于允许的源码、文档、示例和测试目录。个人工作区、客户端生成副本、缓存、历史方案与 Git 目录排除，经验及交接记录用公开模板替换。检查清单不能识别源码中所有私人文字，仍需人工核对公开内容、链接、授权和提交署名。
4. 私人开发历史曾包含 WorkBuddy 记录和作者邮箱。删除文件不会改变历史，开发仓库的 `--public` 检查会继续阻止公开。首次发布仅用核对过的快照建立独立 main 历史，采用适合公开的作者身份及 noreply 邮箱。后续先导出到新空目录，对比并同步到公开仓库的工作树，保留其 .git 及原有历史，审查删除项。切勿将开发仓库分支或标签复制到公开仓库。
5. 在独立发布仓库提交候选后重新执行安装、回归及本地升级验证。在 Linux 上另跑 `bash tests/distribution.sh` 和 `.ai/scripts/audit-secrets.sh --history`。用 `npm run study:release -- --public --tag v1.0.0` 核对拟发布的实际版本号。检查全部分支、标签和三平台 CI，按 README 单独验证 Obsidian 截图。只有维护者明确批准后才创建标签和 GitHub Release。CI 只做校验。


### 制作正式发布附件

在干净的独立公开仓库中，针对已审查的提交执行以下命令。将示例版本替换为本次发布版本，输出目录应在仓库外且为空。

```sh
npm run study:release -- --public --tag v1.0.0 --bundle "../release-assets/v1.0.0"
```

把 `study-system.zip` 和 `study-release.json` 作为同一 GitHub Release 的附件，保留文件名。核对标签指向命令打印的提交，上传附件后再将草稿正式发布。打包命令只生成本地附件。请保留历史正式版和附件供旧用户核对原文。不要替换已发布版本的文件。

客户端通过 [GitHub Releases 接口](https://docs.github.com/en/rest/releases/releases#list-releases) 查询已发布记录，忽略草稿、预发布和没有正式记录的标签。检查标签对应提交、ZIP 摘要、逐文件清单和兼容范围。真实仓库联调时，用旧版副本分别验证三种安装的预览、取消和确认，不在开发目录执行实际更新。

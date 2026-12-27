# 在 Study-Notes 中使用 Study System

## 从本仓库开始

Obsidian、Codex 和 Claude Code 共用仓库根目录。使用 Git、Node.js 24.15 或更高的 24.x 版本、npm 和支持 SQLite FTS5 的 Python 3.9 以上版本。工具还支持 Node.js 22.22.2 以上的 22.x 或 26 以上版本。新电脑首次使用请核对脚本与插件，暂缓开启自动推送。

```sh
npm run ai:setup
npm run --silent study:paths
npm run notes:verify
git config --local core.hooksPath .githooks
```

从根目录打开客户端。状态默认在 `workspace/workflow-runs`，经验沿用 `.learnings`。无需本机路径配置。若路径异常，检查 WORKSPACE_PATH 和本机 study.local.json。技能与角色从 .ai 生成，修改后依次执行 `npm run ai:preview`、`npm run ai:sync` 和 `npm run ai:check`。本地设置、依赖、缓存及迁移日志不会随新配置提交。

## 多设备同步

换设备前先保存、提交并推送，另一台拉取完成后再打开库。两台设备不要同时续写同一篇笔记或运行同一个工作流。Git 会同步工作流进度，锁文件只在本机生效。

笔记、附件、工作区草稿、经验、主题、快捷键、书签、插件代码和启用列表继续同步。Obsidian Git、Terminal、Notebook Navigator 和 Excalidraw 各自的 `data.json` 留在本机，包括文件里的个人偏好。Excalidraw 画稿照常同步。

### 旧库首次切换

1. 暂停各设备的自动同步并关闭 Obsidian。把各设备的上述四份配置分别备份到库外，保留各自的插件目录名。其他设备首次拉取取消跟踪的提交时，Git 可能删除旧配置，或因本地修改而中止。
2. 在主电脑的仓库根目录用 zsh 或 Bash 预览。确认只有系统元数据、插件配置与缓存、工作流锁后，再执行第二条命令。若结果为空，跳过清理。

```sh
git ls-files -ci --exclude-from=.gitignore -- ':(glob)**/.DS_Store' 'Icon?' .obsidian/plugins workspace/workflow-runs/.locks

git ls-files -ci --exclude-from=.gitignore -z -- ':(glob)**/.DS_Store' 'Icon?' .obsidian/plugins workspace/workflow-runs/.locks |
  git rm --cached --pathspec-from-file=- --pathspec-file-nul
git diff --cached --stat
```

3. `--cached` 保留主电脑上的文件。核对暂存区和待推送的提交后，将删除记录与 `.gitignore` 一起提交并同步。其他设备拉取后按需恢复自己的配置，确认自动同步设置再开启插件。若出现冲突，先保留本地改动，避免强制覆盖。

## 数据与验证

[修复稿目录](../workspace/import-study-notes/修复稿目录.md) 收录工作区可读副本。历史运行目录保存只读用途的兼容副本，供比对与审阅。原运行始终是原有流程的依据。未新增用户批准，未自动恢复任务。旧稿保留原来内容，未做时效更新。

`npm test` 检查工作流、工具和暂存区，`npm run notes:verify` 核对修复稿、指定链接和兼容记录。单独运行 `npm run audit:project` 检查完整工作树，`npm run audit:history` 检查历史。完整检查包括归档资料，CI 独立执行。提交前核对暂存范围。若审计告警涉及原始资料，保留证据，核对来源并在解决前暂缓上传。不要直接运行工作区内收集的第三方脚本。

## 文件夹整理

需要合并重复笔记时，指定文件夹和阅读需求，按[整理与恢复步骤](../.ai/guides/consolidation.md#整理文件夹并减少笔记数量)审阅。用仓库根作为库根时，查链会跳过工作区、工具和项目说明。归档目录位于库根旁，只有确认预览后才写入。请保留归档中的原件和回执，以便恢复。

## 版本与回退

当前集成自 [Treasoni/study-system 的 c8dce5a](https://github.com/Treasoni/study-system/commit/c8dce5a9b5701ceb342e3513d595e4de18b2b249)。这是上游开发提交。入口、源码、依赖锁及可复用工具随 Study-Notes 维护。MIT 仅适用于对应软件，第三方许可见 [THIRD_PARTY](../THIRD_PARTY.md)。

手动运行 `npm run study:update`，或用 `npm run --silent study:update -- --preview --json` 获取结构化结果。命令只读比较 [集成基线](../tools/study-system.commit) 与上游 main，不检查本地文件是否被编辑。返回 `current` 表示提交号相同，`different` 表示需要核对 `compare` 中的差异。网络失败时保留原状。

用户要求更新后，从当前提交创建新分支，在独立目录比较两个上游提交，按文件合入工具、文档和测试。保留本库技能、写作约定、工作区、经验与 Git 绑定，更新基线并同步双端入口。运行 `npm test`、`npm run notes:verify` 和版本检查。独立版的初始化、按预览编号安装和恢复流程仅用于[独立安装](distribution.md)，请勿在本库初始化外部数据目录。

本次升级前的提交是 `24eddce9`，对应上游 `df8c87f`。此前的提交 `3d39946a`，对应上游 `a275d75`。再上一版 `a3e8a0b5` 对应上游 `0774f14`。首次集成前的提交是 `49496260`。回退时先关闭本库自动同步并保存所有改动，在独立克隆检出该提交核对数据。不要在当前库直接强制切换，生成文件与旧版的已跟踪配置可能同名。需回退时先备份生成目录和本机设置，再用经核对的旧配置恢复。请勿重写远端历史。

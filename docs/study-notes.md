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

## 数据与验证

[修复稿目录](../workspace/import-study-notes/修复稿目录.md) 收录工作区可读副本。历史运行目录保存只读用途的兼容副本，供比对与审阅。原运行始终是原有流程的依据。未新增用户批准，未自动恢复任务。旧稿保留原来内容，未做时效更新。

`npm test` 检查工作流、工具和暂存区，`npm run notes:verify` 核对修复稿、指定链接和兼容记录。单独运行 `npm run audit:project` 检查完整工作树，`npm run audit:history` 检查历史。完整检查包括归档资料，CI 独立执行。提交前核对暂存范围。若审计告警涉及原始资料，保留证据，核对来源并在解决前暂缓上传。不要直接运行工作区内收集的第三方脚本。

## 版本与回退

集成自 [Treasoni/study-system 的 a275d75](https://github.com/Treasoni/study-system/commit/a275d7540602a106538b0f24835d2a2cfb3f8b58)。入口、源码、依赖锁及可复用工具随 Study-Notes 维护。MIT 仅适用于对应软件，第三方许可见 [THIRD_PARTY](../THIRD_PARTY.md)。独立发行版的 study:init、study:update、study:release 与本仓库的资料跟踪方式不同。本库升级时在新分支比较上游代码，保留自有技能、工作区与 Git 绑定。

本次升级前的提交是 `a3e8a0b5`，对应上游 `0774f14`。首次集成前的提交是 `49496260`。回退时先关闭本库自动同步并保存所有改动，在独立克隆检出该提交核对数据。不要在当前库直接强制切换，生成文件与旧版的已跟踪配置可能同名。需回退时先备份生成目录和本机设置，再用经核对的旧配置恢复。请勿重写远端历史。

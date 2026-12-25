# Study System 项目概览

## 用途

在 Codex 或 Claude Code 中生产、导入和更新 Markdown 学习笔记。交接时先读[当前进度](progress.md)和[任务表](tasks.md)，再检查 Git 分支与未提交改动。两端共享 Git 中的说明和资源。切换机器或分支前，需让接手方获得同一版本的文件。

## 使用入口

Study-Notes 的日常入口见[使用说明](../study-notes.md)。工具与笔记共用根目录，使用 `npm run ai:setup` 初始化。按需用 `npm run study:update` 检查上游，获准后在新分支集成。独立工具发行说明仅供上游维护参考。

可用[日常使用入口](../../README.md#日常使用入口)或自然语言描述目标。新主题、旧笔记导入、多篇笔记更新分别由[路由表](../../.ai/guides/workflow-routing.md)选择流程。单篇整理按要求修改，更新通读全篇并局部替换过时内容。原文件明确时，预览并授权后写回。[文件夹整理](../../.ai/guides/consolidation.md#整理文件夹并减少笔记数量)支持合并去重、修复相关链接和库外归档。默认自动完成工作区草稿，可选逐步确认。未指定 Obsidian 位置时，产物先留在工作区。

新版学习运行在确认学习目标后与写作前查重，在大纲或资料确认时展示样稿。P5 单独展示学习验收报告。旧笔记导入可选择规范化、[迁移旧库或旧项目](../../.ai/guides/migration.md)、按问题整合。发布前核对草稿检查和差异。项目保留本库扩展技能。通过 `research-planner` 启动笔记，通过 `workflow-orchestrator` 恢复笔记，通过 `digest` 复盘或维护经验库。其他项目可以独立使用[安装模板](../../tools/agent-templates/README.md)。

开发者可从[架构](architecture.md)了解目录边界，查阅[决策](decisions.md)、[问题](issues.md)和[变更](changelog.md)。安装条件与命令见[项目说明](../../README.md)。

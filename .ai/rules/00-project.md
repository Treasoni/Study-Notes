---
root: true
targets: ["*"]
description: Study System 项目协作及工作流入口
---

# Study-Notes

先读 .ai/guides/workflow-routing.md 和 .ai/guides/project.md 并遵循其完整规则。项目命令、文件修改或外部调用前先按原始请求判断路由。必选工作流先读对应定义、恢复或创建命名状态，逐阶段读状态并用 npm run workflow:state 启动、按模式审阅和完成（自动审阅用 review，用户确认用 confirm），禁止代替用户确认、手改状态或跳步。未指定发布位置时只写工作区。单篇修改原文须预览并获授权。文件夹合并去重按 .ai/guides/consolidation.md 执行，明确确认后才写回、修复链接和归档。

根目录执行 npm run ai:setup。工作区和经验保留在 workspace 和 .learnings。正式笔记、MOC 和历史记录须原位保护。写作遵循 .ai/guides/obsidian/note-style.md。技能见 .ai/guides/common/skill-invocation.md。默认不读其他客户端的私有目录。通过 .ai 和 Rulesync 维护项目配置，依次执行 npm run ai:preview、npm run ai:sync、npm run ai:check。不得修改全局配置。

开发前核对 Git 状态，读取 docs/ai/progress.md、docs/ai/tasks.md。按需读 docs/ai/overview.md、docs/ai/architecture.md、docs/ai/decisions.md、docs/ai/issues.md、docs/ai/changelog.md。按指南登记和交接。不得覆盖他人的改动、上传本机配置或未经许可提交、推送。

仅在用户要求检查工具更新时运行 `npm run --silent study:update -- --preview --json`。本库按 docs/study-notes.md 比较上游提交，获准更新后在新分支集成，保留本库扩展与数据。普通笔记任务不检查版本。

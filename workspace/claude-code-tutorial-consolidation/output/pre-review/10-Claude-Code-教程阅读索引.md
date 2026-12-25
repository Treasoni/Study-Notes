---
title: "Claude Code 教程阅读索引"
tags: [claude-code, 教程]
created: 2026-12-24
updated: 2026-12-24
status: draft
source_project: claude-code-tutorial-consolidation
---

# Claude Code 教程阅读索引

第一次用，从第 1 篇开始跑通一个小任务。已经在使用时，直接按遇到的问题选篇，不必按顺序读完九篇。

| 你现在要做什么 | 看哪篇 | 要带走的判断 |
| --- | --- | --- |
| 安装、登录并完成第一个项目任务 | [01 · 从安装到完成第一个任务](../../consolidation/cf4215c1adf902ee/merge_draft.md) | 能启动、能限制改动范围、会看差异。 |
| 续聊、开会话分支或撤回改动 | [02 · 会话恢复与回退](../../consolidation/e00afd48f59c9a64/merge_draft.md) | 先分清要恢复对话还是文件。 |
| 设置没有生效或模型不对 | [03 · 配置与模型选择](../../consolidation/de6fe3f759c36a38/merge_draft.md) | 先确定作用范围，再核对实际生效值。 |
| 希望 Claude 熟悉团队和项目约定 | [04 · 项目规则与记忆](../../consolidation/5c923c803931aa4e/merge_draft.md) | 区分团队规则、路径规则、自动记忆和强制检查。 |
| 想复用一套提示词或检查流程 | [05 · 斜杠命令和 Skills](../../consolidation/3bc7f3f46646c0ee/merge_draft.md) | 先试现有命令，反复用的任务再封装。 |
| 需要自动触发、对外连接或团队分发 | [06 · Hooks、插件与 MCP](../../consolidation/9ee5ba1ee77b2ec0/merge_draft.md) | 触发、分发、工具接入解决三类问题。 |
| 一项工作太大，想拆成多项执行 | [07 · 子代理与动态工作流](../../consolidation/ca6bbf42b11f0595/merge_draft.md) | 先试小规模委派，最后再做多阶段编排。 |
| 想让检查自动重复 | [08 · 定时任务](../../consolidation/239ebd2e8beec038/merge_draft.md) | 先决定终端关闭后还要不要运行，再挑调度方式。 |
| 重复发送长材料，想确认是否复用 | [09 · 提示缓存](../../consolidation/6ccd0308e12fbc1b/merge_draft.md) | 用缓存读写指标验证，不凭主观速度判断。 |

## 三条最短路线

- **第一次上手**：01 → 02。先自己验收一个小改动，再学怎么续聊和回退。
- **团队落地**：03 → 04 → 05；需要打包或接外部服务时才看 06。
- **高级使用**：按问题选 07、08 或 09。不因为功能存在就开启并行、调度或扩大权限。

## 草稿状态

第 01–10 篇已通过组审阅。可直接使用[新的工作区阅读索引](../../consolidation/e6f7456b86ac8e2b/merge_draft.md)；正式目录内的原索引仍未变更。所有内容保留在工作区，现有 MOC 与排序规则不改动。要看逐篇取舍和核验边界，见 [整合对照与核验记录](整合对照与核验记录.md)。

## 原笔记与核验范围

- [Claude Code 教程 MOC](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/Claude%20Code%20MOC.md)
- [Sortspec - Claude Code 教程](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/sortspec.md)

供预审。核验日期 2026-12-24：新索引仅做本地链接静态检查，未替换原 MOC。

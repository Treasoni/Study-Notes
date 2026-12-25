---
title: Claude Code 会话恢复与回退
tags: [claude-code, 会话管理, checkpoints]
created: 2026-12-24
updated: 2026-12-24
status: draft
source_project: claude-code-tutorial-consolidation
---

# Claude Code：会话恢复与回退

想把昨天的任务接着做，用恢复会话；想换个方案但保留原对话，用会话分支；想撤掉 Claude 的文件修改，才考虑回退。**恢复对话不等于恢复文件，会话分支也不等于 Git 分支。**

> [!tip] 把聊天和文件看成两本账
> 会话是项目里的聊天记录；工作区是你磁盘上的文件。把聊天翻回昨天，不会让文件自动回到昨天。检查点（Checkpoint）才是 Claude Code 为受跟踪编辑留下的恢复点，也不是整个目录的备份。

## 先选你要恢复的东西

| 我现在想做什么 | 用哪个入口 | 注意什么 |
| --- | --- | --- |
| 接着做刚才的任务 | 在原项目终端运行 `claude --continue` | 打开该目录最近的会话；不会把磁盘文件还原到旧状态。 |
| 从历史里找某一次对话 | 终端运行 `claude --resume`；已经在会话里则用 `/resume` | 先核对是不是正确的项目目录；知道会话名或 ID 时也可以直接指定。 |
| 保留原对话，再试一条路线 | 会话内用 `/branch`；终端恢复时加 `--fork-session` | 得到独立的会话历史，不自动复制文件，也不会替你创建 Git 分支。 |
| 任务不变，只是对话太长 | 先用 `/context` 查看占用，再用 `/compact` | 压缩成摘要以腾出可用上下文；不是撤销。 |
| 切到无关的新任务 | 在会话里用 `/clear` | 开启新对话，不删除旧记录、不撤回文件；旧会话要还能被找到才可恢复。 |
| 撤回一段对话或一部分文件编辑 | 用 `/rewind` 打开菜单，选提示轮次和恢复范围 | 确认选的是「只回退对话」「只恢复代码」还是「两者都做」。 |

命令及行为参见 [官方会话管理](https://code.claude.com/docs/en/sessions)、[命令参考](https://code.claude.com/docs/en/commands)和[检查点说明](https://code.claude.com/docs/en/checkpointing)。

## 两个容易选错的场景

**清空对话后才发现还得接着做。** 用 `/resume` 找上一段对话，不要在新对话里反复猜之前说了什么。如果是在同一个 Claude Code 进程里刚用过 `/clear`，回退菜单还可能显示上一会话入口；退出进程或恢复过其他会话后，不再依赖这个快捷入口。见 [如何找回清空前的会话](https://code.claude.com/docs/en/checkpointing#rewind-past-a-cleared-conversation)。

**想对比方案 A、B。** 如果只是比较思路，复制对话就够；如果两条路线都要改代码，先把磁盘文件分开，例如使用两个 Git worktree（同一仓库的独立目录）。`/branch` 切进一条新对话，`/fork` 通常用于后台副本，具体行为还取决于 agent view 是否开启，别把二者当同义词。见 [会话分支](https://code.claude.com/docs/en/sessions#branch-a-session)与[命令参考](https://code.claude.com/docs/en/commands)。

## 动手实践：分清「回到旧对话」和「回到旧文件」（新手可先看流程）

只在干净的练习仓库中试。先用 `git status --short` 和 `git diff` 记录起点，再让 Claude 用编辑工具只改一处 `README.md`，然后确认差异确实只有这处。下面任选一条；如果想两条都试，各自从干净起点重新做一次。

- **保留 README 的修改，只重新提问：**用 `/rewind` 选中那轮提示，只回退**对话**，然后再看一次 `git diff`，文件应保持刚才的样子。要保留这次对话回退，退出前再发送一条提示。
- **撤掉文件变更，保留对话：**先确认对应检查点确实列出了文件改动，保留需要的内容，再选择只恢复**代码**。如果菜单没有代码恢复选项，不要猜测已经还原；先停下核对文件和 Git 差异。

> [!warning] 恢复代码之前，先保护已有修改
> 文件只被 Bash 命令改过时，检查点不会据此开始追踪；如果 Claude 已用编辑工具碰过该文件，之后的 Bash 修改也可能被撤掉。恢复还可能覆盖该文件在检查点之后的手改，符号链接和硬链接则会被跳过。长久版本和多人协作仍交给 Git，不要把 `/rewind` 当全目录撤销。见 [官方回退限制](https://code.claude.com/docs/en/checkpointing#limitations)。

## 进阶排错（新手可跳过）

- **能打开旧对话，但启动选项没跟回来。** 常规恢复后可能需要重新传 `--add-dir`、`--mcp-config` 等启动参数；已运行的后台会话是另一种情况。按 [官方恢复说明](https://code.claude.com/docs/en/sessions#flags-to-pass-again-when-you-resume) 核对，不照搬旧命令。
- **压缩后忘了关键限制。** 用 `/compact` 附上要保留的内容，例如「保留已验证的报错、排除过的原因和下一步」，压缩后再检查摘要。项目长期要求应有独立记录，不靠一个对话跨任务记住。不要用旧笔记的 token 数字估算本次开销，先在当前会话看 `/context`。见 [上下文窗口指南](https://code.claude.com/docs/en/context-window)。
- **会话能打开，但提示不能还原文件。** 对话记录在，不代表文件快照也在；检查点也有清理和跟踪限制。按 [检查点文档](https://code.claude.com/docs/en/checkpointing#automatic-tracking) 与 Git 状态排查。

## 原笔记与核验范围

- [原会话管理笔记](../../../../AI学习/Claude%20Code%20教程/02-基础功能/Claude%20Code%20会话管理.md)：保留多项目切换、团队记忆和独立调试会话案例。
- [原 Checkpoints 指南](../../../../AI学习/Claude%20Code%20教程/03-进阶应用/Claude%20Code%20Checkpoints%20使用指南.md)：保留安全重构、探索不同实现和故障排除的详细案例。

2026-12-24 对照官方文档核验了恢复与分支命令、清空与压缩、回退选项和文件跟踪边界；未在本机运行 Claude Code，也没有执行任何文件回退。

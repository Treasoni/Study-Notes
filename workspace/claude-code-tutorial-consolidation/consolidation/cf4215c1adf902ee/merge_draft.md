---
title: Claude Code 从安装到完成第一个任务
tags: [claude-code, cli, 入门]
created: 2026-12-24
updated: 2026-12-24
status: draft
source_project: claude-code-tutorial-consolidation
---

# Claude Code：从安装到完成第一个任务

第一次用 Claude Code，不用先配置模型、插件或自动化。选一个自己熟悉的小项目，让它先读懂项目，再只改一行 README；最后你能说清改了什么、凭什么这样改，就算跑通了。

> [!tip] 把它当成坐在旁边的新同事
> 你让新同事看哪个文件、要改到什么程度，越明确越好。CLI 是用终端文字命令操作 Claude Code 的界面；从项目目录启动，比在主目录里随口让它“看看我的项目”更容易控制范围。

## 先分清两种输入

| 输入位置 | 例子 | 用途 |
| --- | --- | --- |
| 系统终端，还没进入 Claude Code | `claude --version`、`claude --permission-mode default` | 查看版本、启动一次会话 |
| 已进入 Claude Code 的对话框 | 普通中文请求、`/help` | 描述任务、查看当前会话可用命令 |

第一次先用**交互模式**：你能逐轮提问，并在需要时处理权限提示。`claude -p` 是执行一次请求后退出的非交互方式，适合之后写脚本，不是本次练习入口。参见 [CLI 参考](https://code.claude.com/docs/en/cli-reference)。

## 动手实践：装好、读懂、改一处

### 1. 安装并验证

从 [Anthropic 官方快速入门](https://code.claude.com/docs/en/quickstart#step-1-install-claude-code) 复制**与你的系统和终端匹配**的安装命令。Windows 的 PowerShell 和 CMD 是不同终端，不要把两套命令混用。安装结束后开一个新终端窗口：

```bash
claude --version
```

看到版本号才算通过安装检查；这一步不能证明已经登录。首次进入 Claude Code 后按提示登录；团队统一管理的账号或云服务接入按管理员提供的方式配置。**跳过首启引导不等于完成身份验证**，遇到登录问题优先查 [官方认证说明](https://code.claude.com/docs/en/authentication)，不要从旧示例里复制令牌或登录状态配置。

### 2. 先让它读，不让它改

用一个可信、可检查改动的项目练习。进入目录后先用 `git status --short` 看工作区。如果 README 已有未提交的改动，不要清掉它们，换个干净的练习项目。把示例路径换成自己的项目目录：

```bash
cd "你的项目目录"
claude --permission-mode default
```

这里显式选 **Manual（手动）** 模式；参数值里的 `default` 指该模式，不表示直接输入 `claude` 一定会进入手动模式，也不保证每次读取都会弹窗。启动后看一下界面显示的模式；碰到请求执行你没预料到的命令或访问其他目录时，先不批准。参见 [官方权限模式说明](https://code.claude.com/docs/en/permission-modes#which-mode-a-session-starts-in)。

输入一条可以验收的请求：

> 先只读当前项目的 README 和目录结构，不修改文件、不安装依赖。请说明这个项目做什么，并给出项目文档里写的启动方式。找不到就说找不到，不要猜。

用 README 核对它给的路径和命令，不需要实际运行项目。如果它没找到启动方式，不凭猜测继续，让它说明查过哪些文件。

### 3. 让它只改一处，再看差异

选一个自己能验证的文档问题，例如 README 的项目简介少了一句用途说明。在同一会话提出：

> 把你刚才确认的项目用途浓缩成一句话，只修改 README 的开头简介。不要改其他文件，也不要提交。完成后告诉我改了哪一段。

回到系统终端，或另开一个位于同一项目目录的终端，检查结果（示例文件名为 `README.md`）：

```bash
git status --short
git diff -- README.md
```

验收只问三件事：**是不是只改了允许的文件？内容有无事实错误？改动是否超出一处？** 对照第 2 步记下的文件状态；如果出现意外改动，先停下来确认，不急着提交。

## 卡住了再看：排错与进阶（新手可跳过）

| 现象 | 下一步 |
| --- | --- |
| 提示找不到 `claude` | 开新终端再试；仍失败就按 [安装排错](https://code.claude.com/docs/en/troubleshoot-install) 查安装路径与 PATH。PATH 是终端查找命令时会检查的目录清单。 |
| 能看到版本号，但登录失败或下载超时 | 先按错误区分账号授权和网络问题；企业代理、证书和放行要求看 [官方网络配置](https://code.claude.com/docs/en/network-config)。优先走受支持的方式，不把旧镜像或本机代理端口当默认配置。 |
| 想用 npm 或其他包管理器 | 只在有需要时看 [官方安装选项](https://code.claude.com/docs/en/setup#advanced-installation-options)，按对应渠道查依赖和更新方式；旧文里的 Node.js 要求不要套到所有安装方式。 |
| 不确定当前有哪些命令 | 在会话里输入 `/help`。本文没重排完整命令表，常用快捷键和进阶参数仍可查下方原笔记。 |

## 继续阅读

- [原入门指南：平台与网络安装排错](../../../../AI学习/Claude%20Code%20教程/01-入门/如何使用Claude%20code.md#七、常见问题与坑)——收录原有环境经验，历史命令不等同于官方建议。
- [原 CLI 参考：标志、输出格式与脚本示例](../../../../AI学习/Claude%20Code%20教程/02-基础功能/Claude%20Code%20CLI%20完整参考.md)——查具体参数，不用现在全学。
- [原常用功能：快捷键与组合用法](../../../../AI学习/Claude%20Code%20教程/02-基础功能/Claude%20Code%20常用功能.md)——按需查找，版本敏感条目对照当前版本和官方文档。

> [!note] 核验范围
> 2026-12-24 对照官方文档核验了安装入口、认证入口、启动方式、权限模式和内置帮助；未在本机安装、登录或运行示例。原笔记中的第三方镜像、端点与具体网络配置未实测，不作为本篇推荐。

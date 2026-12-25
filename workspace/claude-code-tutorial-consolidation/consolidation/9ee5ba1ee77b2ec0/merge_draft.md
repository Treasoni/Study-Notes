---
title: "Claude Code：Hooks、插件与 MCP 怎么选"
tags: [claude-code, 教程]
created: 2026-12-24
updated: 2026-12-24
status: draft
source_project: claude-code-tutorial-consolidation
---

# Claude Code：Hooks、插件与 MCP 怎么选

这三样东西解决的是三个问题：**什么时候触发、怎么分发、怎么接外部工具。** 先问缺哪一项能力，选能解决它的最小扩展，而不是先装一套插件再找用途。

把 Claude Code 当成工作台：Hook 是工序前后的自动开关；插件是可以整包发给同事的工具箱；MCP 是工具台和外部系统之间的接口。工具箱能装开关和连接器，但不是外部服务本身。

| 需求 | 先看什么 | 验收时看什么 |
| --- | --- | --- |
| 想在某个工具调用前或后做检查或提示 | Hook，按事件和匹配条件触发 | 该触发时才触发，脚本失败和工具失败能区分。 |
| 想让多个人安装同一套命令、Skills 或配置 | 插件，将扩展按版本打包 | 来源、版本与实际启用组件清楚，能单独停用。 |
| 想让 Claude 访问已有工单、文档等工具 | MCP（Model Context Protocol）服务 | 是否连的是期望服务，只拿到了任务所需的权限。 |

以 [Hooks 参考](https://code.claude.com/docs/en/hooks)、[插件概览](https://code.claude.com/docs/en/plugins/overview)和 [MCP 参考](https://code.claude.com/docs/en/mcp) 为准。事件名、处理器输入输出、传输方式与安装信任细节到对应文档查；不要把旧文不同版本的配置拼成一份模板。工具执行前被权限拒绝，与开始执行后返回错误，不是同一种事件；例如 `PostToolUseFailure` 不覆盖权限拒绝。

## MCP 作用域不是账号权限

| 作用域 | 首选用途 |
| --- | --- |
| `local` | 我自己在这一个项目里先试。不是项目里的 `settings.local.json`。 |
| `project` | 团队共享项目的 `.mcp.json` 配置；共享的是配置，不是个人凭证。 |
| `user` | 自己跨项目复用；给的范围更大，没必要先选它。 |

无论配置放在哪里，服务究竟能读写哪些数据，仍取决于服务账号、接口权限、服务实现和组织策略。也要分清传输：远程 HTTP 是连到外部地址；`stdio` 服务器则会在本机启动进程，不能当作只是添加了一个链接。只做读取就从只读权限开始，不提交令牌，不把未知插件或脚本直接放进共享项目。

## 动手实践：把排错拆成三步（新手可跳过）

例如「读工单后按团队模板输出」，先验证服务能读到指定测试工单，再写本地 Skill 输出固定格式；有同事也需要时才考虑打包。在隔离练习项目里用 `/mcp` 查看服务状态；连接失败先看作用域、账号与服务地址，连通后再试只读能力。Hook 测试先做不改文件的可见提示，校验匹配事件和错误日志；不要先加会自动写入或发消息的脚本。

## 原笔记与核验范围

- [Claude Code Hooks 使用指南](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/03-%E8%BF%9B%E9%98%B6%E5%BA%94%E7%94%A8/Claude%20Code%20Hooks%20%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97.md)
- [Claude Code 插件系统使用指南](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/03-%E8%BF%9B%E9%98%B6%E5%BA%94%E7%94%A8/Claude%20Code%20%E6%8F%92%E4%BB%B6%E7%B3%BB%E7%BB%9F%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97.md)
- [Claude MCP 使用指南](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/04-%E9%AB%98%E7%BA%A7%E5%8A%9F%E8%83%BD/Claude%20MCP%20%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97.md)

核验日期 2026-12-24：对照正文所列官方文档，未在本机运行示例。原笔记的独有内容和案例仍保留。

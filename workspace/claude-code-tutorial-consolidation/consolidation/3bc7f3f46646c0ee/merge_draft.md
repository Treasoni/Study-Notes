---
title: "Claude Code：斜杠命令和 Skills"
tags: [claude-code, 教程]
created: 2026-12-24
updated: 2026-12-24
status: draft
source_project: claude-code-tutorial-consolidation
---

# Claude Code：斜杠命令和 Skills

**软件自带的动作先用现有命令；同一份任务说明反复复制，才写 Skill。** 记项目规定用规则文件，不要把一条不会变化的约定包装成一个多步骤技能。

## 看见斜杠，不代表背后是同一种东西

可以把命令菜单想成遥控器：系统按键是工具本身的，后来添加的快捷键可能来自项目、插件或外部服务。Skill 是一份可复用操作说明，必要时还带模板或参考材料。

| 要解决的问题 | 推荐入口 |
| --- | --- |
| 查看帮助、继续已有会话 | 先看 `/help` 和[内置命令参考](https://code.claude.com/docs/en/commands)。 |
| 每次审文档都做相同检查 | 把步骤和输出格式做成项目 Skill。 |
| 与团队一起分发一组 Skills 和其他扩展 | 考虑受信的插件，而不是四处复制文件。 |
| 老项目还在用 `.claude/commands/` | 不必仅因目录旧而迁移；需要一起管理模板或辅助文件时再转为 Skill。 |

[官方 Skills 文档](https://code.claude.com/docs/en/skills)说明旧自定义命令仍兼容。不要假设所有斜杠命令都能让 Claude 自动触发；要人工启动的 Skill 可声明 `disable-model-invocation: true`。该字段控制调用时机，**不是文件或网络隔离**。相反，`user-invocable: false` 用于不给用户提供直接调用入口、但允许 Claude 按需使用的背景说明。完整命令名还可能由配置的 `name`、目录或插件命名空间决定，不要凭文件名猜。

## 动手实践：只读文档检查（新手可跳过）

在练习项目准备 `.claude/skills/check-docs/SKILL.md`，内容示例：

```markdown
---
name: check-docs
description: 检查指定 Markdown 的可读性与相对链接
disable-model-invocation: true
---
先确认要检查的文件。只读，不修改文件。
输出三栏：问题、具体位置、改法。没有发现时直接说明。
```

先在项目里发一条普通文档问题，观察是否没有触发这个 Skill；再用 `/check-docs docs/example.md` 指定实际存在的练习文档。检查结果是否有具体位置，是否超出目标文件，以及 Git 差异里是否没有新增改动。同名项、自动调用字段和命令目录都可能因来源不同而影响结果；先核对当时菜单和文件来源，不用历史命令表猜。

## 原笔记与核验范围

- [Claude Code Slash Commands 完整参考](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/04-%E9%AB%98%E7%BA%A7%E5%8A%9F%E8%83%BD/Claude%20Code%20Slash%20Commands%20%E5%AE%8C%E6%95%B4%E5%8F%82%E8%80%83.md)
- [Skills 编写实战指南](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/04-%E9%AB%98%E7%BA%A7%E5%8A%9F%E8%83%BD/%E5%A6%82%E4%BD%95%E7%BC%96%E5%86%99Skills.md)

核验日期 2026-12-24：对照正文所列官方文档，未在本机运行示例。原笔记的独有内容和案例仍保留。

---
title: "Claude Code：配置与模型选择"
tags: [claude-code, 教程]
created: 2026-12-24
updated: 2026-12-24
status: draft
source_project: claude-code-tutorial-consolidation
---

# Claude Code：配置与模型选择

**先决定改动要影响谁，再决定改哪个文件。** 只想试一次模型，不用动团队配置；文件改了却没生效，先查实际加载的来源，不要再复制一份类似设置。

## 先选设置范围

把设置想成酒店房间的温控：这次住店调一下，不需要修改整栋楼的默认设置。Claude Code 的「作用域」就是一个设置会影响哪些人、哪些项目或哪次运行。

| 你要的效果 | 合适入口 |
| --- | --- |
| 当前启动时试一个模型 | 终端 `claude --model <账号可用的模型或别名>`；占位符应替换成实际值。 |
| 自己在多个项目用同一偏好 | 用户层 `~/.claude/settings.json`。 |
| 只改自己在这个项目的行为 | 项目本地层 `.claude/settings.local.json`；自行创建时确认不会进入 Git。 |
| 团队共享、可评审的项目设置 | `.claude/settings.json`；只提交非敏感配置。 |
| 组织统一权限与托管策略 | 由管理员配置，不作为个人排错时的覆盖入口。 |

按[设置优先级](https://code.claude.com/docs/en/settings#settings-precedence)，普通同名键从高到低是托管、`--settings`、项目本地、项目共享、用户。**这是排查起点，不是所有字段的覆盖公式**：列表可能合并，限制性权限规则另有细则，模型环境变量也要按对应键单独查。例如 `ANTHROPIC_MODEL` 可覆盖配置文件中普通 `model` 的选择；遇到组织限制，仍先查实际允许的模型。

## 模型、努力级别、权限是三件事

- **模型**是这轮由谁处理。终端试用可用 `--model`，会话里用 `/model` 查看选项，`/status` 确认实际模型。别名是易记的选择项，并不承诺固定版本；账号、上游和组织策略影响可用项。
- **努力级别（effort）**是支持的模型为一项任务投入多少推理，不等同于切换模型或放宽权限。日常先用默认；结果不足时再在 `/effort` 看可用选项，记录是否保存为偏好。见[模型与努力级别](https://code.claude.com/docs/en/model-config)。
- **权限模式**决定工具操作何时需要确认。它不会因为换了模型就自动变得更严格。特别是 VS Code 会话的起始模式有自己的来源，不要用终端行为推断编辑器。见[权限模式](https://code.claude.com/docs/en/permission-modes)和 [VS Code 指南](https://code.claude.com/docs/en/vs-code)。

## 动手实践：让变量一次只变一个（新手可跳过）

1. 在同一项目跑一条只读提问，用 `/status` 记录实际模型和入口（终端或编辑器）。
2. 新开一个终端会话，只加 `--model`，不要同时改文件和环境变量。再次核对 `/status`，还不一致就看 [模型选择优先级](https://code.claude.com/docs/en/model-config) 与托管限制。
3. 想长期保留，再选适当作用域，只改一个键。验证项目外的会话是否不受影响；牵涉共享文件时先检查差异，密钥和网关私有地址不要抄进笔记或团队文件。

> [!note] 怎么确认没有改错文件
> 记下「期望值 → 修改位置 → 实际观察」。如果只知道改了文件却不知道当前生效值，还不能宣称修复。原笔记的历史模型 ID、第三方映射和本机内置 schema 核对记录只作针对特定版本的参考。

## 原笔记与核验范围

- [Claude Code 模型与推理设置](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/02-%E5%9F%BA%E7%A1%80%E5%8A%9F%E8%83%BD/Claude%20Code%20%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%8E%A8%E7%90%86%E8%AE%BE%E7%BD%AE.md)
- [settings.json 配置详解](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/02-%E5%9F%BA%E7%A1%80%E5%8A%9F%E8%83%BD/settings.json%20%E9%85%8D%E7%BD%AE%E8%AF%A6%E8%A7%A3.md)

核验日期 2026-12-24：对照正文所列官方文档，未在本机运行示例。原笔记的独有内容和案例仍保留。

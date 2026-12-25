---
title: "Claude Code：提示缓存怎么看"
tags: [claude-code, 教程]
created: 2026-12-24
updated: 2026-12-24
status: draft
source_project: claude-code-tutorial-consolidation
---

# Claude Code：提示缓存怎么看

**提示缓存复用的是重复的输入前缀，不是把上次的答案再发一遍。** 想减少重复处理，先量同一环境下的缓存读取和写入，再调整稳定说明与变化数据的顺序。

像给同事一份材料包：前面总是同一版手册，最后一页才是今天的问题。只换最后一页更容易复用前面的输入；重新编排手册、改模型或切到不同环境，就不能把结果当作同一组测试。

## 把 Claude Code 和 API 的证据分开看

| 你用的界面 | 看什么 | 怎么解释 |
| --- | --- | --- |
| Claude Code 终端 | 先跑完一个主会话的回复，再用 `/usage` 查当前版本是否显示 `Prompt cache (main)`。 | 这是主会话的缓存统计，不代表每个辅助请求都有同样命中。 |
| Claude Messages API | 响应 `usage` 中的 `cache_read_input_tokens`、`cache_creation_input_tokens` 与 `input_tokens`。 | 第一项表明读了既有缓存，第二项表明写入了新缓存；`input_tokens` 不是包含缓存部分的总输入。 |

参考 [Claude Code 缓存说明](https://code.claude.com/docs/en/prompt-caching)和 [Messages API 统计字段](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance)。缓存有效期、门槛和计费取决于接口、模型及环境；不以旧笔记的固定百分比、价格或上下文窗口作为保证。

## 动手实践：只改一个因素（新手可跳过）

1. 固定模型、目录和工具配置，用同一份稳定说明连续问两个不同问题。把变化的问题放在说明后面。API 试验中可把缓存断点放在稳定前缀结束处；在 Claude Code 里则先观察，不假定能用同样的方法手动布置断点。
2. 记录是否写入缓存、读了多少、两次的间隔和使用渠道。第一次写入不算后续稳定复用已得到验证。
3. 只改一个变量再比一次，例如把变化字段插到前面。若写入变多而读取减少，检查前缀是否真的保持一致；若两组都无命中，再查最小长度、有效期和缓存报告范围。

> [!note] 缓存与压缩不是一件事
> 缓存是复用输入的处理结果；`/compact` 是把较长对话压成摘要。不能用缓存命中代替控制上下文规模，也不能只凭「这次更快」证明命中。

## 原笔记与核验范围

- [LLM Prompt Caching 提示缓存](../../../../AI%E5%AD%A6%E4%B9%A0/Claude%20Code%20%E6%95%99%E7%A8%8B/04-%E9%AB%98%E7%BA%A7%E5%8A%9F%E8%83%BD/LLM-Prompt-Caching-%E6%8F%90%E7%A4%BA%E7%BC%93%E5%AD%98.md)

核验日期 2026-12-24：对照正文所列官方文档，未在本机运行示例。原笔记的独有内容和案例仍保留。

# Claude Code 教程：原位写回方案（待确认）

目标：把已审阅的教程内容写回 [[AI学习/Claude Code 教程/Claude Code MOC.md|原教程目录]]，使用户直接在 Obsidian 原路径阅读；不要求用工作区链接代替原路径。

```yaml
source_path: "/Users/zhqznc/Documents/项目/AI学习/Claude Code 教程"
source_scope: selected
source_glob: "*.md"
update_goal: "把已审阅的九篇主题稿融入对应的原笔记，修订相互冲突的旧版说法，并更新现有教程阅读索引。"
destination_mode: patch-in-place
batch_size: 3
shared_research: auto
moc_path: "AI学习/Claude Code 教程/Claude Code MOC.md"
```

按下面的精确列表约束 `selected`；glob 仅限定扩展名，不授权扫描库外。Obsidian Vault 根目录为 `/Users/zhqznc/Documents/项目`，写回目录为 `AI学习/Claude Code 教程`。不新增或移动附件，不调整 `sortspec.md`，不依赖更改全局配置。复用 [[workspace/claude-code-tutorial-consolidation/updates/update_report.md|已核验的版本依据]]；只有需要补事实或旧文件与审阅快照不同时再核验。已只读对照 21 份来源文件，此刻无快照差异。

## 写回对象

| 已审主题 | 原位置（保留文件名和有用章节锚点） | 拟局部修改 |
| --- | --- | --- |
| 上手 | [[AI学习/Claude Code 教程/01-入门/如何使用Claude code.md|如何使用Claude code]] | 把安装、认证、首次操作的已核验路线放到开头；旧渠道案例降级为带条件的参考，保留原有排错。 |
| 会话恢复与回退 | [[AI学习/Claude Code 教程/02-基础功能/Claude Code 会话管理.md|会话管理]] | 归并续聊、回退及分支的选择，修正清空与文件恢复边界；保留多项目工作流和原 Checkpoints 专题。 |
| 配置与模型选择 | [[AI学习/Claude Code 教程/02-基础功能/settings.json 配置详解.md|settings.json 配置详解]] | 更新作用域、模型与权限的诊断路线，保留原字段表和原模型专题。 |
| 项目规则与记忆 | [[AI学习/Claude Code 教程/03-进阶应用/Claude Code Memory 完整指南.md|Memory 完整指南]] | 归并规则与自动记忆的边界，区分加载量和写作建议；保留原案例与 CLAUDE.md 专题。 |
| 斜杠命令与 Skills | [[AI学习/Claude Code 教程/04-高级功能/如何编写Skills.md|如何编写 Skills]] | 补现有命令与自定义技能的选型及只读练习，保留原进阶范例和 Slash Commands 速查表。 |
| Hooks、插件与 MCP | [[AI学习/Claude Code 教程/03-进阶应用/Claude Code 插件系统使用指南.md|插件系统使用指南]] | 在概览归并三者的选型和使用边界；Hooks、MCP 专题仍作为独立参考，不复制它们的正文。 |
| 子代理与动态工作流 | [[AI学习/Claude Code 教程/04-高级功能/Claude Code 高级功能.md|高级功能]] | 将子代理、后台会话和工作流的交叉解释改成选型入口；保留桌面、语音和两篇进阶专题。 |
| 定时任务 | [[AI学习/Claude Code 教程/04-高级功能/Claude Code 定时任务自动化指南.md|定时任务自动化指南]] | 明确会话内、云端和系统调度的条件，修订不分版本的过期周期说法；保留 cron 与 launchd 原案例。 |
| 提示缓存 | [[AI学习/Claude Code 教程/04-高级功能/LLM-Prompt-Caching-提示缓存.md|LLM Prompt Caching]] | 用可观测指标改写诊断入口；旧价格、内部结构与固定比例改为历史或待核说明，不丢前缀对照案例。 |
| 阅读索引 | [[AI学习/Claude Code 教程/Claude Code MOC.md|Claude Code MOC]] | 在原 MOC 局部更新阅读路线，链接正式原位置；保留现有章节索引和交叉参考，不链接工作区草稿。 |

## 写回边界

- 默认是局部更新，不整篇替换；保留原文件名、既有链接的可用锚点、可用案例与附件。清单外的 11 个原 Markdown 包含排序配置，均不改；不新增、移动、归档或删除原笔记。
- 先基于原文件生成工作区副本，逐篇检查并集中展示实际差异及目标。此方案确认只确定范围和策略，不替代之后逐份写回授权。遇到内容或目标路径变化先停下复核，不覆盖他人的改动。

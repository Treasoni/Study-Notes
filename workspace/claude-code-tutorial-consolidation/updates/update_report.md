# Claude Code 教程：版本核验报告

核验日期：2026-12-24。范围：10 份已确认工作区稿件，优先追查旧笔记与现行文档之间会改变读者操作的差异。证据为 Anthropic 产品文档及官方变更记录，未检测本机安装版本，也未运行教程命令。

## 更新要点与证据

| 稿件 | 复核了什么 | 对旧内容的处理与仍需注意的条件 |
| --- | --- | --- |
| [01 入门](../consolidation/cf4215c1adf902ee/merge_draft.md) | [官方快速入门](https://code.claude.com/docs/en/quickstart)、[安装选项](https://code.claude.com/docs/en/setup)、[认证](https://code.claude.com/docs/en/authentication)和[权限模式](https://code.claude.com/docs/en/permission-modes) | 原生安装、npm 等是不同入口；不把 npm 的 Node.js 依赖写成通用前提。跳过首启提示不等于获得有效认证。`--permission-mode default` 是显式选择手动模式，不承诺裸启动一定手动。第三方镜像和代理经验未实测，不列为默认。 |
| [02 会话](../consolidation/e00afd48f59c9a64/merge_draft.md) | [会话恢复](https://code.claude.com/docs/en/sessions)及[回退限制](https://code.claude.com/docs/en/checkpointing#limitations) | `/resume` 恢复的是会话，不是磁盘快照；`/rewind` 对只由 Bash 修改的文件和已被编辑工具跟踪的文件处理不同。旧短命令、旧版本菜单未写成通用。没有执行实际回退。 |
| [03 配置与模型](../consolidation/de6fe3f759c36a38/merge_draft.md) | [设置优先级](https://code.claude.com/docs/en/settings#settings-precedence)、[模型配置](https://code.claude.com/docs/en/model-config)和 [VS Code](https://code.claude.com/docs/en/vs-code) | 普通同名键按层处理，列表合并、限制性字段和模型环境变量另查。模型别名不是固定版本或账号承诺；终端行为不直接推断编辑器。保留旧字段表为参考。 |
| [04 规则和记忆](../consolidation/5c923c803931aa4e/merge_draft.md) | [记忆和规则文档](https://code.claude.com/docs/en/memory) | `CLAUDE.md` 的约 200 行是建议；启用自动记忆后的 `MEMORY.md` 前 200 行或 25 KB 是启动读取范围，先到为准。路径规则并非任意文件操作都触发。 |
| [05 命令与 Skills](../consolidation/3bc7f3f46646c0ee/merge_draft.md) | [Skills 文档](https://code.claude.com/docs/en/skills)及[内置命令](https://code.claude.com/docs/en/commands) | 旧 `.claude/commands/` 仍兼容；人工启动与模型调用由不同字段控制，字段不能代替工具权限。旧别名、完整命令和版本表保留在原笔记。 |
| [06 扩展](../consolidation/9ee5ba1ee77b2ec0/merge_draft.md) | [Hooks](https://code.claude.com/docs/en/hooks)、[插件](https://code.claude.com/docs/en/plugins/overview)和 [MCP](https://code.claude.com/docs/en/mcp) | 事前权限拒绝不是 `PostToolUseFailure`；插件分发不等于服务授权，MCP 作用范围也不等于账号权限。未连接任何外部工具或安装扩展。 |
| [07 并行](../consolidation/ca6bbf42b11f0595/merge_draft.md) | [子代理](https://code.claude.com/docs/en/sub-agents)、[工作流](https://code.claude.com/docs/en/workflows)和[团队模式](https://code.claude.com/docs/en/agent-teams) | 分开子代理、后台会话、动态工作流与团队；上下文独立不等于文件独立，工作流权限仍按会话限制处理。旧并发数字不作为通用值，未实际运行编排。 |
| [08 定时任务](../consolidation/239ebd2e8beec038/merge_draft.md) | [会话内调度](https://code.claude.com/docs/en/scheduled-tasks)、[云端调度](https://code.claude.com/docs/en/routines)，并对照 [2.1.330 发布记录](https://code.claude.com/docs/en/changelog)（2026-11-20） | 官方会话内重复任务从 7 天改为 30 天，旧版创建的任务保留原期限；不把期限、进程依赖或时区推断到云端及本机系统层。没有创建调度。 |
| [09 提示缓存](../consolidation/6ccd0308e12fbc1b/merge_draft.md) | [Claude Code 缓存指标](https://code.claude.com/docs/en/prompt-caching)及 [Messages API 缓存指标](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance) | `/usage` 的主会话缓存行依版本提供；API 的缓存读、写及其余输入字段分别解释。不迁用旧文固定折扣、统一时长和缓存窗口说法，不报告不存在的实测命中率。 |
| [10 阅读索引](../consolidation/e6f7456b86ac8e2b/merge_draft.md) | 核对索引中 9 个正式工作区专题入口、两处原目录引用和对照记录 | 已定位并验证索引 links。不迁入旧索引中范围外的引用，保留原索引和排序配置。 |

## 验收和未验证项

- 结论：现有稿件已覆盖本阶段核实的修正，无需改变已确认正文、来源映射或审阅差异。没有改动源笔记、原索引、附件或本机配置。
- 结构验证：10 篇静态检查通过；31 条本地链接目标存在；21 份原 Markdown 内容与原文快照一致。来源分组工具报告的旧原文库外链接未迁入，针对工作区索引的链接提示已逐条对照实际路径。
- 未验证：账户/组织策略和安装渠道差异、第三方网关、镜像、编辑器插件状态、本机回退与定时行为、缓存性能以及 Obsidian 阅读视图的真实渲染。以后若要实测，选用户指定的练习环境，不用正式教程或工作项目做有写入的验证。
- 交付范围：按已确认计划只保留工作区，不发布到正式教程目录，也不更新正式 MOC。

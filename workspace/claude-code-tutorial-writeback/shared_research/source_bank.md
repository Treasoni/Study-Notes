# Claude Code 写回：共享来源卡片

使用上一轮已确认的 [[workspace/claude-code-tutorial-consolidation/updates/update_report.md|版本核验报告]]，原核验日期为 2026-12-24。下列为 Anthropic 一手资料及其在本次写回中对应的结论，未为本次写回额外联网或实机执行。

| 卡片 / 写回目标 | 官方来源 | 可用于改写的结论与边界 |
| --- | --- | --- |
| SB01 · CC01 上手 | [快速入门](https://code.claude.com/docs/en/quickstart)、[安装](https://code.claude.com/docs/en/setup)、[认证](https://code.claude.com/docs/en/authentication)、[权限模式](https://code.claude.com/docs/en/permission-modes) | 新手路线优先走对应平台的官方安装，再核对版本与认证。Node.js 依赖只按渠道解释。已核实显式指定 `default` 进入 Manual 的说明，但裸启动的起始模式可能不同；镜像和第三方端点经验不当作受支持的认证方式。 |
| SB02 · CC03 会话 | [会话管理](https://code.claude.com/docs/en/sessions)、[回退限制](https://code.claude.com/docs/en/checkpointing#limitations) | `/resume` 恢复会话，`/branch` 复制会话历史，不隔离磁盘；`/rewind` 依检查点和选项恢复对话或受跟踪文件。只被 Bash 修改的文件和后续由 Bash 改动的已跟踪文件不能一概而论。优先保留原演练路径并提示先保护手工修改。 |
| SB03 · CC06 配置与模型 | [配置优先级](https://code.claude.com/docs/en/settings#settings-precedence)、[模型配置](https://code.claude.com/docs/en/model-config)、[VS Code](https://code.claude.com/docs/en/vs-code) | 普通键按作用域查，部分列表有合并规则，环境变量与键的优先关系逐项判断。用模型选择器和状态查看实际生效值。不要把旧模型 ID、固定账户默认模型、终端与编辑器行为写成通用事实。 |
| SB04 · CC09 规则与记忆 | [项目指令与记忆](https://code.claude.com/docs/en/memory) | 人写的规则与 Claude 写的自动记忆用途不同。`CLAUDE.md` 的约 200 行是写作建议，`MEMORY.md` 入口的前 200 行或 25 KB 是自动记忆启用时的启动加载范围。路径规则有触发条件，叠加的上下文不是配置键强制覆盖。 |
| SB05 · CC19 命令与 Skills | [Skills](https://code.claude.com/docs/en/skills)、[命令](https://code.claude.com/docs/en/commands) | 旧命令目录仍兼容，不强制迁；需要资源文件和重复流程时适合 Skills。手动调用和模型自动调用分别由配置字段控制，不代表工具权限变化。保留历史字段与例子时明确其适用版本。 |
| SB06 · CC11 插件与接入 | [Hooks](https://code.claude.com/docs/en/hooks)、[插件](https://code.claude.com/docs/en/plugins/overview)、[MCP](https://code.claude.com/docs/en/mcp) | 事件触发、扩展分发和工具接入分别判断。MCP 作用域不是服务权限，项目共享配置不包含用户凭证。权限拒绝和工具启动后执行失败不是同一个 Hook 事件；旧自动批准示例不得转成默认建议。 |
| SB07 · CC15 委派与编排 | [子代理](https://code.claude.com/docs/en/sub-agents)、[动态工作流](https://code.claude.com/docs/en/workflows)、[团队模式](https://code.claude.com/docs/en/agent-teams) | 后台会话、子代理、工作流、团队模式不能混称。上下文独立不等于磁盘隔离；编排调用仍受权限约束。用实际任务选型，保留各专题链接，不继承历史并发常数。 |
| SB08 · CC14 调度 | [会话内调度](https://code.claude.com/docs/en/scheduled-tasks)、[云端调度](https://code.claude.com/docs/en/routines)、[2.1.330 变更记录](https://code.claude.com/docs/en/changelog) | 用会话内、本机、云端三轴选型。自 v2.1.330 起新建会话内重复任务从 7 天延长至 30 天；早期创建的旧任务不受延长，勿用于云端或系统调度。保留日志、时区、权限差异与具体调度案例。 |
| SB09 · CC18 提示缓存 | [Claude Code 缓存](https://code.claude.com/docs/en/prompt-caching)、[Messages API 缓存指标](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance) | 先查 `/usage` 的主会话缓存数据是否可用，API 有独立的缓存读写与其余输入字段。以单变量对照检查稳定前缀；不以耗时证明命中，不把旧价格或 TTL 当作通用保证。 |
| SB10 · CC20 阅读索引 | [[workspace/claude-code-tutorial-consolidation/consolidation/e6f7456b86ac8e2b/merge_draft.md|已审阅读索引]]与 [[workspace/claude-code-tutorial-writeback/01_update_inventory.md|写回目标盘点]] | 只迁阅读顺序，换成指向库内原笔记的链接；保留已有分组和交叉参考，不把工作区路径或教程正文复制进正式 MOC。无需外部来源。 |

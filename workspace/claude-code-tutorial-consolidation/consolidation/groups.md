# 候选知识分组

仅供评审。逐组核对原文、独有内容与冲突，无需合并的来源可单独保留。

## cf4215c1adf902ee · 对照原文，评估合并或补充
共同线索：≈故障、≈配置、≈缓存、ai、claude、code、使用、具使、参考、命令、官方、工具
风险：版本或参数差异待核实：5 分钟、V2、v1、v12、v18、v2.0.37、v2.1.116、v2.1.196、v2.1.198、v2.1.208、v2.1.220、v2.1.224；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/01-入门/如何使用Claude code.md
- 重合候选 · L527 会话中常用 `/` 命令 · | 命令 | 作用 | |------|------| | `/model` | 切换模型（列出可选） | | `/model claude-opus-5` | 直接切换到指定模型（默认 Opus 5） | | `/plan` | 强制规划/只读模式 | | `/effort` | 设置努力级别（standard/high/xhigh） | | `/fast
- 独有内容候选 · L1037 更新记录 · | 日期 | 变更 | |------|------| | 2026-07-31 | 新增「国内网络安装」专题（0️⃣）：代理+官方安装器 / npm+npmmirror 镜像 / Homebrew / GitHub 加速 + 需放行域名表；纠正 npm「已废弃」为「官方仍支持」；Node.js 要求 v18+ → v22+（v2.1.198 起）；版本号更

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/02-基础功能/Claude Code CLI 完整参考.md
- 重合候选 · L585 关键环境变量 · | 变量 | 描述 | |------|------| | `ANTHROPIC_API_KEY` | 认证 API 密钥 | | `ANTHROPIC_MODEL` | 覆盖默认模型 | | `ANTHROPIC_BASE_URL` | API 基础 URL（第三方平台） | | `MAX_THINKING_TOKENS` | 设置扩展思考 token 预
- 独有内容候选 · L585 关键环境变量 · | 变量 | 描述 | |------|------| | `ANTHROPIC_API_KEY` | 认证 API 密钥 | | `ANTHROPIC_MODEL` | 覆盖默认模型 | | `ANTHROPIC_BASE_URL` | API 基础 URL（第三方平台） | | `MAX_THINKING_TOKENS` | 设置扩展思考 token 预

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/02-基础功能/Claude Code 常用功能.md
- 重合候选 · L443 Slash 命令速查 · **高级功能**： | 命令 | 功能 | 使用场景 | |------|------|----------| | `/plan` | 进入规划模式 | 复杂任务预先规划 | | `/agents` | 管理后台子智能体 | 并行任务 | | `/subtask` | 在会话内启动子代理 | 会话内任务拆分 | | `/fork` | 把当前对话复制到新后台
- 独有内容候选 · L108 功能对比表 · | 功能 | 调用方式 | 持久化 | 最佳适用场景 | 学习难度 | |------|----------|--------|--------------|----------| | **Slash Commands** | 手动 (`/cmd`) | 仅会话 | 快速快捷操作 | ⭐ 简单 | | **Memory** | 自动加载 | 跨会话 | 长期

## e00afd48f59c9a64 · 对照原文，评估合并或补充
共同线索：≈故障、≈配置、ai、claude、code、件操、作流、佳实、使用、关文、功能、参考
风险：版本或参数差异待核实：v2.1.191、v2.1.216、v89；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/02-基础功能/Claude Code 会话管理.md
- 重合候选 · L248 内置命令列表 · | 命令 | 功能 | |------|------| | `/add-dir` | 添加目录到上下文 | | `/bug` | 报告 Bug | | `/cd` | 切换工作目录 | | `/checkup` | `/doctor` 的别名（全量环境体检） | | `/clear` | 清理会话历史 | | `/code-review` | 代码正确性审查
- 独有内容候选 · L248 内置命令列表 · | 命令 | 功能 | |------|------| | `/add-dir` | 添加目录到上下文 | | `/bug` | 报告 Bug | | `/cd` | 切换工作目录 | | `/checkup` | `/doctor` 的别名（全量环境体检） | | `/clear` | 清理会话历史 | | `/code-review` | 代码正确性审查

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/03-进阶应用/Claude Code Checkpoints 使用指南.md
- 重合候选 · L456 更新记录 · - **2026-08-10**：同步 Checkpoints / Rewind 到 2026-08 最新行为。 - `/rewind` 现可恢复到 `/clear` 之前的对话（rewind 菜单出现 `/resume <session-id> (previous session)`，需 v2.1.191+）。 - `/rewind` 不再通过符号链接/硬
- 独有内容候选 · L456 更新记录 · - **2026-08-10**：同步 Checkpoints / Rewind 到 2026-08 最新行为。 - `/rewind` 现可恢复到 `/clear` 之前的对话（rewind 菜单出现 `/resume <session-id> (previous session)`，需 v2.1.191+）。 - `/rewind` 不再通过符号链接/硬

## de6fe3f759c36a38 · 对照原文，评估合并或补充
共同线索：≈配置、ai、claude、code、json、mode、settings、什么、会话、佳实、使用、共享
风险：版本或参数差异待核实：30 秒、80%、V4、v2.1.205、v2.1.207、v4；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/02-基础功能/Claude Code 模型与推理设置.md
- 重合候选 · L824 更新记录 · | 日期 | 变更 | |------|------| | 2026-08-07 | 修正「自定义 API 端点配置」：`providers` / `defaultProvider` 为非官方写法、会被静默忽略，改为官方 `env`（`ANTHROPIC_BASE_URL` / `ANTHROPIC_AUTH_TOKEN` / `ANTHROPIC_MODE
- 独有内容候选 · L606 VSCode 特有配置项 · | 设置项 | 默认值 | 说明 | |--------|--------|------| | `selectedModel` | `default` | 新对话使用的模型 | | `useTerminal` | `false` | 是否使用终端模式而非图形面板 | | `initialPermissionMode` | `default` | 初始权限模式

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/02-基础功能/settings.json 配置详解.md
- 重合候选 · L659 更新记录 · - 2026-12-21：按本机 Claude Code 2.1.330 内置 schema 纠错：托管设置路径改为按系统固定目录（macOS `/Library/Application Support/ClaudeCode`、Linux `/etc/claude-code`、Windows `C:\Program Files\ClaudeCode`）；`/
- 独有内容候选 · L659 更新记录 · - 2026-12-21：按本机 Claude Code 2.1.330 内置 schema 纠错：托管设置路径改为按系统固定目录（macOS `/Library/Application Support/ClaudeCode`、Linux `/etc/claude-code`、Windows `C:\Program Files\ClaudeCode`）；`/

## 5c923c803931aa4e · 对照原文，评估合并或补充
共同线索：≈配置、1、2、3、ai、claude、init、md、rules、为什、什么、优先
风险：版本或参数差异待核实：80%、v2.1.206、v2.1.214、v2.1.216、v2.1.59、v2.1.83、v89；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/03-进阶应用/Claude Code Memory 完整指南.md
- 重合候选 · L747 更新记录 · - **2026-08-10**：同步到 2026-08 现状（对照官方 Memory 文档与 2026-07/08 changelog）。 - CLAUDE.md 最佳实践：单个 CLAUDE.md 目标由"500 行以内"改为官方现行"**200 行以内**"；新增 `/doctor`（v2.1.206+）健康体检说明——裁剪已提交 CLAUDE.md、
- 独有内容候选 · L747 更新记录 · - **2026-08-10**：同步到 2026-08 现状（对照官方 Memory 文档与 2026-07/08 changelog）。 - CLAUDE.md 最佳实践：单个 CLAUDE.md 目标由"500 行以内"改为官方现行"**200 行以内**"；新增 `/doctor`（v2.1.206+）健康体检说明——裁剪已提交 CLAUDE.md、

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/04-高级功能/CLAUDE.md 使用指南.md
- 重合候选 · L556 更新记录 · - **2026-08-10**: 更新 CLAUDE.md 精简标准（200 行 / 25KB 内）；补充 `/doctor`（=`/checkup`）裁剪建议（删可推导内容、去重、合并记忆文件、标记慢 hooks）；新增项目级 CLAUDE.md 工作区信任说明；核心概念补充大白话。 - **2026-07-27**: 补充七种定制机制概览、Hooks 
- 独有内容候选 · L61 扩展定制机制（2026） · | 机制 | 位置 | 加载时机 | 权威性 | 最佳用途 | |------|------|----------|--------|----------| | **CLAUDE.md** | `./CLAUDE.md`, `~/.claude/` | 会话启动，持久化 | 建议性 | 项目规范、构建命令、架构约定 | | **Rules** | `.cla

## 3bc7f3f46646c0ee · 对照原文，评估合并或补充
共同线索：≈配置、1、2、ai、frontmatter、skill、skills、slash、关文、创建、如何、心概
风险：版本或参数差异待核实：v2.1.199、v2.1.205、v2.1.212、v2.1.73、v2.1.77、v89；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/04-高级功能/Claude Code Slash Commands 完整参考.md
- 重合候选 · L279 Frontmatter 字段参考 · | 字段 | 用途 | 默认值 | |------|------|--------| | `name` | 命令名称（变成 `/name`） | 目录名 | | `description` | 简短描述（触发匹配用） | 第一段 | | `argument-hint` | 参数提示（自动补全） | 无 | | `allowed-tools` | 免权限提示的
- 独有内容候选 · L626 近期变更 · | 版本 | 变更 | |------|------| | v2.1.212 | `/fork` 复制当前对话到新后台会话；旧 in-session 子代理改为 `/subtask`；`/resume` agent 视图打开历史会话选择器并以后台会话恢复；`/rewind` 可恢复到 `/clear` 之前【SB-08】 | | v2.1.205/206/2

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/04-高级功能/如何编写Skills.md
- 重合候选 · L40 SKILL.md Frontmatter · | 字段 | 说明 | 必填 | |------|------|------| | `name` | 显示名（默认取目录名；命令名来自目录/文件名） | ❌ | | `description` | 描述（最重要——决定自动触发率；未写则取正文首段） | ✅ 推荐 | | `when_to_use` | 补充触发场景/示例请求，追加到 description 
- 独有内容候选 · L85 Slash / Skill 叠加调用（v2.1.199+） · - 尾部文本 `do XYZ` 会作为 `$ARGUMENTS` **同时传给每个**被加载的 skill。 - 第一个 skill 之后最多再叠加 **5 个**（合计最多 6 个），如 `/a /b /c /d /e /f 任务内容`。 - 展开在遇到「非内联用户可调用」的 skill 时停止（如以子代理运行的 `/code-review`、参数可能以 

## 9ee5ba1ee77b2ec0 · 对照原文，评估合并或补充
共同线索：≈故障、≈配置、1、2、3、4、5、6、7、8、ai、claude
风险：版本或参数差异待核实：10%、2 分钟、v2.1.191、v2.1.198、v2.1.203、v2.1.207、v2.1.224、v2.1.225、v2.1.30、v2.1.49、v2.1.78、v2.1.80；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/03-进阶应用/Claude Code Hooks 使用指南.md
- 重合候选 · L735 更新记录 · - **2026-08-10**：同步到 2026-08 现状。 - 新增 `Notification` hook 事件子类型 `agent_needs_input` / `agent_completed` 说明。 - 新增 `DirectoryAdded` hook 事件（`/add-dir` 或 SDK `register_repo_root` 后触发）
- 独有内容候选 · L20 Claude Code Hooks 使用指南 · > [!tip] 大白话 > Hook 就像给 Claude Code 装了一排"传感器 + 自动开关"：它每次开始干活（SessionStart）、要动工具（PreToolUse）、干完活（PostToolUse）、结束回合（Stop），都会按你的设定自动触发一段小程序——可以放行、拦下、改参数，或顺手跑个通知、格式化、安全检查。你只需把规则写进配置文件，

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/03-进阶应用/Claude Code 插件系统使用指南.md
- 重合候选 · L565 更新记录 · - **2026-08-10**：同步 2026-07/08 插件系统安全与来源变化（SB-19）。 - 安全（breaking）：shell 形式 `headersHelper:${user_config.*}` 被拒绝（注入修复）；`pluginConfigs` 不再从项目级 `.claude/settings.json` 读取。 - 安装来源：新增 `
- 独有内容候选 · L495 插件安全限制 · > [!tip] 大白话 > 这几个安全收紧动作，核心是「不给插件自说自话的权限」：项目配置里引用的外部插件要逐条问你同不同意；`pluginConfigs` 不再认项目级配置；敏感值不许拼进 shell 命令。装插件前多看一眼来源，比事后排查省事。

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/04-高级功能/Claude MCP 使用指南.md
- 重合候选 · L979 更新记录 · | 日期 | 变更摘要 | |------|----------| | 2026-08-10 | 同步 2026-08 MCP 行为：capability discovery（`tools/list`、`prompts/list`、`resources/list`）对瞬时网络错误自动重试（v2.1.191+）；会话工作目录加入 MCP `roots/list
- 独有内容候选 · L21 Claude MCP 使用指南 · **MCP 能力示例**： - 从问题跟踪器实现功能："添加 JIRA 问题 ENG-4521 中描述的功能，并在 GitHub 上创建 PR" - 分析监控数据："检查 Sentry 和 Statsig 以检查 ENG-4521 中描述的功能的使用情况" - 查询数据库："根据我们的 PostgreSQL 数据库，找到使用功能 ENG-4521 的 10 

## ca6bbf42b11f0595 · 对照原文，评估合并或补充
共同线索：≈并发、≈配置、≈缓存、6、ai、claude、code、dynamic、subagents、workflows、位置、作流
风险：版本或参数差异待核实：10%、15 分钟、80%、90 秒、95%、v2.1.154、v2.1.160、v2.1.178、v2.1.193、v2.1.198、v2.1.200、v2.1.203；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/03-进阶应用/Claude Code Subagents 完整指南.md
- 重合候选 · L1349 更新记录 · - **2026-08-10**：同步到 2026-08 现状（覆盖 v2.1.193–v2.1.226，来源库 SB-05/SB-06/SB-07）。 - **默认后台运行**：Subagents 默认在后台运行（v2.1.198+），无需 `background: true`。 - **并发上限**：默认 20 个并发，`CLAUDE_CODE_MAX_
- 独有内容候选 · L201 配置字段详解 · | 字段 | 必需 | 描述 | |------|------|------| | `name` | ✅ | 唯一标识符（小写字母和连字符） | | `description` | ✅ | 自然语言描述。包含 "use PROACTIVELY" 鼓励自动调用 | | `tools` | ❌ | 逗号分隔的工具列表。省略则继承所有工具 | | `disallo

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/04-高级功能/Claude Code Dynamic Workflows 使用指南.md
- 重合候选 · L485 更新记录 · - 2026-08-10：同步到 2026-08 现状（覆盖 v2.1.198–v2.1.225，来源库 SB-06/SB-12，并核实官方 workflows 文档）。 - **规模建议**：新增 `workflowSizeGuideline` 设置与 `/config`「Dynamic workflow size」（small <5 / medium <
- 独有内容候选 · L109 核心触发方式 · 1. **运行内置 workflow**：`/deep-research <问题>` —— 内置的 workflow 之一，会扇出多个 web 搜索 agent、交叉验证后输出带引用的报告。v2.1.218 起 `/deep-research` 只在你主动调用时运行，Claude 不会再自行启动 [来源: R1][来源: R9][来源: R10] 2. **

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/04-高级功能/Claude Code 高级功能.md
- 重合候选 · L753 键盘快捷键完整参考 · | 快捷键 | 描述 | |--------|------| | `Ctrl+C` | 取消当前输入/生成 | | `Ctrl+D` | 退出 Claude Code | | `Ctrl+G` | 在外部编辑器中编辑计划 | | `Ctrl+L` | 清屏 | | `Ctrl+O` | 切换详细输出（查看推理） | | `Ctrl+R` | 反向搜索历史 |
- 独有内容候选 · L362 默认阻止的操作 · | 阻止的操作 | 示例 | |------------|------| | 管道安装 | `curl \| bash` | | 发送敏感数据 | 通过网络发送 API 密钥、凭证 | | 生产部署 | 针对生产环境的部署命令 | | 批量删除 | 大目录的 `rm -rf` | | IAM 更改 | 权限和角色修改 | | 强制推送主分支 | `git p

## 239ebd2e8beec038 · 独立保留
共同线索：无可靠词项
风险：版本或参数差异待核实：1 分钟、20000ms、3600 秒、5 分钟、V0、v2.1.193、v2.1.200、v2.1.205、v2.1.206、v2.1.207、v2.1.221、v3；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/04-高级功能/Claude Code 定时任务自动化指南.md
- 重合候选 · L10  · > [!tip] 更新说明 > **🚀 重大更新（2026年3月）**：Claude Code 现已内置 **`/loop` 命令**，支持官方定时任务功能！任务最长运行 **7 天**，支持固定间隔或让 Claude 自定节奏（self-paced）。详见 [[#9-官方方案-loop-命令推荐]] > > **macOS 用户注意**：对于需要长期运行或
- 独有内容候选 · L668 8. Claude Code Hooks 集成 · | 事件 | 触发时机 | 用途 | |------|----------|------| | `SessionStart` | 会话开始时 | 初始化环境、加载配置 | | `SessionEnd` | 会话结束时 | 清理、日志 | | `UserPromptSubmit` | 用户提交提示词时 | 验证提示词 | | `PreToolUse` | 工具

## 6ccd0308e12fbc1b · 独立保留
共同线索：无可靠词项
风险：版本或参数差异待核实：10%、5 分钟、60 秒、80%、90%；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/04-高级功能/LLM-Prompt-Caching-提示缓存.md
- 重合候选 · L12 LLM Prompt Caching 提示缓存 · > [!info] 概述 > **Prompt Caching（提示缓存）是 Claude API 和 Claude Code 的核心成本优化机制**——将不变的提示前缀缓存复用，避免重复计费和传输，可降低 **90% 的输入 token 成本** 和 **80% 的延迟**。理解缓存原理是高效使用 Claude Code 的关键。
- 独有内容候选 · L400 更新记录 · - **2026-08-10**：同步 2026-08 现状（基于共享资料库 SB-01 / SB-20）。 - 新增「1M 上下文与更大的缓存窗口」小节：Sonnet 5 / Opus 5 原生 1M 上下文、缓存窗口对比、`CLAUDE_CODE_DISABLE_1M_CONTEXT=1` 强制回 200K 自动压缩。 - 新增「长上下文分段缓存（1M 

## e6f7456b86ac8e2b · 对照原文，评估合并或补充
共同线索：≈缓存、≈配置、claude、code、教程、01、02、03、04、入门、功能、参考
风险：未自动发现，仍需人工核实

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/Claude Code MOC.md
- 重合候选 · L62 04 高级功能 · | 笔记 | 说明 | |------|------| | [[Claude Code 高级功能]] | 总览：Planning Mode、Auto Mode、沙盒、桌面应用 | | [[Claude Code Slash Commands 完整参考]] | 所有内置 Slash 命令 + 自定义命令编写 | | [[Claude MCP 使用指南]] | 
- 独有内容候选 · L62 04 高级功能 · | 笔记 | 说明 | |------|------| | [[Claude Code 高级功能]] | 总览：Planning Mode、Auto Mode、沙盒、桌面应用 | | [[Claude Code Slash Commands 完整参考]] | 所有内置 Slash 命令 + 自定义命令编写 | | [[Claude MCP 使用指南]] | 

### /Users/zhqznc/Documents/项目/AI学习/Claude Code 教程/sortspec.md
- 重合候选 · L34 Sortspec - Claude Code 教程 · - index: 04 title: 高级功能 files: - 04-高级功能/Claude Code 高级功能 - 04-高级功能/Claude Code Slash Commands 完整参考 - 04-高级功能/Claude Code 定时任务自动化指南 - 04-高级功能/Claude MCP 使用指南 - 04-高级功能/如何编写Skills -
- 独有内容候选 · L3 Sortspec - Claude Code 教程 · sort_by: - method: frontmatter field: order asc: true - method: filename asc: true

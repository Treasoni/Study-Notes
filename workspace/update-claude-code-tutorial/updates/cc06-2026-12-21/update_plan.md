# 更新计划 — settings.json 配置详解（cc06，2026-12-21）

## 基本信息

| 项 | 值 |
|---|---|
| existing_note_path | `AI学习/Claude Code 教程/02-基础功能/settings.json 配置详解.md` |
| update_goal | 清掉老旧、失效的配置键与命令，补齐当前版本（Claude Code 2.1.330）仍有效的取值与作用范围 |
| destination_mode | patch-in-place（vault 内原文件局部 patch，不重写未过时段落） |
| moc_path | `AI学习/Claude Code 教程/Claude Code MOC.md`（笔记标题未变，仅确认索引，不改正文） |
| 一手证据 | 本机 Claude Code CLI 2.1.330 二进制内置 settings schema（zod `.describe` / 枚举 / 默认值）与内置命令文案，2026-12-21 提取核对 |

## 过时映射（Stale Map）

### 需要更新 / 删除

| # | 位置 | 旧内容 | 问题 | 处理 |
|---|---|---|---|---|
| 1 | 配置文件层级 | `~/.claude/managed-settings.d/*.json` 作为托管路径 | 路径不存在；托管设置按 OS 固定目录存放 | 改为 macOS `/Library/Application Support/ClaudeCode`、Linux `/etc/claude-code`、Windows `C:\Program Files\ClaudeCode`（`managed-settings.json` + `managed-settings.d/`）；补 `--settings`（flag）层级与优先级链 `user < project < local < flag < policy` |
| 2 | 查看配置命令 | `/checkup` 标注为「查看当前生效的完整配置」 | `/checkup` 是 `/doctor` 的别名（健康检查），不用于查看/修改配置 | 改为 `/config`（别名 `/settings`）看/改设置；`/doctor`（别名 `/checkup`）健康检查；`/hooks` 查看 Hook；`/status` 看版本/账号/模型/MCP/告警 |
| 3 | §1 `fallbackModel` | 「最多 3 个」 | 无依据，schema 为字符串数组，无数量上限 | 删掉上限；补 `"default"` 展开为默认模型、CLI `--fallback-model` 优先 |
| 4 | §2 `effortLevel` | 表格含 `max`，标注「medium 默认」、版本号（Opus 4.7/4.8+、4.6+） | `effortLevel` schema 只接受 `low/medium/high/xhigh`；`max` 是会话级；默认档位随模型而定 | 拆出 `max` 说明（`/effort max` / `--effort max`）；删去固定「默认 medium」；删版本号标注，改为「模型支持才可用、不支持会降级」；补 `maxEffortLevel`、`modelSettings` 两个字段 |
| 5 | §3 `defaultMode` | 示例 `"manual"` 当作唯一写法 | 规范值是 `default`，`manual` 只是别名 | 示例改 `"default"` 并标注别名；权限模式表补齐 `default`/`acceptEdits`/`plan`/`dontAsk`/`auto`/`bypassPermissions`；补 `permissions.ask`、`blockReadsOutsideWorkingDirectories`、`disableBypassPermissionsMode`；匹配规则改 `Tool(specifier)` 形式并补 `Bash(git:*)` 前缀与文件工具 glob |
| 6 | §4 自动压缩 | `precomputeCompactionEnabled` 默认 `false` | 实测默认 `true`（`ll("precomputeCompactionEnabled", true)`） | 改默认 `true`；补 `idleCompaction`（默认 `true`，`false` 停止空闲压缩） |
| 7 | §4 `autoCompactWindow` | 「范围 100000–1000000」 | schema 只有下限 100000，无 1000000 上限 | 改为「最小 100000（约 100k），无证据表明有上限；可填数字或 `"auto"`」 |
| 8 | §4 `/autocompact` 写入位置 | 「写入 `~/.claude/settings.json`」 | 实际写入用户设置的 `modelSettings.<模型名>.autoCompactWindow` | 更正写入位置；`"auto"` 改为「按模型调优的窗口」，删去「如 1M 模型约 967K」这类无来源数字 |
| 9 | §4 窗口选值建议 | 「约 80%」百分比 + 128K→120000–140000 等表格 | 无来源数字，且与「不超过模型硬上限」自相矛盾 | 删百分比与表格；改为「优先用 `/autocompact auto` 或 `--autocompact auto` 自动调优；手填须 ≥100000 且低于模型上下文窗口」 |
| 10 | §6 Hooks 示例 | `"matcher": "Bash(rm *)"`、`"timeout": 5000`、`{{tool_input.file_path}}` | matcher 是**工具名**模式（`Bash`/`Write\|Edit`），不是命令；timeout 单位是**秒**；command hook 从 stdin 读 JSON，没有 `{{...}}` 占位符 | 重写示例为 `matcher: "Bash"` + `jq -r '.tool_input.command'` + `exit 2` 阻止；PostToolUse 用 `Write\|Edit` + `jq -r '.tool_response.filePath // .tool_input.file_path'`；补 stdin JSON 字段、exit code 2 语义、JSON 输出 `permissionDecision` |
| 11 | §6 钩子类型 & 事件 | 类型缺 `mcp_tool`；事件只列 7 个 | 现有 5 类（command/http/prompt/agent/mcp_tool），33 个事件 | 补 `mcp_tool` 与 prompt/agent 仅支持工具事件的限制；事件表补全常用事件并注明完整列表 |
| 12 | §7 MCP 配置 | 把 `mcpServers` 写进 settings.json | `mcpServers` 不是 settings.json 的键 | 改为 `~/.claude.json` 顶层（user）、`~/.claude.json` 的 `projects["<cwd>"].mcpServers`（local）、`.mcp.json`（project）、托管 `managedMcpServers`（仅 http/sse） |
| 13 | §8 其他配置 | `"plugins": [...]` | 不是合法 settings 键 | 改为 `enabledPlugins` 对象 `{"plugin@marketplace": true}`，只有 `true` 才启用 |
| 14 | §9 沙盒 | `sandbox.filesystem.disabled` 未写平台限制；`strictAllowlist` 未写生效范围 | 前者仅 macOS/Linux/WSL 生效（原生 Windows 忽略）；后者只对沙盒命令生效（WebFetch 等进程内工具不受限），且仅用户/托管/`--settings` 设置生效 | 说明写进表格行 |
| 15 | §10 `disableAutoMode` | `"disableAutoMode": true`（boolean） | schema 是字符串枚举 `["disable"]` | 改为 `"disableAutoMode": "disable"`（字符串枚举，不是 boolean）；`autoMode.classifyAllShell` 描述按原文更正；补 `autoMode` 的 `allow`/`soft_deny`/`hard_deny`/`environment` |
| 16 | §11 `axScreenReader` | 等效方式视为哪种设置都行 | 项目/本地设置被忽略，只有用户/托管设置、`--ax-screen-reader`、`CLAUDE_AX_SCREEN_READER` 生效 | 补作用范围 |
| 17 | §12 `vimInsertModeRemaps` | `"jj": "Esc"` | 目标只支持 `"<Esc>"`；键必须正好两个可打印字符；仅 `editorMode: "vim"` 生效 | 改示例，补约束 |
| 18 | §12 `workflowSizeGuideline` | 只有 small/medium/large，「medium 默认」 | 缺 `unrestricted`；未设置默认 medium，Pro 计划默认 small；有 agent 数量阈值 | 补全 4 个值与阈值、默认规则、「只是建议」 |
| 19 | §13 跨会话 | `"crossSessionInbound": true`、`"dialogExpiry": "24h"` | 前者是字符串枚举 `accept/hold/refuse`；后者是 `60s/5m/10m/never`（默认 5m） | 示例与表格按枚举重写 |
| 20 | 场景示例 / FAQ / 最佳实践 / 小结 | `"defaultMode": "manual"`、`"matcher": "Bash(git push *)"`、`/checkup`、`settings.local.json` 典型内容含「个人 API Key」 | 跟随上述 1/2/5/10 的失效项；且与「不要存 API Key」自相矛盾 | 同步改为 `default`、`matcher: "Bash"`、`/doctor`，删「个人 API Key」 |
| 21 | 参考资料 | 只有 3 条旧链接 | 本次取值来自 CLI 内置 schema | 追加「本机 Claude Code 2.1.330 CLI 内置 settings schema（2026-12-21 核对）」 |

### 保留不动

- 层级合并规则、环境变量段落、凭据掩码、`cleanupPeriodDays`、`fileCheckpointingEnabled`、`emojiCompletionEnabled`、`$schema`、`verbose`、FAQ 里与现状一致的问题与答案、Do's/Don'ts 中仍成立的条目。

### 需要新增

- §2 的 `maxEffortLevel`、`modelSettings`（含 `/effort` 保存位置）。
- §3 的 `permissions.ask`、`blockReadsOutsideWorkingDirectories`、`disableBypassPermissionsMode`。
- §4 的 `idleCompaction`。
- §6 的 hook 输入 JSON 字段、退出码与 JSON 输出说明。
- §13 两个字段的枚举语义。
- `## 更新记录` 新增 2026-12-21 条目。

## 风险与待确认

- `dialogExpiry` 描述里「被忽略于项目设置」归属的是它前一个字段（`askUserQuestionTimeout` 类），未写进 `dialogExpiry`，笔记不据此下结论。
- 网络抓取不可用（curl 超时、WebFetch 拒绝、opencli 浏览器未连接），所有取值来自本机 CLI 2.1.330 二进制内置 schema 与内置命令文案，而非官网页面；若官网文档与 CLI 不同步，以实机为准。
- workspace 副本漂移：本次只更新 vault 一侧；旧 workspace 副本 `updates/cc06/updated_note.md` 停留在 2026-08-10，且其中包含本次判定为错误的取值（如 `defaultMode: "manual"` 唯一写法、`crossSessionInbound: true`），需在报告中登记并请用户确认同步方向，不默认回写。

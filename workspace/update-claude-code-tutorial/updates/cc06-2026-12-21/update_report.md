# 更新报告 — settings.json 配置详解（cc06，2026-12-21）

## 结果摘要

| 项 | 值 |
|---|---|
| 目标笔记 | `AI学习/Claude Code 教程/02-基础功能/settings.json 配置详解.md` |
| 模式 | patch-in-place（原地局部 patch） |
| 内容改动日期 | 2026-12-21（报告落盘 2026-12-23） |
| frontmatter | `updated: 2026-08-12` → `2026-12-21`（`status: updated` 不变） |
| 更新记录 | 在 `## 更新记录` 顶部新增 2026-12-21 条目 |
| 结构 | 保留原有 `##` / `###` 结构与写作风格；未重写未过时段落 |
| 校验 | 16 个 ```json 代码块全部可解析；`.claude/scripts/check-md-structure.py` 0 处可疑；旧表述残留 grep 复查通过 |

## 改动清单（按笔记小节）

| 小节 | 改了什么 |
|---|---|
| 配置文件层级 | 托管设置改为 OS 固定目录（macOS `/Library/Application Support/ClaudeCode`、Linux `/etc/claude-code`、Windows `C:\Program Files\ClaudeCode`，`managed-settings.json` + `managed-settings.d/`）；补 `--settings`（flag）层级与优先级链 `user < project < local < flag < policy`；`/checkup` 改为 `/doctor`（别名 `/checkup`），查看/改配置改用 `/config`（别名 `/settings`），补 `/status` |
| 1. 模型配置 | `fallbackModel` 删去「最多 3 个」，补 `"default"` 展开与 `--fallback-model` 优先 |
| 2. 推理努力级别 | `effortLevel` 只接受 `low/medium/high/xhigh`；`max` 是会话级（`/effort max`、`--effort max`）；无固定默认档位；模型不支持会降级；新增 `maxEffortLevel`、`modelSettings`（含 `/effort` 保存到 `modelSettings.<模型>.effortLevel`） |
| 3. 权限控制 | `defaultMode` 规范值为 `default`（`manual` 是别名，界面显示 Manual）；模式表补 `dontAsk`、`auto`；新增 `permissions.ask`、`blockReadsOutsideWorkingDirectories`、`disableBypassPermissionsMode`；规则格式统一 `Tool(specifier)`，补 `Bash(git:*)` 前缀与 `Edit(docs/**)` glob |
| 4. 自动压缩 | `precomputeCompactionEnabled` 默认改为 `true`；`autoCompactWindow` 改为「最小 100000，可写 `"auto"`」，删无来源的 1000000 上限；新增 `idleCompaction`（默认 `true`）；`/autocompact` 写入位置改为 `modelSettings.<模型名>.autoCompactWindow`；删去「约 80%」与 128K/200K/1M 建议表、删去 967K 示例数字 |
| 6. Hooks | 示例改为 `matcher: "Bash"` + `jq -r '.tool_input.command'` + `exit 2`，`matcher: "Write\|Edit"` + stdin JSON；`timeout` 改为秒；补 stdin JSON 字段、退出码语义、`permissionDecision` JSON 输出；钩子类型补 `mcp_tool` 与 prompt/agent 仅限工具事件；事件表扩到 10 个常用事件，附 33 个完整事件枚举 |
| 7. MCP | 明确 `mcpServers` 不是 settings.json 键；作用域表：`~/.claude.json` 顶层（user）、`projects["<cwd>"].mcpServers`（local）、`.mcp.json`（project）、`managedMcpServers`（仅 http/sse）；示例块标注为项目级 `.mcp.json` |
| 8. 其他配置 | `plugins` 改为 `enabledPlugins` 对象（只有 `true` 启用） |
| 9. 沙盒 | `sandbox.filesystem.disabled` 补「仅 macOS / Linux(WSL) 生效，原生 Windows 忽略」；`sandbox.network.strictAllowlist` 补「只约束沙盒命令（WebFetch 不受限）」与「仅用户/托管/`--settings` 生效，项目/本地忽略」 |
| 10. Auto Mode | `disableAutoMode` 改为字符串 `"disable"`（非 boolean）；`classifyAllShell` 描述按原文更正（暂停 Bash/PowerShell allow 规则、默认 `false`）；补 `autoMode` 的 `allow`/`soft_deny`/`hard_deny`/`environment` 与 `"$defaults"` |
| 11. 无障碍 | 补作用范围：项目/本地设置忽略，仅用户/托管设置、`--ax-screen-reader`、`CLAUDE_AX_SCREEN_READER` 生效 |
| 12. 输入与工作流体验 | `vimInsertModeRemaps` 示例改为 `"<Esc>"`，补「键正好两个可打印字符、目标唯一、仅 `editorMode: "vim"` 生效」；`workflowSizeGuideline` 补 `unrestricted`、agent 阈值（<5 / <10 / <50）、默认值与优先于 `/config`；`language` 补「语音听写」 |
| 13. 跨会话消息 | `crossSessionInbound` 改为 `accept`/`hold`/`refuse` 枚举并写清未设置时的同类判断；`dialogExpiry` 改为 `60s`/`5m`/`10m`/`never`（默认 5m） |
| 场景配置示例 | 团队示例 `matcher` 改为 `Bash` 并说明脚本从 stdin 读 JSON；最小安全配置 `defaultMode` 改为 `"default"`；个人示例改用 `Bash(git:*)` 前缀，移除 `Bash(node *)` 并加 warning 说明解释器通配等于放行任意代码执行 |
| 常见问题 / 最佳实践 / 小结 | `/checkup` → `/doctor`；权限模式 FAQ 与建议改为 `default` 起步；`settings.local.json` 典型内容去掉「个人 API Key」；环境变量引用 FAQ 改为 `.mcp.json` 语境 |
| 参考资料 | 追加「本机 Claude Code 2.1.330 内置 settings schema 与内置命令文案（2026-12-21 提取核对）」 |

## 来源

| 来源 | 用途 | 日期 |
|---|---|---|
| 本机 `/Users/zhqznc/.local/share/claude/versions/2.1.330`（CLI 2.1.330 二进制，`strings` 导出到 `/tmp/cc-strings.txt` 后提取） | 一手取值来源：settings 顶层 zod schema `.describe()`、枚举、默认值（`ll("precomputeCompactionEnabled", true)` 等）、内置命令文案（`/config`、`/doctor`、`/hooks`、`/status`、`/autocompact`）、内置 Hooks 文档 | 2026-12-21 |
| `claude --version` | 确认版本 2.1.330 | 2026-12-21 |

> 网络受限：`curl` 超时、`WebFetch` 所有域名被拒、`opencli` 浏览器扩展未连接，故未引用官网页面；本次所有取值均来自本机 CLI 内置 schema 与内置文案。

## 校验

- 16 个 ```json 代码块全部 `json.loads` 通过。
- `.claude/scripts/check-md-structure.py`：扫描 1 个文件，0 处可疑。
- 旧表述 grep 复查：`/checkup`、`manual`、`Bash(rm *)`、`{{`、`"plugins"`、`disableAutoMode: true`、`crossSessionInbound: true`、`24h`、`967K`、`1000000` 等仅保留在别名说明、历史更新记录和否定说明中，无残留错误用法。
- 双链 `[[Claude Code 会话管理#配置系统详解]]` 锚点存在（该文件第 56 行 `## 配置系统详解`）。
- MOC `AI学习/Claude Code 教程/Claude Code MOC.md`：第 44 行索引项标题未变，无需改；未复制正文。

## 未处理风险与待确认

1. **vault / workspace 漂移**：本次只更新 vault 一侧（`AI学习/Claude Code 教程/02-基础功能/settings.json 配置详解.md`）。`workspace/update-claude-code-tutorial/updates/cc06/updated_note.md` 是 2026-08-10 的旧快照（`updated: 2026-08-10`），且仍包含本次判定为错误或过时的写法（例如把 `"defaultMode": "manual"` 当作唯一写法、`crossSessionInbound: true`、`dialogExpiry: "24h"`、`disableAutoMode: true`、`"plugins"` 等）。该 run 已是 `current_phase: done`，workspace 快照不会再被流程更新。**没有回写 workspace**；同步方向（vault → workspace 刷新快照，或明确弃用 workspace 副本）请用户确认后再动。
2. **`dialogExpiry` 的范围句**：CLI 描述中「忽略于项目设置文件」一句实际归属于 `dialogExpiry` 前一个字段，本次未把它写进 `dialogExpiry` 行，避免张冠李戴。
3. **`/autocompact` 与更高优先级设置的交互**：旧条目保留「命令会保存你的值，但当前会话保持高优先级窗口并提示」的表述，本次未重新实测该提示文案，以实机为准。
4. **凭据掩码段**：沿用 2026-08 版本内容，本次未重新核验其字段细节。
5. **环境变量优先级**（`CLAUDE_CODE_AUTO_COMPACT_WINDOW` 高于 flag/配置）：沿用上一版结论，本次只确认了变量存在，未实测优先级。
6. **CLI 与官网可能不同步**：所有结论以本机 CLI 2.1.330 内置 schema 为准；若后续 `claude` 版本不同，建议以 `claude --version` 对应版本的 schema 复核。

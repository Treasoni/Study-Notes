---
title: settings.json 配置详解
tags: [claude, ai, 工具使用, claude-code, 配置]
created: 2026-07-27
updated: 2026-12-24
status: updated
source_project: claude-code-tutorial
---

# settings.json 配置详解

> [!info] 一句话
> **settings.json 是 Claude Code 的核心配置文件**，控制模型选择、权限范围、自动化钩子、环境变量等行为。支持全局、项目、本地三级配置层级。

---

## 先查作用范围与实际生效值

个人单项目覆盖写在 `.claude/settings.local.json`，团队共享约定写在 `.claude/settings.json`，跨项目偏好放用户设置。只想试一次模型可用 `--model`，在会话里用 `/status` 确认实际选择；不用同时修改项目文件、环境变量和 VS Code 偏好。

按 [设置优先级](https://code.claude.com/docs/en/settings#settings-precedence) 核对普通键，再查列表合并、托管限制及模型变量例外。**模型、努力级别和权限是不同控制项**；`/model` 和 `/effort` 不替代权限。别名与可用项受账号、服务商和组织策略影响，编辑器起始模式按 [VS Code](https://code.claude.com/docs/en/vs-code) 与 [权限模式](https://code.claude.com/docs/en/permission-modes) 核对。

## 配置文件层级

Claude Code 按优先级从低到高合并多个位置的 settings.json。CLI 内置说明给出的优先级链是：user < project < local < flag < policy。

| 位置 | 作用范围 | 是否提交 Git | 优先级 |
|------|----------|-------------|--------|
| `~/.claude/settings.json` | 所有项目（user 设置，全局） | ❌ 个人 | 低 |
| `.claude/settings.json` | 单个项目（project 设置） | ✅ 可共享 | 中 |
| `.claude/settings.local.json` | 单个项目本地覆盖（local 设置） | ❌ 不提交 | 高 |
| `--settings <file-or-json>` | 单次启动传入（flag 设置） | — | 更高 |
| 托管设置（managed policy） | 组织 / IT 统一强制 | — | 最高 |

托管设置放在各系统的固定目录里，主文件名为 `managed-settings.json`，同目录下还可以放 `managed-settings.d/*.json` 分片：

| 系统 | 托管设置目录 |
|------|-------------|
| macOS | `/Library/Application Support/ClaudeCode` |
| Linux / WSL | `/etc/claude-code` |
| Windows | `C:\Program Files\ClaudeCode` |

**合并规则**：对普通同名键，优先级高的值优先；部分列表合并，受限制的安全键有例外。环境变量是否高于对应键需单独查，不当作一个统一层级。

```bash
# 打开设置面板，查看/修改当前配置（别名 /settings）
/config

# 健康检查：安装、权限、hooks、更新等（别名 /checkup）
/doctor

# 查看工具事件已配置的 Hook
/hooks

# 查看版本、账号、模型、MCP 服务器与设置告警
/status
```

> [!note] `/checkup` 不是查看配置的命令
> `/checkup` 是 `/doctor` 的别名，只做健康检查；查看或修改配置用 `/config`（别名 `/settings`）。

> 配置优先级详细说明见 [[Claude Code 会话管理#配置系统详解]]

---

## 完整配置字段

### 1. 模型配置

```json
{
  "model": "sonnet",
  "fallbackModel": ["haiku"]
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `model` | string | 默认使用的模型（`sonnet`、`opus`、`haiku` 等） |
| `fallbackModel` | string[] | 主模型过载或不可用时的备选模型链，按顺序尝试；每项可写模型名或别名，`"default"` 展开为默认模型；CLI 参数 `--fallback-model` 优先 |

模型设置支持多种方式覆盖：settings.json → 环境变量 `ANTHROPIC_MODEL` → CLI 参数 `--model`，后者的优先级更高。

> 模型与推理参数详细说明见 [[Claude Code 模型与推理设置]]

### 2. 推理努力级别

```json
{
  "effortLevel": "high",
  "maxEffortLevel": "high",
  "modelSettings": {
    "claude-sonnet-4-6": { "effortLevel": "medium" }
  }
}
```

顶层 `effortLevel` 合法取值只有 4 个：

| 值 | 说明 |
|----|------|
| `low` | 快速响应，最少 token |
| `medium` | 标准思考 |
| `high` | 深度推理 |
| `xhigh` | 极深推理（模型支持时才可用） |

- **`max` 不写进 `effortLevel`**：它是会话级档位，用 `/effort max` 或启动参数 `--effort max` 临时开启；`/effort` 保存时也不会把 `max` 写进设置文件。
- **没有固定默认档位**：不设置时使用「当前模型的默认努力级别」，不同模型不同（CLI 里显示为该模型的 default effort）。
- **模型不支持所选档位时会自动降级**，CLI 会提示。

两个相关字段：

| 字段 | 类型 | 说明 |
|------|------|------|
| `maxEffortLevel` | string | 努力级别上限，可取 `low` / `medium` / `high` / `xhigh` / `max`。超过上限的 `/effort`、`--effort`、`CLAUDE_CODE_EFFORT_LEVEL` 或模型默认值都会被钳到上限；多个设置文件都写了时取最低值 |
| `modelSettings` | object | 按**规范模型名**（canonical model name，也匹配带日期、`[1m]`、Bedrock、Vertex 写法）逐模型覆盖设置；目前子字段有 `effortLevel`、`maxEffortLevel`、`autoCompactWindow`，同一设置文件内覆盖同名的顶层值 |

会话中可用 `/effort` 命令动态切换，优先级高于配置文件；`/effort` 会把结果保存到用户设置的 `modelSettings.<当前模型>.effortLevel`。

### 3. 权限控制

```json
{
  "defaultMode": "default",
  "permissions": {
    "allow": [
      "Read",
      "Write",
      "Edit",
      "Bash(npm run *)",
      "Bash(git:*)",
      "Bash(cargo:*)",
      "WebSearch",
      "WebFetch"
    ],
    "ask": [
      "Bash(git push:*)"
    ],
    "deny": [
      "Bash(rm -rf *)",
      "Bash(sudo *)",
      "Bash(chmod 777 *)"
    ]
  }
}
```

权限配置是 settings.json 中**最重要也最需要谨慎**的部分：

**权限模式（defaultMode）**

权限模式决定 Claude Code 如何审批操作。规范写法是 `"defaultMode": "default"`（CLI 等价 `--permission-mode default`）；界面标题显示为 **Manual**，`"manual"` 也作为 `default` 的别名被接受。

| 值 | 说明 |
|----|------|
| `default` | 默认模式（界面显示 Manual，别名 `manual`），需要权限的操作逐次询问、手动确认 |
| `acceptEdits` | 自动接受文件编辑 |
| `plan` | 规划模式（Planning mode），不实际执行工具 |
| `dontAsk` | 不弹出权限询问；未被 `allow` 规则放行的操作直接拒绝 |
| `auto` | 由 Auto mode 分类器判断放行或拒绝（见下方「Auto Mode 配置」） |
| `bypassPermissions` | 跳过所有权限检查（最危险，不推荐日常使用） |

> [!tip] 大白话
> `defaultMode` 就是"Claude Code 该多听话"的档位。`default` 相当于"每件事都先问我一声"，最安全；档位越往上，Claude 越自主，风险也越高。

| 字段 | 类型 | 说明 |
|------|------|------|
| `allow` | string[] | 允许 Claude Code 自动执行的操作（无需每次确认） |
| `ask` | string[] | 命中时**总是先询问确认**的规则 |
| `deny` | string[] | 禁止执行的操作（即使你手动确认也不行） |
| `blockReadsOutsideWorkingDirectories` | boolean | 在所有权限模式下拒绝 Read / Grep / Glob / LSP 读取工作目录之外的文件；任何 `allow` 规则都不能解除；也会约束点名工作目录外路径的 shell 命令 |
| `disableBypassPermissionsMode` | string | 设为 `"disable"` 时禁用 bypassPermissions 模式 |

**匹配规则**：规则统一写成 `["Tool(specifier)"]`，可用 `*` 通配。CLI 内置示例：`["Bash(npm run build)", "Edit(docs/**)", "Read(~/.zshrc)"]`。

| 模式 | 示例 | 说明 |
|------|------|------|
| 精确工具名 | `"Read"` | 匹配 Read 工具的所有调用 |
| Bash 命令前缀 | `"Bash(git:*)"` | 匹配所有以 `git` 开头的 bash 命令（`:*` 是前缀语法） |
| Bash 命令带通配 | `"Bash(rm -rf *)"` | 匹配 `rm -rf` 开头的命令 |
| Bash 命令精确 | `"Bash(npm install)"` | 只匹配 npm install |
| 文件路径 glob | `"Edit(docs/**)"` | 只匹配 `docs/` 下的编辑操作 |
| 通配符 | `"Bash(*)"` | 放行所有 bash 命令（不推荐） |

> [!warning] 权限配置建议
> - `allow` 列表应遵循**最小权限原则**，只放行你信任的、高频使用的操作
> - `Bash(*)` 放行所有 bash 命令有安全风险，建议按需放行具体命令
> - 不要放行 `rm -rf`、`sudo`、`chmod 777` 等危险命令
> - 不熟悉时保持默认（`defaultMode: "default"`），让 Claude Code 每次询问，更安全

### 4. 自动压缩

```json
{
  "autoCompactEnabled": true,
  "autoCompactWindow": 200000,
  "precomputeCompactionEnabled": true,
  "idleCompaction": true
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `autoCompactEnabled` | boolean | 是否自动压缩（默认 `true`；`false` 关闭，需手动 `/compact`） |
| `autoCompactWindow` | integer | 自动压缩窗口，单位 token，**最小 100000**（CLI 文案：`auto, or at least 100k tokens`），也可写 `"auto"` 让窗口按模型调优；值越小压缩越频繁、越省上下文，值越大压得越少 |
| `precomputeCompactionEnabled` | boolean | 后台预计算压缩摘要，压缩发生时更快（**默认 `true`**；仅在自动压缩开启时生效） |
| `idleCompaction` | boolean | 会话空闲时是否压缩长对话（**默认 `true`**；设为 `false` 停止空闲压缩） |

> [!warning] 旧配置已变更
> 旧版 `autoCompactThreshold`（按百分比设置阈值）已废弃。压缩窗口改为**按 token 数**控制：可用 settings.json 的 `autoCompactWindow`、会话内 `/autocompact` 命令、CLI 参数 `--autocompact` 或环境变量 `CLAUDE_CODE_AUTO_COMPACT_WINDOW` 调整（最小 100000 token）。

> [!note] `/autocompact`、`--autocompact` 与 `CLAUDE_CODE_AUTO_COMPACT_WINDOW` 的区别
> 同一个窗口值有多个设置入口，作用范围和优先级不同：
>
> | 方式 | 作用范围 | 是否写入文件 | 能否覆盖更高优先级 settings |
> |------|---------|-------------|---------------------------|
> | settings.json `autoCompactWindow` | 按配置层级生效 | ✅ 手动编辑 | 视层级而定 |
> | `/autocompact 500k` | 当前会话 + 以后 | ✅ 写入用户设置的 `modelSettings.<模型名>.autoCompactWindow` | ❌ 被项目/托管配置拦截 |
> | `--autocompact 500k` | 单次启动 | ❌ | ✅ 不被更高优先级抢占 |
> | `CLAUDE_CODE_AUTO_COMPACT_WINDOW=500000` | 单次启动/脚本 | ❌ | ✅ 优先级最高 |
>
> - `/autocompact <值>`：立即生效并保存到用户设置（`~/.claude/settings.json`）的 `modelSettings.<模型名>.autoCompactWindow`，而不是顶层的 `autoCompactWindow`；若更高优先级作用域（`.claude/settings.json`、`.claude/settings.local.json`、组织托管）已设置该键，命令会保存你的值，但当前会话保持高优先级窗口，并会提示你。
> - `/autocompact auto`：恢复为按当前模型自动调优的窗口。
> - `--autocompact <auto|tokens>`：仅本次启动临时覆盖，不修改配置文件；取值为 `auto` 或至少 100k 的 token 数（如 `500k`、`200000`）。
> - 环境变量设置期间优先于命令、flag 和配置；此时 `/autocompact` 只报告被覆盖，不改变窗口。

> 手动压缩用 `/compact` 命令，比自动压缩更可控。

> [!tip] 窗口大小怎么选
> - 不确定就交给自动调优：会话内 `/autocompact auto`，或单次启动 `claude --autocompact auto`。
> - 手填数字时，合法下限是 **100000**（约 100k），同时不要超过当前模型的上下文窗口，否则可能来不及压缩就撞到上限。
> - 想临时试值：单次启动用 `claude --autocompact <值>` 或环境变量 `CLAUDE_CODE_AUTO_COMPACT_WINDOW`，不改任何配置文件；确认合适后再写回项目 settings.json。注意：会话内 `/autocompact` 会写入用户设置，且项目/托管配置优先级更高时当前会话不生效。

### 5. 环境变量

```json
{
  "env": {
    "NODE_ENV": "development",
    "WORKSPACE_PATH": "./workspace",
    "API_URL": "http://localhost:3000",
    "DEBUG": "true"
  }
}
```

在 Claude Code 会话中预设环境变量，影响子进程和工具执行：

- 可以覆盖系统环境变量
- 项目级 settings.json 中的 `env` 适合存放非敏感的项目配置
- **不要**在 settings.json 中存放 API Key、Token 等敏感信息，应使用 `.env` 文件或系统的环境变量

### 6. Hooks（事件钩子）

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "jq -r '.tool_input.command' | grep -q '^rm ' && { echo '禁止执行 rm 命令' >&2; exit 2; } || true",
            "timeout": 30
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "jq -r '.tool_response.filePath // .tool_input.file_path' | { read -r f; prettier --write \"$f\"; } 2>/dev/null || true"
          }
        ]
      }
    ]
  }
}
```

Hooks 是 settings.json 中最复杂的功能，支持多个事件点和多种钩子类型。

**先记住三条**（旧版常见写法大多是错的）：

1. **`matcher` 匹配的是工具名**（如 `"Bash"`、`"Write|Edit"`），**不是命令内容**。想拦「某条命令」，要在命令里自己读参数：`jq -r '.tool_input.command'`。
2. **`timeout` 单位是秒**（上例 30 = 30 秒）。
3. **command 钩子从 stdin 读 JSON**，字段有 `session_id`、`tool_name`、`tool_input`、`tool_response`（仅 PostToolUse）等；不支持 `{{tool_input.file_path}}` 这种占位符。

**阻止操作**：

| 方式 | 写法 | 效果 |
|------|------|------|
| 退出码 2 | `exit 2`，原因写 stderr | PreToolUse：stderr 展示给模型并阻止工具调用；PostToolUse：stderr 立即展示给模型 |
| 退出码 0 | `exit 0` | stdout / stderr 都不展示 |
| 其他退出码 | — | stderr 只展示给用户，工具调用继续 |
| JSON 输出 | `{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"原因"}}` | PreToolUse 专用，`permissionDecision` 可取 `allow` / `deny` / `ask` |

事件（CLI 内置文档列出的常用事件）：

| 事件 | matcher | 触发时机 |
|------|---------|----------|
| `PreToolUse` | 工具名 | 工具执行前（可阻止操作） |
| `PostToolUse` | 工具名 | 工具成功后 |
| `PostToolUseFailure` | 工具名 | 工具失败后 |
| `PermissionRequest` | 工具名 | 权限提示前 |
| `Notification` | 通知类型 | 收到通知时 |
| `PreCompact` / `PostCompact` | `manual` / `auto` | 压缩前 / 压缩后（PostCompact 能拿到摘要） |
| `UserPromptSubmit` | — | 用户提交消息时 |
| `SessionStart` | — | 会话开始时 |
| `Stop` | — | Claude 停止响应时（含 clear、resume、compact） |
| `SubagentStart` / `SubagentStop` | — | 子代理生命周期 |

完整事件列表（schema 枚举）：`PreToolUse`、`PostToolUse`、`PostToolUseFailure`、`PostToolBatch`、`Notification`、`UserPromptSubmit`、`UserPromptExpansion`、`SessionStart`、`SessionEnd`、`Stop`、`StopFailure`、`SubagentStart`、`SubagentStop`、`PreCompact`、`PostCompact`、`PreModelSwitch`、`PostModelSwitch`、`PermissionRequest`、`PermissionDenied`、`Setup`、`TeammateIdle`、`TaskCreated`、`TaskCompleted`、`Elicitation`、`ElicitationResult`、`ConfigChange`、`WorktreeCreate`、`WorktreeRemove`、`InstructionsLoaded`、`CwdChanged`、`FileChanged`、`DirectoryAdded`、`MessageDisplay`。

| 钩子类型 | 说明 |
|----------|------|
| `command` | 执行 shell 命令（从 stdin 读 JSON） |
| `http` | 发送 HTTP 请求 |
| `prompt` | 用 LLM 判断条件（如 `{"type":"prompt","prompt":"Is this safe? $ARGUMENTS"}`）；仅支持工具类事件 `PreToolUse` / `PostToolUse` / `PermissionRequest` |
| `agent` | 运行一个带工具的子代理；同样仅支持工具类事件 |
| `mcp_tool` | 调用已配置 MCP 服务器上的工具（`server` + `tool` + 可选 `input`，字符串值支持 `${path}` 从 hook 输入 JSON 取值） |

> Hook 完整配置指南见 [[Claude Code Hooks 使用指南]]

### 7. MCP 服务器配置

> [!warning] `mcpServers` 不是 settings.json 的键
> MCP 服务器不写在 settings.json 里，各作用域放在各自的位置：

| 作用域 | 位置 | 说明 |
|--------|------|------|
| user | `~/.claude.json` 顶层 `mcpServers` | 所有项目可用 |
| local | `~/.claude.json` 的 `projects["<cwd>"].mcpServers` | 只对当前项目生效，不提交 Git |
| project | 项目根目录 `.mcp.json` | 提交 Git，团队共享 |
| 托管 | 托管设置里的 `managedMcpServers` | 组织统一提供；只接受 `http` / `sse` 类型，不能引用 `${VAR}` |

项目级 `.mcp.json` 示例：

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "${GITHUB_TOKEN}"
      }
    }
  }
}
```

`.mcp.json` 的 `env` 值支持 `${VAR}` 引用系统环境变量；变量未设置时该服务器会连接报错。

> [!tip] 管理方式
> MCP 服务器推荐使用 `claude mcp add` 命令管理，而非手动编辑配置文件：
> ```bash
> claude mcp add my-server -- npx -y @myserver/mcp
> ```
>
> 手动编辑适合需要自定义 `env` 映射或精确控制参数时。

### 8. 其他配置

```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "verbose": false,
  "enabledPlugins": {
    "formatter@anthropic-tools": true
  }
}
```

> [!note] 已移除或不是 settings 键的字段
> - `maxTokens` 已不在当前 schema 中；自定义系统提示词应通过 CLAUDE.md 文件管理，settings.json 不再支持 `systemPrompt`。
> - `plugins` 不是合法的 settings 键；启用插件用 `enabledPlugins`。

| 字段 | 类型 | 说明 |
|------|------|------|
| `$schema` | string | JSON Schema 地址，编辑器可自动补全和校验 |
| `enabledPlugins` | object | 启用的插件，键为 `plugin-id@marketplace-id`，值为 `true` 才真正启用，如 `{"formatter@anthropic-tools": true}` |
| `verbose` | boolean | 是否输出详细日志 |

### 9. 沙盒与安全配置

```json
{
  "sandbox": {
    "filesystem": {
      "disabled": true
    },
    "network": {
      "strictAllowlist": true
    }
  }
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `sandbox.filesystem.disabled` | boolean | 跳过文件系统隔离，但仍保留网络与 seccomp 隔离；**仅 macOS / Linux（含 WSL）生效**，原生 Windows 忽略（Windows 上沙盒进程以独立用户运行，不能跳过文件规则） |
| `sandbox.network.strictAllowlist` | boolean | 沙盒运行时对不在 `allowedDomains` 里的主机直接拒绝，而不是弹窗询问放行；**只约束沙盒命令**（WebFetch 等进程内工具不受此设置限制）；**只有用户设置、托管设置或 `--settings` 里的值生效**，项目/本地设置会被忽略 |

> [!tip] 大白话
> 沙盒像给 Claude Code 穿了一层"防护服"：文件系统隔离限制它只能读写当前目录，网络白名单限制它只能访问指定网站。`sandbox.filesystem.disabled` 相当于脱掉文件系统那层防护（信任 Claude 不乱动别的目录），但网络那层仍然穿着。

> [!note] 凭据掩码（credential masking）
> 沙盒还支持凭据掩码能力：mask 模式新增 `mode: "mask"`；支持 `extract` / `onExtractNoMatch`、`decode: "jwt"` + `maskClaims`、`awsPairs` / `sigv4`（AWS SigV4 重新签名）等，用于在子进程中保护敏感凭据。

### 10. Auto Mode 配置

```json
{
  "disableAutoMode": "disable",
  "autoMode": {
    "classifyAllShell": false
  }
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `disableAutoMode` | string | 只接受字符串 `"disable"`（**不是 boolean**）；设置后关闭 Auto mode |
| `autoMode.classifyAllShell` | boolean | 为 `true` 时，Auto mode 生效期间暂停所有 Bash/PowerShell 的 allow 规则，让所有 shell 命令都过分类器（更安全，但分类器调用更多）；默认 `false` |

`autoMode` 还支持自定义分类器规则：`allow`、`soft_deny`、`hard_deny`、`environment`（在对应位置写 `"$defaults"` 可继承内置规则）。

> [!note] Auto mode 行为变化（v2.1.205/207）
> Auto mode 会阻止篡改会话 transcript 文件；对 `$(…)` / 反引号 / `<(…)` 中的灾难性删除命令（如 `rm -rf ~`），即使加了 `--dangerously-skip-permissions` 也会提示确认。

### 11. 无障碍模式（Screen Reader）

```json
{
  "axScreenReader": true
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `axScreenReader` | boolean | 屏幕阅读器模式：输出线性纯文本、去掉装饰性边框和动画，供 VoiceOver / NVDA 使用 |

> [!tip] 大白话
> 普通终端界面是"图形化布局"，屏幕阅读器读起来很吃力。开启 `axScreenReader` 后，Claude Code 会把界面变成一行行能朗读的纯文本，方便视障用户用读屏软件操作。

等效方式（环境变量与 CLI 参数会覆盖设置文件里的值）：

| 方式 | 写法 | 生效范围 |
|------|------|----------|
| CLI 参数 | `claude --ax-screen-reader` | 本次启动 |
| 环境变量 | `CLAUDE_AX_SCREEN_READER=1` | 当前进程 |
| settings.json | `"axScreenReader": true` | **仅用户设置或托管设置生效；项目、本地设置会被忽略** |

### 12. 输入与工作流体验

```json
{
  "emojiCompletionEnabled": true,
  "vimInsertModeRemaps": {
    "jj": "<Esc>"
  },
  "workflowSizeGuideline": "medium",
  "language": "chinese",
  "fileCheckpointingEnabled": true,
  "cleanupPeriodDays": 30
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `emojiCompletionEnabled` | boolean | 开启 emoji 短码自动补全（如输入 `:thumbsup:` 自动补全 👍）；默认开启，设 `false` 关闭 |
| `vimInsertModeRemaps` | object | 自定义 Vim 插入模式按键映射：键必须是**正好两个可打印字符**，值只支持 `"<Esc>"`（回到普通模式），如 `{"jj": "<Esc>"}`；仅在 `editorMode: "vim"` 时生效 |
| `language` | string | 设定 Claude 的回复语言与语音听写语言，如 `"chinese"`、`"japanese"`、`"spanish"` |
| `fileCheckpointingEnabled` | boolean | 编辑前自动快照文件，可用 `/rewind` 回滚恢复，防手滑改坏内容 |
| `cleanupPeriodDays` | integer | 会话记录保留天数（默认 30，最小 1）；调大可长期保留历史会话，调小则更快清理 |

> [!tip] `cleanupPeriodDays` 怎么选
> 30 天是均衡默认：磁盘紧张用 7–14；想长期回顾历史会话用 60–90。如果会话精华已经通过 Hook / `.learnings/` 沉淀，原始 transcript 不必留太久，30–60 足够，避免 `~/.claude/projects/` 和 `file-history` 占用过多磁盘。

`workflowSizeGuideline` 用于给动态工作流提供规模建议：

| 值 | 说明 |
|----|------|
| `small` | 小型任务：目标少于 5 个 agent |
| `medium` | 中等规模：目标少于 10 个 agent（未设置时的默认值；Pro 计划默认 `small`） |
| `large` | 大型任务：目标少于 50 个 agent |
| `unrestricted` | 不发送规模建议 |

> [!note] 说明
> 设置文件里的 `workflowSizeGuideline`（含托管设置）优先于 `/config` 里的「Dynamic workflow size」选项，且设置该键时 `/config` 中对应行会隐藏。这只是建议，不是强制限制。

### 13. 跨会话消息

```json
{
  "crossSessionInbound": "hold",
  "dialogExpiry": "5m"
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `crossSessionInbound` | string | 其他会话发来跨会话消息时怎么处理，取值 `accept` / `hold` / `refuse`。`accept`：直接投递；`hold`：暂存等你确认，但先不让 Claude 行动；`refuse`：本会话拒收。显式设置时总是以它为准。不设置时按「权限模式同类」判断：发送方权限模式类别与你相同（bypass 对 bypass，或 prompting 对 prompting）才自动投递，不同类则挂起等你批准 |
| `dialogExpiry` | string | 转发给远程客户端的权限/用户对话框最多等待多久，以及 `hold` 的跨会话消息最多等待批准多久，超时后按安全默认处理（对话框取消 / 消息按拒绝丢弃）。取值 `60s` / `5m` / `10m` / `never`，默认 `5m`，`never` 表示不设超时 |

---

## 场景配置示例

### 个人日常开发

```json
{
  "model": "sonnet",
  "permissions": {
    "allow": [
      "Read", "Write", "Edit", "Grep", "Glob",
      "Bash(git:*)",
      "Bash(npm:*)",
      "Bash(ls:*)", "Bash(cat:*)", "Bash(mkdir:*)"
    ],
    "deny": [
      "Bash(rm -rf *)",
      "Bash(sudo *)"
    ]
  }
}
```

> [!warning] 不要把解释器通配放进 allow
> `Bash(node:*)`、`Bash(python3:*)` 这类解释器规则等价于放行任意代码执行，CLI 内置安全提示明确要求不要加入；同理还有 `bash`、`eval` 等 shell。

### 团队项目共享

```json
{
  "model": "opusplan",
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": ".claude/hooks/check-branch.sh" }
        ]
      }
    ]
  },
  "env": {
    "NODE_ENV": "development",
    "PROJECT_STANDARD": "typescript-strict"
  }
}
```

> 脚本从 stdin 读 hook 输入 JSON（用 `jq -r '.tool_input.command'` 取命令），自行判断是不是 `git push` 并决定是否 `exit 2` 阻止；`matcher` 只写工具名 `Bash`。

### 最小安全配置（新手推荐）

```json
{
  "model": "sonnet"
}
```

留空 allow 列表（保持 `defaultMode: "default"`），Claude Code 会在执行每个操作前询问确认，适合初学者或安全敏感场景。

---

## 常见问题

### Q: 配置不生效怎么办？

**排查步骤**：

1. **检查位置**：确认文件在正确的位置（`.claude/settings.json` 而非 `.claude/settings.json.txt`）
2. **检查 JSON 格式**：JSON 不允许注释，末尾不能有多余逗号
3. **检查优先级**：是否有 `.claude/settings.local.json` 覆盖了你的配置
4. **使用 `/doctor`**：运行 `/doctor`（别名 `/checkup`）进行系统诊断
5. **重启会话**：修改 settings.json 后需要重启 Claude Code 会话

### Q: .claude/settings.json 和 .claude/settings.local.json 有什么区别？

| | `settings.json` | `settings.local.json` |
|--|----------------|----------------------|
| 用途 | 团队共享配置 | 个人本地覆盖 |
| Git | ✅ 提交 | ❌ `.gitignore` 已排除 |
| 优先级 | 低 | 高 |
| 典型内容 | 模型、Hooks、权限白名单 | 本地路径、调试开关、个人权限覆盖（不要放 API Key） |

### Q: 修改后需要重启会话吗？

大部分配置需要，少部分不需要。安全做法：修改后重启 Claude Code 会话。

### Q: 全局和项目配置会冲突吗？

会合并。项目级配置覆盖全局配置的同名字段。例如全局设置 `"model": "haiku"`，项目设置 `"model": "sonnet"`，该项目实际使用 `sonnet`。

### Q: 如何在 settings.json 中使用环境变量引用？

`env` 字段（包括 `.mcp.json` 里 MCP 服务器的 `env`）支持 `${VARIABLE_NAME}` 语法引用系统环境变量；变量没设置时对应 MCP 服务器会连接报错。settings.json 的其他字段不支持变量引用，需要直接写值。

### Q: 权限模式有哪些，怎么选？

`defaultMode` 控制审批档位：`default`（默认，界面显示 Manual，别名 `manual`，逐次询问）、`acceptEdits`（自动接受编辑）、`plan`（规划模式，不执行工具）、`dontAsk`（不询问，未放行直接拒绝）、`auto`（分类器判断）、`bypassPermissions`（跳过权限检查）。新手或安全敏感场景选 `default`。

---

## 最佳实践

### Do's（推荐）

- 把**团队规范**放 `.claude/settings.json`，提交到 Git 共享
- 把**个人偏好**放 `.claude/settings.local.json`，不提交
- 用 `allow` 列表放行高频安全操作，减少确认干扰
- 权限模式从 `default` 起步，确认信任后再逐步放宽
- Hooks 配置先在本地测试，再推广到团队
- 使用 `$schema` 字段获得编辑器的自动补全和校验

### Don'ts（避免）

- ❌ 不要在 settings.json 中存放 API Key、Token、密码
- ❌ 不要放行 `Bash(*)` 或过于宽泛的权限
- ❌ 不要提交 `.env` 或 `settings.local.json` 到 Git
- ❌ 不要创建冗余的配置项（多个地方设置同一个值）

---

## 小结

settings.json 是 Claude Code 的"总控面板"：模型、推理级别、权限、自动压缩、环境变量、Hooks、MCP、沙盒、Auto mode、无障碍、输入体验等行为都能在这里配置，并按 全局 → 项目 → 本地 三级合并。

新手建议从最小配置开始（只设 `model`，保持 `defaultMode: "default"`），用 `$schema` 获得编辑器校验，再按需逐项开启；权限与安全相关字段（`defaultMode`、`permissions`、`sandbox`）始终遵循最小权限原则。修改后可用 `/doctor` 诊断，必要时重启会话生效。

---

## 相关文档

| 文档 | 说明 |
|------|------|
| [[Claude Code 会话管理]] | 配置优先级、记忆文件、会话恢复 |
| [[Claude Code 模型与推理设置]] | 模型选择、Effort Level、Fallback |
| [[Claude Code Hooks 使用指南]] | Hook 事件、类型、Matcher 语法 |
| [[Claude Code CLI 完整参考]] | CLI 启动参数、环境变量 |
| [[Claude Code 插件系统使用指南]] | 插件安装与管理 |
| [[如何使用Claude code]] | 安装与基本使用 |

---

## 参考资料

- [Claude Code Settings Documentation](https://code.claude.com/docs/en/settings)
- [JSON Schema for settings.json](https://json.schemastore.org/claude-code-settings.json)
- [Claude Code Overview](https://code.claude.com/docs/en/overview)
- 本机 Claude Code 2.1.330 内置 settings schema 与内置命令文案（2026-12-21 提取核对）

---

## 更新记录

> [!note] 2026-12-24｜补充配置诊断、合并例外与终端/编辑器差异，保留原字段表。

- 2026-12-21：按本机 Claude Code 2.1.330 内置 schema 纠错：托管设置路径改为按系统固定目录（macOS `/Library/Application Support/ClaudeCode`、Linux `/etc/claude-code`、Windows `C:\Program Files\ClaudeCode`）；`/checkup` 更正为 `/doctor` 的别名（查看/修改配置用 `/config`）；`fallbackModel` 去掉「最多 3 个」；`effortLevel` 去掉 `max` 与固定默认档位并新增 `maxEffortLevel`、`modelSettings`；`defaultMode` 规范值改为 `default`（`manual` 为别名），补 `ask`、`blockReadsOutsideWorkingDirectories`、`disableBypassPermissionsMode`；`precomputeCompactionEnabled` 默认值改为 `true`，`autoCompactWindow` 下限 100000、无上限证据，新增 `idleCompaction`，`/autocompact` 写入位置更正为 `modelSettings.<模型名>.autoCompactWindow`，删去无来源的 80% 窗口建议表；Hooks 示例与 matcher / timeout（秒）/ stdin JSON / exit 2 语义更正，补 `mcp_tool` 与完整事件列表；MCP 配置改为 `.mcp.json` / `~/.claude.json`，`plugins` 改为 `enabledPlugins`；`disableAutoMode` 改为字符串 `"disable"`；补 `sandbox` 与 `axScreenReader` 的作用范围；`vimInsertModeRemaps` 目标值改为 `"<Esc>"`；`workflowSizeGuideline` 补 `unrestricted` 与 agent 数量阈值；`crossSessionInbound`、`dialogExpiry` 改为合法枚举。
- 2026-08-12：澄清 `/autocompact`、`--autocompact`、`CLAUDE_CODE_AUTO_COMPACT_WINDOW` 三种设置方式的作用域与优先级：`/autocompact` 会写入用户设置 `~/.claude/settings.json`，且被项目/托管配置拦截时当前会话不生效；临时放大窗口应使用 `--autocompact` 或环境变量。
- 2026-08-07：同步官方 schema 与文档。`autoCompactThreshold` 废弃 → `autoCompactEnabled` + `/autocompact`；`fallbackModels` → `fallbackModel`；移除 `maxTokens`、`systemPrompt`。
- 2026-08-10：同步 2026-08 现状。权限模式「Default」改名「Manual」（`defaultMode: "manual"`）；新增沙盒（`sandbox.filesystem.disabled` / `sandbox.network.strictAllowlist`）、Auto mode（`disableAutoMode` / `autoMode.classifyAllShell`）、无障碍（`axScreenReader`）、输入与工作流体验（`emojiCompletionEnabled` / `vimInsertModeRemaps` / `workflowSizeGuideline`）、跨会话消息（`crossSessionInbound` / `dialogExpiry`）等配置键说明；补齐小结结语；`status` 从 draft 改为 updated。
- 2026-08-10：补充自动压缩直接配置字段 `autoCompactWindow`（token 窗口，100000–1000000）与 `precomputeCompactionEnabled`（预压缩摘要），以及 `language`（回复语言）字段；本项目 `.claude/settings.local.json` 已同步从废弃的 `autoCompactThreshold` 迁移到新版配置。
- 2026-08-10：补充常用工作流配置 `fileCheckpointingEnabled`（编辑前快照，支持 `/rewind` 回滚）与 `cleanupPeriodDays`（会话记录保留天数）。
- 2026-08-10：补充 `autoCompactWindow` 与 `cleanupPeriodDays` 的取值建议（窗口按模型上下文约 80% 设置；保留天数按使用习惯选择）。

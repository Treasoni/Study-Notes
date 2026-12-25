# 给其他项目安装 Agent 工具

这些模板位于 Rulesync 输入目录之外。Study System 的技能只来自 `.ai/skills/`。在本仓库根目录运行以下示例，目标应为另一个已有的项目目录。安装前先检查目标已有的配置。

| 工具 | 用途 | 说明 |
| --- | --- | --- |
| workflow-state | 安装命名工作流、状态脚本、路由表和入口说明 | [工作流模板](workflow-state/SKILL.md) |
| prompt-cache | 安装提示缓存规则，按需加入观测模板 | [使用说明](prompt-cache/SKILL.md) |
| sync-skill-registry | 建立或更新技能索引，保留手工条目 | [索引规则](sync-skill-registry/SKILL.md) |
| manifest-platform | 安装工件注册表、校验器和 Schema | [Manifest 契约](manifest-platform/references/manifest-contract.md) |

前三项共用 [profiles](profiles/README.md) 中的 12 个客户端布局。修改布局只需编辑相应的 YAML。使用 `--with-skill` 导出时，安装器会附带所需脚本和 profiles 快照。目标项目随后可独立运行或再次导出。Manifest 安装器用 `--agent-dir` 等参数指定路径。

```bash
target=/path/to/other-project
templates=tools/agent-templates
bash "$templates/workflow-state/scripts/install.sh" "$target" --profile codex --init-layout --update-agents --with-skill
bash "$templates/prompt-cache/scripts/prompt-cache-bootstrap.sh" --check --platform codex --target "$target"
bash "$templates/prompt-cache/scripts/prompt-cache-bootstrap.sh" --apply --platform codex --target "$target" --with-skill
bash "$templates/manifest-platform/scripts/install.sh" --target "$target" --agent-dir .codex --with-skill --validate
python3 .ai/scripts/sync-skill-registry.py --root "$target" --profile codex --create --with-skill --dry-run
python3 .ai/scripts/sync-skill-registry.py --root "$target" --profile codex --create --with-skill
```

安装到其他客户端时，按布局表替换 `--profile`、`--platform` 及相应的目标路径。不要用通用状态安装器覆盖 Study System 的 `.ai/scripts/todo-state.sh`，项目版额外处理用户确认、模式切换和旧运行恢复。

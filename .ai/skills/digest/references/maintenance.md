# 经验库维护

先从仓库根目录执行 `npm run --silent study:paths -- learnings`，后续使用返回的个人目录。已初始化的用户禁止改写仓库中的经验模板。

## Step 1: 审计经验库

先读取：

- `$LEARNINGS_DIR/RULES.md`
- `$LEARNINGS_DIR/LEARNINGS.md`
- `$LEARNINGS_DIR/ERRORS.md`

从仓库根目录运行只读审计，默认检查 `.ai/skills`、`.ai/rules/00-project.md` 和 `.ai/hooks`。可通过 `--skills-dir`、`--rules-file` 和 `--hooks-path` 指定其他位置。`--active-only` 排除归档，`--json` 输出机器可读报告。

```bash
node src/cli.mjs python .ai/skills/digest/scripts/audit_learnings.py --root .
```

## Step 2: 选择修复目标

优先处理：

1. 活跃记录中同一 skill 出现 2 次及以上。
2. 历史归档和活跃记录合计出现 3 次及以上。
3. 已写入 `RULES.md` 但仍在 `ERRORS.md` / `LEARNINGS.md` 中复发。
4. 活跃文件超过 100 行且包含明显重复主题。

## Step 3: 追溯源头

根据审计报告读取对应源文件：

- skill 问题：`.ai/skills/<skill>/SKILL.md`
- skill 模板问题：`.ai/skills/<skill>/references/`
- 项目规则问题：`.ai/rules/00-project.md` / 项目自定义规则文件
- hook 问题：`.ai/hooks/` / 项目自定义 hook
- 工具脚本问题：对应 `scripts/`

## Step 4: 修改机制

修复必须落到可执行机制之一：

- 在对应 `SKILL.md` 中加入明确步骤、硬性约束或验证 checklist。
- 修改 reference 模板，使正确格式自然生成。
- 添加或修改校验脚本，让错误能被自动发现。
- 更新项目规则，但只提升跨 skill 的铁律。

不要只把“下次注意”追加到 `$LEARNINGS_DIR/`。如果没有源头修改，不能清理对应错误记录。

## Step 5: 验证修复

至少验证两件事：

1. skill 元数据存在：

```bash
npm run ai:check
```

2. 每条待归档记录都能对应到新的步骤、模板或校验逻辑。

## Step 6: 清理活跃 learnings

只处理已经验证修复的记录：

1. 在 `$LEARNINGS_DIR/archive/YYYY-MM-DD-maintenance.md` 追加归档块，包含原记录摘要、修复路径、验证方式、处理结果。
2. 从 `$LEARNINGS_DIR/LEARNINGS.md` 或 `$LEARNINGS_DIR/ERRORS.md` 移除对应详细记录。
3. 保留或更新 `$LEARNINGS_DIR/RULES.md` 中的简短铁律。
4. 未修复、未验证或仍需观察的记录继续留在活跃文件中。

## 禁止行为

- 不要为了“变短”直接清空 `$LEARNINGS_DIR/`。
- 不要归档未修复的问题。
- 不要把多个不同根因的错误合并成一条模糊规则。
- 不要把只适用于某个 skill 的细节提升到项目总规则。
- 修改公共源后运行 `npm run ai:preview`、`npm run ai:sync` 和 `npm run ai:check`。

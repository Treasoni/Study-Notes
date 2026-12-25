---
name: digest
description: 回顾会话并记录学习和错误，压缩去重，审计复发问题，修复源头并验证后归档。触发词：记录学习、复盘、写入 learnings、digest、learnings 太多、错误反复犯、清理经验库、维护自我学习、压缩错误日志、从错误中修技能。
codexcli:
  interface:
    display_name: "Digest"
    short_description: "Record learnings and repair recurring problems"
    default_prompt: "Use $digest to review recent learnings, audit recurring errors and verify fixes."
---

# digest（自我学习）

记录真实发生的学习和错误。不要为了“显得有产出”编造条目；质量比数量重要。

先从仓库根目录执行 `npm run --silent study:paths -- learnings`，后续使用返回的个人目录。已初始化的用户禁止改写仓库中的经验模板。

## 选择处理方式

- 复盘或记录学习时按以下步骤操作。超过 100 行且只是旧记录堆积时，可去重、压缩和归档。
- 用户要求维护、清理、审计，或发现同类错误复发、`RULES.md` 已有规则仍失效时，无论文件长短，都先按[经验库维护](references/maintenance.md)执行。只读审计止于报告，修复经验证后才能归档。无需重复记录。

## Step 1: 检查压缩阈值

读取个人目录已有的 LEARNINGS.md 和 ERRORS.md 并统计各自行数。

## Step 2: 确保目录存在

在个人目录中创建缺失的 archive 子目录，保留现有文件。

若文件不存在，创建最小头部：

- `$LEARNINGS_DIR/LEARNINGS.md`
- `$LEARNINGS_DIR/ERRORS.md`
- `$LEARNINGS_DIR/RULES.md`

## Step 3: 回顾本次任务

只记录本次任务中实际发生的内容：

- 用户纠正了什么？
- 哪个判断、操作或输出有问题？
- 根因是什么？
- 下次应该用什么可执行规则避免？
- 是否需要修改 skill、模板、hook、脚本或项目规则？

## Step 4: 写入条目

学习条目追加到 `$LEARNINGS_DIR/LEARNINGS.md`：

```markdown
## YYYY-MM-DD

### <简短主题>

**类别**：correction | knowledge_gap | best_practice | workflow
**优先级**：low | medium | high
**状态**：pending
**范围**：<skill / module / workflow / docs>

**摘要**：一句话说明学到了什么。

**详情**：
- 事实：
- 根因：
- 下次做法：

---
```

错误条目追加到 `$LEARNINGS_DIR/ERRORS.md`：

```markdown
## YYYY-MM-DD

### <skill 或阶段>：<错误标题>

**错误**：实际发生了什么。

**触发场景**：什么时候发生。

**根因**：为什么发生。

**修复**：
- 已采取的修复动作。

**预防措施**：
- 下次必须执行的检查或规则。

---
```

## Step 5: 更新 RULES.md

只把高价值、可复用、可执行的规则提炼到 `$LEARNINGS_DIR/RULES.md`。格式保持短：

```markdown
## <area>

- **规则名**：用 X，而不是 Y。
```

## Step 6: 无意义则不记录

如果本次任务没有错误、没有纠正、没有可迁移经验，不写空条目。

## 禁止行为

- 不要编造学习点。
- 不要把长故事塞进 `RULES.md`。
- 不要把“下次注意”当成源头修复。
- 不要在未修复、未验证前归档复发错误。

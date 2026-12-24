# 技能调用指南

当用户请求涉及技能（skill）领域时，优先调用对应技能，而非自行实现。

## 日常入口

优先按 [固定入口](../workflow-routing.md) 匹配首字段。整理笔记和更新笔记分别传 `reorganize`、`integrate`，美化只处理格式。后续自然语言触发词只用于无固定入口的请求。审阅方式遵循 [阶段验收](../note-quality.md)。

## 核心原则

1. **技能优先**：用户请求匹配到已有技能时，优先通过宿主的技能机制调用；缺少该机制时读取 `.ai/skills/<name>/SKILL.md` 执行。外部技能须先确认当前可用
2. **精准匹配**：根据用户意图和触发词选择最合适的技能，避免误触发或漏触发
3. **不要猜测**：不确定是否有对应技能时，查阅下方技能列表再决定
4. **单一技能**：每次调用一个技能；如需多个技能协作，按顺序逐个调用

## Obsidian 说明

本项目不依赖全局 Obsidian plugin skills。Obsidian 相关能力由项目本地规则和 skills 承担：

- `note-beautifier`：处理 Obsidian Markdown、frontmatter、标签、Callout、双链和发布位置。
- `legacy-note-importer`：处理已有旧笔记的批量盘点、迁移计划和规范化入口。
- `batch-note-updater`：处理多篇旧笔记的批量更新计划、批次编排和逐篇 note-updater 调用。
- `moc-organizer`：生成或更新 MOC 目录笔记。
- `.ai/guides/obsidian/note-system.md`：Obsidian 输出规范。

写作角色（包括 `note-assembler`）见 [Agent 调用规范](agent-invocation.md)。可选外部工具由宿主提供，不列入本项目技能索引。

## 技能列表
<!-- skill-registry:managed ["ask-matt","batch-note-updater","claude-handoff","code-review","codebase-design","diagnosing-bugs","digest","domain-modeling","git-guardrails-claude-code","grill-me","grill-with-docs","grilling","handoff","implement","improve-codebase-architecture","legacy-note-importer","loop-me","maintain-learnings","manifest-platform","migrate-to-shoehorn","moc-organizer","note-beautifier","note-starter","note-updater","prompt-cache-optimizer","prototype","research","research-collector","research-planner","resolving-merge-conflicts","scaffold-exercises","security-secret-audit","setup-matt-pocock-skills","setup-pre-commit","setup-ts-deep-modules","skill-creator","sync-skill-registry","tdd","teach","to-questionnaire","to-spec","to-tickets","tool-discovery","triage","wait-what","wayfinder","wizard","workflow-orchestrator","workflow-todo-state","writing-beats","writing-for-agents","writing-fragments","writing-shape"] -->

#### 资料研究

| 技能 | 触发场景 | 关键触发词 |
|------|----------|-----------|
| `research-collector` | Collect and curate technical research in two gated stages with compact source… | Collect and curate technical research in… |
| `research-planner` | 启动或恢复新主题学习笔记，澄清学习目标，调用 workflow-orchestrator 建立运行。 | 写笔记、开始写笔记、启动写笔记、创建学习笔记、想学、帮我整理、研究一下、了解一下、不知道从哪开始、research planning、explore topic |

#### 学习笔记工作流

| 技能 | 触发场景 | 关键触发词 |
|------|----------|-----------|
| `batch-note-updater` | 多篇既有学习笔记的批量更新编排。用于用户想一次更新一个目录、文件列表、Obsidian vault 子目录或多篇旧笔记 | 批量更新笔记、批量更新这些笔记、多篇笔记过时了、把一组笔记更新到新版本、refresh multiple notes |
| `legacy-note-importer` | 旧笔记批量导入、盘点、规范化和知识整合。迁移旧项目、旧版本项目迁移、迁移笔记库、批量规范化笔记、migrate notes 使用 migrate。整合笔记… | 导入笔记、整合笔记、迁移旧项目、旧版本项目迁移、迁移笔记库、批量规范化笔记、migrate notes、旧笔记导入、已有笔记、一堆笔记、批量整理、迁移到这个项目、按项目规范、import existing notes、normalize notes |
| `moc-organizer` | 为 Obsidian 生成或更新 MOC（Map of Content）目录笔记。 | 生成 MOC、整理目录、把新笔记加入目录、每次加入笔记自动更新索引 |
| `note-beautifier` | Obsidian 笔记智能美化与发布。用于将最终学习笔记处理成 Obsidian Markdown，补 frontmatter、标签、Callout、双链 | 美化笔记、美化、Obsidian、优化格式、笔记美化、发布到 vault、beautify |
| `note-updater` | 整理或更新一篇已有学习笔记。整理笔记可重编全文，更新笔记将案例、纠错、新资料和阅读感悟融入上下文。 | 整理笔记、更新笔记、更新这篇笔记、这篇笔记过时了、根据新资料刷新旧笔记、同步到 Obsidian 旧笔记 |
| `workflow-orchestrator` | 继续笔记时按主题或编号恢复未完成的运行。新任务使用工作流实例化器。由 planner 技能调用 | 继续笔记 |

#### 自我学习

| 技能 | 触发场景 | 关键触发词 |
|------|----------|-----------|
| `digest` | 回顾会话并记录学习和错误，压缩去重，审计复发问题，修复源头并验证后归档。 | 记录学习、复盘、写入 learnings、digest、learnings 太多、错误反复犯、清理经验库、维护自我学习、压缩错误日志、从错误中修技能 |

#### 未分类

| 技能 | 触发场景 | 关键触发词 |
|------|----------|-----------|
| `ask-matt` | Ask which skill or flow fits your situation. A router over the skills in this… | Ask which skill or flow fits your situat… |
| `claude-handoff` | Hand the current conversation off to a fresh background agent that picks up t… | Hand the current conversation off to a f… |
| `code-review` | Review the changes since a fixed point (commit, branch, tag | review since X |
| `codebase-design` | Shared vocabulary for designing deep modules. Use when the user wants to desi… | Shared vocabulary for designing deep mod… |
| `diagnosing-bugs` | Diagnosis loop for hard bugs and performance regressions. Use when the user s… | diagnose、debug this |
| `domain-modeling` | Build and sharpen a project's domain model. Use when discussing codebase term… | Build and sharpen a project's domain mod… |
| `git-guardrails-claude-code` | Set up Claude Code hooks to block dangerous git commands (push, reset --hard | Set up Claude Code hooks to block danger… |
| `grill-me` | A relentless interview to sharpen a plan or design. | A relentless interview to sharpen a plan… |
| `grill-with-docs` | A relentless interview to sharpen a plan or design | A relentless interview to sharpen a plan… |
| `grilling` | Grill the user relentlessly about a plan, decision | Grill the user relentlessly about a plan… |
| `handoff` | Compact the current conversation into a handoff document for another agent to… | Compact the current conversation into a … |
| `implement` | "Implement a piece of work based on a spec or set of tickets." | Implement a piece of work based on a spec or set of tickets. |
| `improve-codebase-architecture` | Scan a codebase for deepening opportunities | Scan a codebase for deepening opportunit… |
| `loop-me` | Grill me about specs for the workflows I want to build, within this workspace. | Grill me about specs for the workflows I… |
| `maintain-learnings` | 维护 .learnings/ 经验库，把过多或反复出现的学习记录、错误日志、规则失效问题聚类诊断，追溯并修改对应 skill、模板、hook、校验脚本或项目规则； | 维护 .learnings/ 经验库，把过多或反复出现的学习记录、错误日志、规则… |
| `manifest-platform` | Install, configure, migrate, and validate a portable manifest registry for ag… | Install, configure, migrate, and validat… |
| `migrate-to-shoehorn` | Migrate test files from `as` type assertions to @total-typescript/shoehorn. U… | Migrate test files from `as` type assert… |
| `note-starter` | 启动新主题学习笔记。用于用户说“开始写笔记”“启动写笔记”“创建学习笔记”或明确想为新主题建立学习笔记时。检查可恢复运行后 | 开始写笔记、启动写笔记、创建学习笔记 |
| `prompt-cache-optimizer` | 审计并优化 LLM 提示缓存命中率、输入 token、延迟与调用成本。 | 优化缓存命中、降低 token 成本、审计 LLM 调用、提示词缓存优化、优化 AI 调用费用 |
| `prototype` | Build a throwaway prototype to answer a design question. Use when the user wa… | Build a throwaway prototype to answer a … |
| `research` | Investigate a question against high-trust primary sources and capture the fin… | Investigate a question against high-trus… |
| `resolving-merge-conflicts` | "Use when you need to resolve an in-progress git merge/rebase conflict." | Use when you need to resolve an in-progress git merge/rebase conflict. |
| `scaffold-exercises` | Create exercise directory structures with sections, problems, solutions | Create exercise directory structures wit… |
| `security-secret-audit` | Audit a Git repository for exposed API keys, tokens, passwords, private keys | Audit a Git repository for exposed API k… |
| `setup-matt-pocock-skills` | Configure this repo for the engineering skills — set up its issue tracker | Configure this repo for the engineering … |
| `setup-pre-commit` | Set up Husky pre-commit hooks with lint-staged (Prettier), type checking | Set up Husky pre-commit hooks with lint-… |
| `setup-ts-deep-modules` | Wire dependency-cruiser into a TypeScript repo so each package is a deep modu… | Wire dependency-cruiser into a TypeScrip… |
| `tdd` | Test-driven development. Use when the user wants to build features or fix bug… | red-green-refactor |
| `teach` | Teach the user a new skill or concept, within this workspace. | Teach the user a new skill or concept, w… |
| `to-questionnaire` | Turn a decision you can't fully answer into a questionnaire for someone else … | Turn a decision you can't fully answer i… |
| `to-spec` | Turn the current conversation into a spec and publish it to the project issue… | Turn the current conversation into a spe… |
| `to-tickets` | Break a plan, spec, or the current conversation into a set of tracer-bullet t… | Break a plan, spec, or the current conve… |
| `tool-discovery` | 发现当前运行时可用于资料收集的网页、浏览器、MCP 与研究技能，并刷新项目资料工具指南。用于询问可用工具、搜索工具、研究能力或资料收集方案时。 | 发现当前运行时可用于资料收集的网页、浏览器、MCP 与研究技能，并刷新项目资料工… |
| `triage` | Move issues and external PRs through a state machine of triage roles — catego… | Move issues and external PRs through a s… |
| `wait-what` | Stop. That last message did not land — re-pitch it. | Stop |
| `wayfinder` | Plan a huge chunk of work — more than one agent session can hold — as a share… | Plan a huge chunk of work — more than on… |
| `wizard` | Generate an interactive bash wizard that walks a human through steps only the… | Generate an interactive bash wizard that… |
| `workflow-todo-state` | Create or retrofit reusable named workflow state machines for multi-step agen… | Create or retrofit reusable named workfl… |
| `writing-beats` | Writing, exploit — assemble raw material into a journey of beats | Writing, exploit — assemble raw material… |
| `writing-for-agents` | Writing documents for agents. Use when creating or editing skills | Writing documents for agents |
| `writing-fragments` | Writing, explore — mine raw fragments, no structure yet. | Writing, explore — mine raw fragments, n… |
| `writing-shape` | Writing, exploit — shape raw material into an article, paragraph by paragraph. | Writing, exploit — shape raw material in… |

#### 代码质量

| 技能 | 触发场景 | 关键触发词 |
|------|----------|-----------|
| `skill-creator` | Create new skills, modify and improve existing skills | Create new skills, modify and improve ex… |

#### 工具发现

| 技能 | 触发场景 | 关键触发词 |
|------|----------|-----------|
| `sync-skill-registry` | 技能注册表同步工具。扫描任意 agent skill 目录中的 */SKILL.md 并自动更新对应 skill-invocation.md 中的技能列表… | 同步注册表、更新技能列表、sync skill registry、update skill registration、刷新技能列表、同步技能表格 |

### 1. 分析意图

- 用户想做什么？（创建、读取、修改、删除、转换）
- 涉及什么文件类型？（.pdf、.docx、.xlsx、.md）
- 是否属于特定平台？（Obsidian、Excalidraw）

### 2. 匹配技能

- 优先匹配**最具体**的技能
- 触发词可能出现在用户消息的任何位置
- 中英文触发词同等对待


### 错误处理

- 技能调用失败时，向用户说明原因并建议替代方案
- 不要静默失败，明确告知用户发生了什么
- 如果技能不支持某个操作，如实告知而非强行实现

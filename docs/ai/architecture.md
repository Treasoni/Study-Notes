# 系统架构

## 配置生成

本仓库改为 53 个技能、3 个角色、3 条工作流和 3 个 Hook。经验和工作区在仓库内。旧版模板安装器统一引用 tools/agent-templates。

`rulesync.jsonc` 指向 `.ai/`。运行 `npm run ai:sync` 时，脚本检查可移植性，更新技能索引和工作流路由，然后调用项目锁定的 Rulesync。入口的正文只有一份，客户端生成物不参与反向同步。

| 公共源 | Codex | Claude Code |
| --- | --- | --- |
| `.ai/rules/00-project.md` | `AGENTS.md` | `CLAUDE.md` |
| `.ai/skills/<name>/` | `.agents/skills/` | `.claude/skills/` |
| `.ai/subagents/<name>.md` | `.codex/agents/*.toml` | `.claude/agents/*.md` |
| `.ai/hooks.jsonc` | `.codex/hooks.json` | `.claude/settings.json` |
| `.ai/mcp.jsonc` | `.codex/config.toml`（有服务时） | `.mcp.json` |

仅两个生成入口随 Git 提交。角色展示与工具参数写在对应客户端的前置元数据中。两端直接读取详细指南，共用 Python Hook 脚本。SessionStart 读取经验库，Codex Stop 只报告 Git 状态。两个客户端各自的 Hook 锁文件用于区分 Rulesync 和本地配置。

## 技能与模板

Rulesync 同步[本库技能](../../.ai/guides/common/skill-invocation.md)，包括上游技能和本库扩展。research-planner 启动新主题，workflow-orchestrator 根据主题或编号恢复已有运行，digest 负责经验审计和修复。研究工具盘点由指南提供，索引和提交前检查分别使用 `.ai/scripts/sync-skill-registry.py`、`.ai/scripts/audit-secrets.sh`。

`tools/agent-templates/` 存放可导出到其他项目的模板。状态、缓存和技能索引安装器共用 [profiles](../../tools/agent-templates/profiles/README.md) 的 12 份布局。只有显式导出时才在目标项目附带快照。当前仓库依然只生成 Codex 和 Claude Code 两端。

## 工作流与状态

1. 入口根据 `.ai/workflows/*/routing.yaml` 生成的[路由表](../../.ai/guides/workflow-routing.md)选择 planner。
2. workflow-orchestrator 读取工作流模板，创建或恢复命名运行。每个运行写入 `<workspace>/workflow-runs/<run-id>.workflow.md`。
3. 主 Agent 使用 `npm run workflow:state` 管理开始、自动审阅、用户确认、完成、阻塞、恢复、跳过与模式切换。写作角色返回产物和待确认项，主 Agent 管理清单。运行旧记录时按 workflow_id 查找当前定义，保留 created_from 的历史值。
4. 新主题按确认的模式完成收集、大纲、逐章写作与组装，随性模式可跳过大纲和逐章写作。发布和 MOC 同步均需确认。

`src/workflow/guard.py` 将项目标识与命名运行关联。锁文件在 `workflow-runs/.locks/` 中，以统一的项目名称定位。Windows 使用 msvcrt，Unix 使用 fcntl。关联迁移写入、带状态的发布与阶段变更共用项目锁。`src/workflow/state.py` 处理确认、恢复和审计记录，通过校验后原子替换状态。旧 Shell 脚本转发给同一入口。

旧导入的 `migrate` 模式复用这套状态机。`src/migration/` 管理私有目录中的计划、逐文件写入记录和静态验证报告。P2 绑定清单和路径映射，P3 及后续阶段复验结果。文件恢复和工作流确认分别记录，复用步骤见[迁移指南](../../.ai/guides/migration.md)。

## 笔记质量与知识复用

`src/workflow` 读取状态文件所在工作区的产物，新版 review 与 confirm 分别记录自动审阅及用户确认的摘要，complete 再次核对。`src/quality` 为新建、导入、更新和发布共用的静态检查器，支持在测试库内调用 Obsidian CLI 截图。`src/markdown` 供迁移和发布共用，识别本地引用并跳过代码示例。`src/publishing` 默认预览，审阅码绑定正文、目标、附件和引用。正式写入前可用 --baseline 对照编辑前副本。覆盖前自动备份并核验原文，校验附件后写入正文。用户意愿和语义验收仍由主 Agent 负责。

新运行的 `review_mode` 独立于写作或导入模式。自动模式累计 auto_reviewed_phases 并读取 reviewed.md，逐步模式和旧运行采用 confirmed_phases 和 confirmed.md。学习 P6 外发只接受真实确认，P5/P7 仍需交付回执。

新 v2 状态用 `review_contract: 1` 启用章节摘要、批次清单和交付复查。`src/workflow/batch.mjs` 将 CSV、计划动作和分阶段结果按 ID 对齐。`src/publishing/receipt.mjs` 将实际文件与获批审阅码关联，明确保留工作区时只核对成稿。历史运行沿用原产物要求。

`delivery_contract: 1` 同时固定大纲和样稿。`src/publishing/delivery.mjs` 将批次输出关联到唯一交付决策，批量 P5 和学习 P7 在工作流锁内重查前置产物，成功写入后分别保留回执。大纲模式的 P5、P6 允许在阻塞状态逐章复核，只有 resume 才能解除阻塞。迁移通过解析后的渲染引用复查文件去向，旧项目仅提升成稿实际引用的附件。

`src/knowledge` 使用 Python SQLite FTS5，按段落建立标题、标签、正文和中文单字与双字索引。无正文的标题也可检索，围栏代码标识符用独立 FTS 表并按需启用。`src/research` 优先使用原始文档和 GitHub 内容接口，HTML 走 Trafilatura 与结构提取，动态页面复用 Crawl4AI。数据仅写入项目本地缓存和用户工作区。参见[产物约定](../../.ai/guides/note-quality.md)。

## 整合与个人安装

旧笔记导入保留 standard 兼容，新运行默认 normalize，在 P0 选择 consolidate 可按问题整合。每个候选组以来源路径和内容指纹标识。P2 绑定提案和证据，P3 逐组保存映射、草稿、差异及审阅记录，P5 再次核对原件。程序只能识别词项线索和结构问题，主 Agent 逐组核实语义。新学习运行用 learning_review 标记开启独立的 P5 验收，未标记的历史运行保持原契约。

`src/study_paths.py` 统一解析个人路径，供工作流、经验 Hook、审计、检索与采集共用。Study-Notes 保留仓库内工作区与经验。独立版用 `study:init` 创建仓库外数据目录，并在本机记录初始摘要。见[分发约定](../distribution.md)。

### 文件夹整理

集成版以 `tools/study-system.commit` 识别库根，允许状态和草稿留在根下的 `workspace/`。查链排除工作区和项目工具，原件和回执在库根旁独立保存。预览码绑定归档路径。

同一个 `consolidate` 运行可先交付工作区稿，再由 [knowledge:organize](../../.ai/guides/consolidation.md#整理文件夹并减少笔记数量) 检查原址写回。P3 的 `sources.json` 记录主笔记、归档来源和标题映射。P5 完成后仍按其审阅摘要核对原文和草稿。旧版独立交付和批量发布约束不变。

`src/knowledge/organize.mjs` 使用现有项目锁，限制主笔记和归档来源所在的目录。`links.mjs` 复用 Markdown 解析器，按整个库生成受影响的反向链接清单，核对主稿目标、标题、块和附件。`archive.mjs` 在库外先保留原件和回执，写回后复查引用，再移出已合并的文件。写入后用独立回执验收和恢复，避免依赖已移出的原件。

## 运行环境与分发

`src/cli.mjs` 和 `src/runtime.mjs` 统一探测 Python 版本、设置 UTF-8 并调用本地 Rulesync。`study:doctor` 在数据盘用临时目录实测文件锁及硬链接，`study:init` 在安装前运行诊断。`src/research/environment.py` 区分 Windows、Unix 虚拟环境路径与 Conda。磁盘使用本机路径，Markdown 引用及计划内的相对文件名使用 `/`。

`study:export` 按允许清单读取已提交版本，交接历史替换为公共模板。生产分发沿用独立公开仓库的历史。Rulesync 的版本升级、扩展和回退策略见[维护者指南](../distribution.md)。

### 模板更新与恢复

Study-Notes 用 `tools/study-system.commit` 记录集成基线。手动运行 `study:update` 时，`src/updates/cli.py` 只读查询上游 main，报告提交号及差异链接。独立发行快照不包含该文件，按以下流程更新。

`src/updates/releases.py` 从独立发布仓库的已审阅提交生成 ZIP 和清单。客户端只读取正式稳定版，逐项验证附件和标签。`plan.py` 按安装路径隔离预览和官方原文，`merge.py` 比对原版、本地和目标版本。预览编号关联实际候选内容及本地状态。

`cli.py` 提供交互和 JSON 入口。`apply.py` 在安装锁下复查预览、试装、备份并验证结果。合格的官方克隆快进，其他安装按清单写入。恢复按文件复查后续修改。`adopt.py` 将缺少可信原版或配置的旧安装接入独立副本，保留工作区绑定。

## 扩展与验证

- 新增技能需提供 SKILL.md 和 manifest.yaml，角色正文位于 subagents，相邻同名目录保存 manifest.yaml。工作流和 Hook 也须登记。项目策略见[注册表](../../.ai/platform/registry.yaml)。
- `.ai/platform/` 由 manifest-platform 安装，校验器与[可分发模板](../../tools/agent-templates/README.md)一起核验。项目状态脚本有额外的用户确认和模式约束，保留其独立实现。
- 新客户端先在临时目录运行 `npm exec --offline -- rulesync generate --targets antigravity-cli --features rules,skills --output-roots .tmp/extra-client --strict`。Rulesync 53.1.0 已通过 antigravity-cli 的隔离预演，未启用该客户端。该版本无法直接使用 geminicli 目标。核对支持范围、共享路径与工具专用字段，再更新 targets、忽略项和集成测试。
- 运行状态只在工作区维护，项目交接摘要放在 docs/ai，复发错误和经验放在 .learnings。请勿在交接文档中复制私人笔记或完整会话。

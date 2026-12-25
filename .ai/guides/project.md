# Study System

本仓库用于学习笔记生产和 Obsidian 发布。入口由 Rulesync 从 `.ai/rules/00-project.md` 生成。修改公共源后依次执行 `npm run ai:preview`、`npm run ai:sync`、`npm run ai:check`。本仓库使用 `npm run ai:setup`。在根目录使用 workspace/、.learnings/ 和本库正式笔记。保留原 Git 绑定。仅在用户要求时运行 `npm run --silent study:update -- --preview --json` 只读检查上游，按 docs/study-notes.md 在新分支集成。独立发行版的 study:init、study:release 和模板写入流程不用于本库。所有配置仅限项目，保留客户端私有配置。三平台均用 npm 命令，示例中的 <状态文件> 等占位符替换为实际路径。

## 任务开始前

1. 先读 `.ai/guides/workflow-routing.md`。在修改文件、运行项目命令或调用外部服务前，用原始请求匹配触发条件和排除项。优先匹配首字段固定入口，其他情况取最具体的一条，仍有歧义时先询问用户。
2. 阅读 `docs/ai/progress.md` 与 `docs/ai/tasks.md`，按需查阅 `docs/ai/architecture.md`、`docs/ai/decisions.md`、`docs/ai/issues.md`。检查 `git status --short --branch` 和 `git log -5 --oneline`，核实已有工作和修改范围。
3. 开发任务开始时在 tasks.md 登记负责人、状态和范围。遇到同一文件或同一任务有未完成改动，先协调范围。保护他人工作，禁止擅自覆盖、回滚、提交或推送。只读查询无需登记或更新文档。

## 笔记工作流

- 先从仓库根运行 `npm run --silent study:paths`，使用返回的 workspace 作为下文和各技能中 WORKSPACE_PATH 的实际值并传给角色。任务明确要求优先于个人偏好。vault 仅作位置建议，每次检索和发布都要核对用户授权范围。个人笔记任务的状态和反馈写入个人目录，无需在开发任务表登记。

- 命中 Required 工作流时先读对应 `.ai/workflows/<workflow-id>/workflow.md`。由入口技能澄清意图，workflow-orchestrator 根据 state-template.md 创建或恢复 `workspace/workflow-runs/<run-id>.workflow.md`。使用 WORKSPACE_PATH 指定工作区时沿用该路径。同一项目只使用一个命名运行。并行修订另选项目目录和运行编号，遇到写入冲突先重新读取状态。
- 命名运行中的每个技能和角色先读当前状态文件，核实 YAML、阶段标记和前置条件。每阶段由主 Agent 使用 `npm run workflow:state -- "<状态文件>"` 执行 start，审阅通过后执行 review（自动）或 confirm（真实用户确认），再 complete。禁止手改阶段标记、代替用户确认或任意跳步。仅在工作流允许时用 mode、skip 或 block 并记录原因。新版运行遇到 blocked，排除阻塞后执行 `resume PN "恢复依据"`，复核通过再继续当前阶段。
- “开始写笔记”“启动写笔记”“创建学习笔记”由 research-planner 发起，先检查同主题已有运行。旧笔记导入、旧项目迁移或知识整合用 legacy-note-importer（normalize、migrate 或 consolidate），批量更新用 batch-note-updater，单篇按需整理或核实后局部更新用 note-updater，继续笔记用 workflow-orchestrator 恢复。发布前确认 Obsidian 位置，未指定时只保存到项目 output/。新任务按本次指令、个人偏好、默认 auto 的顺序决定 review_mode。自动模式在开头集中明确范围后连续完成草稿，各章和阶段自动复核并独立记账。manual、迁移和未标模式的旧运行沿用逐步确认。详见 .ai/guides/note-quality.md。
- 单篇更新在原位置自然替换过时内容，整理只按要求修改并单独提醒过时项。原文件明确时预览后经授权写回原路径。整理文件夹需要合并去重时按 `.ai/guides/consolidation.md` 走 consolidate。整合稿审阅完成后，预览全库受影响的链接、主笔记差异和库外归档清单，确认后才应用。其他目录只修复相关链接。普通整合保留原件。
- 按 `.ai/guides/common/agent-invocation.md` 调用写作角色，传入当前状态路径。大纲用 `outline-generator`，逐章写作用 `chapter-writer`，组装用 `note-assembler`。支持且获准委派时使用原生子 Agent，否则在当前线程读取 `.ai/subagents/<name>.md` 正文执行。主 Agent 统一维护状态和章节清单。
- 新运行使用 workflow_version 2。读取 `.ai/guides/note-quality.md`，在目标澄清和写作前查重，结合样稿确认深度。审阅前先运行 `npm run workflow:check -- <状态文件>`。含 `review_contract: 1` 的学习运行在 P6 确认前追加 `P6 --draft`，完成前必须复核实际交付。所有发布和原文更新先检查工作区草稿，展示差异，自动模式集中取得明确写入及覆盖授权，逐步模式单独确认覆盖。含 `delivery_contract: 1` 的运行在 P3 锁定学习大纲，批量 P2 逐稿核对交付计划。批量外发 P5 和学习 MOC 更新 P7 均遵循 `.ai/guides/obsidian/note-system.md`，按实际写入回执验收。旧运行按原版本恢复。
- 新增、修改、重命名或删除工作流须同步 routing.yaml，运行 `npm run workflow:routing --` 及其 `--check` 检查。

## 公共资源

项目运行时资源统一维护在 `.ai/`。技能见 `.ai/skills/` 及 `.ai/guides/common/skill-invocation.md`。按任务读取 `.ai/guides/research-tools.md`、`.ai/guides/obsidian/note-system.md`、`.ai/guides/common/env.md` 和 `.ai/guides/common/sync-workflow.md`。高频提示遵循 `.ai/guides/common/prompt-cache.md`，固定规则在前，动态内容按需读取。复盘、审计和维护个人经验目录 使用 `digest`。

询问可用研究工具时按 `.ai/guides/research-tools.md` 盘点。更新技能列表使用 `npm run ai:sync`。提交前检查见 `.ai/guides/common/pre-commit.md`。为其他项目安装工作流、缓存规则、技能索引或 Manifest 时读取 `tools/agent-templates/README.md`。

## 开发交接

完成或暂停时，重新读取当前任务和进度，只更新自己负责的条目。在 `docs/ai/tasks.md` 更新状态，在 `docs/ai/progress.md` 记录改动、验证命令和结果、未验证项、阻塞与下一步。重要决策、问题和变更分别写入 `docs/ai/decisions.md`、`docs/ai/issues.md`、`docs/ai/changelog.md`。项目定位或架构变化同步 `docs/ai/overview.md` 和 `docs/ai/architecture.md`。不要将关键决定只留在对话里，禁止记录密钥、个人路径和私人笔记正文。

## Study-Notes 约定

- 学习、导入、批量更新沿用上面的三条工作流。note-starter 委派 research-planner，maintain-learnings 复用 digest，避免重复创建运行。
- 写作和复核都读 .ai/guides/obsidian/note-style.md。正式笔记、工作区草稿与 MOC 分开管理。历史兼容副本只供查阅，不能当作新运行。
- 默认不读其他客户端的私有目录。仅在明确要求维护相应配置或项目同步时处理。共享配置只在 .ai 中维护，用 Rulesync 生成客户端资源。不要写入全局配置。
- 新增或改变技能、角色、工作流、Hook 时更新 manifest.yaml 的版本、依赖及最小权限。提交前运行 npm run ai:check 与 .ai/scripts/audit-secrets.sh --staged。不得提交本机配置、凭据、迁移日志或重写历史。

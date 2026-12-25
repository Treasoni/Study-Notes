# Claude Code 教程：原位写回计划（待确认）

把已审阅稿件里的有效内容融入现有教程，而不是给每篇旧文叠一整份新版。**目标是更正冲突段落、保留独有案例和现有链接。**

## 逐篇改动范围

全部 10 项都按 `update` 生成局部更新副本；每份工作区草稿和正式目标一一对应。第一批为入门、会话、配置；之后为记忆/Skills/插件，再为高级/定时/缓存；最后更新 MOC。

| ID / 原位目标 | 按已审稿写入的内容 | 必须保留的部分 |
| --- | --- | --- |
| CC01 · [[AI学习/Claude Code 教程/01-入门/如何使用Claude code.md\|Claude Code 使用指南]] | 在开头增加安装、验证版本、登录、手动权限和 README 小练习；在原认证章节明确「首启引导」不等于授权，并把原固定版本或镜像方案注明历史/环境适用性。（[[workspace/claude-code-tutorial-consolidation/consolidation/cf4215c1adf902ee/merge_draft.md\|已审稿]]） | 保留网络排错路径、安装说明、原文标题锚点和附带的第三方环境经验；不照抄认证状态字段。 |
| CC03 · [[AI学习/Claude Code 教程/02-基础功能/Claude Code 会话管理.md\|Claude Code 会话管理]] | 合并会话管理命令表和恢复章节中的重复说明，补「继续、分支、清空、压缩、文件回退」选择表；修正把 `/rewind` 只写成找回 `/clear` 前对话的描述。（[[workspace/claude-code-tutorial-consolidation/consolidation/e00afd48f59c9a64/merge_draft.md\|已审稿]]） | 保留多项目切换和专用调试案例，链接原 Checkpoints 笔记，保留会话命令章节锚点。 |
| CC06 · [[AI学习/Claude Code 教程/02-基础功能/settings.json 配置详解.md\|settings.json 配置详解]] | 将作用域排查放在文件层级章节；补普通同名键、列表合并、环境变量、托管及模型/努力级别/权限的边界。（[[workspace/claude-code-tutorial-consolidation/consolidation/de6fe3f759c36a38/merge_draft.md\|已审稿]]） | 不删除字段表、托管目录表或模板；旧本机 schema 核对明确作为版本信息；详细模型笔记继续独立。 |
| CC09 · [[AI学习/Claude Code 教程/03-进阶应用/Claude Code Memory 完整指南.md\|Claude Code Memory 完整指南]] | 在记忆与规则章节区分 `CLAUDE.md`、路径规则与 Auto Memory；纠正把规则叠加写成同名键覆盖，明确 200 行建议与 200 行或 25 KB 读取上限的区别。（[[workspace/claude-code-tutorial-consolidation/consolidation/5c923c803931aa4e/merge_draft.md\|已审稿]]） | 保留导入及按目录加载示例、原记忆模板和《CLAUDE.md 使用指南》。 |
| CC19 · [[AI学习/Claude Code 教程/04-高级功能/如何编写Skills.md\|Skills 编写实战指南]] | 补内置命令、现有 `.claude/commands/` 与 Skills 的选型；增加只读文档检查示例，澄清 `disable-model-invocation` 和 `user-invocable`。（[[workspace/claude-code-tutorial-consolidation/consolidation/3bc7f3f46646c0ee/merge_draft.md\|已审稿]]） | 保留原 SQL 教学案例、进阶字段和斜杠命令专题；不倍增完整命令表。 |
| CC11 · [[AI学习/Claude Code 教程/03-进阶应用/Claude Code 插件系统使用指南.md\|Claude Code 插件系统使用指南]] | 在插件概览更新 Hooks、插件、MCP 的选型；增加作用域与账户权限边界的说明，以及先验证只读功能再分发的操作顺序。（[[workspace/claude-code-tutorial-consolidation/consolidation/9ee5ba1ee77b2ec0/merge_draft.md\|已审稿]]） | 保留插件结构、企业管理和排错；Hooks 与 MCP 专题不改，不自动安装扩展。 |
| CC15 · [[AI学习/Claude Code 教程/04-高级功能/Claude Code 高级功能.md\|Claude Code 高级功能]] | 在高级总览补子代理、后台会话、动态工作流及团队模式选型；用文档核对的只读委派案例解释并行边界，注明旧并发数字的条件。（[[workspace/claude-code-tutorial-consolidation/consolidation/ca6bbf42b11f0595/merge_draft.md\|已审稿]]） | 保留各高级功能原章节和锚点、桌面/语音/无障碍例子；两个专题原文件不改。 |
| CC14 · [[AI学习/Claude Code 教程/04-高级功能/Claude Code 定时任务自动化指南.md\|Claude Code 定时任务自动化指南]] | 在调度选项、周期表和 FAQ 更新 `/loop` 有效期与适用版本；区分云端和系统调度的进程、时区与权限；不把无提示执行作为默认。（[[workspace/claude-code-tutorial-consolidation/consolidation/239ebd2e8beec038/merge_draft.md\|已审稿]]） | 保留现有 cron、launchd 长例和历史变更记录，不创建任何实际定时任务。 |
| CC18 · [[AI学习/Claude Code 教程/04-高级功能/LLM-Prompt-Caching-提示缓存.md\|LLM Prompt Caching 提示缓存]] | 更新看命中的诊断入口，分开 CLI `/usage` 与 API 读写字段；加单变量验证思路，对不分渠道的固定价格、TTL、窗口或统计加历史/待核限定。（[[workspace/claude-code-tutorial-consolidation/consolidation/6ccd0308e12fbc1b/merge_draft.md\|已审稿]]） | 保留前缀案例、背景原理与历史模型信息；不调用 API 或实测成本。 |
| CC20 · [[AI学习/Claude Code 教程/Claude Code MOC.md\|Claude Code 教程 MOC]] | 只修改原 MOC 的阅读路线，链接上述正式文件；检查本目录这些入口与标注，不复制专题正文。（[[workspace/claude-code-tutorial-consolidation/consolidation/e6f7456b86ac8e2b/merge_draft.md\|已审稿]]） | 保留现有分区、库外交叉参考、properties 和排序文件。 |

## 生成差异和写入边界

- 复用 [[workspace/claude-code-tutorial-consolidation/updates/update_report.md|已核验的 Anthropic 资料]]。P3 制作精简共享来源卡片，不重新搜集无关资料；如有内容变化，所涉项标出需复核。
- P4 在工作区生成 10 个完整副本、逐篇过时点、更新报告及真实差异。保留原路径、标题与有用锚点；优先修复本次新增引用，不因脚本告警擅自删除既有库外引用。对课程外文件不扩展读取授权。
- P5 只写下表所引用的已批准原路径；对比草稿、原文摘要和实际预览。集中展示全部差异后，请用户逐项确认覆盖，再写入原位。旧版整合的 `workspace-only` 交付计划和结果保留不变。
- 本阶段不改动任何原文件；不移动、重命名、删除笔记或附件。原目录中另外 11 个 Markdown 不在写回范围内。

机器清单：[[workspace/claude-code-tutorial-writeback/batch_plan.json|逐稿处置计划]] · [[workspace/claude-code-tutorial-writeback/delivery_plan.json|原位交付目标]]。

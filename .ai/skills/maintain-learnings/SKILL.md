---
name: maintain-learnings
description: 维护 .learnings/ 经验库，把过多或反复出现的学习记录、错误日志、规则失效问题聚类诊断，追溯并修改对应 skill、模板、hook、校验脚本或项目规则；修复并验证后再归档或移除已解决记录。用户提到 learnings 太多、错误反复犯、清理经验库、维护自我学习、压缩错误日志或从错误中修技能时触发。
codexcli:
  interface:
    display_name: "Maintain Learnings"
    short_description: "Audit and repair recurring learning errors"
    default_prompt: "Use $maintain-learnings to audit .learnings, fix recurring skill issues, and verify multi-agent skill sync."
---

# 维护经验

复用 digest 的经验库审计与修复流程。先读取 .ai/skills/digest/SKILL.md 和 references/maintenance.md，按要求选择审计、诊断、修复或归档。工作区默认使用现有 .learnings，禁止自动删除历史记录。

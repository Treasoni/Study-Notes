# 原地整理 Git 笔记：范围待确认

用户澄清交付应当直接改原有内容，而不是新增正式笔记或只交付工作区副本。复用已审阅的 [[workspace/git-notes-consolidation/02_migration_plan.md|三篇结构]]，改为在原文件内局部整理，不重开内容方向讨论。

```yaml
source_path: /Users/zhqznc/Documents/项目/Git
source_scope: selected
source_glob: '*.md'
source_files:
  - Git MOC.md
  - Git 入门教程.md
  - Git 命令速查.md
update_goal: 原地改善入口、首读顺序和日常检索，保留资料深度
destination_mode: patch-in-place
batch_size: 3
shared_research: 'no'
moc_path: Git/Git MOC.md
```

| 原文件 | 建议局部改动 |
| --- | --- |
| [[Git/Git MOC.md]] | 页首改为一屏导航，直接指向原入门、速查和进阶笔记；去掉重复路径和已删除的入口，保留有用的外部资源。 |
| [[Git/Git 入门教程.md]] | 把已审过的首次本地提交练习放到前面；原来的概念、分支与远程内容保留供按需阅读。 |
| [[Git/Git 命令速查.md]] | 把看改动、撤销和冲突放到页首；整理高风险撤销场景，保留独有的命令表和按需参考。 |

第一批只做这三篇。其余教程、进阶原文、附件与排序配置不动，不新增正式笔记，不重命名、不删除。保留已有标题锚点优先；若必须调整，先核对受影响链接并列出差异。输出目标是三个原文件本身，工作区副本只用来核对差异；写入前单独授权，不把之前仅工作区的批准转用到正式原文。

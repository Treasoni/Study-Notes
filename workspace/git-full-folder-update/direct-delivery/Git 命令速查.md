---
tags:
  - git
  - 版本控制
  - 速查
  - cheat-sheet
cssclass: git-cheatsheet
created: 2026-03-02
updated: 2026-12-24
---

# Git 命令速查表

## 先按问题找答案

安装或认证出问题，去 [[Git/Git 安装配置教程#目录|安装配置]]；误操作后想找旧提交，去 [[Git/Git 高级技巧#9. Reflog 恢复|恢复旧提交]]。
**遇到问题先跑 `git status`。** 它会告诉你哪些改动已选入下一次提交，以及你是不是做到一半卡在合并或变基。

### 我改了什么？

| 你想看 | 命令 | 结果 |
| --- | --- | --- |
| 哪些文件变了 | `git status --short` | `??` 是 Git 还没跟踪的新文件 |
| 已跟踪文件还有什么没选入提交 | `git diff` | 未暂存的差异；不显示新文件的内容 |
| 下一次提交里已经选了什么 | `git diff --staged` | 已暂存的差异 |
| 某个文件以前怎么改过 | `git log --follow -- <文件>` | 这个文件的提交记录，尝试追踪重命名前的历史 |

### 我想撤销，但不想丢改动

| 你现在的情况 | 怎么做 |
| --- | --- |
| 文件加错了，不想放进下一次提交 | 仓库已有提交时，用 `git restore --staged -- <文件>`。文件内容还在，只是移出暂存区。 |
| 提交漏了文件，最近一次提交**还没共享** | `git add -- <文件>`，用 `git diff --staged` 确认没有混入其他内容，再用 `git commit --amend --no-edit` 更新最近一次提交。 |
| 提交漏了文件，但**已经共享** | 把漏掉的文件另做一次提交，不改写别人已经拿到的历史。 |
| 想把最近一次**未共享**的提交拆回来重做 | 先确认没有其他未提交改动、而且还有上一条提交，再用 `git reset --soft HEAD~1`。那次提交的改动仍在暂存区。 |
| 想抵消**已经共享**的普通提交 | 工作区干净时用 `git revert <提交编号>`，新增一条抵消记录，保留原历史。 |

> [!warning] 如果你本来只是想保留改动
> 别用 `git reset --hard` 试错，也别用强推当补救。如果不确定提交别人有没有拿到，按「已共享」处理。

### 合并或变基冲突了怎么办？

先用 `git status` 确认正在做的是合并（merge）还是变基（rebase）。要继续的话，打开冲突文件，选好最终要保留的内容、删掉冲突标记，然后用 `git add -- <已解决的文件>` 标记。处理完后再选下面的一条：

| 正在做什么 | 继续 | 决定放弃这次操作 |
| --- | --- | --- |
| 合并（merge） | `git merge --continue` | `git merge --abort` |
| 变基（rebase） | `git rebase --continue` | `git rebase --abort` |

中止前先另存想保留的冲突修订。变基可能不止停一次；再遇到冲突就重新看 `git status`，不要换成合并命令。团队场景见 [[Git/分支管理最佳实践#解决冲突|分支协作：解决冲突]]。

---

## ⚡ 常用命令速查

| 操作 | 命令 | 说明 |
|------|------|------|
| **初始化** | `git init` | 创建新仓库 |
| **克隆** | `git clone <url>` | 克隆远程仓库 |
| **状态** | `git status` | 查看当前状态 |
| **添加** | `git add .` | 添加所有修改 |
| **提交** | `git commit -m "msg"` | 提交更改 |
| **推送** | `git push` | 推送到远程 |
| **先看远端变化** | `git fetch` | 下载更新，不自动整合到当前分支 |
| **日志** | `git log --oneline` | 查看提交历史 |
| **差异** | `git diff` | 查看未暂存差异 |
| **分支** | `git branch` | 查看分支 |
| **切换** | `git checkout -b <name>` | 创建并切换分支 |
| **合并** | `git merge <branch>` | 合并分支 |

---

## 📂 按场景分类

### 🏠 仓库初始化

```bash
git init                    # 初始化新仓库
git clone <url>             # 克隆远程仓库
git remote add origin <url> # 添加远程仓库
git remote -v               # 查看远程仓库
```

### 📄 文件操作

```bash
git add <file>              # 添加文件到暂存区
git add .                   # 添加所有修改
git add -u                  # 只添加已跟踪文件的修改
git reset <file>            # 取消暂存
git rm <file>               # 删除文件
git mv <old> <new>          # 重命名文件
```

### 💾 提交操作

```bash
git commit -m "message"     # 提交更改
git commit -am "message"    # 添加并提交已跟踪文件
git commit --amend          # 修改最后一次提交
git commit --amend -m "new" # 修改提交信息
```

### 📜 查看历史

```bash
git log                     # 完整日志
git log --oneline           # 简洁日志
git log -n 5                # 最近 5 条
git log --graph             # 图形化显示
git log <file>              # 某个文件的历史
git show <commit>           # 查看某次提交
```

### 🔍 查看差异

```bash
git diff                    # 工作区 vs 暂存区
git diff --staged           # 暂存区 vs HEAD
git diff HEAD               # 工作区 vs HEAD
git diff <file>             # 某个文件的差异
git diff --name-only        # 只看改了哪些文件
```

### 🌿 分支操作

```bash
git branch                  # 查看本地分支
git branch -a               # 查看所有分支
git branch <name>           # 创建分支
git checkout -b <name>      # 创建并切换
git switch -c <name>        # 创建并切换（新命令）
git checkout <name>         # 切换分支
git switch <name>           # 切换分支（新命令）
git branch -d <name>        # 删除已合并分支
git branch -D <name>        # 强制删除分支
```

### 🔀 合并操作

```bash
git merge <branch>          # 合并分支
git merge --abort           # 取消合并
git rebase <branch>         # 变基
git rebase -i HEAD~3        # 交互式变基
git rebase --abort          # 取消变基
```

### 🌐 远程操作

```bash
git fetch                   # 获取远程更新
git pull --no-rebase        # 拉取并合并
git pull --rebase           # 拉取并变基；按团队约定选择
git push                    # 推送到远程
git push -u origin <branch> # 首次推送
git push origin --delete <branch>  # 删除远程分支
```

### ↩️ 撤销操作

先看 [[#我想撤销，但不想丢改动]]，按未提交、未共享、已共享来选。

- 想丢掉一个文件的未暂存修改：先用 `git diff -- <文件>` 核对；确认不再需要才用 `git restore -- <文件>`。
- 想撤回尚未共享的最后一次提交并把改动留在工作区、不留在暂存区：工作区干净并且有上一条提交时，用 `git reset --mixed HEAD~1`。
- `git reset --hard` 会覆盖暂存区和工作区的已跟踪内容，不是保留改动的撤销方式。

### 📦 暂存操作

```bash
git stash                   # 暂存当前修改
git stash save "message"    # 带消息的暂存
git stash list              # 查看暂存列表
git stash pop               # 恢复并删除
git stash apply             # 恢复但不删除
git stash drop              # 删除暂存
git stash clear             # 清空所有暂存
```

### 🏷 标签操作

```bash
git tag                     # 查看所有标签
git tag <name>              # 创建标签
git tag -a <name> -m "msg"  # 创建注释标签
git tag -d <name>           # 删除标签
git push origin <name>      # 推送标签
git push origin --tags      # 推送所有标签
```

---

## 🎬 常见场景速查

### 场景 1：日常开发流程 🔄

```bash
git status -sb
git fetch
# 确认当前分支就是准备派生新分支的起点；需要同步时按团队约定处理
git switch -c feature/new-feature
# ... 开发 ...
git add .
git commit -m "feat: 添加新功能"
git push -u origin feature/new-feature
```

### 场景 2：提交后发现漏了文件 📝

直接看 [[#我想撤销，但不想丢改动]]。未共享才修改上一条；已共享就另做提交，不默认强推。

### 场景 3：临时切换分支 🔀

```bash
git stash                    # 保存当前工作
git checkout other-branch     # 切换分支
# ... 做其他事 ...
git checkout feature-branch   # 切回原分支
git stash pop                 # 恢复工作
```

### 场景 4：撤销最近一次提交 ⏪

直接看 [[#我想撤销，但不想丢改动]]。先确认改动要不要保留，再确认这条提交有没有共享。

### 场景 5：解决合并冲突 ⚔️

直接看 [[#合并或变基冲突了怎么办？]]。先确认正在合并还是变基，不要猜用哪条继续命令。

### 场景 6：查看某文件历史 📋

```bash
git log --follow <file>       # 包含重命名历史
git log -p <file>            # 显示每次修改的内容
```

### 场景 7：清理无用分支 🧹

```bash
git branch -d $(git branch --merged | grep -v "main\|develop")  # 删除已合并的本地分支
git remote prune origin       # 清理已删除的远程分支引用
```

---

## 🔧 常用参数速查

| 参数 | 含义 | 示例 |
|------|------|------|
| `-a` | 所有 | `git commit -a` |
| `-m` | 消息 | `git commit -m "msg"` |
| `-u` | 上游 | `git push -u origin main` |
| `-v` | 详细 | `git log -v` |
| `--amend` | 修改 | `git commit --amend` |
| `--hard` | 覆盖暂存区和工作区的已跟踪内容 | 可能丢失未提交改动 |
| `--soft` | 软 | `git reset --soft` |
| `--force` | 强制推送，可能覆盖远程历史 | 日常补漏不要用 |
| `--no-verify` | 跳过钩子 | `git commit --no-verify` |

---

## 📎 相关文档

| 想要... | 查看文档 |
|--------|----------|
| 学习 Git 基础 | [[Git/Git 入门教程]] |
| 学习高级技巧 | [[Git/Git 高级技巧]] |
| 团队协作策略 | [[Git/分支管理最佳实践]] |
| 解决冲突 | [[#合并或变基冲突了怎么办？]] |
| 知识体系索引 | [[Git/Git MOC]] |

---

## 更新记录

- 2026-12-24：把看改动、撤销与冲突移到页首，按是否共享区分补漏和撤销。

- 2026-12-24：接上安装排错与旧提交恢复入口，让日常速查不重复专题步骤。

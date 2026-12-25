---
tags:
  - git
  - 版本控制
  - 高级
  - 技巧
cssclass: git-advanced
created: 2026-03-02
updated: 2026-12-24
---

# Git 高级技巧

这里不是第二份入门教程。遇到一个具体问题时，挑对应的小节就够了；如果只想看差异、补漏或处理冲突，先用 [[Git/Git 命令速查#先按问题找答案|日常速查]]。

## 📑 目录

- **写到一半要切任务**：[[#3. Stash 暂存|临时收起改动]]；只想提交文件的一部分：[[#5. 交互式添加|按改动块暂存]]。
- **不知道问题是哪次引入的**：[[#6. 搜索代码|在历史中找改动]] → 有稳定的复现步骤时用 [[#8. Bisect 二分查找|二分定位]]。
- **旧提交找不到了**：[[#9. Reflog 恢复|先看本地引用记录，再建恢复分支]]。如果是要抵消已经共享的提交，走 [[#2. Revert 反转提交|新增反转提交]]。
- **要调整提交**：[[#1. Rebase 变基|整理自己的提交历史]]；只拿另一条分支上的一个改动，选 [[#7. Cherry-pick 精选提交|挑选提交]]。
- **管理项目文件和依赖**：[[#4. .gitignore 忽略文件]] · [[#10. 子模块]]。

---

# 1. Rebase 变基

> 🎯 **一句话定义**：Rebase = 重新整理提交历史，让分支看起来像是"基于最新代码开发"
>
> 📦 **通俗比喻**：就像重新整理一摞纸牌，把你的提交"移动"到最新的基础之上

## Rebase vs Merge 对比

| 场景 | 推荐 | 原因 |
|------|------|------|
| 个人整理提交记录 | `rebase` | 保持历史线性整洁 |
| 同步仅自己使用的分支 | 团队允许时用 `rebase` | 让本地提交重新接到选定基线后 |
| 功能分支合并到 main | `merge` | 保留完整历史 |
| 团队协作已 push 的提交 | `merge` | 不改写公共历史 |

## ⚡ 常用操作

### 拉取时使用 rebase

`git pull --rebase` 会先获取更新，再把本地提交接到配置的上游上。它不总是以 `origin/main` 为基线。只想查看远端变化，先做 `git fetch`；需要按团队约定用变基整合、且不会改写他人依赖的提交时，再继续。

### 分支合并前 rebase

```bash
git checkout feature-login
git rebase main
# 现在 feature-login 包含了 main 的最新更改
git checkout main
git merge feature-login
```

### 交互式 rebase（整理提交）

```bash
git rebase -i HEAD~3  # 最近 3 次提交
```

打开编辑器后，可以看到类似：

```text
pick abc1234 第一个提交
pick def5678 第二个提交
pick aef9012 第三个提交
```

**操作命令**：

| 命令 | 作用 |
|------|------|
| `pick` | 保留该提交 |
| `squash` / `s` | 合并到前一个提交 |
| `drop` / `d` | 删除该提交 |
| `reword` / `r` | 修改提交信息 |
| `edit` | 停下来修改该提交 |

**示例：合并多个提交**

```text
pick abc1234 第一个提交
squash def5678 第二个提交
squash aef9012 第三个提交
```

保存后，会打开编辑器让你输入合并后的提交信息。

## ⚠️ Rebase 的危险

> [!danger] Rebase 禁忌
> **不要自行变基他人已基于其工作的共享分支。**

### 为什么危险？

1. **改写历史**：rebase 会创建新的提交，旧提交不再是当前分支历史的一部分
2. **影响他人**：别人基于旧历史的工作会出问题
3. **难以恢复**：一旦其他人基于新历史工作，很难恢复

### ✅ 安全使用原则

```bash
# ✅ 安全：本地、个人、未 push 的提交
git rebase -i HEAD~3

# 如果分支已经共享，先停下，不按这个示例改写历史。
```

---

# 2. Revert 反转提交

> 🎯 **一句话定义**：创建一个新提交来"撤销"某个旧提交的效果
>
> 📦 **通俗比喻**：就像撤销操作，但是会留下"撤销记录"

## 何时使用 Revert

| 情况 | 使用命令 | 原因 |
|------|----------|------|
| 已 push 到远程 | `revert` | 不改写历史 |
| 本地未 push | `reset` | 直接回退更简单 |

## ⚡ 常用操作

```bash
# 反转某个提交（创建新提交来抵消旧提交）
git revert abc1234

# 反转最近一次提交
git revert HEAD

# 依次反转多次普通提交时，先核对编号，从较新到较旧处理
git revert <较新的提交> <较旧的提交>

# 只准备反转改动，稍后自行提交；工作区和暂存区先保持干净
git revert --no-commit abc1234
git diff --staged
git commit -m "Revert abc1234"
```

`--no-commit` 不会自动解决冲突。若中途停止，先看 `git status`，按提示处理；只在确认放弃这次反转时用 `git revert --abort`。合并提交的反转需要明确主线，这里的普通提交示例不适用。

## Revert vs Reset 对比

| 特性 | Revert | Reset |
|------|--------|-------|
| 创建新提交 | ✅ 是 | ❌ 否 |
| 改写历史 | ❌ 否 | ✅ 是 |
| 可用于公共提交 | ✅ 是 | ❌ 否 |
| 撤销多个提交 | 需多次执行 | 一次完成 |

---

# 3. Stash 暂存

> 🎯 **一句话定义**：临时保存当前工作进度，让你可以切换分支做其他事
>
> 📦 **通俗比喻**：就像把当前工作"放进抽屉"，等会儿再拿出来继续

## ⚡ 基本用法

```bash
git stash                      # 暂存当前修改
git stash save "message"       # 带消息的暂存
git stash list                 # 查看暂存列表
git stash show                 # 查看暂存内容
git stash pop                  # 恢复并删除
git stash apply                # 恢复但不删除
git stash drop                 # 删除指定暂存
git stash clear                # 清空所有暂存
```

## 🔧 高级用法

```bash
# 暂存包括未跟踪的文件
git stash -u

# 暂存所有文件（包括忽略的文件）
git stash -a

# 恢复指定暂存
git stash apply stash@{2}

# 从暂存创建分支
git stash branch feature-branch stash@{1}
```

## 📋 使用场景

### 场景 1：紧急修复

```bash
# 正在开发新功能，需要紧急修复 bug
git stash                    # 保存当前工作
git checkout main
git checkout -b hotfix/critical-bug
# ... 修复 ...
git checkout main
git merge hotfix/critical-bug
git checkout feature-new
git stash pop                 # 恢复新功能开发
```

### 场景 2：切换分支但不想提交

```bash
git stash
git checkout other-branch
# ... 做其他事 ...
git checkout feature-branch
git stash pop
```

---

# 4. .gitignore 忽略文件

> 🎯 **一句话定义**：告诉 Git 哪些尚未跟踪的路径通常不要加入版本历史
>
> 📦 **通俗比喻**：就像给 Git 一个"黑名单"，已被跟踪的文件不会因为加入名单而自动停止跟踪

## ⚡ 常用规则

```gitignore
# 注释

*.log                  # 忽略所有 .log 文件
node_modules/          # 忽略目录
config.json            # 忽略具体文件
temp-*.txt            # 忽略匹配的文件
**/*.log              # 忽略多级目录中的文件

# 反向规则（不忽略）
!important.log

# 目录下的所有文件，但不忽略目录本身
dir/*

# 忽略所有 .txt 文件，但保留 important.txt
*.txt
!important.txt
```

## 📦 常见模板

### Node.js 项目

```gitignore
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.env
.env.local
dist/
build/
```

### Python 项目

```gitignore
__pycache__/
*.py[cod]
*$py.class
.env
venv/
env/
.venv/
*.egg-info/
dist/
build/
```

### 通用项目

```gitignore
# 操作系统
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
*.swp
*.swo

# 日志
*.log
logs/

# 临时文件
*.tmp
*.bak
*.cache
```

## ❓ 常见问题

### 文件已被跟踪，想忽略

```bash
# 从跟踪中删除，但保留本地文件
git rm --cached file.txt
git commit -m "stop tracking file.txt"

# 确保在 .gitignore 中添加规则
echo "file.txt" >> .gitignore
```

### 清理缓存

```bash
# 清除所有缓存
git rm -r --cached .

# 重新添加
git add .
git commit -m "update .gitignore"
```

---

# 5. 交互式添加

> 🎯 **一句话定义**：选择性地添加文件的部分修改，而非全部

## ⚡ 基本用法

```bash
# 交互式添加（逐块选择）
git add -p

# 交互式添加（逐文件选择）
git add -i
```

### `git add -p` 常用命令

| 命令 | 作用 |
|------|------|
| `y` | 添加这块 |
| `n` | 不添加这块 |
| `s` | 分割成更小的块 |
| `e` | 手动编辑这块 |

## 📋 使用场景

```bash
# 修改了一个文件，但只想提交部分修改
git add -p file.js
# 会显示每个修改块，让你选择是否添加
```

---

# 6. 搜索代码

> 🎯 **一句话定义**：在 Git 历史中查找代码变更

## 🔍 搜索提交内容

```bash
# 查找该字符串出现次数发生变化的提交
git log -S "functionName"

# 查找次数发生变化的提交并显示差异
git log -p -S "functionName"

# 查找差异中有匹配表达式的新增或删除行
git log -G "functionName"
```

## 📄 搜索文件

```bash
# 按文件名搜索
git log --follow -- filename

# 按内容搜索
git grep "searchTerm"
git grep -e "pattern1" --and -e "pattern2"
```

---

# 7. Cherry-pick 精选提交

> 🎯 **一句话定义**：从其他分支"摘取"特定的提交应用到当前分支
>
> 📦 **通俗比喻**：就像从一棵树上摘下特定的果实，而不是整棵树

## ⚡ 基本用法

```bash
# 将某个提交应用到当前分支
git cherry-pick abc1234

# 应用多个提交
git cherry-pick def5678..abc1234

# 应用但不自动提交
git cherry-pick -n abc1234

# 应用并继续（解决冲突后）
git cherry-pick --continue

# 跳过当前提交
git cherry-pick --skip

# 取消 cherry-pick
git cherry-pick --abort
```

## 📋 使用场景

```bash
# 在 bugfix 分支修复了问题，想单独应用到 main
git checkout main
git cherry-pick abc1234  # bugfix 分支的提交 ID
```

---

# 8. Bisect 二分查找

> 🎯 **一句话定义**：用二分法快速定位引入 bug 的提交
>
> 📦 **通俗比喻**：就像猜数字游戏，每次排除一半的可能性

## ⚡ 使用方法

```bash
# 开始二分查找
git bisect start

# 标记当前为坏的版本
git bisect bad

# 标记已知好的版本
git bisect good abc1234

# Git 会自动切换到中间的提交，测试后标记
git bisect good  # 或 git bisect bad

# 重复直到找到问题提交
git bisect reset  # 结束查找
```

---

# 9. Reflog 恢复

把 Reflog 想成这台电脑的「指针移动记录」。误删分支或回退后，可以先查 `HEAD`（当前检出位置）曾指向的提交。找到旧提交不等于要把当前分支退回去。

## ⚡ 基本用法

```bash
# 先查看，不改工作区
git reflog
git reflog show main     # 仅当本地有 main 分支时
git show <找到的提交编号>

# 确认这是要找的提交后，给它一个新分支名；不切换当前分支
git branch rescue/old-work <找到的提交编号>
```

Reflog 是本地记录，可能过期，不是备份，也不会替你找回从未提交、暂存或另存的编辑。先建恢复分支，再决定要不要挑回改动；不要把 `reset --hard` 当成查看或找回提交的第一步。

---

# 10. 子模块

> 🎯 **一句话定义**：在一个 Git 仓库中包含另一个 Git 仓库
>
> 📦 **通俗比喻**：就像在项目中引用一个独立的组件库

## ⚡ 基本用法

```bash
# 添加子模块
git submodule add https://github.com/user/repo.git path/to/submodule

# 初始化子模块
git submodule init

# 更新子模块
git submodule update

# 克隆包含子模块的项目
git clone --recursive https://github.com/user/repo.git
```

---

## 📎 相关文档

| 想要... | 查看文档 |
|--------|----------|
| 学习 Git 基础 | [[Git/Git 入门教程]] |
| 快速查找命令 | [[Git/Git 命令速查]] |
| 团队协作策略 | [[Git/分支管理最佳实践]] |
| 合并或变基冲突 | [[Git/Git 命令速查#合并或变基冲突了怎么办？]] |
| 知识体系索引 | [[Git/Git MOC]] |

---

## 更新记录

- 2026-12-24：按实际问题组织进阶入口，修复历史搜索锚点、反转提交说明与 Reflog 恢复步骤。

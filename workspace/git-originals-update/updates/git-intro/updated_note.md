---
tags:
  - git
  - 版本控制
  - 教程
  - 入门
cssclass: git-tutorial
created: 2026-03-02
updated: 2026-12-24
---

# Git 入门教程

## 10 分钟做出第一次提交

你刚改好一个文件，想把现在这个版本存下来。给自己 10 分钟：在电脑上给一个文件做一次 Git 存档。**看到一条历史记录就算完成，不用登录 GitHub，也不用联网。**

### 保存文件，不等于给它存档

把 Git 想成游戏里的手动存档。你还在编辑的文件是**工作区**里的内容；挑好准备存进去的那份是**暂存区**里的内容；按下存档键生成的那条历史记录，就是一次**提交**。

所以，Git 记住的是你**上次挑好的那一份**。如果挑好后又改了文件，记得把新版再挑进去一次。

### 动手：给一个文件存档

先在终端运行 `git --version`。能看到版本号就继续；找不到 Git 再去看 [[Git/Git 安装配置教程#第二章：Windows 安装与验证|Windows 安装]] 或 [[Git/Git 安装配置教程#第三章：macOS 安装与验证|macOS 安装]]。

**1. 建一个练习仓库。** 在现有项目、笔记库之外新建一个空文件夹，在这个文件夹里打开终端。用编辑器新建 `README.md`，写一行「今天学 Git」并保存。运行：

```bash
git init
git status --short
```

`git init` 让 Git 开始在这个文件夹里记录历史，这样的文件夹叫**仓库**。看到 `?? README.md`，表示 Git 看见了这个新文件，但你还没选它进存档。

**2. 选中要保存的内容。** 只添加这一个文件：

```bash
git add README.md
git status --short
```

现在看到以 `A` 开头的 `README.md`，说明它已进入暂存区，等着提交。

**3. 保存并检查。**

```bash
git commit -m "Save first version"
git log -1 --oneline
```

如果提交提示缺少姓名或邮箱，先看下面的「首次提交提示身份未设置」，再回到这一步。成功后，最后一行会类似：

```text
a1b2c3d Save first version
```

前面的字母和数字是这次提交的编号，你看到的不必与示例一样。**能在历史里找到这条记录，就完成了。**

#### 首次提交提示身份未设置（没遇到可跳过）

下面只给当前练习仓库设置作者信息，不改电脑上其他仓库的设置，也不需要注册账号。设置后重跑第 3 步。

```bash
git config --local user.name "Git Practice"
git config --local user.email "practice@example.com"
```

---

## 📚 学习路径

已经完成首次提交？下面按需读，不必从头再走一遍。

- [[#1. Git 基础概念|先理解 Git]]，再看 [[#4. Git 的区域与状态|工作区与暂存区]]。
- [[#5. 基础操作|查日常操作]]，遇到补漏、撤销或冲突，直接去 [[Git/Git 命令速查#先按问题找答案|速查入口]]。
- 开始多人协作时，再看 [[#6. 分支管理|分支]] 和 [[#7. 远程仓库与协作|远程仓库]]。

---

# 1. Git 基础概念

## Git 是什么？

> [!info] 三大核心功能
> - **保存代码的历史版本**：可以回到任何一个过去的状态
> - **支持多人协作**：可以并行改代码；改到同一处仍可能需要解决冲突
> - **安全地实验新功能**：用分支，不怕改坏

## Git 的核心思想

### 🏠 本地优先

> [!summary] 与 SVN 最大的区别
> - 所有历史记录都在你电脑上
> - 不联网也能提交、回退、切换分支

### 📸 Git 管理的是「快照」，不是「差异」

每次 commit 会记录**整个项目当时的状态**，内部会智能复用没变的文件（不浪费空间）。

---

# 2. Git 配置

## 配置层级

| 级别 | 作用范围 | 文件位置 | 命令格式 |
|------|----------|----------|----------|
| **system** | 整台电脑 | `/etc/gitconfig` | `git config --system` |
| **global** | 当前用户 | `~/.gitconfig` | `git config --global` |
| **local** | 当前项目 | `.git/config` | `git config` |

## ⚡ 快速配置

```bash
# 设置用户名和邮箱（必须）
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# 查看所有配置
git config --list --show-origin

# 设置默认分支名为 main
git config --global init.defaultBranch main

# 开启颜色输出
git config --global color.ui true
```

> [!tip] 建议
> - 使用 `--global` 配置个人信息（90% 的配置都在这里）
> - 使用 `--local` 为特定项目设置不同身份（如公司项目）

> [!info] 安装 Git
> 只想完成第一次提交，不必改全局设置。需要安装、配置或排错时，再读 [[Git/Git 安装配置教程]]。

---

# 3. 创建仓库

## 创建仓库的三种方式

### 方式一：从零开始 🆕

```bash
mkdir my-project && cd my-project
git init
touch README.md
git add README.md
git commit -m "initial commit"
```

### 方式二：克隆远程仓库 📥

```bash
git clone https://github.com/user/repo.git
cd repo
```

### 方式三：已有代码转为 Git 仓库 🔄

```bash
cd existing-project
git init
git add .
git commit -m "initial commit"
```

## .git 目录结构

```text
.git/
├── config      # 当前仓库配置
├── HEAD        # 当前分支指针
├── objects/    # Git 核心数据（存储所有对象）
└── refs/       # 分支、标签引用
```

---

# 4. Git 的区域与状态

## 🗺️ 四个区域

```mermaid
flowchart LR
    A[工作区<br>Working Directory] -->|git add| B[暂存区<br>Staging Area]
    B -->|git commit| C[本地仓库<br>Local Repository]
    C -->|git push| D[远程仓库<br>Remote Repository]
    D -->|git pull| A
```

| 区域 | 说明 | 对应命令 |
|------|------|----------|
| **工作区** | 你正在写代码的地方 | 直接编辑 |
| **暂存区** | 临时存放"下一次要提交的内容" | `git add` |
| **本地仓库** | 你电脑上的 Git 历史库 | `git commit` |
| **远程仓库** | GitHub/GitLab 上的仓库 | `git push` |

## 🔄 四种文件状态

| 状态 | 所在区域 | 说明 | 如何处理 |
|------|----------|------|----------|
| **Untracked** | 工作区 | 新文件，Git 不知道 | `git add` |
| **Modified** | 工作区 | 已跟踪文件被修改 | `git add` |
| **Staged** | 暂存区 | 已添加到暂存区 | `git commit` |
| **Committed** | 本地仓库 | 已提交到历史 | 可回退/推送 |

## 状态变化示例

```bash
# 完整生命周期
touch app.js          # → Untracked
git add app.js        # → Staged
git commit            # → Committed
vim app.js           # → Modified
git add app.js        # → Staged
git commit            # → Committed
```

---

# 5. 基础操作

## 📝 添加文件

```bash
git add main.py              # 添加单个文件
git add a.txt b.txt         # 添加多个文件
git add .                   # 添加所有修改（最常用）
git add -u                  # 只添加已跟踪文件的修改
```

> [!warning] 重要细节
> `git add` 不会自动跟踪后续修改！如果你 add 后又改了文件，需要再次 add。

## 💾 提交文件

```bash
git commit -m "添加用户登录功能"      # 最常用方式
git commit -am "修复登录 bug"            # 跳过 add，直接提交已跟踪文件
git commit --amend -m "修改提交说明"     # 修改最后一次提交
```

## 📜 查看版本历史

```bash
git log                              # 完整日志
git log --oneline                     # 简洁显示（推荐）
git log -n 5                        # 只看最近 5 条
git log --graph --oneline --decorate  # 图形化显示分支
git log README.md                    # 查看某个文件的历史
```

## 🔍 查看差异

```bash
git diff                    # 工作区 vs 暂存区
git diff --staged          # 暂存区 vs HEAD（即将提交什么）
git diff HEAD              # 工作区 vs HEAD（所有改动）
git diff app.js            # 只看某个文件
git diff --name-only       # 只看改了哪些文件
```

## 🗑️ 删除文件

```bash
git rm file.txt           # 删除并暂存（推荐）
git rm --cached file.txt  # 从 Git 删除，但保留本地文件
```

> [!tip] 普通删除方式
> 如果用 `rm file.txt`，还需要运行 `git add file.txt` 来通知 Git。

## ⏪ 回退版本

| 模式 | HEAD | 暂存区 | 工作区 | 使用场景 |
|------|------|--------|--------|----------|
| `--soft` | 回退 | 保留 | 保留 | 想重新组织提交 |
| `--mixed`（默认） | 回退 | 清空 | 保留 | 回退但保留代码 |
| `--hard` | 回退 | 清空 | 丢弃 | 确认不要所有改动 |

```bash
git reset --soft HEAD~1        # 回退 1 次，改动保留在暂存区
git reset --mixed HEAD~1       # 回退 1 次，改动保留在工作区（默认）
git reset --hard HEAD~1        # 回退 1 次，丢弃所有改动

git reset --hard b91e7a2      # 回退到指定提交
```

> [!warning] reset 后悔了？
> ```bash
> git reflog                    # 查看 HEAD 历史记录
> git reset --hard <commit-id>   # 恢复到之前的提交
> ```

---

# 6. 分支管理

## 🌿 分支基本操作

```bash
git branch                    # 查看本地分支（* 表示当前）
git branch -a                 # 查看所有分支（含远程）
git branch feature-login        # 创建分支
git checkout -b feature-login  # 创建并切换分支
git switch -c feature-login    # 新版本命令（同上）
git checkout main              # 切换到 main 分支
git branch -d feature-login    # 删除已合并的分支
git branch -D feature-login    # 强制删除分支
```

## 📋 分支命名规范

| 类型 | 命名格式 | 示例 |
|------|----------|------|
| 新功能 | `feature/功能名` | `feature/user-login` |
| 修复 bug | `bugfix/问题描述` | `bugfix/login-timeout` |
| 紧急修复 | `hotfix/问题描述` | `hotfix/security-fix` |
| 重构 | `refactor/模块名` | `refactor/api-module` |
| 文档 | `docs/内容` | `docs/readme-update` |

## 🔀 合并分支

```bash
# 1. 切换到目标分支
git checkout main

# 2. 合并其他分支
git merge feature-login

# 3. 解决冲突后
git add <conflict-file>
git commit

# 4. 删除已合并的分支
git branch -d feature-login
```

> [!tip] 推荐工作流
> ```bash
> # 先 rebase 保持历史线性
> git checkout feature-login
> git rebase main
> git checkout main
> git merge feature-login
> ```

---

# 7. 远程仓库与协作

## 🔐 SSH 配置

### 检查现有 SSH Key

```bash
ls ~/.ssh
# 如果看到 id_ed25519 和 id_ed25519.pub，说明已有
```

### 生成新的 SSH Key

```bash
ssh-keygen -t ed25519 -C "your@email.com"
# 直接回车使用默认路径， passphrase 可以留空
```

### 添加公钥到 GitHub

```bash
cat ~/.ssh/id_ed25519.pub  # 复制输出内容
# GitHub → Settings → SSH and GPG keys → New SSH key
```

### 验证 SSH 连接

```bash
ssh -T git@github.com
# 成功会看到：Hi username! You've successfully authenticated...
```

## 🌐 远程仓库操作

```bash
git remote add origin git@github.com:user/repo.git  # 添加远程仓库
git remote -v                                        # 查看远程仓库
git remote show origin                                 # 查看远程仓库详情
git remote set-url origin <new-url>                   # 修改远程仓库地址
git remote remove origin                              # 删除远程仓库关联
```

## 📤📤 推送与拉取

```bash
# 推送
git push                           # 推送当前分支
git push -u origin main             # 首次推送并建立跟踪关系
git push origin --delete branch-name  # 删除远程分支

# 拉取
git fetch                          # 只下载，不合并（安全）
git pull --no-rebase               # 拉取后用合并整合
git pull --rebase                  # 拉取后用变基整合；按团队约定选择
```

> [!warning] 常见错误处理
> ```bash
> # 推送被拒绝时先查看本地和远端状态，不直接强推或变基
> git fetch
> git status -sb
>
> # 错误：Permission denied (publickey)
> ssh -T git@github.com  # 检查 SSH 配置
> ```

---

# 🎯 下一步学习

恭喜你完成了 Git 入门！接下来可以：

> [!tip] 进阶学习
> | 想要... | 查看文档 |
> |---------|----------|
> | 快速查找命令 | [[Git/Git 命令速查]] |
> | 学习 Rebase、Stash 等 | [[Git/Git 高级技巧]] |
> | 团队协作分支策略 | [[Git/分支管理最佳实践]] |
> | 合并或变基遇到冲突 | [[Git/Git 命令速查#合并或变基冲突了怎么办？]] |

## 📎 相关文档
- [[Git/Git MOC]] - Git 知识体系索引
- [[Git/Git 安装配置教程]] - Git 安装与环境变量配置

---

## 更新记录

- 2026-12-24：首次本地提交放在开头，原概念、分支与远程章节继续按需查阅。

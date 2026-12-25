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

你刚写下一条笔记，想留住现在这个版本，但还要继续改。Git 像手动存档：文件保存到磁盘，只是写完这一页；**提交**才是在 Git 历史里留下一个可以回看的版本。

## 10 分钟做出第一次提交

**目标**：存下 `ideas.md` 的第一个版本，再看同一个文件为什么能同时有「选好了」和「还没选」两份改动。

### 1. 建一个不会碰到真实笔记的练习仓库

先运行 `git --version`。找不到命令就看 [[Git/Git 安装配置教程#目录|安装入口]]。以下用 macOS 终端或 Windows 的 Git Bash；整套练习都在新建的 `git-study-lab` 里做，不进现有项目或 Obsidian 库。

```bash
mkdir git-study-lab && cd git-study-lab && git init -b main
```

如果文件夹已存在，换一个新名字并从头运行这一行。确认终端位于新目录后，用编辑器新建 `ideas.md`，写一行 `Today: Git`，保存。

```bash
git status --short
git add -- ideas.md
git status --short
```

第一次看到 `?? ideas.md`：新文件还没被 Git 跟踪。第二次看到 `A  ideas.md`：这个版本已经选入**暂存区**，也就是下一次提交的清单。

### 2. 存下它，并亲眼看到历史

练习仓库可用以下示例身份，它们只写到这个仓库，不动全局设置：

```bash
git config --local user.name "Git Practice"
git config --local user.email "practice@example.com"
git commit -m "Save first idea"
git log -1 --oneline
```

看到类似 `a1b2c3d Save first idea` 就完成了第一份存档。前面的短编号每个人都不同。

### 3. 故意让两份内容不一样

把 `ideas.md` 改成 `Today: Git practice`，保存，再执行 `git add -- ideas.md`。然后把文件再改成 `Today: Git practice and notes` 并保存，**这次先别执行 `add`**。

先猜：如果现在提交，会存两句话里的哪一句？猜完再看：

```bash
git status --short
git diff --staged -- ideas.md
git diff -- ideas.md
```

| 看到什么 | 说明 |
| --- | --- |
| `MM ideas.md` | 左边的 `M` 是已暂存改动；右边的 `M` 是后来又改、还没暂存的内容。 |
| `git diff --staged` 的新增行是 `Today: Git practice` | 这份已经选好。现在提交会存它。 |
| `git diff` 的新增行是 `Today: Git practice and notes` | 这份只在你正在编辑的文件里，还没选入下次提交。 |

所以，`add` 选的是**当时那一份内容**，不是给这个文件开了自动保存。两条 `diff` 看的也不是同一段差异。

### 收好练习现场

为了让第二次练习从同一个状态出发，把现在这一版也存下来：

```bash
git add -- ideas.md
git commit -m "Save practice note"
git status --short
```

最后一行没有输出，就是这个练习仓库没有未提交的文件改动。

## 学完不用背命令，回答这两句就够

1. **我改了文件但还没 `add`，能不能用 `commit` 把这份新修改存进去？** 不能用这里这条 `git commit -m …` 存进去，它提交的是暂存区已有内容。
2. **我想知道下一次提交会包含什么，先看哪个命令？** `git diff --staged`；不要只看普通的 `git diff`。

能答出来就去 [[Git/Git 命令速查#第 2 次练习：撤掉暂存，不丢改动|第 2 次：撤掉暂存，不丢改动]]。今天只做到这里也可以。

## 6. 分支管理

想做一个尝试又不想直接改主线？等做完第二次练习，再去 [[Git/分支管理最佳实践#第 3 次练习：同一行被改了两次|练分支和冲突]]。

## 7. 远程仓库与协作

远程仓库是另一处共享的仓库。`commit` 写本地历史；`push` 才把提交发出去。这个系列先不连接远端。要开始协作时，再读 [[Git/Git 安装配置教程#第五章：认证配置——SSH 与 HTTPS|远程认证]]。

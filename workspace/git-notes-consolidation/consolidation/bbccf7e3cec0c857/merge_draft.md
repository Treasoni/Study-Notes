---
title: 第一次用 Git 保存一个版本
tags:
  - git
  - 入门
created: 2026-12-24
updated: 2026-12-24
status: draft
source_project: git-notes-consolidation
---

# 第一次用 Git 保存一个版本

你刚改好一个文件，想把现在这个版本存下来。给自己 10 分钟：在电脑上给一个文件做一次 Git 存档。**看到一条历史记录就算完成，不用登录 GitHub，也不用联网。**

## 保存文件，不等于给它存档

把 Git 想成游戏里的手动存档。你还在编辑的文件是**工作区**里的内容；挑好准备存进去的那份是**暂存区**里的内容；按下存档键生成的那条历史记录，就是一次**提交**。

所以，Git 记住的是你**上次挑好的那一份**。如果挑好后又改了文件，记得把新版再挑进去一次。

## 动手：给一个文件存档

先在终端运行 `git --version`。能看到版本号就继续；找不到 Git 再去看 [[../../../../Git/Git 安装配置教程#第二章：Windows 安装与验证|Windows 安装]] 或 [[../../../../Git/Git 安装配置教程#第三章：macOS 安装与验证|macOS 安装]]。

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

### 首次提交提示身份未设置（没遇到可跳过）

下面只给当前练习仓库设置作者信息，不改电脑上其他仓库的设置，也不需要注册账号。设置后重跑第 3 步。

```bash
git config --local user.name "Git Practice"
git config --local user.email "practice@example.com"
```

---
title: Git 安装配置教程
tags:
  - git
  - 版本控制
  - 教程
  - 安装配置
created: 2026-07-31
updated: 2026-12-24
status: 已完成
source_project: learning-note-flow
---

# Git 安装配置教程

**先在你平时用的终端运行 `git --version`。** 能看到版本号，就能先做 [[Git/Git 入门教程#10 分钟做出第一次提交|本地练习]]，不用重装，不用先配 SSH，也不用注册 GitHub。只有下面的某一步卡住，才需要读对应小节。

## 目录

- 找不到 `git` → [[#第二章：Windows 安装与验证|Windows]] 或 [[#第三章：macOS 安装与验证|macOS]]。
- `Author identity unknown`，提交没成功 → [[#第四章：首次基础配置（通用 + 双平台差异）|提交身份]]。
- 本地已经能提交，但是远端拒绝认证 → [[#第五章：认证配置——SSH 与 HTTPS|远程认证]]。

## 第二章：Windows 安装与验证

到 [Git 下载页](https://git-scm.com/downloads) 选适合系统的 Git for Windows。想跟本系列的练习做，保留 Git Bash；它是安装后可以直接打开的终端。若希望 PowerShell 也能用 Git，安装时选择允许从命令行使用 Git 的 PATH 选项。

装完后重开你实际会用的终端，再跑 `git --version`。Git Bash 能用、PowerShell 不能用，先检查 PowerShell 用的 PATH，不要来回重装。PowerShell 中可用 `Get-Command git` 确认找到的程序。

## 第三章：macOS 安装与验证

如果 `git --version` 已经能显示版本，这节可以跳过。若系统提示没有开发工具，可以用 `xcode-select --install` 启动安装；如果你已有 Homebrew，也可以用 `brew install git`。选一个办法即可。

安装或修复后，重开终端，先看 `git --version`，再用 `command -v git` 确认当前终端选中了哪一份。系统里有两份 Git 不是问题；只有你实际用到的那一份不符合需求时，才调整 PATH。

## 第四章：首次基础配置（通用 + 双平台差异）

提交身份是给存档签名的，不等于远端账户登录。只给练习仓库签名，在该目录用下面两条即可：

```bash
git config --local user.name "Git Practice"
git config --local user.email "practice@example.com"
```

这里的示例邮箱只为本地练习。真实项目用你的团队身份；要为多个仓库设统一默认，才用 `--global`。如果已有团队级换行符或编辑器配置，不用为了跟教程而更改。

## 第五章：认证配置——SSH 与 HTTPS

本地能提交但远端推不上时，**先用 `git remote -v` 确认你真的在连目标仓库**，再按 URL 的类型查问题：

- `https://...`：使用平台提供的登录或凭据管理器；若平台要求令牌，按平台流程处理，不把令牌写进笔记、URL 或提交记录。
- `git@...`：用 SSH 公钥认证。公钥（常见 `.pub` 后缀）交给平台，私钥留在本机。已有密钥不要随手覆盖。见 [GitHub 的 SSH 配置指引](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)。

远端认证在这些本地练习中不是必做项。**自检**：版本号能显示，只能证明当前终端找得到 Git；是否能提交取决于身份等本地条件，是否能推送还取决于远端地址和权限。

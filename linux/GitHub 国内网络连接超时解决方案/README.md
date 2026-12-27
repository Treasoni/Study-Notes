---
title: "GitHub 国内网络连接超时解决方案"
tags:
  - github
  - 网络
  - 代理
  - 镜像
  - GFW
  - MOC
created: 2026-08-29
updated: 2026-08-29
status: 已完成
source_project: github-network-timeout-solution
---

# GitHub 国内网络连接超时解决方案

这是一篇实战向的排障笔记，面向会用 git / 命令行、懂基本网络概念，并遇到过「agent 或工具从大陆网络拉取 GitHub 包超时」的开发者。全文按「现象与诊断 → 根因原理 → 三种解决方案（代理 / 国内镜像 / hosts·gh-proxy）→ Agent 场景落地 → 决策速查表」共七章组织：先学会把超时定位到具体环节，再理解 GFW 的干扰原理，随后逐工具配置代理或国内镜像，最后落到 agent 场景并汇总为一张可随时回查的速查表。

## 目录

- [[linux/GitHub 国内网络连接超时解决方案/01_现象与诊断|01_现象与诊断]] — 先确定超时发生在哪一环
- [[linux/GitHub 国内网络连接超时解决方案/02_根因_GFW如何干扰大陆访问GitHub|02_根因_GFW如何干扰大陆访问GitHub]] — 根因：GFW 如何干扰大陆访问 GitHub
- [[linux/GitHub 国内网络连接超时解决方案/03_方案一_走代理|03_方案一_走代理]] — 方案一：走代理（环境变量与各工具配置）
- [[linux/GitHub 国内网络连接超时解决方案/04_方案二_国内镜像加速|04_方案二_国内镜像加速]] — 方案二：国内镜像加速
- [[linux/GitHub 国内网络连接超时解决方案/05_方案三_hosts与gh-proxy工具|05_方案三_hosts与gh-proxy工具]] — 方案三：hosts 与 gh-proxy 工具
- [[linux/GitHub 国内网络连接超时解决方案/06_Agent场景落地|06_Agent场景落地]] — Agent 场景落地
- [[linux/GitHub 国内网络连接超时解决方案/07_决策速查表与常见坑|07_决策速查表与常见坑]] — 决策速查表与常见坑

## 学习路径

1. **第 1-2 章**：先诊断、再懂原理（GitHub 官方状态、GIT_TRACE_CURL、GFW 干扰机制）。
2. **第 3-4 章**：核心实操——有代理走代理，无代理用国内镜像。
3. **第 5 章**：hosts 与 gh-proxy 工具（应急，注意安全风险）。
4. **第 6 章**：Agent 拉包场景落地。
5. **第 7 章**：五步决策流程与常见坑，随时回查。

## 相关笔记

- [[linux/linux MOC|linux MOC]]
- [[linux/Linux换源|Linux换源]]
- [[linux/Ubuntu curl SSL连接问题排查|Ubuntu curl SSL连接问题排查]]
- [[linux/Linux网络信息获取与概念/_index|Linux 网络信息获取与概念]]

## 笔记信息

- **创建/更新**：2026-08-29 · **状态**：已完成
- **源项目**：github-network-timeout-solution
- **类型**：实战笔记（解决方案 + 原理）

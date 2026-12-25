---
title: "无公网 IP 接入选型"
tags:
  - 学习
  - 网络
  - 接入
created: 2026-12-24
updated: 2026-12-24
status: 草稿
source_project: domain-name-learning-restructure
---

# 无公网 IP 接入选型

[[workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft|域名完全上手]] · 重组稿

**先定访问范围，再选工具。** 家用设备没有公网入口时，出站隧道像让内网应用主动去公网前台报到；能从公网接到请求，不等于应用自动获得访问控制。

## 你的情况适合哪条

- **仅自己或团队使用**：先选私有访问，别把演示的公网命令当默认。Tailscale 用户可以对照[官方 Funnel 与 Serve 说明](https://tailscale.com/docs/features/tailscale-funnel)。
- **自有域名，想用托管的公网前台**：[[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Cloudflare Tunnel 接入|Cloudflare Tunnel 接入]]。核对域名、路由和访问策略。
- **自有域名，已有公网 VPS，愿意自管入口**：[[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/frp 与 Caddy 接入|frp 与 Caddy 接入]]。由 VPS 接入，家中设备仍主动外连。
- **临时公网演示，可用 `ts.net`**：[[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Tailscale Funnel 接入|Tailscale Funnel 接入]]。只给预期对象看私有内容时不要选它。

## 开始前和完成后

先确认应用本地能访问；写下谁应该能打开、谁不应该能打开，以及如何关闭。完成后用外部网络和未授权会话各测一次。最后走 [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/域名上线检查清单|域名上线检查清单]]。

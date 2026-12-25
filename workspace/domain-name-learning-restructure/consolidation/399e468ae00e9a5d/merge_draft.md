---
title: "域名完全上手"
tags:
  - 学习
  - 网络
  - 域名
created: 2026-12-24
updated: 2026-12-24
status: 草稿
source_project: domain-name-learning-restructure
---

# 域名完全上手

**先选你要做的事，再读对应笔记。** 不用从头学完三套隧道。只想理解 URL、域名和缓存，先读 [[网络与部署/域名概念入门/域名概念入门|《域名概念入门》]]，不用先买域名。

## 我现在在哪一步？

1. **还没买域名**：先读 [[workspace/domain-name-learning-restructure/consolidation/4f8dee842097e84e/merge_draft|域名选购与注册]]，涉及中国内地部署或节点接入，再读 [[workspace/domain-name-learning-restructure/consolidation/4f8dee842097e84e/域名实名与 ICP 备案|域名实名与 ICP 备案]]。
2. **要让域名找到入口**：配置去哪改，看 [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/DNS 托管、委派与域名安全|DNS 托管、委派与域名安全]]；改了但答案不对，看 [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/merge_draft|DNS 查询与排障]]。
3. **应用已能本地运行，有公网入口**：选 [[workspace/domain-name-learning-restructure/consolidation/b8e04e571a269a06/merge_draft|HTTPS 与反向代理]] 中的一套方案。
4. **应用在内网，没有直接公网入口**：先看 [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/merge_draft|无公网 IP 接入选型]]，再选 [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Cloudflare Tunnel 接入|Cloudflare Tunnel 接入]]、[[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/frp 与 Caddy 接入|frp 与 Caddy 接入]] 或 [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Tailscale Funnel 接入|Tailscale Funnel 接入]]。只给自己或团队用时，不默认公开。
5. **准备发给别人使用**：照 [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/域名上线检查清单|域名上线检查清单]] 验收域名、证书、应用、权限和撤回方式。

## 怎么读这套笔记

- **只学概念**：入门篇 → DNS 查询的示意输出，不用执行部署。
- **准备动手**：先确认应用本地能打开，有权改域名配置；只走一条接入路线。
- **已经卡住**：从验收清单定位失败在哪一层，再回相应笔记排查。

本页及所链接笔记是重组工作区稿；原分册未覆盖或改名。配置示例未在你的机器上执行。

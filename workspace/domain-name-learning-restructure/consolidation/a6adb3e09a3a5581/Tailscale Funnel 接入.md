---
title: "Tailscale Funnel 接入"
tags:
  - 学习
  - 网络
  - 接入
created: 2026-12-24
updated: 2026-12-24
status: 草稿
source_project: domain-name-learning-restructure
---

# Tailscale Funnel 接入

[[workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft|域名完全上手]] · 重组稿

如果你**明确要给外部访客一个公网演示地址**，且接受 `ts.net` 名称，可以考虑 Funnel。仅给自己或团队使用时看 6.1 的私有路线，不要启用下方公网命令。它建立在 Tailscale 的 tailnet 之上：你的机器加入 tailnet 后，一行 `tailscale funnel 3000` 就把本机的 3000 端口暴露成一个**公网 HTTPS URL**，形如 `https://<主机名>.<你的tailnet>.ts.net`[^c6-2]。

```bash
# 1) 安装并登录，让设备加入你的 tailnet
tailscale up

# 2) 前置：到 admin 控制台打开 MagicDNS 与 HTTPS Certificates
#    （公网 URL 需要可解析的 ts.net 名字 + 一张 .ts.net 证书）
#    https://login.tailscale.com/admin/dns

# 3) 一行暴露：把本机 3000 端口的服务放上公网（确保该端口确有服务在监听）
tailscale funnel 3000
# 输出形如：https://<主机名>.<tailnet>.ts.net  （C3）

# 4) 在另一终端查看状态；上面前台演示用 Ctrl+C 结束
tailscale funnel status
```

前置条件与边界（来自官方文档）：**MagicDNS + tailnet HTTPS 要先行开启**，Funnel 才能拿到 `ts.net` 的名字和证书。若用后台选项运行，按官方 CLI 文档以相同选项停用对应入口，再通过 `status` 和一次外部访问核对已关闭。[^c6-2][^c6-9]

> [!tip] 大白话：Funnel 发的是「临时工牌」
> 把 Funnel 想成公司前台发的临时工牌：好用、五分钟就办好，但**工牌上印的是公司的地址（ts.net），不是你自己设计的门牌**。演示完、访客散了，工牌一收就恢复原状。
> 所以 Funnel 适合「临时给个公网入口看看效果」，不适合需要把服务长期挂在自己域名下的正式项目。

Funnel 的硬边界（务必记牢）：

- **只能绑 `ts.net` 域，不能绑自有域名**——证书是 tailnet 自动签的 `.ts.net` 证书，浏览器信任的是这个 ts.net 名字，换不成你自己的域名[^c6-2]；
- **只有 443 / 8443 / 10000 三个端口可以被 Funnel**，不是任意端口都能开[^c6-2]；
- **带宽受限**——官方只表述为受限，未公开具体数值（本批研究的开放问题，不臆造额度），只适合演示与低流量场景[^c6-2]；
- 证书/域名都由 Tailscale 托管，访问质量取决于 Tailscale 基础设施与你所在网络的连通情况（经验）。

> [!note] 和[[workspace/domain-name-learning-restructure/consolidation/b8e04e571a269a06/merge_draft|HTTPS 与反向代理]]的一个交叉点
> Caddy 对 `.ts.net` 这类域名不会走 ACME 自动签证书，而是在握手时向本机 Tailscale 取证书[^c6-5]。所以别试图在 Funnel 前面再叠一层 Caddy 来「换掉」ts.net 域名——Funnel 的域名绑定是它自己定的，不是靠反代能改的。

## 验收与撤回

核对 CLI 状态和外部访问；结束演示时退出前台或按官方方式关闭对应后台入口，再复查外部不可用。

返回 [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/merge_draft|无公网 IP 接入选型]]，或继续 [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/域名上线检查清单|域名上线检查清单]]。

[^c6-2]: Tailscale Funnel 官方文档（C3）：https://tailscale.com/docs/features/tailscale-funnel
[^c6-5]: Caddy Automatic HTTPS 官方文档（C1）：https://caddyserver.com/docs/automatic-https
[^c6-9]: Tailscale：Funnel CLI 状态与停用 · https://tailscale.com/docs/reference/tailscale-cli/funnel

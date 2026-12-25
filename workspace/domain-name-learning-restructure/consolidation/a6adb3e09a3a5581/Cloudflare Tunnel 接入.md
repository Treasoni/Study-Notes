---
title: "Cloudflare Tunnel 接入"
tags:
  - 学习
  - 网络
  - 接入
created: 2026-12-24
updated: 2026-12-24
status: 草稿
source_project: domain-name-learning-restructure
---

# Cloudflare Tunnel 接入

[[workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft|域名完全上手]] · 重组稿

这一节的目标很单一：**把内网服务映射成一个公网 HTTPS 主机名，但内网机器一个入站端口都不开**。

**原理与前提。** Cloudflare Tunnel 的核心是一个叫 `cloudflared` 的小进程，装在你的内网机器上。它**主动出站**连接到 Cloudflare 边缘并维持一条加密长连接；你在 Cloudflare 侧把某个公网主机名（如 `app.example.com`）「路由」到这条隧道上。访客请求先落到 Cloudflare 边缘，边缘把请求交给隧道，`cloudflared` 再转给你内网的 HTTP/TCP/SSH 服务[^c6-1]。

关键点：

- **不需要公网 IP，也不需要任何入站端口**——`cloudflared` 只会主动往外连[^c6-1]；
- **本章本地管理的公开主机名示例要求域名已接入 Cloudflare DNS**——「公网主机名 → 隧道」的映射挂在 CF 的 DNS / Zero Trust 上，[[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/DNS 托管、委派与域名安全|DNS 托管、委派与域名安全]]讲的「把 NS 切到 Cloudflare」在这里就是前置步骤[^c6-1]；
- 因为公网流量必经 CF 边缘，公网请求经过 Cloudflare 边缘；具体 CDN、WAF、防护与身份访问策略按实际配置及套餐核对[^c6-1]；
- 支持映射的不止 HTTP，TCP / SSH 也在能力范围内，本章示例用 HTTP 讲通主线[^c6-1]。

> [!tip] 大白话：出站隧道
> 把 `cloudflared` 想成一位「住你家、每天主动出门到全球网点报到」的管家。访客不需要知道你家门牌号（公网 IP），只要去网点（CF 边缘）说「我要找 app.example.com」，网点就喊管家从后门把人领进来。你家甚至可以没有门牌号（无公网 IP），只要管家能出门（能出站联网）就行。
> 所以 Tunnel 的实质收益是：**内网设备对公网零入站可达**，攻击面被收窄到你主动选择暴露的那几个公网主机名上。

**动手实践：最小接入配置（示意，未实测）。** 下面是官方 quickstart 的最小操作序列。命令以 `cloudflared tunnel --help` 与你安装版本为准，这里按 C2 描述的行为模型组织，不逐条复刻官方原文。

先做一次性授权并创建隧道：

```bash
# 1) 授权：会打开浏览器，让你选择 Cloudflare 账号与域名
cloudflared tunnel login

# 2) 创建一条命名隧道（成功后打印隧道 ID，并在 ~/.cloudflared/ 下生成凭据文件）
cloudflared tunnel create my-home
```

接着是核心的配置文件。**先睹为快**：

```yaml
# /etc/cloudflared/config.yml
tunnel: <隧道UUID>                   # 使用创建命令返回的 UUID
credentials-file: /root/.cloudflared/<隧道UUID>.json   # create 时生成的凭据文件

ingress:
  - hostname: app.example.com        # 公网主机名（前提：example.com 已托管在 CF）
    service: http://localhost:3000   # 映射到你内网的 HTTP 服务
  - service: http_status:404         # 兜底规则：没匹配到的主机名统一返回 404
```

逐段拆讲：

- `tunnel` + `credentials-file`：告诉 `cloudflared` 用哪条命名隧道、用哪个凭据文件去连接 CF 边缘。凭据文件是 `cloudflared tunnel create` 时自动生成的。
- `ingress` 是**从上到下逐条匹配**的路由表：请求的 Host 命中 `app.example.com`，就转发到 `http://localhost:3000`（你内网那个真实服务）。
- 最后一条 `service: http_status:404` 是**兜底表达式**——任何没匹配到 `hostname` 的请求都回 404，避免未匹配的请求被这一规则错误转给某个应用；这不是访问控制。

最后把公网主机名指到隧道并启动：

```bash
# 3) 把 app.example.com 路由到这条隧道（自动在 CF DNS 生成对应记录）
cloudflared tunnel route dns my-home app.example.com

# 4) 前台启动（生产环境建议用 systemd / Docker 守护）
cloudflared tunnel run my-home
```

完成这四步后，浏览器访问 `https://app.example.com` 应该能看到内网服务。新增公开服务时，同时核对新主机名的 DNS 路由、ingress 和访问策略。公网 TLS 入口在 Cloudflare 边缘；应用身份验证及边缘到源站的访问策略仍需自己核对。验证时从外部用真实域名测试：预期页面要能打开，未授权者不能进入私用资源。停用该入口时，同时确认公开路由或 DNS 映射已按计划撤回，不只关闭当前进程。[^c6-8]

> [!tip] 大白话：为什么本例要先接入 Cloudflare DNS
> 「公网主机名 → 隧道」这张对应表存在 Cloudflare 的 DNS 里，就像访客名单存在网点前台。如果域名解析不在 CF，CF 就不知道 `app.example.com` 该交给哪条隧道。
> 所以这条路的前提是[[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/DNS 托管、委派与域名安全|DNS 托管、委派与域名安全]]那个动作：把域名的 NS 切到 Cloudflare。

## 验收与撤回

在外部检查公开主机名是否指向预期应用；私有资源还要验证未授权访问被拒。停用时撤回公开路由并从外部复查。

返回 [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/merge_draft|无公网 IP 接入选型]]，或继续 [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/域名上线检查清单|域名上线检查清单]]。

[^c6-1]: Cloudflare Tunnel 官方文档（C2）：https://developers.cloudflare.com/tunnel/
[^c6-8]: Cloudflare：创建本地管理的隧道 · https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/do-more-with-tunnels/local-management/create-local-tunnel/

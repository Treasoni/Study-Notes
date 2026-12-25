---
title: "frp 与 Caddy 接入"
tags:
  - 学习
  - 网络
  - 接入
created: 2026-12-24
updated: 2026-12-24
status: 草稿
source_project: domain-name-learning-restructure
---

# frp 与 Caddy 接入

[[workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft|域名完全上手]] · 重组稿

Cloudflare Tunnel 的代价是「域名要托管到 CF」。如果你已经有一台 VPS，想把 DNS、证书、服务控制面都留在自己手里，frp + Caddy 是自建派的主流选择。分工是：

- **frp** 负责「内网拨号到 VPS」的隧道：内网机器跑 `frpc` 主动出站连上 VPS 的 `frps`，并声明「我负责哪个域名」；
- **Caddy** 负责 VPS 上的 **TLS 终止与反向代理**：对公网持有证书，收到 HTTPS 后解密，再以明文 HTTP 转发给 frps 的虚拟主机端口。

为什么非要 Caddy 这一层？因为 **frp 的虚拟主机入口工作在明文 HTTP 层，不做 TLS 终止**——它只按 Host 头把请求路由给对应的 `frpc`[^c6-3]。下面这张拓扑图把完整链路画出来：

```text
公网访客
   │  https://app.edge.example.com
   ▼
┌─────────────────────────── VPS（有公网 IP）───────────────────────────┐
│  Caddy :443（TLS 终止，自动持有证书）                                  │
│     │  reverse_proxy 127.0.0.1:8080                                    │
│     ▼                                                                  │
│  frps  vhostHTTPPort :8080（按 Host 头路由，明文 HTTP）                │
└───────────────────────────┬──────────────────────────────────────────┘
                            │  frpc 主动建立的出站长连接
┌───────────────────────────▼──────────────────────────────────────────┐
│  内网机器（无公网 IP）：frpc ──▶ 本地 HTTP 服务 :3000                    │
└──────────────────────────────────────────────────────────────────────┘
```

**动手实践：frps 端配置（结构示意）。** 裸配置省略了认证，不直接用于公网上线。按所用版本配置 [frp 客户端认证](https://gofrp.org/en/docs/features/common/authentication/)；在安全组和防火墙限制控制端口来源，让虚拟主机的 HTTP 端口仅供本机前置反代访问。

```toml
# /etc/frp/frps.toml
bindPort = 7000        # frpc 连接端口；仅向必要来源放行
vhostHTTPPort = 8080   # 关键：虚拟主机 HTTP 入口，按 Host 头路由到对应 frpc
```

逐段拆讲：

- `bindPort`：`frpc` 主动连上来的控制端口，也是两者维持长连接的端口；
- `vhostHTTPPort`：**本章的关键参数**——frp 在这里开一个「虚拟主机」HTTP 入口，所有走这个端口的请求按 Host 头分发给不同的 `frpc`。一个端口就能服务多个域名的内网服务[^c6-3]。

**frpc 端配置。** 在内网机器上跑 frp 客户端。**先睹为快**：

```toml
# frpc.toml
serverAddr = "vps.example.com"   # frps 所在 VPS 的地址（IP 或域名）
serverPort = 7000                # 与 frps 的 bindPort 对应

[[proxies]]
name = "myapp"
type = "http"                    # http 虚拟主机类型：frps 按 Host 头路由到这条代理
localIP = "127.0.0.1"
localPort = 3000                 # 你内网真实的 HTTP 服务
customDomains = ["app.edge.example.com"]  # 访客带这个 Host 访问 vhostHTTPPort 时，路由到这里
```

逐段拆讲：

- `serverAddr` / `serverPort`：告诉 `frpc` 去哪里拨号（你的 VPS）；
- `type = "http"` + `customDomains`：声明这是一条 **HTTP 虚拟主机代理**，并把自己认领的域名报给 frps。frps 在 `vhostHTTPPort` 收到某个 Host 的请求时，就查这张表找到你这条隧道，转发回 `localIP:localPort`[^c6-3]；
- 一条 `frpc.toml` 里可以写多个 `[[proxies]]`，每个认领不同子域——这就是「一个 8080 端口按 Host 路由多个内网服务」的由来。

此时两个进程起来后，从 VPS 本机访问 `http://127.0.0.1:8080` 并带 `Host: app.edge.example.com` 已经能打通内网。但公网用户要的是 HTTPS，所以还差 Caddy。

> [!tip] 大白话：vhostHTTPPort 像公寓前台
> frps 的 `vhostHTTPPort` 就像一栋只有一个大门的公寓前台。访客进门喊一句「我找 myapp」（Host 头），前台看一眼名单（customDomains）就把他领到对应房间（某条 frpc 隧道）。所以**一个端口能同时服务很多个不同域名的内网服务**，前提是每个 frpc 都声明自己认领哪个域名。

**Caddy 端：TLS 终止与反代。** 单服务最小版完整文件先睹为快：

```caddyfile
# /etc/caddy/Caddyfile
app.edge.example.com {
    reverse_proxy 127.0.0.1:8080   # 反代到 frps 的 vhostHTTPPort
}
```

逐段拆讲：

- 这一步的前提是 DNS 里 `app.edge.example.com` 指向 VPS 的公网 IP，且 VPS 的 80/443 公网可达——这正是[[workspace/domain-name-learning-restructure/consolidation/b8e04e571a269a06/merge_draft|HTTPS 与反向代理]] 5.3 讲的 Caddy 自动 HTTPS 触发条件：A 记录指向本机 + 端口可达 + 配置里写了域名[^c6-5]；
- Caddy 会自动用 ACME 为 `app.edge.example.com` 签证书并续期，默认 80→443 跳转[^c6-5]；
- `reverse_proxy 127.0.0.1:8080` 把解密后的明文 HTTP 交给本机 frps 的 `vhostHTTPPort`；frps 再按 Host 头把请求送进隧道。**注意 8080 只需要在本机可达，不必对公网开放**。

> [!warning] 本例的 frps HTTP 入口不终止 TLS
> frp 的虚拟主机入口工作在**明文 HTTP 层**：它按 Host 头转发，但**不会**把你的 `http://` 源站自动升级成公网可用的 `https://`。想让对外是 HTTPS，有三条路，别指望 frps 自己完成：
> 1. **本地服务本身就是 HTTPS**——frp 原样转发（frp 的 https 代理要求源站已经是 HTTPS，frps 不帮你终结 TLS）[^c6-3]；
> 2. **frpc 侧挂 `https2http` 类插件**，让 frp 链路内部做「外部 HTTPS → 内部 HTTP」转换[^c6-3]；
> 3. **在 VPS 前置 Caddy/Nginx 终结 TLS**（本小节做法）：Caddy 对外持证书，frps 只保留 `vhostHTTPPort` 走明文 HTTP。
>
> 不要向访客开放 `vhostHTTPPort` 直接访问：那会绕过本例的 Caddy TLS 入口。

> [!tip] 大白话：TLS 终止的分工
> 把 Caddy 想成大厦门口的**安检门卫**，frps 是里面的**前台**。门卫负责「验明正身、拆开加密包裹」（TLS 终止），前台只管按收件人名字把包裹送到对应房间。frp 这个前台**不会拆包裹**——如果你直接让它收 HTTPS 包裹，它只认「包裹本来就是拆好的」（源站已是 HTTPS），否则就要在源站侧加个能拆包裹的插件（https2http）。

**多子域升级：通配证书 + DNS-01。** 上面的单服务写法每加一个子域就要在 Caddyfile 加一段。要服务一堆子域（`app.edge`、`blog.edge`、`api.edge`……），更省事的是让 Caddy 持一张 `*.edge.example.com` 通配证书[^c6-4]。完整文件先睹为快：

```caddyfile
# /etc/caddy/Caddyfile —— 通配升级版
*.edge.example.com {
    tls {
        dns <你的DNS商的插件> <凭据>   # 占位：具体写法见对应 caddy-dns 插件文档
    }
    reverse_proxy 127.0.0.1:8080
}
```

拆讲与提醒：

- **Let's Encrypt 的通配证书强制走 DNS-01**，Caddy 需要你 DNS 商的凭据去写一条 TXT 记录，而不是开放 80 端口验证[^c6-5]；
- Caddy 2.10+ 在自动管理通配证书时，可将该证书用于配置中匹配的子域[^c6-5]；
- 这样 frpc 那边新增一条 `customDomains` 子域时，Caddy 配置不用动——前提是新增子域（或泛解析）也指向 VPS；
- **测试/反复签发务必先切 LE staging**，以免碰到生产端的签发限额（衔接[[workspace/domain-name-learning-restructure/consolidation/b8e04e571a269a06/merge_draft|HTTPS 与反向代理]] 5.4 的提醒）[^c6-5]。

## 验收与撤回

先在 VPS 本机验证虚拟主机端口，再从外部验证 Caddy HTTPS。确认明文后端端口没有公开；停用时撤回 Caddy 站点及不再需要的代理配置，并复查端口与访问结果。

返回 [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/merge_draft|无公网 IP 接入选型]]，或继续 [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/域名上线检查清单|域名上线检查清单]]。

[^c6-3]: frp 官方示例·自定义域名访问内网 Web（C4）：https://gofrp.org/zh-cn/docs/examples/vhost-http/
[^c6-4]: 边缘设备上云：Frp+CF+Caddy 工程博客（C9）：https://blog.soulter.top/posts/edge-server-tunnel.html
[^c6-5]: Caddy Automatic HTTPS 官方文档（C1）：https://caddyserver.com/docs/automatic-https

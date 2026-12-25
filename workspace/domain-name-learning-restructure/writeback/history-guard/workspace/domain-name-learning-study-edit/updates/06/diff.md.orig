# 原文与整理稿差异

`````diff
--- 网络与部署/域名完全上手/06_no-public-ip.md
+++ workspace/domain-name-learning-study-edit/updates/06/updated_note.md
@@ -6,40 +6,29 @@
   - 内网穿透
   - HTTPS
 created: 2026-09-04
-updated: 2026-09-04
-status: 已完成
+updated: 2026-12-24
+status: 草稿
 source_project: domain-name-learning
 ---
 
 > [!abstract] 本章导航
-> [[05_https-reverse-proxy|← 第5章 HTTPS 反代实战]]  ·  [[域名完全上手|📖 返回目录]]  ·  [[07_compliance-checklist|第7章 合规速查与串联 →]]
+> [[网络与部署/域名完全上手/05_https-reverse-proxy|← 第5章 HTTPS 反代实战]]  ·  [[网络与部署/域名完全上手/域名完全上手|📖 返回目录]]  ·  [[网络与部署/域名完全上手/07_compliance-checklist|第7章 合规速查与串联 →]]
 
 # 第6章 没有公网 IP 也能用域名——Cloudflare Tunnel / frp+Caddy / Tailscale Funnel
 
-到第 5 章为止，我们默认的路径都是「你有公网 IP，DNS 解析到你家或服务器，Caddy/Nginx 在 80/443 接客」。但真实世界经常不满足这个前提：家用宽带往往在运营商 NAT 后面，并没有一个独享的公网 IPv4；公司、校园或某些小区宽带还会封掉入站端口。本章要解决的问题是：**没有公网 IP（或不便开入站端口）时，怎么让一个域名访问到你内网的服务？**
-
-答案不是把公网 IP「变出来」，而是换一个思路——**让内网的一台设备主动「出站」，去连接一个公网可达的中间方**。访客永远只访问这个中间方，中间方再通过那条已经建立的出站通道，把请求送进你的内网。本章对比三种最常见的落地方式：Cloudflare Tunnel、frp + Caddy、Tailscale Funnel，并给出可复制的接入配置。
+**没有公网 IP 时，先决定谁应该访问，再决定是否发布公网入口。** 出站隧道像服务主动跑去一个有街道门牌的前台报到：访客找前台，前台把请求送回来。家里的机器不需要直接接待互联网，不代表入口自动是私有的。
 
 ## 6.1 场景与三方案概览
 
-先判断你是否需要本章。出现下面任一情况，就属于「没有公网 IP」的赛道：
-
-- **无公网 IP**：你的宽带处于 CGNAT / 运营商大内网，路由器 WAN 口拿到的是运营商私网地址，端口映射无从谈起；
-- **有 IP 但不便开入站**：有公网 IP，但 80/443 被运营商封锁，或你出于安全考虑不想给内网服务开任何入站端口。
-
-三条方案的共同骨架是「出站隧道」，区别只在于**谁在公网替你接客、要不要你自己的域名、要不要一台自建 VPS**。先看总览表：
-
-| 对比维度 | Cloudflare Tunnel | frp + Caddy | Tailscale Funnel |
-| --- | --- | --- | --- |
-| 谁在公网接客 | Cloudflare 边缘节点 | 你自己的 VPS（frps + Caddy） | Tailscale 基础设施 |
-| 需要自有域名？ | **是**，且须把域名托管到 Cloudflare | **是**（一个主域 + 子域/泛解析） | **否**，只能用分配的 `ts.net` 域名 |
-| 需要自建 VPS？ | 否 | **是** | 否 |
-| 入站端口要求 | 零入站（cloudflared 只出站） | VPS 需开 443 与 frp 控制/数据端口 | 仅 443/8443/10000，由 Funnel 托管 |
-| TLS 证书归谁管 | Cloudflare 边缘托管 | Caddy 自动签发（HTTP-01 / DNS-01） | tailnet HTTPS 自动签发 `.ts.net` 证书 |
-| 大陆访问与合规差异 | 流量走 CF 全球边缘，大陆访问延迟/稳定性波动明显（经验）；合规看源站物理位置，套隧道≠免备案 | 取决于 VPS 机房位置；香港/海外免备案但大陆访问有波动，大陆机房则需备案 | 经 Tailscale 中继，大陆可用性不保证、域名也不受你控制（经验） |
-| 一句话适用 | 有域名、愿托管 CF、想零入站 + CDN/WAF | 有 VPS、想自持 DNS 与控制面、长期多子域 | 临时演示 / 内部工具 / 还没买域名 |
-
-上表「大陆访问与合规差异」一栏属于**社区经验与政策解读**，不是各厂商的功能承诺[^c6-6][^c6-7]。后面 6.5 会专门提醒：**把「工具的功能承诺」和「大陆访问/合规现实」分开评估**，别因为用了某个隧道就误以为「免备案」或「大陆快」。
+如果只允许自己的设备或团队访问，先考虑仅在私有网络内共享，例如 Tailscale Serve，并配置访问权限；**不要为了能连上就默认启用 Funnel**。若明确要发布公网 HTTPS，再选下面的一条。[^c6-1][^c6-2][^c6-3]
+
+| 你的需求 | 路线 | 入口及前置 |
+| --- | --- | --- |
+| 希望通过自有域名公开，不想额外维护 VPS | Cloudflare Tunnel | Cloudflare 边缘接入；本章本地管理示例要求已接入 Cloudflare DNS |
+| 希望用自有域名、自管公网入口，已有 VPS 并愿意维护 | frp + Caddy | 家中客户端出站连 VPS，VPS 仍需接收公网 HTTPS，以及必要的受限 frp 连接 |
+| 明确要公开一个短时演示，不需要自有域名 | Tailscale Funnel | 使用官方支持的 `ts.net` 名字和端口；知道怎样关闭后再启动 |
+
+**动手前**：确认本地应用在目标端口响应，把准备公开的服务、路径及访问权限写清；没有把握时先不公开。
 
 ## 6.2 Cloudflare Tunnel
 
@@ -50,15 +39,15 @@
 关键点：
 
 - **不需要公网 IP，也不需要任何入站端口**——`cloudflared` 只会主动往外连[^c6-1]；
-- **前提是域名托管在 Cloudflare**——「公网主机名 → 隧道」的映射挂在 CF 的 DNS / Zero Trust 上，第 4 章讲的「把 NS 切到 Cloudflare」在这里就是前置步骤[^c6-1]；
-- 因为公网流量必经 CF 边缘，**CDN / WAF / DDoS 防护会随 Tunnel 一起生效**[^c6-1]；
+- **本章本地管理的公开主机名示例要求域名已接入 Cloudflare DNS**——「公网主机名 → 隧道」的映射挂在 CF 的 DNS / Zero Trust 上，第 4 章讲的「把 NS 切到 Cloudflare」在这里就是前置步骤[^c6-1]；
+- 因为公网流量必经 CF 边缘，公网请求经过 Cloudflare 边缘；具体 CDN、WAF、防护与身份访问策略按实际配置及套餐核对[^c6-1]；
 - 支持映射的不止 HTTP，TCP / SSH 也在能力范围内，本章示例用 HTTP 讲通主线[^c6-1]。
 
 > [!tip] 大白话：出站隧道
 > 把 `cloudflared` 想成一位「住你家、每天主动出门到全球网点报到」的管家。访客不需要知道你家门牌号（公网 IP），只要去网点（CF 边缘）说「我要找 app.example.com」，网点就喊管家从后门把人领进来。你家甚至可以没有门牌号（无公网 IP），只要管家能出门（能出站联网）就行。
 > 所以 Tunnel 的实质收益是：**内网设备对公网零入站可达**，攻击面被收窄到你主动选择暴露的那几个公网主机名上。
 
-**最小接入配置。** 下面是官方 quickstart 的最小操作序列。命令以 `cloudflared tunnel --help` 与你安装版本为准，这里按 C2 描述的行为模型组织，不逐条复刻官方原文。
+**动手实践：最小接入配置（示意，未实测）。** 下面是官方 quickstart 的最小操作序列。命令以 `cloudflared tunnel --help` 与你安装版本为准，这里按 C2 描述的行为模型组织，不逐条复刻官方原文。
 
 先做一次性授权并创建隧道：
 
@@ -74,8 +63,8 @@
 
 ```yaml
 # /etc/cloudflared/config.yml
-tunnel: my-home                      # 与上一步创建的隧道名一致
-credentials-file: /root/.cloudflared/<隧道ID>.json   # create 时生成的凭据文件
+tunnel: <隧道UUID>                   # 使用创建命令返回的 UUID
+credentials-file: /root/.cloudflared/<隧道UUID>.json   # create 时生成的凭据文件
 
 ingress:
   - hostname: app.example.com        # 公网主机名（前提：example.com 已托管在 CF）
@@ -87,7 +76,7 @@
 
 - `tunnel` + `credentials-file`：告诉 `cloudflared` 用哪条命名隧道、用哪个凭据文件去连接 CF 边缘。凭据文件是 `cloudflared tunnel create` 时自动生成的。
 - `ingress` 是**从上到下逐条匹配**的路由表：请求的 Host 命中 `app.example.com`，就转发到 `http://localhost:3000`（你内网那个真实服务）。
-- 最后一条 `service: http_status:404` 是**兜底表达式**——任何没匹配到 `hostname` 的请求都回 404，避免隧道被当开放代理乱用。
+- 最后一条 `service: http_status:404` 是**兜底表达式**——任何没匹配到 `hostname` 的请求都回 404，避免未匹配的请求被这一规则错误转给某个应用；这不是访问控制。
 
 最后把公网主机名指到隧道并启动：
 
@@ -99,9 +88,9 @@
 cloudflared tunnel run my-home
 ```
 
-完成这四步后，浏览器访问 `https://app.example.com` 应该能看到内网服务。以后要加服务，只需在 `ingress` 里增加一条 `hostname → service` 映射并重启 `cloudflared`。证书、跳转、WAF 这些都在 CF 边缘处理，内网侧不用管 PEM、不用开 443。
-
-> [!tip] 大白话：为什么「域名托管在 CF」是硬前提
+完成这四步后，浏览器访问 `https://app.example.com` 应该能看到内网服务。新增公开服务时，同时核对新主机名的 DNS 路由、ingress 和访问策略。公网 TLS 入口在 Cloudflare 边缘；应用身份验证及边缘到源站的访问策略仍需自己核对。验证时从外部用真实域名测试：预期页面要能打开，未授权者不能进入私用资源。停用该入口时，同时确认公开路由或 DNS 映射已按计划撤回，不只关闭当前进程。[^c6-8]
+
+> [!tip] 大白话：为什么本例要先接入 Cloudflare DNS
 > 「公网主机名 → 隧道」这张对应表存在 Cloudflare 的 DNS 里，就像访客名单存在网点前台。如果域名解析不在 CF，CF 就不知道 `app.example.com` 该交给哪条隧道。
 > 所以这条路的前提是第 4 章那个动作：把域名的 NS 切到 Cloudflare。
 
@@ -130,11 +119,11 @@
 └──────────────────────────────────────────────────────────────────────┘
 ```
 
-**frps 端配置。** 在 VPS 上跑 frp 服务端。**先睹为快**：
+**动手实践：frps 端配置（结构示意）。** 裸配置省略了认证，不直接用于公网上线。按所用版本配置 [frp 客户端认证](https://gofrp.org/en/docs/features/common/authentication/)；在安全组和防火墙限制控制端口来源，让虚拟主机的 HTTP 端口仅供本机前置反代访问。
 
 ```toml
 # /etc/frp/frps.toml
-bindPort = 7000        # frpc 拨号上来的控制端口（VPS 安全组需放行）
+bindPort = 7000        # frpc 连接端口；仅向必要来源放行
 vhostHTTPPort = 8080   # 关键：虚拟主机 HTTP 入口，按 Host 头路由到对应 frpc
 ```
 
@@ -164,7 +153,7 @@
 - `type = "http"` + `customDomains`：声明这是一条 **HTTP 虚拟主机代理**，并把自己认领的域名报给 frps。frps 在 `vhostHTTPPort` 收到某个 Host 的请求时，就查这张表找到你这条隧道，转发回 `localIP:localPort`[^c6-3]；
 - 一条 `frpc.toml` 里可以写多个 `[[proxies]]`，每个认领不同子域——这就是「一个 8080 端口按 Host 路由多个内网服务」的由来。
 
-此时两个进程起来后，访问 `http://VPS:8080` 并带 `Host: app.edge.example.com` 已经能打通内网。但公网用户要的是 HTTPS，所以还差 Caddy。
+此时两个进程起来后，从 VPS 本机访问 `http://127.0.0.1:8080` 并带 `Host: app.edge.example.com` 已经能打通内网。但公网用户要的是 HTTPS，所以还差 Caddy。
 
 > [!tip] 大白话：vhostHTTPPort 像公寓前台
 > frps 的 `vhostHTTPPort` 就像一栋只有一个大门的公寓前台。访客进门喊一句「我找 myapp」（Host 头），前台看一眼名单（customDomains）就把他领到对应房间（某条 frpc 隧道）。所以**一个端口能同时服务很多个不同域名的内网服务**，前提是每个 frpc 都声明自己认领哪个域名。
@@ -184,13 +173,13 @@
 - Caddy 会自动用 ACME 为 `app.edge.example.com` 签证书并续期，默认 80→443 跳转[^c6-5]；
 - `reverse_proxy 127.0.0.1:8080` 把解密后的明文 HTTP 交给本机 frps 的 `vhostHTTPPort`；frps 再按 Host 头把请求送进隧道。**注意 8080 只需要在本机可达，不必对公网开放**。
 
-> [!warning] frp 不做 TLS 终止
+> [!warning] 本例的 frps HTTP 入口不终止 TLS
 > frp 的虚拟主机入口工作在**明文 HTTP 层**：它按 Host 头转发，但**不会**把你的 `http://` 源站自动升级成公网可用的 `https://`。想让对外是 HTTPS，有三条路，别指望 frps 自己完成：
 > 1. **本地服务本身就是 HTTPS**——frp 原样转发（frp 的 https 代理要求源站已经是 HTTPS，frps 不帮你终结 TLS）[^c6-3]；
 > 2. **frpc 侧挂 `https2http` 类插件**，让 frp 链路内部做「外部 HTTPS → 内部 HTTP」转换[^c6-3]；
 > 3. **在 VPS 前置 Caddy/Nginx 终结 TLS**（本小节做法）：Caddy 对外持证书，frps 只保留 `vhostHTTPPort` 走明文 HTTP。
 >
-> 直接把 `vhostHTTPPort` 裸奔给公网 = 访客只能拿到明文 HTTP，没有证书、没有域名体验。
+> 不要向访客开放 `vhostHTTPPort` 直接访问：那会绕过本例的 Caddy TLS 入口。
 
 > [!tip] 大白话：TLS 终止的分工
 > 把 Caddy 想成大厦门口的**安检门卫**，frps 是里面的**前台**。门卫负责「验明正身、拆开加密包裹」（TLS 终止），前台只管按收件人名字把包裹送到对应房间。frp 这个前台**不会拆包裹**——如果你直接让它收 HTTPS 包裹，它只认「包裹本来就是拆好的」（源站已是 HTTPS），否则就要在源站侧加个能拆包裹的插件（https2http）。
@@ -210,13 +199,13 @@
 拆讲与提醒：
 
 - **Let's Encrypt 的通配证书强制走 DNS-01**，Caddy 需要你 DNS 商的凭据去写一条 TXT 记录，而不是开放 80 端口验证[^c6-5]；
-- Caddy 2.10+ 拿到通配证书后，会自动用它服务配置里的所有子域[^c6-5]；
+- Caddy 2.10+ 在自动管理通配证书时，可将该证书用于配置中匹配的子域[^c6-5]；
 - 这样 frpc 那边新增一条 `customDomains` 子域时，Caddy 配置不用动——前提是新增子域（或泛解析）也指向 VPS；
-- **测试/反复签发务必先切 LE staging**，否则可能被限流封禁最长一周（衔接第 5 章 5.4 的提醒）[^c6-5]。
+- **测试/反复签发务必先切 LE staging**，以免碰到生产端的签发限额（衔接第 5 章 5.4 的提醒）[^c6-5]。
 
 ## 6.4 Tailscale Funnel
 
-如果你**连域名都还没买**，或者只想给同事/自己快速看一个效果，Funnel 是三条路里最短的。它建立在 Tailscale 的 tailnet 之上：你的机器加入 tailnet 后，一行 `tailscale funnel 3000` 就把本机的 3000 端口暴露成一个**公网 HTTPS URL**，形如 `https://<主机名>.<你的tailnet>.ts.net`[^c6-2]。
+如果你**明确要给外部访客一个公网演示地址**，且接受 `ts.net` 名称，可以考虑 Funnel。仅给自己或团队使用时看 6.1 的私有路线，不要启用下方公网命令。它建立在 Tailscale 的 tailnet 之上：你的机器加入 tailnet 后，一行 `tailscale funnel 3000` 就把本机的 3000 端口暴露成一个**公网 HTTPS URL**，形如 `https://<主机名>.<你的tailnet>.ts.net`[^c6-2]。
 
 ```bash
 # 1) 安装并登录，让设备加入你的 tailnet
@@ -230,12 +219,11 @@
 tailscale funnel 3000
 # 输出形如：https://<主机名>.<tailnet>.ts.net  （C3）
 
-# 4) 查看当前 funnel 状态 / 关闭
-tailscale funnel
-tailscale funnel off
-```
-
-前置条件与边界（来自官方文档）：**MagicDNS + tailnet HTTPS 要先行开启**，Funnel 才能拿到 `ts.net` 的名字和证书[^c6-2]。
+# 4) 在另一终端查看状态；上面前台演示用 Ctrl+C 结束
+tailscale funnel status
+```
+
+前置条件与边界（来自官方文档）：**MagicDNS + tailnet HTTPS 要先行开启**，Funnel 才能拿到 `ts.net` 的名字和证书。若用后台选项运行，按官方 CLI 文档以相同选项停用对应入口，再通过 `status` 和一次外部访问核对已关闭。[^c6-2][^c6-9]
 
 > [!tip] 大白话：Funnel 发的是「临时工牌」
 > 把 Funnel 想成公司前台发的临时工牌：好用、五分钟就办好，但**工牌上印的是公司的地址（ts.net），不是你自己设计的门牌**。演示完、访客散了，工牌一收就恢复原状。
@@ -253,37 +241,29 @@
 
 ## 6.5 选型与边界提醒
 
-**怎么选。** 按三步决策，不用纠结：
-
-1. **没有域名、只想临时开个公网 URL**（给同事看 demo、自己在外网访问家里工具）→ **Tailscale Funnel**；
-2. **有域名，愿意把解析托管到 Cloudflare**，想要零入站 + 自带 CDN/WAF，不想养 VPS → **Cloudflare Tunnel**；
-3. **有域名也有 VPS**，想把 DNS、证书、服务控制面都留在自己手里、长期跑多个子域 → **frp + Caddy**。
-
-**三条边界提醒。**
-
-- **把「功能承诺」和「大陆现实」分开看。** Cloudflare Tunnel 官方承诺的是「出站-only 接入、无需公网 IP/入站端口、CDN/WAF/DDoS 自动生效」[^c6-1]；但这不等于「大陆访问快」，也不等于「免备案」。大陆访问质量是社区经验层面的事[^c6-6]，合规判定看的是**源站物理位置**，套隧道/套 CF 都改变不了这个判定——完整合规速查放第 7 章。**别因为用了 Tunnel 就默认「大陆快 + 免备案」。**
-- **frp 组合里，证书职责在 Caddy，不在 frps。** frps 只做明文 HTTP 的按 Host 路由；对外 HTTPS 由 Caddy 终结，或源站自已是 HTTPS，或用 `https2http` 插件[^c6-3][^c6-4]。测试证书签发先走 LE staging，防封禁[^c6-5]。
-- **Funnel 的域名、端口、带宽三个硬边界**决定了它只能是轻量/临时方案：不能绑自有域名、只有 443/8443/10000、带宽受限且官方未公开额度[^c6-2]。
-
-最后一条通用提醒：三条隧道本质上都是**把内网服务反向暴露到公网**，暴露面仍然在你映射出去的那个服务上。别因为「用了隧道」就觉得内网是安全的——内网服务该有的认证、补丁、最小暴露一样都别省；只映射你确实要给别人用的端口和服务。
+1. **验本地、再验外部。** 先确认应用在预期端口正常，再用外部网络访问实际域名。代理在线不等于应用在线。
+2. **验访问范围。** 给成员用的服务，不应在未授权会话里可用。公开演示也不要把管理、敏感数据或其它未计划的端口一起暴露。
+3. **验撤回。** 记录停用主机名、隧道或前置代理的方法，结束后在外部重新测试入口。自己维护 VPS 时，把不需要公网访问的中间端口挡在安全组和防火墙内。
+4. **合规单独核对。** 源站、实际节点和接入产品条件不互相替代；可达性和延迟也不能靠产品名字保证。见 [[网络与部署/域名完全上手/03_icp-filing|第 3 章]]。
 
 ## 本章小结与下一章预告
 
-- 没有公网 IP 的通用思路是**出站隧道**：内网设备主动连一个公网可达的中间方，访客只访问中间方；
-- **Cloudflare Tunnel**：`cloudflared` 出站-only 连 CF 边缘，零入站端口，域名须托管在 CF，CDN/WAF/DDoS 自动生效[^c6-1]；
-- **frp + Caddy**：frps 用 `vhostHTTPPort` 按 Host 头路由多个子域，Caddy 在前面做 TLS 终止；frp 本身不做 TLS 终止，暴露本地 HTTP 需要 Caddy 前置或 `https2http` 插件[^c6-3][^c6-4]；
-- **Tailscale Funnel**：一行命令得到公网 HTTPS URL，但只能绑 `ts.net`、只有 443/8443/10000、带宽受限[^c6-2]；
-- 选型看三个变量：**要不要自有域名、要不要自建 VPS、能否接受大陆访问/合规现实**。
-
-下一章把整本笔记收束成一条 0→1 上线路径，并把本章反复出现的「合规」问题一次讲透：源站到底放哪、什么情况必须备案、「域名被墙」和「IP 被封」怎么区分、上线前按什么清单自查。
+**只选一条适合当前访问范围的路线**：私有访问先看私有网络方案；自有域名公开、托管入口可选 Tunnel；自管 VPS 可用 frp + Caddy；公开演示且接受 `ts.net` 时才考虑 Funnel。做完应能验证“预期的人进得来，不该访问的人进不来，入口可以撤回”。
+
+下一步到 [[网络与部署/域名完全上手/07_compliance-checklist|第 7 章]] 把域名、证书、应用和权限逐项验收。
 
 [^c6-1]: Cloudflare Tunnel 官方文档（C2）：https://developers.cloudflare.com/tunnel/
 [^c6-2]: Tailscale Funnel 官方文档（C3）：https://tailscale.com/docs/features/tailscale-funnel
 [^c6-3]: frp 官方示例·自定义域名访问内网 Web（C4）：https://gofrp.org/zh-cn/docs/examples/vhost-http/
 [^c6-4]: 边缘设备上云：Frp+CF+Caddy 工程博客（C9）：https://blog.soulter.top/posts/edge-server-tunnel.html
 [^c6-5]: Caddy Automatic HTTPS 官方文档（C1）：https://caddyserver.com/docs/automatic-https
-[^c6-6]: V2EX 社区经验帖（C11）：https://global.v2ex.co/t/1208376 （大陆访问/合规体验，经验参考，非官方承诺）
-[^c6-7]: LINUX DO 社区经验帖（C12）：https://linux.do/t/topic/471983/6 （「被墙的是域名还是服务器 IP」，经验参考，非官方承诺）
+[^c6-8]: Cloudflare：创建本地管理的隧道 · https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/do-more-with-tunnels/local-management/create-local-tunnel/
+[^c6-9]: Tailscale：Funnel CLI 状态与停用 · https://tailscale.com/docs/reference/tailscale-cli/funnel
+
 ---
 
-[[05_https-reverse-proxy|← 第5章 HTTPS 反代实战]]  ·  [[域名完全上手|返回目录]]  ·  [[07_compliance-checklist|第7章 合规速查与串联 →]]
+[[网络与部署/域名完全上手/05_https-reverse-proxy|← 第5章 HTTPS 反代实战]]  ·  [[网络与部署/域名完全上手/域名完全上手|返回目录]]  ·  [[网络与部署/域名完全上手/07_compliance-checklist|第7章 合规速查与串联 →]]
+
+## 更新记录
+
+- 2026-12-24：按私用或公开、自有域名和 VPS 做选型，标清配置前置、认证以及撤回后复查

`````

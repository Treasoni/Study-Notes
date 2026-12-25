---
title: "第5章 把域名接上 HTTPS——Caddy 与 Nginx+certbot 反向代理实战"
tags:
  - 学习
  - 网络
  - HTTPS
  - 反向代理
created: 2026-09-04
updated: 2026-12-24
status: 草稿
source_project: domain-name-learning
---

> [!abstract] 本章导航
> [[网络与部署/域名完全上手/04_dns-hosting-security|← 第4章 解析托管与域名安全]]  ·  [[网络与部署/域名完全上手/域名完全上手|📖 返回目录]]  ·  [[网络与部署/域名完全上手/06_no-public-ip|第6章 无公网 IP 接入 →]]

# 第5章 把域名接上 HTTPS——Caddy 与 Nginx+certbot 反向代理实战

**已有 Nginx 就读 Certbot 路径；新建反代可从 Caddy 的最小配置开始，两套不用同时跑。** 像给商店装一个能识别门牌的前台：反向代理接收请求并转给里面的应用，HTTPS 证书则帮助访客确认自己访问的是对应的域名。先验里面的应用，再验外部入口、证书和续期。

## 5.1 场景判断：你的条件适合走哪条路

| 你现在的条件 | 建议读哪条 |
| --- | --- |
| 现有应用在本机已能访问，你准备新建公网入口 | 先看 5.2，再用 5.3 的 Caddy 示例 |
| 现有 Nginx 已运行，打算保留配置 | 先看 5.2，再选 5.5 中适合的 Certbot 方式，续期看 5.6 |
| 没有可直接访问的公网入口 | DNS-01 可能让你取得证书，但证书不会凭空创建可访问的入口；接入看 [[网络与部署/域名完全上手/06_no-public-ip\|第 6 章]] |

**开始前**：确认你能管理域名、应用已在预期端口响应、DNS 地址和计划中的入口一致。80 或 443 是否必须由外部访问，取决于选用的验证方式和提供服务的入口，不是所有签发方式的共同前提。[^c5-1]

## 5.2 HTTPS 与证书签发：ACME 三种「控域证明」

HTTPS = HTTP 跑在 TLS 加密通道上，服务器还要出示一张 CA 签发的证书，证明「我是 example.com」。Let's Encrypt（LE）是最常用的免费 CA，ACME 是它和客户端（Caddy/certbot）对话的自动签发协议。签发全程的难点不是加密算法，而是**域控制验证（challenge）**——CA 得先确认你确实控制这个域名。验证方式分三种，区别只在「CA 去哪里查证据」：[^c5-1]

- **HTTP-01（走 80 端口）**：CA 访问 `http://你的域名/.well-known/acme-challenge/<token>`，验证方读到对应挑战响应，用来证明你对该标识的控制权。前提是 80 公网可达。
- **TLS-ALPN（走 443 端口）**：同一思路，把验证放进 TLS 握手阶段完成，前提是 443 公网可达。
- **DNS-01（走 DNS，不开端口）**：你到 DNS 托管商给 `_acme-challenge.你的域名` 加一条指定 TXT 记录，CA 去公共 DNS 查询核对。它不需要任何入站端口，因此是**通配符证书唯一可行的验证方式**。

Caddy 把这些封装成「自动 HTTPS」：遇到公网域名自动向 LE/ZeroSSL 签证书、到期前自动续期、通常将 HTTP 重定向到 HTTPS；遇到 `localhost`、内网 IP 这类本地名，则用自建本地 CA，不去打扰公网 CA。[^c5-1]

> [!tip] 大白话：HTTP-01 = 往你家门口信箱投一封验证信
> 验房师要确认「这台服务器归你管」，就往 80 端口这扇「信箱」投一封信（token），谁能取出来回信，谁就控制这个域名对应的机器。所以**信箱（80 端口）必须能被外面投递到**，这就是「HTTP-01 要求 80 公网可达」的原因。

> [!tip] 大白话：DNS-01 = 在单位公告栏贴一张指定告示
> 验房师不进你办公室，只去「DNS 公告栏」看：你在托管商后台的 `_acme-challenge` 记录上贴了指定内容的 TXT 告示，他就认。因为公告栏管着整个域，**不用开任何服务器端口**——代价是你要能登录 DNS 托管商后台、或给它 API 凭据让程序替你贴。

## 5.3 Caddy 最小反向代理

**动手实践（可跳过）**。假设服务已跑在 `127.0.0.1:8080`（Docker 容器 `-p 127.0.0.1:8080:8080` 映射到本机同理）。先看完整的 Caddyfile，只有几行：

```caddyfile
# /etc/caddy/Caddyfile
example.com {
	reverse_proxy 127.0.0.1:8080
}
```

拆开讲：

- `example.com` 是**站点地址**，换成你自己的域名。Caddy 看到配置里出现域名，就会启动自动 HTTPS。
- `reverse_proxy 127.0.0.1:8080` 把收到的请求反代给本机 8080 端口——你已有的 Nginx/Docker 反代经验在这里直接平移。想再加一个服务，就再写一个站点块（换域名、换端口）。

先确认配置和后端端口，再按实际安装方式重载，例如已用 systemd 安装并运行的服务可用 `systemctl reload caddy`。在默认自动 HTTPS 的条件具备时，Caddy 管理证书与续期；应用仍需独立验证。

但自动 HTTPS 不是魔法。下列是官方文档给出的常规公网部署检查项：[^c5-1]

1. 域名的 A/AAAA 记录已指向本机（第 4 章用 `dig` 验证过的那步）；
2. 入口端口与所选验证方式匹配，Caddy 能绑定对应端口或收到转发；
3. 配置里确实写了域名，证书数据目录可写且能持久保存。

> [!warning] HTTP-01 要求 80 公网可达
> CA 是从公网访问你的 80 端口完成验证的。若 80 被运营商封锁、被防火墙挡掉，或已被别的进程占用，用 HTTP-01 时这一条验证路径会失败；其它验证方式另行核对。排错时在外部网络检查 HTTP 入口，并看 Caddy 日志。

## 5.4 通配符与 staging：两个进阶必知

**进阶（可跳过）**。先为一个具体名字跑通 HTTPS，真的要覆盖多个同级子域时再考虑通配符。

- `*.example.com` 覆盖 `app.example.com` 这一级，不覆盖 `example.com` 本身或 `a.b.example.com`。Let's Encrypt 的通配符使用 DNS-01；自动化时需要能更新负责挑战的 TXT 记录。Caddy 自 2.10 起可将**已经配置自动管理的通配证书**复用于相符子域；仅配置多个子域不等于它会自动去申请通配符。[^c5-1]
- 反复测试用 CA 的 staging（测试环境），避免消耗生产签发额度；测试证书不是正式上线证书。流程通过后切回生产，再看客户端实际拿到的证书。[^c5-1][^c5-2]

## 5.5 Nginx + certbot：三条签发路径

已有 Nginx 想继续用，就用 certbot。它把签发拆成两个角色：**authenticator** 负责证明控域，**installer** 负责把证书写进 Web 服务器配置。[^c5-2] 你系统对应的精确安装命令以 certbot.eff.org 指令页为准（选操作系统 + Nginx，它会生成步骤）。[^c5-3] 下面是三种最常用的签发方式：

**① `--nginx`：签发并自动装入 Nginx**

```bash
sudo certbot --nginx -d example.com
```

自动完成「验证 → 签证书 → 改 Nginx 配置 → reload」，会改动现有 Nginx 配置。先备份和检查配置，不把工具的回滚能力当成唯一备份。适合 Nginx 配置本来就由 certbot 托管的情况。[^c5-2]

**② `certonly --webroot`：使用现有站点验证，只签证书**

```bash
sudo certbot certonly --webroot -w /var/www/html -d example.com
```

`-w` 指向现有站点根目录，certbot 在它下面放 HTTP-01 验证文件，Nginx 照常服务即可完成验证。只产出证书文件，不碰 Nginx 配置，适合你想手动管理配置的情况。[^c5-2]

**③ `--standalone`：certbot 自己当临时服务器**

```bash
sudo certbot certonly --standalone -d example.com
```

certbot 临时起一个服务响应 HTTP-01，因此要求 **80 端口空闲且由它独占**。Nginx/Caddy 正听着 80 时不能用这条，需要先停掉它们，或改用 webroot 方式。[^c5-2]

证书统一落在 `/etc/letsencrypt/live/<证书名>/`：`fullchain.pem`（证书链）+ `privkey.pem`（私钥）。只给负责读证书的进程必要权限；不要为解决权限报错公开私钥。[^c5-2]

## 5.6 续期机制：让证书自己续

LE 证书寿命短，设计上就要求「频繁、自动、无人值守地续期」。certbot 的续期命令是幂等的，可以放心反复跑：

```bash
# 只续「临期」证书；本次真的续了才重载 Nginx
sudo certbot renew --deploy-hook "nginx -s reload"
```

拆开讲：

- **`certbot renew` 在符合续期条件时尝试更新**。没有证书应续期时也可能成功退出；应检查实际安装方式的自动任务、续期日志与验证链路。[^c5-2]
- **判断「真续期」看 `--deploy-hook`**：`renew` 默认只替换证书文件，**不会自动重载 Web 服务器**。`--deploy-hook` 里的命令只在「本次确实续了证」之后才执行——把重载（`nginx -s reload` / `systemctl reload nginx`）放进去，既让新证书生效，也给你一个「到底续没续」的明确信号。[^c5-2]

两个容易踩的续期坑：

> [!warning] 纯手动、无认证钩子的验证不能无人值守续期
> `certbot certonly --manual` 每次验证都要你手动交互（贴文件/TXT），续期自然无法无人值守。它只适合一次性试验；长期站点选与验证方式相符、能自动完成的方案。[^c5-2]

> [!warning] DNS-01 需要可以重复的验证方式
> 支持的 DNS 插件可自动处理 TXT；使用 `--manual` 时也可按官方方式接入自动化认证钩子。仅手动贴 TXT、没有钩子，不会自动续期。[^c5-2]

## 本章小结

- **应用**：先从部署机器验证后端能响应。
- **入口**：再从外部用实际域名访问，分别看 DNS、HTTP/HTTPS 及证书名称，不拿 IP 直连代替。
- **续期**：记录负责续期的是谁、如何测试、续期成功后谁重载服务；自动化成功退出不等于本次确实更新了证书。

如果你无法直接开放公网入口，继续看第 6 章的接入选择。配置是讲解用示例，未在你的系统、证书账户或反代上执行。

[^c5-1]: Caddy — Automatic HTTPS（官方文档）：https://caddyserver.com/docs/automatic-https
[^c5-2]: Certbot User Guide（官方文档）：https://eff-certbot.readthedocs.io/en/stable/using.html
[^c5-3]: certbot.eff.org 指令页（官方）：https://certbot.eff.org/instructions
---

[[网络与部署/域名完全上手/04_dns-hosting-security|← 第4章 解析托管与域名安全]]  ·  [[网络与部署/域名完全上手/域名完全上手|返回目录]]  ·  [[网络与部署/域名完全上手/06_no-public-ip|第6章 无公网 IP 接入 →]]

## 更新记录

- 2026-12-24：先将 Caddy 与 Nginx 分成两个阅读入口，再补证书申请、访问和续期的独立验收

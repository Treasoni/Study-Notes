---
title: "DNS 查询与排障"
tags:
  - 学习
  - 网络
  - DNS
created: 2026-12-24
updated: 2026-12-24
status: 草稿
source_project: domain-name-learning-restructure
---

# DNS 查询与排障

[[workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft|域名完全上手]] · 重组稿

**域名查到什么，要看你问了哪个 DNS 服务器。** 把它想成查订单：仓库有原始记录，客服可能先翻手边的缓存。下面先补足实战需要的术语，再用 1.6 的 `dig` 判断是记录没改对，还是递归解析器仍返回旧值。

已经读过 [[网络与部署/域名概念入门/域名概念入门|《域名概念入门》]]？可从 1.4 看 TTL，或者直接跳到 1.6 做只读查询。只读查询不会修改域名。

## 1.1 域名是什么与层级

域名像从右往左读的地址：`.`（根）→ `.com` → `example.com` → `www.example.com`。完整名字常写成 `www.example.com.`，最后那个点表示根。**区域顶点（apex）**指某个 DNS 管理区域的顶端，本例是 `example.com`；已经独立委派的子域也可以是另一片区域的顶点。读懂层级的用处是：当 `www` 查错时，先确认究竟哪个区域负责这个名字。[^c1-7]

## 1.2 DNS 是什么

DNS 是按名字查记录的分布式系统。**权威服务器**负责自己管理范围内的记录；**递归解析器**替设备查，并可复用已经记下的结果。公网和内网也可能给同一个名字不同答案，排障时记下你查了哪个名字、哪种记录、哪台服务器。常规 DNS 查询可以使用 UDP 或 TCP，通常使用 53 端口；加密 DNS 与验证记录真实性的 DNSSEC 是不同机制。[^c1-4][^c1-7]

## 1.3 一次未缓存的解析：四类服务器与典型八步

用一个简化示例区分角色：设备将 `www.example.com` 交给递归解析器；解析器没有可复用信息时，向根问 `.com` 的去向，再向 `.com` 问 `example.com` 的权威，最后向权威请求 A 记录。根和顶级域在此例中负责**指路**；权威给出自己区域的记录，解析器再向设备交回结果。[^c1-7]

「典型八步」只是把发问和回答分别计数。真实查询可能少问（缓存已命中或已有委派信息），也可能多问（例如遇到别名）。`dig +trace` 是工具自己按转介走一遍，不能当作浏览器那次查询的内部记录。[^c1-8]

### 未缓存 vs 缓存命中：同一机制的两个状态

| 解析器手头有什么 | 接下来可能怎么做 |
| --- | --- |
| 同名、同类型的有效答案 | 直接返回缓存 |
| 只记得该找哪家权威 | 直接问权威，不必从根开始 |
| 没有可用信息 | 从上层开始按转介询问；遇到别名还要继续查 |

## 1.4 TTL、各级缓存与「DNS 传播」真相

TTL 像答复上的保质期。要分清：**权威已发出新值**，与**你使用的递归器已拿到新值**，不是同一个时刻。

### TTL：这条记录能在缓存里活多久

TTL 以秒计，表示记录通常最多能被缓存多久。向支持递减 TTL 的递归器连续查询时，第二列常能看到剩余时间；两次结果的变化是排查线索，不是每层缓存状态的完整证据。切换前降低 TTL，只有在权威已发布低值、并等旧 TTL 走完之后，才有助于缩短旧结果停留时间。[^c1-7]

### 「DNS 传播」不是传播，是各缓存各自过期

假设 09:55 某解析器拿到旧值，TTL 是 1800 秒。即使 10:00 权威开始返回新地址，正常情况下旧值仍可能被复用到 10:25。另一方面，若**权威自己还在返回旧值**，就不能只等缓存：先查记录是否保存、问的是不是当前承担委派的权威、问的名字和记录类型是否正确。不要按统一的“全球几小时生效”倒计时。[^c1-5][^c1-7]

## 1.5 记录类型速查表与两个经典坑

域名真正「干活」靠的是挂在它名下的各种**DNS 记录**。下表是入门最常用的十种[^c1-1][^c1-4]：

| 记录类型 | 作用（一句话） | 常见用途 |
|---|---|---|
| **A** | 单条记录给出一个 **IPv4** 地址 | 网站服务器、API 指向 |
| **AAAA** | 单条记录给出一个 **IPv6** 地址 | 同上，IPv6 环境 |
| **CNAME** | 声明这个域名是另一个域名的别名（不等于网页跳转） | `www` 指向主域、指向 CDN 厂商域名 |
| **MX** | 指定该域名的**邮件接收服务器** | 收信路由（常配多个，带优先级） |
| **TXT** | 任意文本，机器可读 | SPF 反垃圾、域名所有权/SSL 验证 |
| **NS** | 声明该域由哪些**权威域名服务器**托管 | 决定「谁说了算」，切解析托管时改它 |
| **SOA** | 该域管理信息的「起始授权记录」 | 记录主权威服务器、刷新策略等 |
| **SRV** | 定位「某服务跑在哪台机器 + 哪个端口」 | 游戏/聊天/办公类服务发现 |
| **PTR** | 反向查询：IP → 域名 | 反垃圾邮件、日志溯源（与 A 相反方向） |
| **CAA** | 声明**允许哪些 CA 机构**为该域签发证书 | HTTPS 证书策略，可被子域继承 |

> [!note] 细节：TXT 的长度上限
> TXT 记录在协议层单条字符串上限为 255 字节，需要更长时可**拼接多条字符串**。部分服务商控制台把单条 TXT 的录入上限设成 512 字符，这是「产品录入上限」而非协议限制——两者语境不同，别混为一谈[^c1-4]。这条在以后做证书 DNS-01 验证、SPF 时可能踩到。

### 坑一：CNAME 不能用于根域（apex）

先理解 CNAME 的本质：A 记录直接给你 IP，而 **CNAME 不提供 IP**，它只说「我是某某的别名，你去问那个名字」。因此一条 CNAME 记录的生效，依赖它指向的那个名字最终解析出 IP[^c1-1]。

麻烦在于：DNS 规则规定 **CNAME 不能与其它记录共存**——一旦某名字是 CNAME，它就只能是「别名」，不能再有 A/AAAA/MX/TXT 等其它记录。而**根域（apex，裸主域，如 `example.com`）天然必须存在 NS、SOA 等记录**，所以根域上放不了 CNAME[^c1-1][^c1-4]。

> [!tip] 大白话：CNAME 是店门口贴的「搬家纸条」
> 把 CNAME 想成店门口贴的一张纸条：「本店已搬到隔壁 xxx」——它不告诉你具体门牌号，只告诉你**去哪家再问**。问题是这张纸条只能贴在「租来的店面」上，而根域（`example.com` 本身）是「整栋楼的物业处」，物业处必须挂着各种正式招牌（NS/SOA），没地方再贴搬家纸条。所以想让根域也享受「别名转发」的效果，得用服务商提供的 **ALIAS / ANAME** 这类特殊记录：它们在权威侧帮你把目标「摊平」成 A/AAAA 再返回，根域因此能用[^c1-1][^c1-4]。

### 坑二：主机记录 `@` 与泛解析 `*`

在解析服务商的控制台里加记录时，会让你填「主机记录」（也叫主机名）。几个特殊写法要知道[^c1-4]：

- **`@` = 主域本身**。比如在 `example.com` 的解析里，主机记录填 `@`，就是给 `example.com` 这个裸域配记录（通常配 A/AAAA 指到服务器，或用 ALIAS 指向 CDN）。
- **`www` = 子域 `www.example.com`**，其它子域同理，填什么就是什么子域。
- **`*` = 泛解析（wildcard）**：可为某些没有对应名字的查询合成答案；并不匹配主域或覆盖显式名字。例如填一条 `*` 的 A 记录，那么 `foo.example.com`、`anything.example.com` 都会得到同一个答案。

泛解析看起来省事——一条记录可以给一些未明确配置的名字提供默认答案，但**别拿它当兜底**。原因是它把「没配置的子域」也变成了「有答案」，这会带来一串麻烦：你想排查某个子域怎么解析到错误 IP 时，它把「漏配」掩盖了；部分原本返回「查无此域（NXDOMAIN）」的名字也可能获答，而不少安全/校验机制恰恰依赖 NXDOMAIN 来判断「这个子域不该存在」[^c1-4]。

> [!warning] 易错点：`@` 与 `*` 别写错
> 给主域加记录却把主机记录留空或填错成 `www`，会导致「裸域打不开、www 能开」；反过来把本意是「只给主域」的记录填成 `*`，则会给原本没配置的一部分名字答复，却不会为主域本身提供记录。加记录前先在心里念一遍：「我这行是给谁配的——`@` 主域、`www`、还是泛解析 `*`？」这是 DNS 控制台里最常见的低级事故来源。

## 1.6 用 dig 看一次真实解析

**动手实践（只读，可跳过）**。`dig` 是 Linux/macOS 上自带的 DNS 查询工具（没有的话可用 `apt install dnsutils` / `brew install bind` 安装；Windows 用 `nslookup`，命令见本节末尾）。它的好处是把一次 DNS 查询的来龙去脉**开箱给你看**[^c1-6]。

下面命令都可直接执行：

```bash
# 默认查 A 记录（IPv4）
dig example.com

# 只看答案，仅展示简短结果；排障时保留完整输出
dig example.com +short

# 查指定记录类型
dig example.com MX
dig example.com NS

# 指定用某个递归解析器（绕过本机/ISP 默认设置）
dig @1.1.1.1 example.com

# 从根开始走完整条「根 → TLD → 权威」委托链
dig +trace example.com
```

`dig example.com` 的输出类似下面（**数值为示意**，用文档保留网段 `192.0.2.1` 代替真实 IP；实际查询会得到真实地址）：

```text
; <<>> DiG 9.10.6 <<>> example.com
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 12345
;; flags: qr rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1

;; ANSWER SECTION:
example.com.		3600	IN	A	192.0.2.1

;; Query time: 23 msec
```

重点看两处：

- **`status: NOERROR`** 是本次查询的结果码（RCODE），含义见下表[^c1-6]：

| RCODE | 含义 |
|---|---|
| `NOERROR` | 查询没有报错；可能有答案，也可能没有该类型记录 |
| `NXDOMAIN` | 该查询名不存在；名字存在但记录类型缺失时，不是同一回事 |
| `SERVFAIL` | 服务器未能完成本次查询；故障或 DNSSEC 验证失败等均有可能 |
| `REFUSED` | 服务器**拒绝**服务（例如该递归器不允许你的递归请求） |

- **`ANSWER SECTION`** 是真正的答案：`example.com.` 这条 A 记录，`3600` 是它的 TTL（秒），`192.0.2.1` 是对应的 IP。

`dig +trace example.com` 会一口气展示委托链的每一跳：根服务器怎么把 `.com` 指给 TLD，`.com` 怎么把 `example.com` 指给它的权威服务器，最后权威返回 A 记录。输出较长，展示的是这次工具看到的委派路径，不等于递归解析器处理原查询的全过程（示意骨架）[^c1-6]：

```text
; <<>> DiG 9.10.6 <<>> +trace example.com
.			518400	IN	NS	a.root-servers.net.       ← 根
com.			172800	IN	NS	a.gtld-servers.net.      ← .com TLD
example.com.		172800	IN	NS	a.iana-servers.net.      ← 权威
example.com.		3600	IN	A	192.0.2.1                 ← 最终答案
```

### 改了解析为什么还没生效？用 dig 三步定位

以你有权管理的名字为对象，下例仅示意。每次都查同一个名字、同一记录类型；先看 `status`、`ANSWER`，再记下响应服务器。

```bash
# 1. 两个递归视角：记录各自的答复，不假设公共递归器一定更新
dig www.example.com A
dig @1.1.1.1 www.example.com A

# 2. 追踪当前委派：看父区实际指向哪组 NS
dig +trace www.example.com A

# 3. 此 NS 仅示意，替换成上一步所见的权威；多台权威时分别核对
dig @ns1.example.net www.example.com A +norecurse
```

| 看到什么 | 下一步 |
| --- | --- |
| 权威都返回新值，递归器仍有旧答案 | 先看旧 TTL，确认是否为缓存或不同解析视图；不要因为一边旧就反复改同一条记录 |
| 当前委派仍指旧 NS | 查注册商提交状态、父区转介和是否仍有旧委派缓存；第 4 章有切换检查清单 |
| 当前权威仍返回旧值，或几台权威不同 | 检查控制台、记录名、类型与权威同步；不要只等终端缓存 |
| DNS 值正确，网页仍打不开 | 到第 5 或第 7 章从连接、证书、应用继续查 |

Windows 上可用 `nslookup -type=A www.example.com` 查看默认答案或追加目标 DNS 服务器；查看完整委派链仍用支持相应能力的工具。[^c1-6][^c1-8]

## 1.7 IDN / 中文域名简介

最后浅看一类特殊的域名。使用国际化域名时，应用会把需要转换的标签表示为可用于 DNS 查询的 ASCII 形式。**国际化域名（IDN）** 的目标，就是让用户能用本地文字（如中文）注册和访问域名。做法是：浏览器和注册系统在背后自动把本地文字转成一种以 `xn--` 开头的 ASCII 编码，称为 **A-label / Punycode**——真正在 DNS 里传输和存储的，仍是 ASCII[^c1-3]。也就是说，你看到的是「中文.中国」，DNS 世界里它长成 `xn--…` 的样子。

IDN 不是小打小闹：截至 2021 年，已有 37 种语言、23 种文字、154 个 IDN 顶级域被纳入根区；IDN 注册量约 830 万个，其中 77% 落在国家/地区顶级域（ccTLD）之下[^c1-3]。

但 IDN 的现实障碍不在技术编码，而在**「通用接受（Universal Acceptance, UA）」**：软件、邮箱系统、表单校验等必须能正确处理非 ASCII 的域名和邮箱地址，否则就会出现「域名能注册、却在很多地方用不起来」的尴尬[^c1-3]。

> [!note] 开放问题
> Punycode 的具体编码规则，以及利用形近字（如拉丁字母与西里尔字母同形）的**同形攻击**风险，超出了本章范围，本笔记不做展开——若你以后要正经用中文域名，建议另行补一篇技术源，把「显示层长得像、底层编码完全不同」的安全含义搞清。

## 本章小结

- **查谁**：权威负责记录，递归替你查并缓存；委派告诉查询该去哪家。
- **看哪列**：状态码、记录名称 / 类型 / 值、TTL 和回答服务器。没有某类记录不等于名字不存在。
- **先怎么查**：查默认递归答复，再确认委派并直问当前权威。DNS 正确后，按服务连接和 HTTPS 继续排查。

要改记录或迁移 NS，接着看 [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/DNS 托管、委派与域名安全|DNS 托管、委派与域名安全]]；DNS 正常却打不开网页，去 [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/域名上线检查清单|域名上线检查清单]] 核对连接和证书。

---

[^c1-1]: A1 · DNS records（Cloudflare Learning）· https://www.cloudflare.com/learning/dns/dns-records/
[^c1-2]: A2 · What is DNS?（Cloudflare Learning）· https://www.cloudflare.com/learning/dns/what-is-dns/
[^c1-3]: A3 · Enabling IDNs（ICANN Blog，2021-06）· https://www.icann.org/en/blogs/details/hello-world-enabling-internationalized-domain-names-idns-16-6-2021-en
[^c1-4]: A4 · DNS 基本概念（阿里云云解析）· https://help.aliyun.com/zh/dns/basic-concepts-dns2-0
[^c1-5]: A5 · 什么是 DNS 传播？（IBM Think）· https://www.ibm.com/cn-zh/think/topics/dns-propagation
[^c1-6]: A6 · DNS 排障工具 dig/nslookup/host（Red Hat）· https://www.redhat.com/en/blog/DNS-name-resolution-troubleshooting-tools
---

[[workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft|域名完全上手]]  ·  [[workspace/domain-name-learning-restructure/consolidation/4f8dee842097e84e/merge_draft|域名选购与注册]]
[^c1-7]: IETF RFC 9499 · https://www.rfc-editor.org/rfc/rfc9499.html
[^c1-8]: ISC BIND 9：dig 手册 · https://bind9.readthedocs.io/en/stable/manpages.html#dig-dns-lookup-utility

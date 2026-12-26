---
title: CDN 站点入门：它是什么、一次请求怎么走、有什么用
tags:
  - 学习
  - 网络
  - CDN
  - 部署
created: 2026-12-26
updated: 2026-12-26
status: 已定稿
source_project: cdn-site-basics
---

# CDN 站点入门：它是什么、一次请求怎么走、有什么用

> [!summary] 一句话看懂
> CDN 是一张铺在各地、替网站就近发货的服务器网络。接入 CDN 后，网站本身没变，变的是用户的请求会先经过离他更近的边缘节点。
>
> **适合谁**：CDN 零基础、已经了解域名和 DNS 基本概念的读者。

## 目录

- [[#第一章：CDN 站点到底是什么]]
  - [[#1.1 正式定义：一张离用户更近的服务器网络]]
  - [[#1.2 「CDN 站点」这个词从哪来]]
  - [[#1.3 它不是虚拟主机]]
- [[#第二章：一次请求怎么走]]
  - [[#2.1 接入的第一步：改 DNS]]
  - [[#2.2 一条请求的五步旅程]]
  - [[#2.3 命中与未命中：一张对照表]]
  - [[#2.4 缓存什么时候过期，怎么清]]
  - [[#2.5 怎么找到「最近」的节点]]
- [[#第三章：CDN 有什么用]]
  - [[#3.1 更快打开页面]]
  - [[#3.2 替源站挡请求：省带宽、降负载]]
  - [[#3.3 可用性与冗余]]
  - [[#3.4 安全与隐藏源站]]
  - [[#3.5 用与不用：一张对照表]]
- [[#第四章：什么时候值得用，什么时候不必用]]
  - [[#4.1 先破除五个误解]]
  - [[#4.2 三个真实代价]]
  - [[#4.3 我的小站要不要上 CDN：五个判断问题]]
  - [[#4.4 合规提醒：备案不是可选项]]
  - [[#4.5 延伸阅读]]

## 第一章：CDN 站点到底是什么

CDN（Content Delivery Network，内容分发网络）是一张铺在各地、替网站「就近发货」的服务器网络。「CDN 站点」不是一种新网站，而是「已经接入 CDN 的网站」的俗称；它由源站、边缘节点和接入配置三件事组成。

> [!tip] 大白话
> 把 CDN 想成全国连锁前置仓：总仓（**源站**）存着全部原始货物，城市分仓（**边缘节点**）提前放常要的货。用户下单时，从最近的分仓发货；分仓没有的货，才向总仓调拨。分仓只负责备货和发货，不生产货物——源站仍是内容的唯一出处。

### 1.1 正式定义：一张离用户更近的服务器网络

CDN 是一组分布在不同地理位置的服务器，保存内容副本，让请求由离用户最近的服务器响应[^c1-s1][^c1-s2]。分发的对象是网页加载要用的 HTML、JavaScript、CSS、图片和视频[^c1-s1]；AWS 的说法是 CloudFront 通过遍布全球的边缘节点（edge locations）分发内容，请求会被路由到延迟最低的节点[^c1-s3]；Cloudflare 则把核心目标总结为：把内容缓存到离最终用户尽可能近的位置，降低延迟、提升性能[^c1-s6]。

先记住三个角色：

| 术语 | 大白话 | 在系统里的角色 |
|---|---|---|
| 源站（origin） | 原始内容所在的服务器 | 内容的唯一出处，如云服务器、对象存储或虚拟主机[^c1-s3][^c1-s9] |
| 边缘节点（edge / POP） | 离用户近、存缓存副本的机房 | 命中缓存时直接响应用户[^c1-s3][^c1-s4] |
| DNS | 把域名翻译成地址的「电话簿」 | 决定请求先到哪个节点[^c1-s4][^c1-s9] |

### 1.2 「CDN 站点」这个词从哪来

「CDN 站点」不是跨厂商的标准术语，而是接入后的习惯叫法：

- **Cloudflare** 叫「站点（site / domain）」：添加域名后，Cloudflare 成为该域名的 DNS 提供商，流量经过时充当反向代理，提供缓存与 DDoS 防护[^c1-s7]。
- **腾讯云 CDN** 叫「加速域名」：接入 CDN、供终端用户实际访问的域名；添加后还要配置 CNAME，把请求指向 CDN 调度体系[^c1-s9][^c1-s10]。
- **通用做法**：向 CDN 服务商注册，把域名 CNAME 指向服务商；DNS 改动生效后，访问流量就会经过 CDN[^c1-s5]。

所以「CDN 站点」= **域名 + 源站 + CDN 接入**。域名和网站还是你的，只是用户与源站之间多了一层 CDN。

举个具体例子：假设你的博客在 `blog.example.com`，源站是一台云服务器。接入 CDN 后，读者访问 `https://blog.example.com/logo.png` 时，先到 CDN 的边缘节点；如果这个节点已经缓存了 `logo.png`，就直接把副本返回给读者；没有缓存时，才回到你的云服务器取一次。域名和源站都没变，变的是中间多了一层负责缓存和转发的网络。

### 1.3 它不是虚拟主机

最容易混淆的是：**CDN 不托管内容，也不能替代虚拟主机**。Cloudflare 明确写道，CDN 不 host content，只在网络边缘缓存内容来提升性能[^c1-s1]。Web 主机保存原始文件，CDN 只是让这些文件离访问者更近[^c1-s1]。

换句话说，CDN 是「源站前面的货架和配送站」，不是源站的替代品：源站停了或内容没发布，CDN 不会凭空变出页面。

想补域名和 DNS 基础，可先读 [[网络与部署/域名概念入门/域名概念入门|域名概念入门]]。

[^c1-s1]: Cloudflare 学习中心：[什么是 CDN](https://www.cloudflare-cn.com/learning/cdn/what-is-a-cdn/)，检索 2026-12-26。
[^c1-s2]: MDN：[CDN - Glossary](https://developer.mozilla.org/en-US/docs/Glossary/CDN)，检索 2026-12-26。
[^c1-s3]: AWS 文档：[What is Amazon CloudFront?](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)，检索 2026-12-26。
[^c1-s4]: AWS 文档：[How CloudFront delivers content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)，检索 2026-12-26。
[^c1-s5]: web.dev：[Content delivery networks (CDNs)](https://web.dev/articles/content-delivery-networks)，检索 2026-12-26。
[^c1-s6]: Cloudflare：[CDN Reference Architecture](https://developers.cloudflare.com/reference-architecture/architectures/cdn/)，检索 2026-12-26。
[^c1-s7]: Cloudflare：[Onboard a domain](https://developers.cloudflare.com/fundamentals/manage-domains/add-site/)，检索 2026-12-26。
[^c1-s9]: 腾讯云 CDN 文档：[CDN 新手指引](https://cloud.tencent.com/document/product/228/43827)，检索 2026-12-26。
[^c1-s10]: 腾讯云 CDN 文档：[接入域名](https://cloud.tencent.com/document/product/228/5734)，检索 2026-12-26。



> 第一章把「谁在干活」讲清了：源站、边缘节点和 DNS。下一章沿着一条真实请求，看看这三者怎么接力。



## 第二章：一次请求怎么走

把网站接入 CDN，最先变的不是源站，而是 DNS：域名不再直接指向源站，而是交给 CDN 调度。访问时走的是「用户 → DNS → 就近边缘节点 → 命中直接返回 / 未命中回源 → 源站」这条路。

### 2.1 接入的第一步：改 DNS

- **Cloudflare**：添加站点后，到注册商处把域名的 NS（权威域名服务器）改为 Cloudflare 分配的地址；Cloudflare 成为该域名的权威 DNS，开启代理（橙色云 / Proxied）时流量经过 Cloudflare 网络[^c2-s7]。
- **腾讯云 CDN**：添加「加速域名」后，到 DNS 解析处配置一条 **CNAME**，指向 CDN 分配的 CNAME 域名[^c2-s9][^c2-s10]。CNAME 不能直接当业务访问地址[^c2-s9]；文档示例后缀是 `.cdn.dnsv1.com.cn` 或 `.dsa.dnsv1.com.cn`，实际以控制台为准[^c2-s9]。

DNS 里的典型变化（记录值为示意）：

| 主机记录 | 类型 | 记录值 | 含义 |
|---|---|---|---|
| `www.example.com` | CNAME | `<CDN 分配的 CNAME 域名>` | 访问该域名的请求进入 CDN 调度体系 |

改完后，`www.example.com` 解析到的不再是你的源站 IP，而是 CDN 的边缘节点；用户不再直接连源站[^c2-s7][^c2-s9]。

### 2.2 一条请求的五步旅程

AWS 官方描述为五步[^c2-s4]，腾讯云文档也是同一套路[^c2-s9]：

1. 用户请求一个对象，例如一张图片或一个 HTML 文件。
2. DNS 把请求路由到最能服务它的边缘节点（POP，Point of Presence），通常是延迟最近的那个[^c2-s4]。
3. 节点查缓存：**命中就直接返回**，不联系源站[^c2-s4]。
4. **未命中**：节点按配置把请求转发给源站；腾讯云把这一步叫「回源」，实际访问由回源 HOST 决定[^c2-s4][^c2-s9]。
5. 源站把对象送回节点；从第一个字节到达开始，节点一边向用户转发，一边写入缓存[^c2-s4]。

```text
用户
  │ ① DNS 解析：域名 → CDN 调度 → 就近边缘节点
  ▼
边缘节点 ──③ 缓存命中────────────────▶ 用户
  │
  └─④ 未命中，回源──▶ 源站 ──⑤ 返回并写入缓存──▶ 用户
```

### 2.3 命中与未命中：一张对照表

| 情形 | 谁响应 | 是否联系源站 | 结果 |
|---|---|---|---|
| 缓存命中 | 边缘节点用缓存副本响应 | 否 | 快；源站不消耗这次带宽 |
| 缓存未命中 | 节点回源取回后再响应 | 是 | 多一次回源往返；源站消耗一次请求 |
| 动态内容 / 不可缓存请求 | 节点转发给源站 | 是（每次） | 取决于源站；CDN 仍可优化中间链路 |

动态内容也能短暂缓存：web.dev 举例可缓存 5 秒左右，在高峰时减轻源站压力；静态资源适合较长 TTL（缓存有效期），如 6 个月或 1 年[^c2-s5]。

### 2.4 缓存什么时候过期，怎么清

- **TTL（Time To Live，缓存有效期）**：例如 CloudFront 默认在边缘节点保留 24 小时，可设为 0 秒，无最大上限[^c2-s3]。
- **驱逐（eviction）**：缓存快满时移除部分资源，不必等过期[^c2-s5]。
- **主动清除（purge / invalidation）**：主动删除某个缓存资源，让它下次重新回源[^c2-s4][^c2-s5]。
- **分层缓存（tiered caching）**：部分 CDN 在边缘与源站之间有更大的区域级缓存；边缘未命中先去那里，仍没有才回源[^c2-s4][^c2-s5]。

### 2.5 怎么找到「最近」的节点

| 维度 | DNS 单播路由 | Anycast 路由 |
|---|---|---|
| 怎么算「近」 | 看客户端 DNS 解析器的位置，而非客户端 IP | 由 BGP 把流量送到最近且有容量的数据中心 |
| 节点关系 | 每个节点有独立 IP | 多个节点宣告同一个 IP |
| 故障切换 | 通常要重新建立会话 | 请求自动转到附近其他节点 |

结论：**你不需要自己挑节点，CDN 会在 DNS 解析或网络路由层面把用户带到较近的那台**[^c2-s4][^c2-s6]。

[^c2-s3]: AWS 文档：[What is Amazon CloudFront?](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)，检索 2026-12-26。
[^c2-s4]: AWS 文档：[How CloudFront delivers content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)，检索 2026-12-26。
[^c2-s5]: web.dev：[Content delivery networks (CDNs)](https://web.dev/articles/content-delivery-networks)，检索 2026-12-26。
[^c2-s6]: Cloudflare：[CDN Reference Architecture](https://developers.cloudflare.com/reference-architecture/architectures/cdn/)，检索 2026-12-26。
[^c2-s7]: Cloudflare：[Onboard a domain](https://developers.cloudflare.com/fundamentals/manage-domains/add-site/)，检索 2026-12-26。
[^c2-s9]: 腾讯云 CDN 文档：[CDN 新手指引](https://cloud.tencent.com/document/product/228/43827)，检索 2026-12-26。
[^c2-s10]: 腾讯云 CDN 文档：[接入域名](https://cloud.tencent.com/document/product/228/5734)，检索 2026-12-26。



> 请求的路径清楚了，CDN 的价值也就有了解释的基础。下一章逐条看它到底「有什么用」。



## 第三章：CDN 有什么用

CDN 的价值不只是「快」：它把内容放到用户附近，替源站挡掉重复请求，还能在节点故障时兜底、在源站前加一层安全。每条用处都对应一个具体机制。

### 3.1 更快打开页面

- **物理距离更近**：用户连到就近节点，请求不必每次都跨越大半个网络到源站，往返时延更低[^c3-s1][^c3-s3]。
- **连接成本更低**：客户端到近处 CDN 节点建立连接，余下到源站的传输走 CDN 网络，且 CDN 往往与源站保持长连接；web.dev 指出，即使内容不可缓存，这通常也比用户直连源站更快[^c3-s5]。
- **附带优化**：连接复用、压缩与 TLS 优化等[^c3-s1][^c3-s6]。

### 3.2 替源站挡请求：省带宽、降负载

缓存命中的请求由节点直接响应，源站不被联系；只有未命中或动态请求才回源[^c3-s4]。因此：

- **省源站带宽**：重复下载的图片、脚本、样式不再占用源站出口[^c3-s1][^c3-s6]。
- **降源站压力**：源站只需处理真正需要处理的请求，面对突发流量更从容[^c3-s5][^c3-s6]。

web.dev 建议多数站点以 **90% 缓存命中率（CHR）** 为目标[^c3-s5]：粗略理解为 10 个请求里 9 个由节点直接响应，源站只看到 1 个。这不是硬指标，但能建立数量级直觉。

### 3.3 可用性与冗余

CDN 在多个节点保存内容副本；某个服务器或数据中心故障时，请求可被送到其他可用节点[^c3-s1][^c3-s3]。Anycast 下节点故障时流量会自动转到附近其他节点[^c3-s6]。常见说法是 CDN 能吸收流量尖峰、扛住单点故障[^c3-s1]。

边界也要说清：**CDN 不是源站的备份**。命中缓存的请求还能响应，但未命中、动态内容仍要回源；源站挂了，这些请求依然失败[^c3-s4]。

### 3.4 安全与隐藏源站

CDN 通常以**反向代理**身份站在源站前面：用户先连 CDN，再由 CDN 转发给源站[^c3-s6]。因此：

- 用户看到的是 CDN 节点地址，源站真实 IP 不直接暴露[^c3-s6]；
- CDN 厂商可在边缘提供 DDoS 缓解、证书管理、WAF 等能力，在请求到达源站前先挡一层[^c3-s1][^c3-s6]。

「隐藏源站」是附带效果，不是绝对保证（源站 IP 可能从其他渠道泄露）[^c3-s6]；但对个人站点来说，多一层遮挡本身就有价值。

把四个用处串成一条具体路径：一位读者打开你放在美国的图片站，请求先到离他近的边缘节点（就近加速）；图片命中缓存，源站不必被每次访问打扰（省带宽、降负载）；如果这台节点出故障，请求会被转到附近其他节点（冗余）；源站 IP 也不直接露面（安全）。同一条链路，四类收益可以同时发生。

### 3.5 用与不用：一张对照表

| 场景 | 不使用 CDN | 使用 CDN |
|---|---|---|
| 同一张图片被反复访问 | 每次都请求源站 | 首次回源后由边缘节点响应 |
| 源站带宽 | 随访问量增长 | 命中缓存的部分不占源站带宽 |
| 用户离源站很远 | 每次都走长距离链路 | 先到就近节点，再由 CDN 网络回源 |
| 源站部分故障 | 直接不可用 | 命中缓存的请求还能响应，未命中仍失败 |
| 更新了资源 | 立即取到新版本 | 可能要等 TTL 过期或清除缓存 |
| 纯静态站点 | 由源站逐次服务 | 可以整站由 CDN 提供服务[^c3-s2] |

[^c3-s1]: Cloudflare 学习中心：[什么是 CDN](https://www.cloudflare-cn.com/learning/cdn/what-is-a-cdn/)，检索 2026-12-26。
[^c3-s2]: MDN：[CDN - Glossary](https://developer.mozilla.org/en-US/docs/Glossary/CDN)，检索 2026-12-26。
[^c3-s3]: AWS 文档：[What is Amazon CloudFront?](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)，检索 2026-12-26。
[^c3-s4]: AWS 文档：[How CloudFront delivers content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)，检索 2026-12-26。
[^c3-s5]: web.dev：[Content delivery networks (CDNs)](https://web.dev/articles/content-delivery-networks)，检索 2026-12-26。
[^c3-s6]: Cloudflare：[CDN Reference Architecture](https://developers.cloudflare.com/reference-architecture/architectures/cdn/)，检索 2026-12-26。



> 好处列完了，但 CDN 不是万能药。最后一章看代价、边界，以及怎么判断自己的站点要不要上。



## 第四章：什么时候值得用，什么时候不必用

CDN 不是「一开就快」的开关，更像给网站加一层前置仓：常用货放近处，冷门货仍要从总仓调，而且这层仓要额外维护。要不要上 CDN，先看清代价，再按场景判断。

### 4.1 先破除五个误解

1. **「CDN 会托管我的网站」**：不会。CDN 只缓存和分发，不托管源文件，也不能替代虚拟主机[^c4-s1]。
2. **「所有请求都走缓存」**：不会。未命中、动态内容以及部分代理方法会回源[^c4-s4]。
3. **「更新马上生效」**：不一定。要等 TTL 过期、被驱逐或主动清缓存；清缓存后下一次请求会回源[^c4-s4][^c4-s5]。
4. **「任何场景都更快」**：不一定。MDN 指出，第三方 CDN 会多一次 DNS 查询和内容协商，浏览器也不在不同源之间共享缓存，同一资源仍会被重复下载——这种情况下反而可能更慢[^c4-s2]。这与 web.dev「用自己 CDN 交付自己站点通常更快」是场景不同，不是互相否定[^c4-s5]。
5. **「节点越多越好」**：不一定。节点多延迟可能更低，但缓存更分散、命中率可能下降；节点少可能离用户远但命中率更高[^c4-s5]。

### 4.2 三个真实代价

- **第三方依赖**：CDN 宕机、在某地区被封锁或停止服务，你的网站也可能跟着不可用[^c4-s2]。
- **额外攻击面**：CDN 若被攻破，可能被用来向访问者投送恶意内容；可用子资源完整性（SRI）等机制降低风险[^c4-s2]。
- **配置与维护成本**：改 DNS、设缓存策略、处理刷新；命中率与节点数存在取舍，不是配置一次就一劳永逸[^c4-s5]。

### 4.3 我的小站要不要上 CDN：五个判断问题

1. **源站带宽吃紧吗？** 访问量不大、带宽有富余时，CDN 省下的带宽价值有限[^c4-s1]。
2. **内容以静态资源为主吗？** 图片、JS、CSS、视频越多，缓存能覆盖的比例越高[^c4-s2][^c4-s5]。
3. **读者离源站远吗？** 读者与源站都在国内时就近收益有限；读者分散在不同地区或国家，收益更明显[^c4-s3][^c4-s6]。
4. **能接受更新延迟或愿意刷新吗？** 经常改内容、要求立即生效的站点要考虑缓存有效期与清除成本[^c4-s5]。
5. **合规和依赖能接受吗？** 中国内地加速通常需要 ICP 备案[^c4-s8][^c4-s10]；同时要多依赖一个第三方服务商[^c4-s2]。

按这五个问题看：个人博客源站在国内、读者主要在国内、访问量小、静态资源少，先不急着上也完全能运行；图片/视频多、读者分散在各地，或访问量上来后源站带宽经常告急，就值得考虑。官方文档没有「多少访问量才算值得」的统一答案，这只是一个判断思路[^c4-s1][^c4-s5]。

### 4.4 合规提醒：备案不是可选项

- 阿里云和腾讯云文档都说明：**中国内地加速**时，加速域名需要完成 ICP 备案；未备案无法正常接入中国内地加速[^c4-s8][^c4-s10][^c4-s11]。
- 港澳台及海外加速：阿里云口径是无需工信 ICP 备案（需完成公安备案），腾讯云口径是中国境外加速对加速域名备案不作要求；细节不完全一致，**以服务商和加速区域的最新文档为准**[^c4-s8][^c4-s11]。
- 阿里云还说明：主域名（如 `www.example.com`）已完成 ICP 备案时，其子域名无需再次备案，可用于 CDN 加速[^c4-s8]。

### 4.5 延伸阅读

- 想看「CDN 如何拯救被墙节点」的代理场景和进阶原理，继续读 [[自建代理节点/CDN 拯救被墙节点/01 CDN 是什么|CDN 是什么（进阶篇）]]。
- 想补域名和 DNS 基础，读 [[网络与部署/域名概念入门/域名概念入门|域名概念入门]]。

[^c4-s1]: Cloudflare 学习中心：[什么是 CDN](https://www.cloudflare-cn.com/learning/cdn/what-is-a-cdn/)，检索 2026-12-26。
[^c4-s2]: MDN：[CDN - Glossary](https://developer.mozilla.org/en-US/docs/Glossary/CDN)，检索 2026-12-26。
[^c4-s3]: AWS 文档：[What is Amazon CloudFront?](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)，检索 2026-12-26。
[^c4-s4]: AWS 文档：[How CloudFront delivers content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)，检索 2026-12-26。
[^c4-s5]: web.dev：[Content delivery networks (CDNs)](https://web.dev/articles/content-delivery-networks)，检索 2026-12-26。
[^c4-s6]: Cloudflare：[CDN Reference Architecture](https://developers.cloudflare.com/reference-architecture/architectures/cdn/)，检索 2026-12-26。
[^c4-s8]: 阿里云帮助中心：[使用阿里云 CDN 加速域名的 ICP 备案要求](https://help.aliyun.com/zh/icp-filing/basic-icp-service/product-overview/use-alibaba-cloud-cdn)，检索 2026-12-26。
[^c4-s10]: 腾讯云 CDN 文档：[接入域名](https://cloud.tencent.com/document/product/228/5734)，检索 2026-12-26。
[^c4-s11]: 腾讯云 CDN 文档：[从零开始配置 CDN](https://cloud.tencent.com/document/product/228/3149)，检索 2026-12-26。

# 第一章：CDN 站点到底是什么

CDN（Content Delivery Network，内容分发网络）是一张铺在各地、替网站「就近发货」的服务器网络。「CDN 站点」不是一种新网站，而是「已经接入 CDN 的网站」的俗称；它由源站、边缘节点和接入配置三件事组成。

> [!tip] 大白话
> 把 CDN 想成全国连锁前置仓：总仓（**源站**）存着全部原始货物，城市分仓（**边缘节点**）提前放常要的货。用户下单时，从最近的分仓发货；分仓没有的货，才向总仓调拨。分仓只负责备货和发货，不生产货物——源站仍是内容的唯一出处。

## 1.1 正式定义：一张离用户更近的服务器网络

CDN 是一组分布在不同地理位置的服务器，保存内容副本，让请求由离用户最近的服务器响应[^c1-s1][^c1-s2]。分发的对象是网页加载要用的 HTML、JavaScript、CSS、图片和视频[^c1-s1]；AWS 的说法是 CloudFront 通过遍布全球的边缘节点（edge locations）分发内容，请求会被路由到延迟最低的节点[^c1-s3]；Cloudflare 则把核心目标总结为：把内容缓存到离最终用户尽可能近的位置，降低延迟、提升性能[^c1-s6]。

先记住三个角色：

| 术语 | 大白话 | 在系统里的角色 |
|---|---|---|
| 源站（origin） | 原始内容所在的服务器 | 内容的唯一出处，如云服务器、对象存储或虚拟主机[^c1-s3][^c1-s9] |
| 边缘节点（edge / POP） | 离用户近、存缓存副本的机房 | 命中缓存时直接响应用户[^c1-s3][^c1-s4] |
| DNS | 把域名翻译成地址的「电话簿」 | 决定请求先到哪个节点[^c1-s4][^c1-s9] |

## 1.2 「CDN 站点」这个词从哪来

「CDN 站点」不是跨厂商的标准术语，而是接入后的习惯叫法：

- **Cloudflare** 叫「站点（site / domain）」：添加域名后，Cloudflare 成为该域名的 DNS 提供商，流量经过时充当反向代理，提供缓存与 DDoS 防护[^c1-s7]。
- **腾讯云 CDN** 叫「加速域名」：接入 CDN、供终端用户实际访问的域名；添加后还要配置 CNAME，把请求指向 CDN 调度体系[^c1-s9][^c1-s10]。
- **通用做法**：向 CDN 服务商注册，把域名 CNAME 指向服务商；DNS 改动生效后，访问流量就会经过 CDN[^c1-s5]。

所以「CDN 站点」= **域名 + 源站 + CDN 接入**。域名和网站还是你的，只是用户与源站之间多了一层 CDN。

举个具体例子：假设你的博客在 `blog.example.com`，源站是一台云服务器。接入 CDN 后，读者访问 `https://blog.example.com/logo.png` 时，先到 CDN 的边缘节点；如果这个节点已经缓存了 `logo.png`，就直接把副本返回给读者；没有缓存时，才回到你的云服务器取一次。域名和源站都没变，变的是中间多了一层负责缓存和转发的网络。

## 1.3 它不是虚拟主机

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

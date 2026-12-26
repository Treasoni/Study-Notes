---
url: "https://www.cloudflare-cn.com/learning/cdn/what-is-a-cdn/"
title: "什么是 CDN：CDN 的工作原理与 CDN 服务器的好处"
publisher: "Cloudflare 学习中心中文页"
tier: "official"
retrieved_at: 2026-12-26
---

探索 CDN 如何快速、高效、安全地向网站和互联网服务交付内容。

阅读本文后，您将能够：

复制文章链接

内容分发网络 (CDN) 是一个分布在不同地理位置的服务器群，用于缓存靠近最终用户的内容。CDN 可以快速传输加载互联网内容所需的资产，包括 HTML 网页、JavaScript 文件、样式表、图像和视频。

CDN 服务的受欢迎程度不断提高，当今大部分 Web 流量都通过 CDN 传送，包括 Facebook、Netflix 和 Amazon 等主要网站的流量。

正确配置的 CDN 还可帮助保护网站免受某些常见的恶意攻击，例如[分布式拒绝服务（DDOS）攻击](https://www.cloudflare-cn.com/learning/ddos/what-is-a-ddos-attack/)。

虽然 CDN 并不[托管内容](https://www.cloudflare.com/zh-cn/developer-platform/solutions/hosting/)，也无法替代正规的网站托管服务，但它能够在[网络边缘](https://www.cloudflare-cn.com/learning/cdn/what-is-caching/)[缓存](https://www.cloudflare-cn.com/learning/serverless/glossary/what-is-edge-computing/)内容，从而提升网站性能。许多网站很难通过传统的托管服务满足其[性能](https://www.cloudflare-cn.com/learning/cdn/performance/)需求，因而选择使用 CDN。

CDN 利用缓存来减少托管带宽，[帮助防止服务中断](https://www.cloudflare-cn.com/learning/cdn/cdn-load-balance-reliability/)，以及[提高安全性](https://www.cloudflare-cn.com/learning/cdn/cdn-ssl-tls-security/)，因此对于传统网页托管带来的一些主要痛点，CDN 成为一种流行的选择。

尽管使用 CDN 的好处取决于互联网资产的大小和需求，但对于大多数用户而言，主要好处可以分为以下四个不同的部分：

CDN 的核心是一个服务器网络，目的是尽可能快速、便宜、可靠和安全地交付内容。为了提高速度和连接性，CDN 会将服务器放置在不同网络之间的交换点。

这些[互联网交换点（IXP）](https://www.cloudflare-cn.com/learning/cdn/glossary/internet-exchange-point-ixp/)是不同互联网提供商连接的主要位置，以便彼此提供对来自其不同网络的流量的访问。通过连接到这些高速且高度互连的位置，CDN 提供商可以减少高速数据传输中的成本和传输时间。

除了在 IXP 中放置服务器，CDN 还对标准客户端/服务器数据传输进行了诸多优化。 CDN 将数据中心放置在全球的战略位置，增强安全性，并设计成可承受各种类型的故障和互联网拥塞。

在网站加载内容方面，隨着网站速度变慢，用户数量会迅速减少。 CDN 服务可以通过以下方式帮助减少加载时间：

对于拥有互联网资产的任何人来说，正常运行时间都是至关重要的组成部分。恶意攻击或只是受欢迎程度增加所致的硬件故障和流量激增，都有可能使 Web 服务器停机并阻止用户访问站点或服务。完善的 CDN 具备一些可最大程度减少停机时间的功能：

信息安全是 CDN 不可或缺的一部分。CDN 可以使用新的 [TLS/SSL 证书](https://www.cloudflare-cn.com/application-services/products/ssl/)保护站点的安全，这将确保高标准的身份验证、[加密](https://www.cloudflare-cn.com/learning/ssl/what-is-encryption/)和完整性。了解有关 CDN 的安全问题，并探索可以采取什么措施来安全地交付内容。[了解 CDN SSL/TLS 安全性](https://www.cloudflare-cn.com/learning/cdn/cdn-ssl-tls-security/)

源服务器每次响应请求时，都会消耗带宽。了解 CDN （例如 [Cloudflare CDN](https://www.cloudflare-cn.com/application-services/products/cdn/) ）如何减少对源服务器的请求并[降低带宽成本](https://www.cloudflare-cn.com/learning/cdn/how-cdns-reduce-bandwidth-cost/)。

CDN 的目的是提供快速的互联网内容交付。CDN 可以快速传输加载互联网内容所需的资产，包括 HTML 网页、JavaScript 文件、样式表、图像和视频。

CDN 通过战略性布局的数据中心将内容分发至距网站访问者更近的位置，从而缩短数据传输的物理距离。这可以最大限度地减少延迟，并确保用户体验到更快的页面加载速度。

源服务器每次响应请求时，都会消耗带宽。CDN 通过从自身服务器提供缓存内容来处理大部分请求，从而大幅减少源站服务器需要提供的数据量，进而降低托管成本。

由于其分布式特性，CDN 比单个源服务器能够处理更大流量并更好地承受硬件故障。如果一台服务器或数据中心发生故障，网络可以自动将流量重新分配到其他可用的服务器，以保持网站在线。

CDN 可以通过提供 DDoS 缓解、管理安全证书、托管 WAF 以及其他优化措施来提高网站安全性。由于它位于网络边缘，因此可以在多种恶意流量到达源服务器之前识别并进行阻止。

Web 主机存储您的原始文件，而 CDN 通过缓存这些文件使全球受众更容易访问。

缓存是在临时位置存储文件副本的过程，以便可以更快地访问它们。在 CDN 中，文件缓存在世界各地的边缘服务器上，从而使网络可以为附近的用户提供内容，而无需每次都从源服务器获取。

虽然全球网站的好处最引人注目，但任何具有分布式受众的网站都可以从 CDN 中受益。它有助于确保所有用户无论身在何处，都能获得一致、快速的体验，并为各种规模的网站提供额外的安全性和可靠性。
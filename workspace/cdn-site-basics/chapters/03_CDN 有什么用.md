# 第三章：CDN 有什么用

CDN 的价值不只是「快」：它把内容放到用户附近，替源站挡掉重复请求，还能在节点故障时兜底、在源站前加一层安全。每条用处都对应一个具体机制。

## 3.1 更快打开页面

- **物理距离更近**：用户连到就近节点，请求不必每次都跨越大半个网络到源站，往返时延更低[^c3-s1][^c3-s3]。
- **连接成本更低**：客户端到近处 CDN 节点建立连接，余下到源站的传输走 CDN 网络，且 CDN 往往与源站保持长连接；web.dev 指出，即使内容不可缓存，这通常也比用户直连源站更快[^c3-s5]。
- **附带优化**：连接复用、压缩与 TLS 优化等[^c3-s1][^c3-s6]。

## 3.2 替源站挡请求：省带宽、降负载

缓存命中的请求由节点直接响应，源站不被联系；只有未命中或动态请求才回源[^c3-s4]。因此：

- **省源站带宽**：重复下载的图片、脚本、样式不再占用源站出口[^c3-s1][^c3-s6]。
- **降源站压力**：源站只需处理真正需要处理的请求，面对突发流量更从容[^c3-s5][^c3-s6]。

web.dev 建议多数站点以 **90% 缓存命中率（CHR）** 为目标[^c3-s5]：粗略理解为 10 个请求里 9 个由节点直接响应，源站只看到 1 个。这不是硬指标，但能建立数量级直觉。

## 3.3 可用性与冗余

CDN 在多个节点保存内容副本；某个服务器或数据中心故障时，请求可被送到其他可用节点[^c3-s1][^c3-s3]。Anycast 下节点故障时流量会自动转到附近其他节点[^c3-s6]。常见说法是 CDN 能吸收流量尖峰、扛住单点故障[^c3-s1]。

边界也要说清：**CDN 不是源站的备份**。命中缓存的请求还能响应，但未命中、动态内容仍要回源；源站挂了，这些请求依然失败[^c3-s4]。

## 3.4 安全与隐藏源站

CDN 通常以**反向代理**身份站在源站前面：用户先连 CDN，再由 CDN 转发给源站[^c3-s6]。因此：

- 用户看到的是 CDN 节点地址，源站真实 IP 不直接暴露[^c3-s6]；
- CDN 厂商可在边缘提供 DDoS 缓解、证书管理、WAF 等能力，在请求到达源站前先挡一层[^c3-s1][^c3-s6]。

「隐藏源站」是附带效果，不是绝对保证（源站 IP 可能从其他渠道泄露）[^c3-s6]；但对个人站点来说，多一层遮挡本身就有价值。

把四个用处串成一条具体路径：一位读者打开你放在美国的图片站，请求先到离他近的边缘节点（就近加速）；图片命中缓存，源站不必被每次访问打扰（省带宽、降负载）；如果这台节点出故障，请求会被转到附近其他节点（冗余）；源站 IP 也不直接露面（安全）。同一条链路，四类收益可以同时发生。

## 3.5 用与不用：一张对照表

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

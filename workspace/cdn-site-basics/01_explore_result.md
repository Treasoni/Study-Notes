# CDN 站点是什么？有什么用？ - 阶段 1 探测结果

- 检索日期：2026-12-26
- 对应意图：`00_intent.md`（概念笔记 / 入门 / 零基础 / 大纲模式 / auto）
- 探测方向：3 个独立视角，全部围绕「CDN 是什么、怎么工作、有什么用与边界」

## 候选来源

| ID | 标题 | 来源 / 层级 | URL | 相关性 | 日期 | 评分 |
|---|---|---|---|---|---|---|
| E1 | What is a CDN? | Cloudflare Learning Center / 官方文档（T1） | https://www.cloudflare.com/learning/cdn/what-is-a-cdn/ | 定义、工作原理、收益与 FAQ，适合作为主定义来源 | 未标注（持续更新） | 5 |
| E2 | CDN - Glossary | MDN Web Docs / 标准性文档（T1） | https://developer.mozilla.org/en-US/docs/Glossary/CDN | 简明定义、使用场景与缺点（第三方依赖、区域封锁、跨源缓存） | 未标注（持续更新） | 4 |
| E3 | What is Amazon CloudFront? | AWS 官方文档（T1） | https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html | 边缘节点、源站（origin）、distribution 的权威定义 | 未标注（持续更新） | 5 |
| E4 | CDN 新手指引 | 腾讯云 CDN 官方文档（T1） | https://cloud.tencent.com/document/product/228/43827 | 中文术语「加速域名 / CNAME / 回源」与国内接入流程 | 未标注（持续更新） | 5 |
| E5 | 接入域名 | 腾讯云 CDN 官方文档（T1） | https://cloud.tencent.com/document/product/228/5734 | 加速域名、源站配置、CNAME 域名（`.cdn.dnsv1.com`）的真实字段 | 未标注（持续更新） | 4 |
| E6 | How CloudFront delivers content | AWS 官方文档（T1） | https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html | 一次请求的完整链路：DNS → POP → 缓存命中/回源 → 首字节即转发 | 未标注（持续更新） | 5 |
| E7 | Content Delivery Networks | web.dev（Google）/ 技术文档（T1） | https://web.dev/articles/content-delivery-networks | Origin Pull、TTL、缓存驱逐/清空、边缘与中心分层缓存 | 未标注（持续更新） | 4 |
| E8 | Content Delivery Network (CDN) Reference Architecture | Cloudflare 官方文档（T1） | https://developers.cloudflare.com/reference-architecture/architectures/cdn/ | CDN 作为反向代理、Anycast 路由、Tiered Cache 的架构视角 | 未标注（持续更新） | 4 |
| E9 | 从零开始配置 CDN | 腾讯云 CDN 官方文档（T1） | https://cloud.tencent.com/document/product/228/3149 | 加速域名长度/备案要求、境内/全球加速的合规边界 | 未标注（持续更新） | 4 |
| E10 | 使用 CDN 加速域名的 ICP 备案要求 | 阿里云 ICP 官方文档（T1） | https://help.aliyun.com/zh/icp-filing/basic-icp-service/product-overview/use-alibaba-cloud-cdn | 使用 CDN 加速域名时的备案条件，用于「国内可用性」边界 | 未标注（持续更新） | 4 |
| E11 | 性能优化排障指南 | 阿里云 CDN 官方文档（T1） | https://www.alibabacloud.com/help/zh/cdn/user-guide/performance-troubleshooting | 缓存命中率、回源耗时等排障视角，支撑「为什么会变慢」 | 未标注（持续更新） | 3 |
| E12 | 用了CDN就一定比不用更快吗？ | 百度智能云文章 / 技术博客（T3，运营经验） | https://cloud.baidu.com/article/4622527 | 反例与代价：动态内容、首次访问、缓存键、小站收益低 | 未标注 | 2 |
| E13 | 网站要不要上 CDN：流量包与服务器带宽的成本分界点 | 腾讯云开发者社区（T3，运营经验） | https://cloud.tencent.com.cn/developer/article/2799073 | 小站成本判断的经验参考 | 未标注 | 2 |

**按视角归纳**

- **视角 1：定义、术语与「站点/加速域名」**：E1、E2、E3、E4、E5（5 条）
- **视角 2：核心机制（请求链路、缓存、回源、DNS/CNAME、Anycast）**：E6、E7、E8、E4、E5（5 条，E4/E5 复用）
- **视角 3：价值、代价、备案与适用场景**：E1、E9、E10、E11、E12、E13（6 条，E1 复用）

去重后共 13 个独立候选；其中 T1 官方/标准文档 11 条，T3 运营经验 2 条。

## 方向选择

**待选方向菜单（供逐步模式参考）**

- **方向 A（推荐·概念主线）**：CDN 是什么 → 一次请求怎么走 → 有什么用 → 什么情况下不必用。
- **方向 B（机制深挖）**：边缘节点、缓存命中/未命中、回源、DNS CNAME、Anycast 的工作原理。
- **方向 C（决策视角）**：CDN 的价值、代价、备案/合规与小站适用性。

**自动模式选择：方向 A 为主线，并入方向 B 的机制证据，方向 C 作为结尾边界。**

理由：

1. 与 P0 的核心问题一一对应：问题 1/2 落在方向 A 与 B，问题 3/4 落在方向 C。
2. 用户选择 1A「厂商无关的通用概念入门」，不需要厂商配置教程；E4/E5 仅用于对照中文术语「加速域名 / CDN 站点」。
3. 验收要求 1–5 均可由 A+B 的机制解释与 C 的判断边界覆盖。

**建议 P2 重点采集（4–6 个核心来源）**：E1（定义与收益）、E2（缺点/边界）、E3 + E6（请求链路）、E7（缓存/回源机制）、E4 + E5（中文术语与 CNAME）、E9/E10（国内备案边界）。E12/E13 仅作标注为「运营经验」的补充，不用于支撑核心结论。

## 覆盖与缺口

- **术语缺口**：「CDN 站点」不是统一标准术语。英文 Cloudflare 语境常指添加到账号的 site/zone；腾讯云等国内平台称「加速域名」。P2 需核对官方原文，正文用一节说清「大家口中的 CDN 站点通常指什么」。
- **日期缺口**：多数官方文档为持续更新页面，未标注发布日期；记录检索日期 2026-12-26，引用时以「截至检索日」表述。
- **证据强度**：「用了 CDN 反而更慢」「小站不必用」主要来自技术博客（T3），P2 只能作运营经验并标注，不能写成硬结论。
- **未覆盖**：具体厂商控制台操作、CDN 计费细节、边缘计算/动态加速，按 P0 排除项不采集。
- **预计 P2 规模**：6–8 个核心来源，产出 `02_deep_research.md`（来源清单、结论与来源、覆盖与缺口）。

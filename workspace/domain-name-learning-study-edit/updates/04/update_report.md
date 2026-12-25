# 整理报告：04_dns-hosting-security.md

- 原文：[[../../../../网络与部署/域名完全上手/DNS 托管、委派与域名安全]]
- 原文 SHA-256：`27acb8e94c4ccb119104d2b49f7a251364a1f75806d9e7f490ffded9932a01fd`
- 已完成：拆开改记录、整域换 NS 与子域委派，补验证顺序及 DNSSEC 迁移边界
- 保留：原章节锚点、DNS 迁移、注册商转移、安全层级及 Cloudflare 案例
- 验收重点：能说明去哪处改记录及如何核对父区、权威、递归和 DS
- 查证：DNS-01 至 DNS-05。参见 [[workspace/domain-name-learning-study-edit/shared_research/source_bank.md|共享来源库]]。
- 未实测：不代表已在你的网络或服务商配置上验证。原文未改。

- 静态检查：0 项错误，9 项警告；均是草稿所在目录无法解析的跨目录双链，已逐条核对实际文件存在。未验证真实渲染或运行配置。

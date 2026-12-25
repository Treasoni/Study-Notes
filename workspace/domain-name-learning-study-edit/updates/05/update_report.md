# 整理报告：05_https-reverse-proxy.md

- 原文：[[网络与部署/域名完全上手/05_https-reverse-proxy.md]]
- 原文 SHA-256：`454425c42687e202317f92721533251a4b70972103b616c2cf5437a3aa3e9d12`
- 已完成：先将 Caddy 与 Nginx 分成两个阅读入口，再补证书申请、访问和续期的独立验收
- 保留：三类验证、Caddyfile、三种 Certbot 示例、续期模块和章节锚点
- 验收重点：知道自己该读哪条配置、签发与连通条件、如何确认实际续期
- 查证：WEB-01、WEB-02。参见 [[workspace/domain-name-learning-study-edit/shared_research/source_bank.md|共享来源库]]。
- 未实测：未操作实际域名、备案账户或部署环境。原文未改。

- 静态检查：0 项错误，7 项警告；均是草稿所在目录无法解析的跨目录双链，已逐条核对实际文件存在。未验证真实渲染或运行配置。

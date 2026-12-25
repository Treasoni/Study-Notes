# Caddy 术语补充记录

- 范围：Caddy 术语解释，不改变部署配置、主题方案或发布状态；不修改索引和原学习稿。
- [静态文件指南](https://caddyserver.com/docs/quick-starts/static-files)（核对：2026-12-24）：Caddy 可以将指定目录作为网站根目录，把已经生成的 HTML 和其他静态资源提供给浏览器；通过 Caddyfile 指定域名、站点根目录并启用文件服务。它不需要替 Astro 构建 Markdown，这一点对应笔记中的本地构建和服务器托管分工。
- [自动 HTTPS 文档](https://caddyserver.com/docs/automatic-https)（核对：2026-12-24）：Caddy 对符合条件的正式域名会管理证书，从申请到续期均自动处理。部署时需要域名解析正确、证书验证所需端口可访问、服务配置与域名一致，并能持久保存证书数据。修改仅解释这一原理，未登录真实服务器进行验证。

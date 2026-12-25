# P1 官方页面定位摘要

检索日期：2026-12-24。来源 ID 和 URL 对应 [[workspace/personal-blog-astro/01_explore_result.md]]；以下为摘要，不是网页转载。

- **T1**：「需要备案」「不需要备案」段落区分中国大陆云资源与香港等非大陆地区；不要把没有域名的测试和正式公开上线混为一谈。
- **T2、T3、T4**：「安全组规则」「添加防火墙规则」「前提条件」分别支撑 CVM 和轻量实例走不同的入站入口，以及公网访问和 SSH 密钥的核对。
- **D1**：「Getting Started」「Commands」确认配置、文章目录、构建和部署前预览；构建输出为 `dist/`。
- **D2、D3**：「Debian, Ubuntu, Raspbian」「Syntax」确认软件包可运行官方服务，`file_server` 与 `root` 配合提供静态目录；服务账户必须能访问发布目录。
- **D4、D5**：「DESCRIPTION」「免费版 DNS 解析」分别确认 OpenSSH 上传和通过 DNS 记录把站点名称指向云资源公网 IP 的能力。
- **V1**：「Overview」「HTTP challenge」「TLS-ALPN challenge」确认自动 HTTPS 的网络、域名与服务监听前提；朴素部署先按 TCP 80/443 检查。
- **V2、V3**：「Linux Service」「caddy validate」分别支撑 `journalctl` 查日志、重载服务及应用配置前的语法与配置初始化检查。
- **V4**：`--head`、`--location` 为响应头与重定向探测的入口。完整验收还应访问首页和文章正文，不把只收到一个响应头当作页面可用。

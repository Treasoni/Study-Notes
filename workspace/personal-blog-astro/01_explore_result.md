# 个人博客部署：资料探测

检索日期：2026-12-24。平台按通用 Linux，Ubuntu/Debian 只作为软件安装命令的示例。服务器地域、镜像、域名仍未知；未登录或更改真实实例。

## 候选来源

评分反映与部署手册的相关性（5 为最高），不等于已实测。各行均为对应项目或平台的一手来源；“—”表示未采用可确认的修订日期。

| 方向 | ID | 来源及发布者 | 更新日期 | 支持的操作 | 相关性 |
| --- | --- | --- | --- | --- | --- |
| 云端前置 | T1 | [是否需要备案 · 腾讯云](https://cloud.tencent.com/document/product/243/19630) | 2026-09-28 | 区分大陆和香港节点，确定公开上线前置条件。 | 5 |
| 云端前置 | T2 | [安全组概述 · 腾讯云 CVM](https://cloud.tencent.com/document/product/213/112610) | — | 找到 CVM 入站规则，理解端口、允许来源与规则优先级。 | 5 |
| 云端前置 | T3 | [管理实例防火墙 · 腾讯云轻量](https://cloud.tencent.com/document/product/1207/44577/) | — | 找到轻量实例的入站管理入口，不把 CVM 菜单照搬过去。 | 5 |
| 云端前置 | T4 | [使用 SSH 登录 Linux 实例 · 腾讯云 CVM](https://cloud.tencent.com/document/product/213/35700) | — | 核对公网 IP、账号、SSH 入口和密钥前提。 | 4 |
| 构建与上线 | D1 | [Fuwari 项目 README · Fuwari](https://github.com/saicaca/fuwari#getting-started) | 持续更新 | 核对模板入口、站点配置、`pnpm build` 与 `dist/` 产物。 | 5 |
| 构建与上线 | D2 | [Install · Caddy](https://caddyserver.com/docs/install#debian-ubuntu-raspbian) | 持续更新 | 核对 Ubuntu/Debian 安装路径和官方软件包的服务行为。 | 5 |
| 构建与上线 | D3 | [file_server · Caddy](https://caddyserver.com/docs/caddyfile/directives/file_server) | 持续更新 | 核对站点根目录、默认索引文件、404 和服务目录权限。 | 5 |
| 构建与上线 | D4 | [scp(1) · OpenBSD / OpenSSH](https://man.openbsd.org/scp) | — | 核对密钥参数、递归复制和上传目标语法。 | 4 |
| 构建与上线 | D5 | [云解析 DNS 产品介绍 · 腾讯云](https://cloud.tencent.com/document/product/302/2589) | — | 核对域名、A 记录和公网 IP 的关系；不要求使用 DNSPod。 | 4 |
| 验收、排错与更新 | V1 | [Automatic HTTPS · Caddy](https://caddyserver.com/docs/automatic-https) | 持续更新 | 核对 DNS 指向、外部 80/443 和端口监听条件，以及自动续期。 | 5 |
| 验收、排错与更新 | V2 | [Keep Caddy Running · Caddy](https://caddyserver.com/docs/running#linux-service) | 持续更新 | 核对官方服务下如何看状态、日志、重载和确认运行账户。 | 5 |
| 验收、排错与更新 | V3 | [Command Line · Caddy](https://caddyserver.com/docs/command-line#caddy-validate) | 持续更新 | 核对改配置后如何先校验再生效，区分配置错误与外网错误。 | 4 |
| 验收、排错与更新 | V4 | [curl 手册 · curl 项目](https://curl.se/docs/manpage.html) | 持续更新 | 核对如何从客户端验证 HTTPS、响应状态和重定向。 | 4 |

简短定位记录见 [[workspace/personal-blog-astro/sources/p1-verified.md]]。本地采集探测遇到 DNS 解析失败，已用公开网页正文核对，不把采集器输出当证据。

## 方向选择

- **A｜首次上线全流程（推荐）**：控制台 → SSH → 本地构建 → 上传 → Caddy → 域名和 HTTPS → 发文与回退。包含每步成功标志；操作命令标明执行地点。
- **B｜网络与 HTTPS 优先**：缩短构建部分，重点把云端入站、系统防火墙、域名解析和证书错误分层排查。适合本地已经有可预览网站的情况。
- **C｜以后怎么更新优先**：保留最短上线步骤，重点讲版本目录、如何避免旧文件残留、更新后的验证和上一版回退。适合已会首次部署的情况。

下一阶段以所选方向围绕 3–5 个核心来源深入核对，其他官方文档只补端口、DNS 或命令等材料缺口。视觉方案只保留到上线后的可选事项。

## 覆盖缺口

- 实例类型、系统、地域与域名状态仍待用户自行查看；资料不能推断哪一条腾讯云入口或备案分支适用。
- “独立发布目录 + 回到上一版”是针对静态站提出的操作方案，不是 Caddy 自带发布功能。具体切换命令、目录权限和边界情况需要后续核对与可复现实验。
- 未在用户服务器验证软件源访问、端口是否已有服务占用、DNS、证书签发或实际公网延迟。

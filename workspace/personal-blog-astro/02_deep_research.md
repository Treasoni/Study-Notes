# 首次把个人博客部署到腾讯云：深度资料

选择：A，全流程。环境：常见 Linux；安装与服务命令以 Ubuntu/Debian + systemd 为例。下文是带来源的操作依据，不代表已操作真实实例。检索日期：2026-12-24。

## 来源清单

五份核心资料，另外只取官方材料补齐命令和控制台分支。本次未纳入社区经验或商业教程。无可确认修订日期的页面记为「持续更新」或「未标注」，不拿抓取日期代替文档发布日期。

| ID | 一手来源 | 版本或更新时间 | 证据落点 |
| --- | --- | --- | --- |
| T1 | [是否需要备案 · 腾讯云](https://cloud.tencent.com/document/product/243/19630) | 2026-09-28 | 「需要备案／不需要备案」「只把三级域名指向腾讯云服务器」「使用中国香港的服务器需要备案吗」。 |
| D1 | [Fuwari README · Fuwari 项目](https://github.com/saicaca/fuwari#getting-started) | 当前文档 | 「Getting Started」「Commands」：创建、用 pnpm 构建及预览、配置站点、`dist/`。 |
| D2 | [Install · Caddy](https://caddyserver.com/docs/install#debian-ubuntu-raspbian) | 持续更新 | Debian/Ubuntu 官方稳定源，安装包会启动 systemd 服务；其它发行版需看该页对应段落。 |
| V1 | [Automatic HTTPS · Caddy](https://caddyserver.com/docs/automatic-https) | 持续更新 | 「Overview」「HTTP challenge」「TLS-ALPN challenge」：DNS、端口、持久存储和证书验证前提。 |
| V2 | [Keep Caddy Running · Caddy](https://caddyserver.com/docs/running#linux-service) | 持续更新 | 「Using the Service」：`/etc/caddy/Caddyfile`、站点目录、运行用户、`systemctl` 与 `journalctl`。 |

补充来源：腾讯云 [CVM 安全组 T2](https://cloud.tencent.com/document/product/213/112610)、[轻量防火墙 T3](https://cloud.tencent.com/document/product/1207/44577/)（2026-01-27）、[SSH 登录 T4](https://cloud.tencent.com/document/product/213/35700)、[备案流程 T5](https://cloud.tencent.com/document/product/243/39038)（2026-05-14）、[DNS D5](https://cloud.tencent.com/document/product/302/2589)；Fuwari [实际构建脚本 D1a](https://raw.githubusercontent.com/saicaca/fuwari/main/package.json)；[OpenSSH scp D4](https://man.openbsd.org/scp)；Caddy [file_server D3](https://caddyserver.com/docs/caddyfile/directives/file_server)、[配置校验 V3](https://caddyserver.com/docs/command-line#caddy-validate)；[curl V4](https://curl.se/docs/manpage.html)。

## 结论与来源

| 问题 | 核验结论 | 证据 |
| --- | --- | --- |
| 先看哪台机器？ | 记录实例类型、地域、镜像、管理用户、公网 IP。CVM 看绑定的安全组；轻量看实例详情的防火墙。云端规则不是 Linux 系统防火墙，两层均需检查。SSH 使用实际端口（常见为 TCP 22），尽量只允许管理来源；网站直连流程放行公网 TCP 80/443，不放开所有端口。 | T2「安全组规则」；T3「添加防火墙规则」「轻量应用服务器防火墙和操作系统防火墙的区别？」；T4「前提条件」；V1「Overview」。 |
| 大陆实例可直接发布吗？ | 用大陆腾讯云实例公开上线前，核对域名与云资源资格并按要求完成 ICP 备案；在其他服务商备案的还要核对接入备案。香港或海外服务器不走大陆 ICP 流程。没有域名或备案未完成时，先做本地预览和私下环境核对，不指导用临时端口对外发布。符合适用情况时补备案号展示及公安备案。 | T1「需要备案／不需要备案」「三级域名」；T5「备案前提条件」「公安备案」「下一步操作」。 |
| 为什么只上传 `dist/`？ | 默认 Fuwari 的 `pnpm build` 先构建静态文件，再为 `dist` 生成搜索索引。先设正式 `site`（已确定域名时）、本地构建并用 `pnpm preview` 查真实产物。手动仅复制允许公开的 Markdown；检查正文、搜索、RSS、图片和软链接，禁止上传整个库、源码、`.git`、`.env`。使用默认静态模式时，服务器无须 Node.js；改成按请求生成的路由则不是本方案。 | D1「Getting Started」「Commands」；D1a `scripts.build`；D4 `-r` 会跟随符号链接。公开内容检验项为工程建议。 |
| 上传和运行用不同目录？ | 先把 `dist` 上传到 SSH 用户自己的暂存目录，不需要用 root 跑文件传输。检查后复制到站点专用目录 `/srv/blog/releases/<版本>/`，让 `index.html` 正好位于 `root` 目录直接下层，且 `caddy` 可读取文件、可穿过各级目录。禁止用 `chmod 777` 解权限问题，也不把 SSH 家目录设为网站根。 | D4「DESCRIPTION」「-i」「-P」「-r」；V2「Using the Service」；D3「Syntax」「index」。 |
| DNS 和 Caddy 怎么接？ | 已满足正式上线条件后，在实际管理域名记录的托管商添加 `blog` 的 A 记录指向公网 IPv4。没有可访问的 IPv6 不新增 AAAA；若已有该子域的错误 IPv6 记录，先修正。使用正式域名作为 Caddyfile 站点地址，配置 `root` 和 `file_server`，不启用 `browse`。检查 80/443 没有被现有站点占用，不直接覆盖其它应用配置。 | D5 公网 IP 解析；V1「Overview」「HTTP challenge」「TLS-ALPN challenge」；D3「Syntax」「browse」。 |
| 怎么验证，不通先看哪？ | 改配置前留一份备份。可先用 `sudo caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile` 检查本示例的静态站配置，再 `sudo systemctl reload caddy`。服务状态、日志、域名、站点证书和实际文章要分开核对；TLS 检查不使用 `curl -k` 来假装通过。 | V2「Using the Service」；V3「caddy validate」，特别区分配置加载、外网和权限验证；V4 `--head`、`--location`。 |

## 实操顺序与验证信号

1. **【腾讯云控制台】** 核实登录与网络资料，区分 CVM 安全组和轻量防火墙。先确认可登录，不在唯一 SSH 会话中盲改入站规则；如果实例有站点在用，先明确端口和配置归属。
2. **【本地终端】** 安装与模板兼容的 Node.js/pnpm，创建最小示例，`pnpm build`、`pnpm preview`，看得到 `dist/index.html`，且预览首页、文章、图片和搜索正常。没有域名先做本地部分，不必等备案。
3. **【本地 → 服务器】** 在服务器建全新暂存目录（示例 `~/blog-upload-r01`）。从本地将 `./dist` 递归复制到该已存在目录，核对落点是 `~/blog-upload-r01/dist/index.html`。若不是默认 SSH 端口，`ssh` 用小写 `-p`，`scp` 用大写 `-P`。只传检查过的静态内容，再把产物放入独立站点目录，切勿让公网直接指向暂存区。
4. **【服务器终端】** 查 `cat /etc/os-release`，按发行版选安装方法；以官方 Ubuntu/Debian 安装说明为例。安装包可能立即启动服务，先用 `sudo ss -ltnp` 查 80/443，发现旧 Nginx/Apache 等不要直接关停。Caddyfile 使用正式域名、`root * /srv/blog/releases/r01`、`file_server` 三部分；可独立用 `sudo -u caddy test -r /srv/blog/releases/r01/index.html` 验证实际读取权限。
5. **【DNS 管理台 → 外网终端】** 满足上线条件后解析 `blog`，在本地用 `dig +short A` 或 `nslookup` 核对结果。写好配置并重载后，HTTP 通常跳转 HTTPS，HTTPS 首页和一篇文章应同时有正确证书、成功响应和可读内容；用实际浏览器再看图片和站内搜索。
6. **【更新与回滚】** 新版上传到新目录（如 `r02`），不向 `r01` 直接覆盖。检查新版后把 `root` 改为 `r02`，校验并重载；若异常，改回 `r01` 再重载和复验。旧产物本身不要直接放网根的子目录，若回滚会重新上线已撤下的隐私内容，不回退到含该内容的版本。此方案是部署约定，不是 Caddy 内置版本管理。

## 排错顺序

| 现象 | 第一项核对 | 后续分支 |
| --- | --- | --- |
| `ssh` 超时 | 控制台确认实例在运行、公网 IP 和 TCP 端口正确 | 看管理来源和规则优先级，再看系统防火墙、服务是否监听。`Permission denied` 则优先查用户名与密钥，不是继续开端口。 |
| DNS 找不到或 IP 错 | 查是否在权威托管商写入正确子域与记录 | 对比 A 和现有 AAAA，避免只在购买域名的页面添加了不生效的记录。 |
| HTTPS 证书失败 | 核对正式域名写法、DNS、TCP 80/443 和监听 | `sudo journalctl -u caddy -n 80 --no-pager`，查 DNS、端口、证书验证具体日志。不连续盲试，保留错误信息。 |
| 首页 404 或空白 | 检查实际配置的 `root/index.html`、文章 URL 和目录读取权限 | 先排除多套了一层 `dist/`，再检查构建时 `base`、静态资源与缓存。不要用全页回落到首页的做法掩盖真正的 404。 |

## 覆盖与缺口

- **无直接冲突**：腾讯云的备案是上线资格，Caddy 的自动 HTTPS 是技术可达性；拿到证书并不能替代备案。站点响应头正确也不是验收完成，仍要查正文与资源。
- **安装分支**：官方 apt 包的 systemd 行为只用于所述 Ubuntu/Debian 示例，不能套用到所有容器、发行版或现有镜像。未知用户名不固定写 `root` 或 `ubuntu`；以控制台和真实登录行为为准。
- **已做文件级验证**：在临时目录建立两个独立版本，确认新版本没有旧版独有文件，回到旧目录可读旧首页。未运行 Caddy，也未验证真实网络、证书签发或用户服务器权限。故不承诺实际部署结果。
- **后续写作边界**：主线只走首次直连部署；主题定制、反代面板、Docker、CDN、DNS 代理和 CI/CD 不展开。必须在每个命令前标明执行地点、示例值和成功标志。

## 写作模式与二次查重

- 用户选择「直接出手册」。按完整操作顺序组装，不另审大纲或逐章确认；[[workspace/personal-blog-astro/writing_sample.md|部署样稿]]待核对。
- [[workspace/personal-blog-astro/overlap_outline.md|二次查重]]命中的 EduHub「版本与代理发布」段落讨论技能包版本指针与发布扫描。共用「上传、发布、回滚」等词，但不含腾讯云静态网站部署操作。人工建议继续 **CREATE（新建）**，不链接、不补写或合并该旧文，待用户随样稿确认。

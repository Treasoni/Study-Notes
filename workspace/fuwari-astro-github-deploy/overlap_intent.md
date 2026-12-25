# 笔记重合检查

Fuwari Astro 二次开发 Claude Code Codex GitHub Actions 自动部署 腾讯云 1Panel GitHub Pages 从零启动 静态博客

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:76 · 2. 本地终端：创建博客并生成 `dist/`
匹配词：astro、fuwari、github、从零、博客、启动、腾讯、讯云、部署、静态

> ackage.json` 的 `packageManager`，不要随手换成 npm。服务器不需要安装这两个构建工具。[Fuwari 启动与构建命令](https://github.com/saicaca/fuwari#getting-started)

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:154 · 5. 域名管理台与服务器终端：解析、重载、验收
匹配词：astro、fuwari、从零、博客、启动、腾讯、讯云、部署、静态

> 回到**服务器终端**，检查配置通过再重载；不要每次改配置都停服务。如果服务没运行，先看日志找原因，解决后再启动。

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:162 · 5. 域名管理台与服务器终端：解析、重载、验收
匹配词：astro、fuwari、从零、博客、腾讯、自动、讯云、部署、静态

> 明公网和证书已经正常。正式域名、DNS、网站端口和服务都就绪后，Caddy 才能按默认配置申请和续期证书。[Caddy 自动 HTTPS](https://caddyserver.com/docs/automatic-https) · [配置校验](https://caddyserver.com/docs/command-line#caddy-validate)

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:121 · 4. 服务器终端：安装 Caddy，指向刚上传的版本
匹配词：astro、fuwari、从零、博客、启动、腾讯、讯云、部署、静态

> 了发行版常规软件源、有 `caddy` 软件包的 Ubuntu/Debian。先检查上一节的端口占用，因为安装包可能立即启动服务。若没有安装候选版本，或使用其他发行版，转看 [Caddy 官方安装说明](https://caddyserver.com/docs/install)，不要随便添加第三方软件源。[Ubuntu 软件包](https://packages.ubuntu.com/noble/caddy) · [Debian 软件包](https://packages.debian.org/trixie/cad

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:37 · 上线前：确认服务器、域名和端口
匹配词：astro、fuwari、从零、博客、开发、腾讯、讯云、部署、静态

> 自己的来源 IP，并使用已绑定的密钥。先试通新会话，再收紧旧规则；别在唯一能用的远程会话里贸然修改 SSH 和防火墙。[腾讯云 SSH 登录说明](https://cloud.tencent.com/document/product/213/35700)
> - **公开网站**：准备正式上线时，允许公网访问 TCP `80` 和 `443`，并确认 Linux 的系统防火墙也放行。云端规则和系统防火墙是两道门，只开一道不够。不要为了排错放开全部端口，也不需要把本地开发端口或 Caddy 的管理端口公开。
> - **域名

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:60 · 1. 本地终端：先用 SSH 登录服务器
匹配词：astro、fuwari、从零、博客、腾讯、讯云、部署、静态

> 进入后，下列命令是在**服务器终端**执行的：

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:12 · 从零部署个人博客到腾讯云：Astro、Fuwari 与 Caddy
匹配词：astro、fuwari、从零、博客、腾讯、讯云、部署、静态

> **先在自己的电脑把博客生成网页，再把网页上传到腾讯云，用域名和 HTTPS 打开它。** 这篇手册用 Astro 和 Fuwari 生成网页，用 Caddy 对外提供网页；你的 4 核、4 GB、8 Mbps 服务器可以先跑这套方案，不需要给第一版装数据库，也不需要在服务器上装 Node.js。安装和服务命令以 **Ubuntu/Debian + systemd** 为例；其他 Linux 发行版部署顺序相同，安装命令不要照抄。

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:164 · 5. 域名管理台与服务器终端：解析、重载、验收
匹配词：astro、fuwari、从零、博客、腾讯、讯云、部署、静态

> 最后回到**本地终端或换手机流量从外网测试**：


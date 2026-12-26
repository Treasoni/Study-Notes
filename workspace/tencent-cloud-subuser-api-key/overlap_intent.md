# 笔记重合检查

腾讯云 子用户 API 密钥 CAM 策略 DNSPod 主账号 SecretId SecretKey

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/网络与部署/域名完全上手/05_https-reverse-proxy.md:188 · 5.6 1Panel：面板里的反向代理与证书
匹配词：api、dnspod、密钥、腾讯、讯云、账号

> ** → 顶部 **DNS 账户** → **创建**：填 **名称**（任意）、**类型**（你的 DNS 服务商，如腾讯云、阿里云、Cloudflare）和该服务商要求的 API 凭据。腾讯云类型填 **Secret ID** / **Secret Key**（在腾讯云控制台的访问管理 → API 密钥管理里创建；建议用只授权 DNSPod 权限的子账号）。v2.6.1 面板里「DNSPod」类型已标注被 lego v5 移除、不能用于申请/续签，腾讯云域名请选「腾讯云」。
> 2. 回到申请证书：验证方式选 **

## /Users/zhqznc/Documents/项目/网络与部署/从零部署个人博客到腾讯云.md:153 · 2.2 先在本机留一个能回去的版本
匹配词：密钥、腾讯、讯云

> 先确认待提交文件不含 `.env*`、密钥、私人原图、整个笔记库或缓存。模板已忽略 `dist/` 和 `node_modules/`；你若有额外本机文件，先补 `.gitignore`，不要靠私有仓库兜底。确认文件列表后再运行：

## /Users/zhqznc/Documents/项目/网络与部署/从零部署个人博客到腾讯云.md:279 · 4.2 建一个只负责发布的账户
匹配词：腾讯、讯云、账号

> **腾讯云 Linux 终端。** 先检查 `cat /etc/os-release` 和 `systemctl --version`，确认符合本章条件。下面 `WEBROOT` 是实际测试通过的目录；把示例换掉，再逐行检查。`blogdeploy` 是专用的 Linux 服务账户，不是服务器登录账号。

## /Users/zhqznc/Documents/项目/网络与部署/从零部署个人博客到腾讯云.md:292 · 4.2 建一个只负责发布的账户
匹配词：腾讯、讯云、账号

> 若 `useradd` 报账号已存在，先核对它确实是本教程的专用账号，再继续。`realpath` 输出必须是测试通过的绝对路径；若有链接或多余斜杠，把 `WEBROOT` 改成实际规范化路径后再验证。系统自带的 `gh` 如果太旧不认命令，按 [GitHub CLI 官方 Linux 安装说明](https://github.com/cli/cli/blob/trunk/docs/install_linux.md)安装，而不是装第三方上传插件。

## /Users/zhqznc/Documents/项目/网络与部署/从零部署个人博客到腾讯云.md:61 · 1. 在本机跑起原版博客
匹配词：策略、腾讯、讯云

> 装 pnpm。PowerShell 用 `npx.cmd` 明确选中命令，不必为了执行 `npx.ps1` 更改系统执行策略。[Microsoft 命令查找规则](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_command_precedence)

## /Users/zhqznc/Documents/项目/网络与部署/从零部署个人博客到腾讯云.md:264 · 4. 让腾讯云和 1Panel 自动更新网站
匹配词：密钥、腾讯、讯云

> 把 1Panel 的静态站点当成展示柜，它只读取已经排好的网页。这里用**出站拉取**：腾讯云每隔几分钟问 GitHub 有没有新成品，下载并核对后再放进展示柜。**不用给 GitHub 配置服务器 SSH 密钥，也不用为了自动部署放宽 SSH 入站。** 下文服务器命令以已有 1Panel、支持 `sudo` 的 Ubuntu 22.04/24.04 或 Debian 12 为例，需要 systemd 247 或更新版。先检查实际系统，不在 Mac 或 Windows PowerShell 里执行这些 Linux

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:47 · 1. 本地终端：先用 SSH 登录服务器
匹配词：密钥、腾讯、讯云

> 先确认密钥已绑定到实例。下面假设私钥在本地 `~/.ssh/tencent-blog.pem`；已有 SSH 配置的，也可以用你自己的可登录方式。

## /Users/zhqznc/Documents/项目/workspace/fuwari-astro-github-deploy/output/final_note.md:119 · 2.2 先在本机留一个能回去的版本
匹配词：密钥、腾讯、讯云

> 先确认待提交文件不含 `.env*`、密钥、私人原图、整个笔记库或缓存。模板已忽略 `dist/` 和 `node_modules/`；你若有额外本机文件，先补 `.gitignore`，不要靠私有仓库兜底。确认文件列表后再运行：


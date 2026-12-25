---
title: 从零部署个人博客到腾讯云：Astro、Fuwari 与 Caddy
tags: [个人博客, 云服务器, 静态网站]
created: 2026-12-24
updated: 2026-12-24
status: 已定稿
source_project: personal-blog-astro
---

# 从零部署个人博客到腾讯云：Astro、Fuwari 与 Caddy

**你已经装了 1Panel，就用 OpenResty 部署 Astro 博客，不用再装 Caddy。** 在电脑上把文章构建成 `dist/`，再把它上传到腾讯云；服务器只负责把网页发给访客，不需要运行 Node.js，也不需要数据库。

- **本地还没有博客：** [[#从零搭好本地博客：Windows 和 macOS|先在 Windows 或 Mac 上搭好博客]]。
- **本地已能预览、用 1Panel：** [[#用 1Panel 部署：OpenResty 静态网站|直接看面板部署步骤]]（推荐）。
- **不用面板：** [[#动手实践：从本地构建到 HTTPS 上线|看 Caddy 命令行方案]]。命令以 Ubuntu/Debian + systemd 为例，其他发行版不要照抄安装命令。

## 从零搭好本地博客：Windows 和 macOS

**第一次先做到：浏览器能打开 Fuwari 首页，你能改一篇文章。** 这部分全部在自己的电脑操作；还不用改域名，不用打开 1Panel，也不用登录腾讯云。下面先做共同的准备，再按你的系统选一组命令，**不需要两组都跑**。

### 1. 安装 Node.js，下载 Fuwari 模板

1. 打开本机终端，输入 `node --version`。如果找不到命令，可在 [Node.js 官方下载页](https://nodejs.org/en/download)选择 **Node.js 22 LTS**。Windows 选与你电脑架构匹配的 `.msi`（常见 PC 是 x64，ARM 设备选 ARM64）；Mac 选 `.pkg`。安装后关闭并重新打开终端，再检查一次。[Node.js 22 官方安装包](https://nodejs.org/download/release/latest-v22.x/)
2. 打开 [Fuwari 的 GitHub 仓库](https://github.com/saicaca/fuwari)，点 **Code → Download ZIP**。下载后先解压，把解压出来的**项目文件夹**改名为 `my-blog`，放在「下载」目录。不需要先注册 GitHub 或安装 Git。
3. 打开 `my-blog`：如果同一层能看到 `package.json` 和 `astro.config.mjs`，这就是博客项目目录。如果打开后只有一个 `fuwari-main` 子文件夹，要再进入一层。这不是 Obsidian 库，也不是服务器网站目录。

### 2. 启动博客：选你的系统

**Windows：打开 PowerShell。** 如果你的「下载」目录在 OneDrive 或别的盘，从资源管理器复制 `my-blog` 的实际完整路径，替换第一行。然后逐行运行；如果第一行就报错，先纠正路径，不要继续安装。

```powershell
Set-Location "$HOME\Downloads\my-blog"
Get-ChildItem package.json, astro.config.mjs
npx.cmd --yes pnpm@9.14.4 install
npx.cmd --yes pnpm@9.14.4 dev
```

Windows 这里显式运行 Node.js 附带的 `npx.cmd`。若 `npx` 报 `npx.ps1` 无法运行，照上面用 `npx.cmd`，不需要修改 PowerShell 执行策略。[Microsoft：PowerShell 的命令查找规则](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_command_precedence)

**macOS：打开「终端」。** 项目如果不在 Downloads，可以输入 `cd` 加一个空格，再把 `my-blog` 文件夹从 Finder 拖入终端，按回车。

```bash
cd "$HOME/Downloads/my-blog"
ls package.json astro.config.mjs
npx --yes pnpm@9.14.4 install
npx --yes pnpm@9.14.4 dev
```

前两行只是确认你在博客项目里；`install` 下载博客需要的工具包，第一次要联网。这里用 `npx` 调用[模板指定的 pnpm 版本](https://github.com/saicaca/fuwari/blob/main/package.json)，不用全局安装 pnpm。若你下载的新版本在 `package.json` 的 `packageManager` 里写了别的 pnpm 版本，把命令里的 `9.14.4` 相应替换。

**成功标志：**终端出现本地访问地址，通常是 `http://localhost:4321/`。用浏览器打开它，看到 Fuwari 首页就搭好了。终端必须保持运行；按 `Ctrl+C` 可以停止。这个地址只用于本地查看，别人还不能通过它访问你的博客。[Fuwari 启动与构建命令](https://github.com/saicaca/fuwari#getting-started)

### 3. 先改一篇文章，确认自己的修改有效

在 VS Code 用「打开文件夹」打开 `my-blog`。进入 `src/content/posts/`，打开一篇模板文章，先改一行正文并保存，再回浏览器看变化。站名和导航可以之后去 `src/config.ts` 改。想新建文章，在项目目录的另一个终端运行 `npx.cmd --yes pnpm@9.14.4 new-post hello`（Windows）或 `npx --yes pnpm@9.14.4 new-post hello`（Mac），再打开生成的 Markdown 文件。[Fuwari 创建文章](https://github.com/saicaca/fuwari#-getting-started)

### 4. 准备上线时：填正式域名，生成发布文件

**只在本地练习，可以先不填域名。** 确定正式地址后，打开项目里的 `astro.config.mjs`，找到 `site` 和 `base`。假设访客打开 `https://blog.example.com/` 就看到首页，在**原配置文件**里改成下面这样，其余内容保留：

```js
site: "https://blog.example.com/",
base: "/",
```

- `site` 是正式网址，把 `blog.example.com` 换成你自己的域名。它用于生成站点地图等链接，**不会替你解析域名或创建 1Panel 网站**。
- `base` 是**网址里的路径前缀**，不是磁盘目录。主页直接用域名打开就留 `/`；只有计划把整站放在 `https://blog.example.com/notes/` 时才考虑 `/notes`。[Astro 的 `site` 与 `base`](https://docs.astro.build/en/reference/configuration-reference/#site)

保存后，在项目目录生成要上传的网页。可以先在正在运行 `dev` 的窗口按 `Ctrl+C`，然后选对应的两条命令。第一条成功之后再执行第二条。

**Windows PowerShell：**

```powershell
npx.cmd --yes pnpm@9.14.4 build
npx.cmd --yes pnpm@9.14.4 preview
```

**macOS 终端：**

```bash
npx --yes pnpm@9.14.4 build
npx --yes pnpm@9.14.4 preview
```

**区别别搞反：**`dev` 是改文章时用的本地开发预览，`build` 才生成 `dist/`，`preview` 用来检查刚生成的网页。看到 `dist/index.html`，并且生产预览里的首页、文章、图片和搜索都正常，才进入后面的上传步骤。上线前检查 `dist/`、图片、RSS 和搜索结果没有私人资料，不上传整个项目或 Obsidian 库。

## 先搞清楚三个操作地点

把 `dist/` 想成已经印好的书：Markdown 文章、主题和构建工具是排版车间，腾讯云服务器是书架，**只把印好的书放上去**。正式名称是「静态部署」：构建工具事先把文章变成 HTML、CSS、JavaScript 和图片文件，访客打开网站时，服务器直接把现成文件发出去。

| 地点 | 做什么 | 看见什么算成功 |
| --- | --- | --- |
| **腾讯云控制台** | 查实例资料、管理入站规则，确认上线条件。 | 找到公网 IP、地域、系统和正确的网络控制入口。 |
| **本地终端** | 构建博客、预览网页。 | 出现 `dist/index.html`，预览里能看见首页和文章。 |
| **1Panel 或服务器终端** | 上传网页、设置网站目录和 HTTPS。 | 能用正式域名打开首页和文章。 |

域名像书店招牌，**DNS 解析**负责把招牌名称换成服务器的 IP 地址；**HTTPS**让浏览器建立加密连接，证书让浏览器核对访问的是不是这个域名。能登录服务器，不代表网站端口已开放；域名解析成功，也不代表证书和网页已就绪。每一层单独验收，排错会快很多。

如果还分不清域名、IP 和 DNS 记录，可以先看 [[网络与部署/域名概念入门/域名概念入门.md|域名概念入门]]，再回到你选的路线配置域名和 HTTPS。

## 上线前：确认服务器、域名和端口

在腾讯云控制台的实例详情记下 **实例类型、地域、系统镜像、公网 IPv4、登录账号**。不要凭 `4 核 4 GB` 判断它是 CVM 还是轻量应用服务器：两种实例的端口设置入口不同。登录账号也以实际镜像和控制台为准，不固定用 `root` 或 `ubuntu`。

| 实例类型 | 去哪里改入站规则 |
| --- | --- |
| CVM 云服务器 | 打开实例绑定的 [安全组](https://cloud.tencent.com/document/product/213/112610)，检查入站规则。 |
| Lighthouse 轻量应用服务器 | 打开实例详情的 [防火墙](https://cloud.tencent.com/document/product/1207/44577/)，检查或添加实例规则。 |

- **远程登录**：SSH 常用 TCP `22`，如果你的实例改过，用实际端口。管理入口尽量只允许自己的来源 IP，并使用已绑定的密钥。先试通新会话，再收紧旧规则；别在唯一能用的远程会话里贸然修改 SSH 和防火墙。[腾讯云 SSH 登录说明](https://cloud.tencent.com/document/product/213/35700)
- **公开网站**：准备正式上线时，允许公网访问 TCP `80` 和 `443`，并确认 Linux 的系统防火墙也放行。云端规则和系统防火墙是两道门，只开一道不够。不要为了排错放开全部端口，也不需要把本地开发端口或 Caddy 的管理端口公开。
- **域名与备案**：如果是中国大陆节点，正式用域名上线前先检查实例和域名的备案资格，并完成所需 ICP 备案；已有备案但接入商不同，先核对是否要做接入备案。用香港或海外节点不走中国大陆 ICP 备案流程。大陆站点上线后，按要求展示备案信息并办理公安备案。没有域名或备案没好，可以先本地构建和预览，暂不做公开解析与开放网站。[是否需要备案](https://cloud.tencent.com/document/product/243/19630) · [腾讯云备案流程](https://cloud.tencent.com/document/product/243/39038)

## 用 1Panel 部署：OpenResty 静态网站

**顺序：建静态网站 → 本地构建 → 上传 `dist/` 内容 → 绑域名和证书 → 验收。** OpenResty 只负责传输已生成的文件，换 Web 服务器不影响主题和动效。你的 4 核、4 GB、8 Mbps 实例可以先用这套方案，不必为第一版升级。

菜单以 1Panel v2 为例。还没有博客项目时，先[[#从零搭好本地博客：Windows 和 macOS|在自己的电脑跑起来]]；准备公开上线时再[[#上线前：确认服务器、域名和端口|核对地域、备案与端口]]。

### 1. 确认 OpenResty 运行，创建静态站点

1. **应用商店 → 已安装**：确认 OpenResty 正在运行；没有才安装。默认网站端口是 HTTP `80`、HTTPS `443`。[安装 OpenResty](https://docs.fit2cloud.com/1panel/user_manual/appstore/openresty/)
2. **网站 → 创建网站 → 静态网站**：主域名填 `blog.example.com`（换成真实域名，不带 `https://`），代号填 `blog`。还没有证书就先不启用 HTTPS。**不选**运行环境或反向代理，也不用创建数据库或 FTP 账号。[1Panel 创建静态网站](https://docs.fit2cloud.com/1panel/user_manual/websites/website-create/)

> [!warning] 端口被占用时先查已有服务
> 不要为了安装 OpenResty 就关停已有网站，也不要让 Caddy 和 OpenResty 同时监听同一个地址和端口。

### 2. 本地构建，在面板上传网页

先按[[#4. 准备上线时：填正式域名，生成发布文件|本地准备上线步骤]]检查 `site`、`base` 并构建。**已经有 `dist/index.html` 才继续上传**；如果只是运行了 `dev`，还没有生成上传所需的文件。

1. **本地**：确认首页、文章和搜索都能打开，检查没有私人文件，再退出预览。
2. **1Panel → 对应站点 → 配置 → 基本 → 网站目录**：记下**运行目录**，以你的面板显示为准。[1Panel 网站目录与默认文档](https://docs.fit2cloud.com/1panel/user_manual/websites/website-config-basic/)
3. **1Panel → 系统 → 文件**：把 `dist/` **里面的内容**打包，上传到运行目录以外的暂存位置；解压检查后，把公开产物按原有层级复制进运行目录。不上传源码或整个 Obsidian 库，不把压缩包留在公开目录。

```text
网站运行目录/
├── index.html      ← 首页在这一层，不是「运行目录/dist/index.html」
├── _astro/         ← 构建输出中有就完整保留
└── 其他文章、图片和搜索文件
```

**这一步做对的标志：**运行目录直接包含你生成的 `index.html`。若新站点有面板欢迎页，确认没有动到其他站点后再替换默认首页。遇到 `403`，检查默认文档和 OpenResty 用户的读取权限，不要用 `777`。

### 3. 域名解析、证书与 HTTPS 验收

1. **DNS 管理台**：核对上方的备案要求后，把 `blog` 的 A 记录指向腾讯云公网 IPv4。确认云端和系统防火墙均放行网站的 TCP `80/443`，先用 `http://你的域名` 打开首页。1Panel 的管理端口不是博客端口。
2. **1Panel → 网站 → 证书**：创建或选择 Let's Encrypt ACME 账户，申请覆盖博客域名的证书。走 HTTP 验证时，公网 TCP `80` 必须可达；可按需开启自动续签。[1Panel 申请证书](https://docs.fit2cloud.com/1panel/user_manual/websites/certificate-create/) · [HTTP 验证端口要求](https://letsencrypt.org/docs/challenge-types/#http-01-challenge)
3. **1Panel → 对应站点 → 配置 → 基本 → HTTPS**：选中已签发的证书并启用 HTTPS。先确认 HTTPS 可用，再启用 HTTP 跳转。[网站 HTTPS 配置](https://docs.fit2cloud.com/1panel/user_manual/websites/website-config-basic/)

**这一步做对的标志：**从外网打开 HTTPS 首页和一篇文章，刷新文章也能看到正文；图片和搜索正常；输入 HTTP 地址会跳到 HTTPS。

| 现象 | 先检查 |
| --- | --- |
| 出现面板欢迎页 | 域名是否绑定到正确站点，运行目录里是不是你构建的首页。 |
| 首页返回 `404` | `index.html` 是否多套了一层 `dist/`。 |
| 证书申请失败 | 域名是否指向正确公网 IP，TCP `80` 能否从外网访问。 |

### 4. 以后发文章：先备份，再发布

**改 Markdown → 本地构建并预览 → 备份 → 上传 → 从外网复查。** 备份放在公开运行目录之外，别只把新文件盖在旧目录里，否则已删除的文章可能还可以访问。

- **支持切换运行目录时**：先把新版放在当前公开目录之外的另一个可选目录，检查后切换；新版有问题就切回旧目录。
- **不支持切换时**：先备份，再完整替换站点文件；有问题就恢复旧文件。

无论用哪种方式，都不要回退到含有已撤下私人内容的版本。

**走完这一节就够了。** 已经在用 1Panel，不用再执行下面的 Caddy 命令。

## 动手实践：从本地构建到 HTTPS 上线

**以下是不用 1Panel 时的 Caddy 命令行方案。**

> [!note] Caddy 是什么？
> Caddy 是和 Nginx 同类的 Web 服务器。这里 **Astro 负责生成网页，Caddy 负责把网页发给访客**：你在本地把 Markdown 构建成 `dist/`，上传后告诉 Caddy 用哪个域名、从哪个目录读文件。[静态文件指南](https://caddyserver.com/docs/quick-starts/static-files)
>
> 正式域名指向服务器、相关端口可达且证书验证通过后，Caddy 能[自动申请和续期 HTTPS 证书](https://caddyserver.com/docs/automatic-https)。

下面的 `203.0.113.10`、`blog.example.com` 和 `ubuntu` 都是**示例**。把它们换成控制台上的真实信息。`r01` 是首次发布的版本名，以后换成 `r02`；不要把整页不同环境的命令一次性贴到同一个终端。只想理解原理可跳过代码；实际部署按下面顺序执行。

### 1. 本地终端：先用 SSH 登录服务器

先确认密钥已绑定到实例。下面假设私钥在本地 `~/.ssh/tencent-blog.pem`；已有 SSH 配置的，也可以用你自己的可登录方式。

```bash
SERVER_IP='203.0.113.10'
SSH_USER='ubuntu'
SSH_KEY="$HOME/.ssh/tencent-blog.pem"

chmod 600 "$SSH_KEY"
ssh -i "$SSH_KEY" "$SSH_USER@$SERVER_IP"
```

首次出现主机指纹时，先通过可信渠道核对再接受；如果曾经能登录、现在却提示主机身份变了，先查实例是否重装或 IP 是否换过，不要直接跳过校验。非默认端口在 `ssh` 后加 `-p 实际端口`。

进入后，下列命令是在**服务器终端**执行的：

```bash
id -un
cat /etc/os-release
sudo -v
sudo ss -ltnp
```

**成功标志：**当前账号和发行版都与你预期一致，且能获得所需的管理员权限。做完请 `exit` 回到本地终端，或保留远程窗口并另开一个本地窗口。

> [!warning] 先检查 80 和 443 是否已被占用
> 如果已有 Nginx、Apache、Caddy 或其他应用在监听，先理清旧站用途和端口归属；不要停止已有服务或覆盖原配置。下文假设这是一个你可以用来运行 Caddy 的实例。

### 2. 本地终端：创建博客并生成 `dist/`

还没创建博客时，先看[[#从零搭好本地博客：Windows 和 macOS|本地起步]]，确保能预览首页和文章；然后按[[#4. 准备上线时：填正式域名，生成发布文件|准备上线步骤]]设置正式地址并构建。拿到 `dist/index.html` 后再走下面的上传流程，不要在服务器终端重复安装构建工具。

**上传前再检查一次：**删掉不想保留的模板示例后重新构建；Obsidian 文章的双链、图片和附件先在本地预览核对。在 Mac 里可运行 `find ./dist -type l -print` 查看是否有符号链接；按本手册使用 `scp -r` 前，确认产物没有指向外部文件的符号链接，因为 `scp -r` 会跟随链接。[OpenSSH `scp` 手册](https://man.openbsd.org/scp)

### 3. 本地终端上传，服务器终端发布

先把 `dist` 放进登录用户自己的**暂存目录**，不直接覆盖正在访问的网站。下面在**本地终端**、博客项目目录内执行。如果换了本地终端，重新设置第 1 步的三个变量。暂存目录存在时这段会停止，不继续覆盖；失败重试可改用新的版本名，并在后续路径中保持一致。

```bash
ssh -i "$SSH_KEY" "$SSH_USER@$SERVER_IP" 'mkdir -p "$HOME/blog-upload" && mkdir "$HOME/blog-upload/r01"' &&
scp -i "$SSH_KEY" -r ./dist "$SSH_USER@$SERVER_IP:blog-upload/r01/"
```

自定义端口时，`ssh` 用小写 `-p`，`scp` 用大写 `-P`。上传后再次 SSH 进入服务器。下列命令在**服务器终端**执行，用新的版本目录接收产物，最后统一目录和文件权限：目录可进入、文件可读，但不是人人可写。不要为了消除权限错误使用 `chmod 777`。

```bash
test -f "$HOME/blog-upload/r01/dist/index.html" &&
sudo install -d -m 0755 /srv/blog/releases &&
sudo test ! -e /srv/blog/releases/r01 &&
sudo cp -R -- "$HOME/blog-upload/r01/dist" /srv/blog/releases/r01 &&
sudo find /srv/blog/releases/r01 -type d -exec chmod 0755 {} + &&
sudo find /srv/blog/releases/r01 -type f -exec chmod 0644 {} + &&
ls -l /srv/blog/releases/r01/index.html
```

**成功标志：**最后一行列出 `/srv/blog/releases/r01/index.html`，不是 `/srv/blog/releases/r01/dist/index.html`。如果提示目录已存在，不要直接覆盖或删除在线版本；先确认它是正在用的版本还是失败留下的目录，再选择一个没用过的版本名。

### 4. 服务器终端：安装 Caddy，指向刚上传的版本

以下适用于启用了发行版常规软件源、有 `caddy` 软件包的 Ubuntu/Debian。先检查上一节的端口占用，因为安装包可能立即启动服务。若没有安装候选版本，或使用其他发行版，转看 [Caddy 官方安装说明](https://caddyserver.com/docs/install)，不要随便添加第三方软件源。[Ubuntu 软件包](https://packages.ubuntu.com/noble/caddy) · [Debian 软件包](https://packages.debian.org/trixie/caddy)

```bash
sudo apt update
apt-cache policy caddy
sudo apt install caddy
caddy version
systemctl status caddy --no-pager
sudo -u caddy test -r /srv/blog/releases/r01/index.html && echo 'Caddy 可以读取首页'
```

确认实际发布条件及 DNS 后再加载正式域名配置，避免在解析未生效时反复试签。新站备份现有配置再编辑；如果同一个 Caddy 已经服务其他网站，只新增本站配置块，不替换原有块。

```bash
sudo cp /etc/caddy/Caddyfile "/etc/caddy/Caddyfile.pre-blog.$(date +%Y%m%d-%H%M%S)"
sudo nano /etc/caddy/Caddyfile
```

将以下站点块加入 `Caddyfile`，把 `blog.example.com` 换成你打算让访客访问的域名。`root` 要对准含首页的版本目录；`file_server` 才是把目录里的网页发给访客的开关。[静态文件指令](https://caddyserver.com/docs/caddyfile/directives/file_server) · [Caddy 服务用法](https://caddyserver.com/docs/running#linux-service)

```caddyfile
blog.example.com {
    root * /srv/blog/releases/r01
    file_server
}
```

### 5. 域名管理台与服务器终端：解析、重载、验收

在**实际托管域名 DNS 的服务商**添加记录。假设主域名为 `example.com`，主机记录填写 `blog`，记录类型选 `A`，记录值填写实例的公网 IPv4。只写 IP，不加 `https://`、端口或路径；如果服务器没有对外可用的 IPv6，不新增 `AAAA`，同时确认这个子域没有错误的旧 IPv6 解析。先在**本地终端**核对 `nslookup blog.example.com`（或 `dig +short A blog.example.com`）返回预期 IP。[云解析 DNS 说明](https://cloud.tencent.com/document/product/302/2589)

确认腾讯云入站 TCP 80/443 和 Linux 防火墙都配好。如服务器的 Ubuntu UFW **已经启用**，用 `sudo ufw status` 检查规则，再按需要运行 `sudo ufw allow 80/tcp` 与 `sudo ufw allow 443/tcp`。如果不认识当前防火墙，先核对发行版或镜像文档，不为放行两个端口而关闭防火墙或对远程服务器贸然启用一套新规则。

回到**服务器终端**，检查配置通过再重载；不要每次改配置都停服务。如果服务没运行，先看日志找原因，解决后再启动。

```bash
sudo caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile &&
sudo systemctl reload caddy
sudo journalctl -u caddy -n 80 --no-pager
```

配置校验通过只说明这一份配置能被加载，不能证明公网和证书已经正常。正式域名、DNS、网站端口和服务都就绪后，Caddy 才能按默认配置申请和续期证书。[Caddy 自动 HTTPS](https://caddyserver.com/docs/automatic-https) · [配置校验](https://caddyserver.com/docs/command-line#caddy-validate)

最后回到**本地终端或换手机流量从外网测试**：

```bash
BLOG_HOST='blog.example.com'
curl -I "http://$BLOG_HOST/"
curl -fsS -o /dev/null -w '%{http_code}\n' "https://$BLOG_HOST/"
```

**成功标志：**HTTP 返回跳转到 HTTPS，HTTPS 首页返回 `200` 且浏览器没有证书警告。再点进一篇文章、刷新文章深链接、打开图片并试一次站内搜索。发现证书报错时不要用 `curl -k` 把错误压掉，那样没有验证安全连接。[curl 参数说明](https://curl.se/docs/manpage.html)

## 打不开时，按错误位置排查

| 症状 | 先看什么 |
| --- | --- |
| `ssh` 一直超时 | 核对实例运行状态、公网 IP、SSH 端口、云端入站规则和系统防火墙。若报 `Permission denied`，连接已经到了认证阶段，先查账号、密钥或绑定关系，不是继续开端口。 |
| 域名查不到或查到旧 IP | 检查记录是否加在正确的 DNS 管理商，`blog` 是否拼错，再核对原有 `A` 或 `AAAA`。改完以实际查询结果为准，不靠反复刷新猜测。 |
| 域名能解析，但 HTTPS 失败 | 先看 `systemctl status caddy`，再查 `journalctl` 中与该域名相关的错误。确认公网 80/443 可达、没有被其他服务占用、配置中的域名和解析一致。遇到临时签发问题先查日志，不连续重启或反复试签。 |
| HTTPS 正常，但首页 404 | 先查 `root` 和 `index.html` 是否在同一层，再用 `sudo -u caddy test -r` 检查实际权限。若只坏在某篇文章或资源，再核对它在构建产物里的路径和 Astro 的站点路径设置。 |
| 首页正常，文章样式或搜索坏了 | 先用本地生产预览复现。如果本地正常，核对是否传了整个 `dist/`，而不是只传 `index.html`，并在浏览器看失败请求所指的文件是否真的存在。 |

如果这些检查还不能定位，用**一个具体失败现象**找帮助，例如“SSH 正常，域名 A 记录正确，Caddy 日志显示 443 被占用”。带上脱敏的错误行，别贴私钥、账号密码或完整云控制台截图。

## 以后发文章：新建一版，不覆盖旧版

第一次上线后，发文章不是重新装服务。**改 Markdown → 本地重新构建 → 上传到新的版本目录 → 检查内容和权限 → 切换网站目录 → 验收。** 举例：用第 3 步把目录名里的 `r01` 改成 `r02`，确认 `/srv/blog/releases/r02/index.html` 存在。然后只把本站 Caddyfile 的 `root` 从 `r01` 改成 `r02`，按第 5 步校验并重载。域名、证书、Caddy 的数据目录都不用改。

如果新版打不开或内容不对，把 `root` 改回 `r01`，重新校验、重载，然后从外网确认原首页和文章恢复。新旧目录分开，已从新版删掉的文件就不会因为覆盖式上传而留在线上；但如果旧版含有必须撤下的隐私内容，**不要回退到含该内容的版本**。旧版本只留在独立目录，不放进正在对外提供的目录下。

建议先用测试文章做一次 `r01 → r02 → r01` 演练，不等到正式故障才尝试。能验证新版出现、旧版恢复，就已经跑通最重要的更新闭环。**这之后再换封面和动效**，改坏了也有上一版可恢复。

## 更新记录

- 2026-12-24：在开头补充 Caddy 的用途、与 Astro 的分工和自动 HTTPS 的条件。
- 2026-12-24：补充 1Panel + OpenResty 静态网站路线，包含建站、上传、HTTPS、验证与更新。
- 2026-12-24：把 1Panel 作为主阅读路线，拆分操作与验收，Caddy 改为可跳过的备选。
- 2026-12-24：补齐 Windows 与 macOS 的本地搭建、首篇文章、域名配置和生产构建；两条上线方案共用本地起步。

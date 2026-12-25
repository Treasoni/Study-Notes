## 用 1Panel 部署：OpenResty 静态网站

**已经在用 1Panel，就走这条路线，不用再装 Caddy。** 1Panel 是点菜单、改配置的面板；OpenResty 是它用来把网页发给访客的 Web 服务器。Astro 仍在本地生成 `dist/`。换成 OpenResty 不会改变主题、动画或深浅色效果。下列菜单以 1Panel v2 官方文档为准；如果你的版本布局不同，找对应的「网站」「文件」「证书」入口即可。

### 1. 确认 OpenResty 运行，创建静态站点

在 **应用商店 → 已安装** 看 OpenResty 是否正常运行；没有才去应用商店安装。首次安装默认使用 HTTP `80`、HTTPS `443`。如果提示端口被占用，先弄清是哪个已有服务在占用，别直接停旧站，也不要让 Caddy 和 OpenResty 同时抢同一个监听地址和端口。[安装 OpenResty](https://docs.fit2cloud.com/1panel/user_manual/appstore/openresty/)

进入 **网站 → 创建网站 → 静态网站**。主域名填 `blog.example.com`（换成你的真实域名，不带 `https://`），代号可以填 `blog`。如果此时还没有证书，先不启用 HTTPS。默认静态部署不选「运行环境」或「反向代理」，不用创建数据库或 FTP 账号。[1Panel 创建静态网站](https://docs.fit2cloud.com/1panel/user_manual/websites/website-create/)

### 2. 本地构建，在面板上传网页

在**本地博客项目**把 `astro.config.mjs` 的 `site` 改为正式地址，例如 `https://blog.example.com`。若部署在该子域名的根路径，保留默认 `base`，不要填之前项目用过的子路径。然后执行：

```bash
pnpm build && pnpm preview
```

先确认能预览首页、文章和搜索，检查无私密文件，再停止预览。在 1Panel 打开该站点的 **配置 → 基本 → 网站目录**，记下当前**运行目录**，以面板显示为准，不照抄服务器路径。选中 `dist/` **里面的内容**打包，通过面板的 **系统 → 文件** 上传到运行目录之外的暂存位置、解压并检查，再把所有公开产物复制进运行目录。保留文件和子目录原来的层级，不公开压缩包、源码或整个 Obsidian 库。[1Panel 网站目录与默认文档](https://docs.fit2cloud.com/1panel/user_manual/websites/website-config-basic/)

```text
网站运行目录/
├── index.html      ← 首页在这一层，不是「运行目录/dist/index.html」
├── _astro/         ← 构建输出中有就完整保留
└── 其他文章、图片和搜索文件
```

若新站点有面板生成的欢迎页，确认这是你刚创建的站点后，用新产物替换那个默认首页。若出现 403，先看面板的「默认文档」是否包含 `index.html`，再确认 OpenResty 的运行用户能进入目录并读取文件；不要直接给目录 `777` 权限。

### 3. 域名解析、证书与 HTTPS 验收

按上方「上线前」核对备案条件和腾讯云入站规则后，到域名 DNS 管理台添加 `blog` 的 **A 记录**，值填服务器公网 IPv4。确认域名指向预期地址，云端防火墙和系统防火墙都允许网站的 TCP `80/443`，先用 `http://你的域名` 验收首页。不要把 1Panel 的管理端口当成博客端口。

进入 **网站 → 证书**，先建或选一个 **Let's Encrypt ACME 账户**，再申请覆盖博客域名的证书。公网 TCP `80` 可达时可用 **HTTP 验证**，并按需勾选自动续签。签发成功后，回到 **网站 → 对应站点 → 配置 → 基本 → HTTPS**，选中已签发的证书并启用 HTTPS。先确认 `https://你的域名` 能正常打开，再打开 HTTP 跳转 HTTPS。[1Panel 申请证书](https://docs.fit2cloud.com/1panel/user_manual/websites/certificate-create/) · [HTTP 验证的端口要求](https://letsencrypt.org/docs/challenge-types/#http-01-challenge) · [网站 HTTPS 配置](https://docs.fit2cloud.com/1panel/user_manual/websites/website-config-basic/)

**验收顺序：**外网打开 HTTPS 首页 → 打开并刷新一篇文章的直链 → 检查图片和站内搜索 → 从 HTTP 打开同一地址，确认会跳转 HTTPS。看到欢迎页先查访问的域名是否绑定到这个站点、运行目录里是不是你的 `index.html`；看到 404 先查 `dist/` 是否多套了一层；证书签发失败先查域名解析和公网 TCP `80`。

### 4. 以后发文章：先备份，再发布

改 Markdown → 本地重跑 `pnpm build` 和预览 → 备份线上站点文件到**公开运行目录之外** → 上传新版完整产物 → 复查首页和文章。尽量别只把新版文件盖在旧目录上，否则被删掉的旧文章仍可能通过原链接访问。如果你的面板版本支持，且能把新版放在**当前公开目录之外**的另一个可选版本目录，就在「网站目录」里切换运行目录；上线异常时切回上一版。否则先备份、再用新产物完整替换站点文件，出错就恢复旧文件。不要回退到含有已撤下私人内容的版本。

**走完这条路线即可。** 下面的 Caddy 命令行流程只为不用面板、想直接管理 Web 服务器时保留，不需要两套都做。

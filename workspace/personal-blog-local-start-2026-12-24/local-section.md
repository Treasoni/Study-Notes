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

### 4. 准备上线时：填正式域名，生成 `dist/`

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

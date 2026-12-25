---
title: 从零搭建 Fuwari 个人博客：Mac 与 Windows 二次开发，GitHub 自动部署到腾讯云
tags: [个人博客, Astro, Fuwari, GitHub-Actions, 腾讯云]
created: 2026-12-24
updated: 2026-12-25
status: 已定稿
source_project: fuwari-astro-github-deploy
---

# 从零搭建 Fuwari 个人博客：Mac 与 Windows 二次开发，GitHub 自动部署到腾讯云

**先在 Mac 或 Windows 跑起原版 Fuwari，再用 Claude Code 或 Codex 做一次小改动。** 推到 GitHub 后由 Actions 构建网页，腾讯云主动拉取成品，最后让 1Panel 的 OpenResty 把博客发给访客。第一次上线后再改一行文章、推一次，确认不手动上传也会更新。

| 在哪里做 | 做什么 | 做对时看到什么 |
| --- | --- | --- |
| 自己的电脑 | 装原版、写文章、改主题 | 本地首页和文章能打开，构建生成 `dist/index.html` |
| GitHub | 保存源码、自动构建 | `Build blog` 成功，有 `blog-dist` |
| 腾讯云 + 1Panel | 取构建产物、提供网页 | 用 HTTPS 打开首页，公网版本与提交号吻合 |

**零基础入口：从第 1 节开始，Mac 和 Windows 的本地命令只选一套。** 如果尚无域名、备案或服务器权限，先完成前三节；本地搭建和 GitHub 构建不必等网站上线。第 4 节是一次性的服务器设置，第一次先演练；以后发文通常只重复第 5 节。

> [!tip] 分清构建和发布
> `dist/` 是成品，Actions 绿灯代表成品做好了。只有腾讯云下载成功、而且你的域名指向这份成品，访客才会看到新版。

## 目录

1. [[#1. 在本机跑起原版博客|本机跑起原版博客]]
2. [[#2. 把模板改成自己的博客|写文章、改外观和用 AI 改页脚]]
3. [[#3. 让 GitHub 产出可以发布的网页|GitHub Actions 构建]]
4. [[#4. 让腾讯云和 1Panel 自动更新网站|1Panel 与服务器自动部署]]
5. [[#5. 验证第二次部署并练习回退|验证更新、排错和回退]]

## 1. 在本机跑起原版博客

把 Fuwari 想成已经排好版的博客模板；**Astro** 是把文章和模板排成网页的工具。**Node.js** 负责在电脑上运行构建工具，**pnpm** 负责按清单安装这些工具的依赖。第一步只看本机，不碰 GitHub 或腾讯云。

1. 安装 [Node.js 22.x 的当前补丁版](https://nodejs.org/download/release/latest-v22.x/)和 [Git](https://git-scm.com/downloads)。按系统和 CPU 架构选安装包，装完重开终端。Windows 用 **PowerShell**；macOS 用「终端」。`node --version` 应显示 `v22.x.x`，`git --version` 应显示 Git 版本。如果已有工具但版本不同，先确认当前终端用的是哪个版本，不必为了本教程移除原有工具。
2. 下载 [Fuwari 原版 ZIP（固定修订）](https://github.com/saicaca/fuwari/archive/6d39b0dec41282e7852e23e032998a5789abee28.zip)，先解压，再把含 `package.json`、`pnpm-lock.yaml`、`astro.config.mjs` 的那一层改名为 `my-blog-clean`，放入个人主目录下的 `Downloads`。如果 Downloads 在 OneDrive 或别的盘，把命令第一行换成真实路径。已有旧项目先保留，不覆盖。

这份 [Fuwari 快照](https://github.com/saicaca/fuwari/commit/6d39b0dec41282e7852e23e032998a5789abee28) 用 Astro `5.13.10` 和 pnpm `9.14.4`。`package.json` 是依赖清单，`pnpm-lock.yaml` 是已经选好的具体版本；[`--frozen-lockfile`](https://pnpm.io/cli/install#--frozen-lockfile) 不让安装时改写后者。**不要执行 `pnpm update`、`astro upgrade` 或删锁文件**来处理安装失败。

**macOS：**

```bash
cd "$HOME/Downloads/my-blog-clean" &&
ls package.json pnpm-lock.yaml astro.config.mjs &&
npx --yes pnpm@9.14.4 install --frozen-lockfile &&
npx --yes pnpm@9.14.4 dev
```

**Windows PowerShell：**

```powershell
Set-Location "$HOME\Downloads\my-blog-clean" -ErrorAction Stop
Get-Item package.json, pnpm-lock.yaml, astro.config.mjs -ErrorAction Stop
npx.cmd --yes pnpm@9.14.4 install --frozen-lockfile
if ($LASTEXITCODE -ne 0) { throw '安装失败，先看终端报错' }
npx.cmd --yes pnpm@9.14.4 dev
```

`npx` 只是临时调用指定版本的 pnpm，不需要全局安装 pnpm。PowerShell 用 `npx.cmd` 明确选中命令，不必为了执行 `npx.ps1` 更改系统执行策略。[Microsoft 命令查找规则](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_command_precedence)

**验收一：**打开终端显示的地址，通常是 `http://localhost:4321/`。看到 Fuwari 首页，再点开一篇示例文章。`npm warn Unknown project config` 本身不等于安装失败。若出现 `LegacyContentConfigError` 或要求安装 `@astrojs/markdown-remark`，先核对你是不是进了旧的 Astro 7 项目；不要边看旧目录边补包。[Astro 6](https://docs.astro.build/en/guides/upgrade-to/v6/#removed-legacy-content-collections) / [Astro 7 迁移说明](https://docs.astro.build/en/guides/upgrade-to/v7/)

**验收二：生成成品网页，再在本机打开检查。** `dev` 看的是开发中的博客；`build` 把文章和模板生成到 `dist/`，`preview` 才是用浏览器检查这份成品。下面的命令在电脑的终端里运行，不是在浏览器或 Obsidian 里。

1. **停掉 `dev`。** 回到刚才运行 `dev` 的「终端」（Mac）或 PowerShell（Windows），按 **Ctrl + C**（Mac 用 Control 键，不是 Command 键）。看到可以再次输入命令就行。如果已关掉窗口，直接开一个新的。
2. **确认你在 `my-blog-clean` 文件夹里。** Mac 输入 `pwd`，Windows 输入 `Get-Location`，看显示的路径是不是你刚才运行 `dev` 的博客目录。如果不是，先切换过去：放在「下载」时，Mac 用 `cd "$HOME/Downloads/my-blog-clean"`，Windows 用 `Set-Location "$HOME\Downloads\my-blog-clean"`；放在 Mac 的「文稿 → 博客」时，用 `cd "$HOME/Documents/博客/my-blog-clean"`。放在别处就改成实际路径。如果提示找不到目录，先不要继续。
3. **运行构建，确认首页文件已生成。** 按系统复制下面一条，回车后等它跑完：

   **macOS**

   ```bash
   npx --yes pnpm@9.14.4 build
   ```

   **Windows PowerShell**

   ```powershell
   npx.cmd --yes pnpm@9.14.4 build
   ```

   构建成功后，Mac 输入 `ls dist/index.html`，Windows 输入 `Get-Item .\dist\index.html`。能列出 `index.html`，就找到了成品首页。如果构建失败，先看终端最后几行报错，不要接着预览。

4. **在浏览器里检查成品。** 在同一个终端运行对应命令：

   **macOS**

   ```bash
   npx --yes pnpm@9.14.4 preview
   ```

   **Windows PowerShell**

   ```powershell
   npx.cmd --yes pnpm@9.14.4 preview
   ```

   这次不要等命令结束。把终端实际显示的地址（例如 `http://localhost:4321/`）复制到浏览器地址栏。能打开 Fuwari 首页、再点开一篇示例文章，就通过了。看完回终端按 **Ctrl + C**，只会停止预览，不会删除 `dist/`。这一步没有把网页上传到腾讯云。

原版跑通后，再从旧博客复制你自己的文章和相对配图；不要复制旧配置、依赖目录或锁文件。原版在 Mac 上已实测通过；Windows 命令按 PowerShell 写，尚未在 Windows 实机执行。

## 2. 把模板改成自己的博客

先用模板提供的配置改站名，再让 AI 改一个真正的 Astro 组件。这样出了问题，容易分清是配置没填对，还是代码改坏了。

### 2.1 写第一篇文章、改站名

用编辑器打开 `my-blog-clean`，不是它的上一级，也不是 Obsidian 库。另开终端，在项目目录运行对应一行；`new-post` 是 Fuwari 提供的建文章命令。[Fuwari 上手说明](https://github.com/saicaca/fuwari#getting-started)

```bash
# macOS
npx --yes pnpm@9.14.4 new-post first-post/index
```

```powershell
# Windows PowerShell
npx.cmd --yes pnpm@9.14.4 new-post first-post/index
```

**封面图不是必需的。** 示例中的 `image` 指的是这篇文章的封面。Fuwari 会把它显示在首页的文章卡片上，也会在文章页上方显示。它不是插在正文里的图片，也不是整个博客的背景。

- **想加封面：** 把一张 JPEG 图片命名为 `cover.jpg`，放在 `src/content/posts/first-post/`，和 `index.md` 放在一起。`image: ./cover.jpg` 里的 `./` 表示「从 `index.md` 所在的文件夹找」，所以文件名、大小写和扩展名要对得上。
- **暂时不加封面：** 不用准备图片，把下面示例中的 `image: ./cover.jpg` 整行删掉，就能先写一篇纯文字文章。

打开 `src/content/posts/first-post/index.md`，写入下面内容。两个 `---` 中间叫 **frontmatter**，也就是标题、日期、封面这些文章信息。日期可改成实际发布日期。

```markdown
---
title: 我的第一篇博客
published: 2026-12-25
description: 用 Fuwari 搭建个人博客的第一天
image: ./cover.jpg
tags: [博客]
category: 实战
draft: false
---

这是我的第一篇博客。下一步，我要让它从 GitHub 自动上线。
```

**改站名、署名和顶部菜单。** `index.md` 只管当前这篇文章，`src/config.ts` 管整个博客。用编辑器打开 `my-blog-clean`，在左侧文件列表展开 `src`，打开 `config.ts`。先找下面这几组已有设置，不要用示例替换整份文件。

| 在 `config.ts` 里找 | 改了以后在哪儿看 | 示例值 |
| --- | --- | --- |
| `siteConfig` → `title` | **站名**：显示在网页左上角和浏览器标签页。点左上角站名会回到首页。 | `小周的学习笔记` |
| `siteConfig` → `subtitle` | **一句话介绍博客写什么**。这版模板会把它接在首页浏览器标签页的站名后面，不会显示在网页左上角的站名下方。 | `记录编程、部署和踩坑` |
| `siteConfig` → `lang` | **默认界面语言**。设为 `zh_CN` 后，模板自带的菜单等用简体中文，不会翻译文章正文。 | `zh_CN` |
| `profileConfig` → `name` | **公开署名**：显示在头像旁的个人资料卡上，也用于页脚。可以用昵称。 | `小周` |
| `profileConfig` → `bio` | **一句自我介绍**：显示在个人资料卡的署名下方。副标题介绍博客，简介介绍写博客的人。 | `一边学编程，一边把踩过的坑记下来。` |

**第一次先只改站名。** 在 `siteConfig` 里找到 `title: "Fuwari",`，只把引号里的 `Fuwari` 改成 `小周的学习笔记`，保留引号和逗号。保存后用第一章的 `dev` 命令打开首页；如果 `dev` 已经开着，直接回浏览器刷新。先看左上角和浏览器标签页的站名是否变了，再改其他项。按表里的示例改完后，首页标签页会显示「小周的学习笔记 - 记录编程、部署和踩坑」。

**顶部菜单的 GitHub 只是一个链接，不负责上传或部署。** 在 `navBarConfig` 的 `links` 里找到 `name: "GitHub"` 那一项：想让访客点过去看你的 GitHub，就把该项的 `url` 改成你的公开地址；不想显示，就删掉这项的整组 `{ ... },`，别删首页、归档和关于。如果头像旁也有 GitHub 图标，那是 `profileConfig.links` 里的另一项，要分开改。[模板的配置文件](https://github.com/saicaca/fuwari/blob/6d39b0dec41282e7852e23e032998a5789abee28/src/config.ts)

**保存后自己验收。** 打开首页，核对左上角站名、浏览器标签页、个人资料卡和顶部导航。再从首页点开新文章；如果加了封面，确认图片能显示。

第一次提交前，把不打算公开的样例文章移到博客项目外备份。`draft: true` 能让文章不进入正式构建，但不能把已经提交的源文件从 Git 历史里删掉。

### 2.2 先在本机留一个能回去的版本

Git 的 **commit** 像给一批修改拍快照。用 Finder 或资源管理器把模板自带的 `.github/workflows/biome.yml` 和 `build.yml` 移到项目外另存：它们是上游检查，这篇教程会写自己的发布流程。两个系统的 Git 命令相同，以下在全新项目根目录执行。

```bash
git init -b main
git status --short --untracked-files=all
```

先确认待提交文件不含 `.env*`、密钥、私人原图、整个笔记库或缓存。模板已忽略 `dist/` 和 `node_modules/`；你若有额外本机文件，先补 `.gitignore`，不要靠私有仓库兜底。确认文件列表后再运行：

```bash
git add -- .
git diff --cached --stat
git diff --cached
git commit -m "Set up my Fuwari blog"
```

差异页按 `q` 退出。若 Git 要求作者身份，在**这个仓库**里用 `git config user.name "你的公开署名"` 和 `git config user.email "你选择公开的邮箱"`，或填 GitHub 提供的 `noreply` 邮箱，再提交。此时没有推到网络。[GitHub 上传本地项目指南](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)

### 2.3 让 Claude Code 或 Codex 改一次页脚

二选一。按 [Claude Code 安装说明](https://code.claude.com/docs/en/setup) 或 [Codex CLI 说明](https://learn.chatgpt.com/docs/codex/cli) 装好工具、登录，然后在这个博客目录运行 `claude` 或 `codex`；不用两套都装。先用 `git switch -c footer-note` 新建分支（与 `main` 隔开的改动副本）。把下面这段发给你选的工具：

```text
先说明计划，再只改 src/components/Footer.astro。
在现有页脚里加一行「这里记录我的学习与实践」。保持原来的布局、RSS、Sitemap 和 Astro/Fuwari 链接。
不加依赖、不升级模板、不修改锁文件或部署配置、不接触凭据、不提交、不推送。
完成后告诉我改了哪一段以及我如何本地验证。
```

以后要让规则在每次打开项目时都生效，可以把上面的限制写进博客根目录的 [`CLAUDE.md`](https://code.claude.com/docs/en/memory) 或 [`AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md)，只写规则，不放秘密。不要在整个文档目录启动 AI，也不要给它部署令牌。

**自己验收，不看 AI 的「已完成」就提交：**`git status --short` 应只看到页脚改动；用 `git diff -- src/components/Footer.astro` 看实际修改。开 `dev` 翻到页脚，确认首页和文章页都能看到新文案、原有链接仍在。再按第一章对应系统的命令跑 `build`。验收通过后：

```bash
git add -- src/components/Footer.astro
git commit -m "Add a personal footer note"
git switch main
git merge --ff-only footer-note
```

如果结果不满意，先停在分支检查差异，不要合并。这就是以后每次二次开发的基本动作：小改动 → 本机验证 → 自己合并。

## 3. 让 GitHub 产出可以发布的网页

**GitHub Actions** 像一位只负责施工的工人：你把已检查的修改推到 `main`，它在 GitHub 提供的临时电脑上安装依赖并构建。它把 `dist/` 打包成一次构建的**产物（artifact）**。这时还没上线，腾讯云下一章来取这份成品。

### 3.1 填正式地址，写构建流程

在 `astro.config.mjs` 原位置修改 `site` 和 `base`，其余配置保留。下面假设博客用独立子域名，网址打开就是首页。`blog.example.com` 只是占位，不要原样提交：

```js
site: "https://blog.example.com/",
base: "/",
```

`site` 用于 RSS、站点地图等链接；`base` 是网址里的路径前缀，不是服务器的文件夹。改完再跑一次本机构建并预览；检查首页、文章、封面和 `dist/` 中没有不打算公开的文件。[Astro `site` 配置](https://docs.astro.build/en/reference/configuration-reference/#site)

新建 `.github/workflows/blog.yml`，完整复制下面内容。Windows 保存成 UTF-8，确认文件扩展名是 `.yml` 而不是 `.yml.txt`。这是 Linux 构建脚本，Mac、Windows 用户写同一份，不要把里面的 `npx` 改成 `npx.cmd`。

```yaml
name: Build blog
on:
  push:
    branches: [main]

permissions:
  contents: read

concurrency:
  group: blog-main
  cancel-in-progress: true

jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd # v6.0.2
        with:
          persist-credentials: false
      - uses: actions/setup-node@48b55a011bda9f5d6aeb4c2d9c7362e8dae4041e # v6.4.0
        with:
          node-version: '22'
      - name: Install and build
        run: |
          npx --yes pnpm@9.14.4 install --frozen-lockfile
          npx --yes pnpm@9.14.4 build
          test -s dist/index.html
          printf '%s\n' "$GITHUB_SHA" > dist/__build.txt
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: blog-dist
          path: dist/
          if-no-files-found: error
          retention-days: 14
          overwrite: true
```

工作流只上传网页，不需要服务器地址、SSH 密钥或 1Panel 密码。`__build.txt` 是有意公开的源码提交号，不含密码，用来确认公网显示的版本；其他本地配置不进产物。固定动作的完整提交哈希是为避免版本标签移动；这些版本分别来自 [checkout](https://github.com/actions/checkout/releases/tag/v6.0.2)、[setup-node](https://github.com/actions/setup-node/releases/tag/v6.4.0)、[upload-artifact](https://github.com/actions/upload-artifact/releases/tag/v7.0.2)。[GitHub Actions 安全说明](https://docs.github.com/en/actions/reference/security/secure-use)

### 3.2 第一次推送到独立仓库

在 GitHub 新建仓库，示例名 `my-blog`，建议先选 **Private**，不勾选添加 README、许可证或 `.gitignore`，因为本地已经有第一次提交。复制页面给的 HTTPS 地址。以下两种本地系统通用，先检查当前分支必须是 `main`，替换 `OWNER` 后再推送：

```bash
git status --short
git branch --show-current
git add -- astro.config.mjs .github/workflows/blog.yml
git diff --cached
git commit -m "Build the blog on GitHub Actions"
git remote add origin https://github.com/OWNER/my-blog.git
git push -u origin main
```

若已有 `origin`，先 `git remote -v` 核对它指向哪个仓库，不要覆盖或强推；认证选择 Git 提供的浏览器登录或凭据管理流程，不要把个人访问令牌放进 URL。GitHub 的 **Actions → Build blog** 显示成功后，在此次运行页面确认有 `blog-dist`。绿色只证明构建成功，**公网有更新要等第四章**。源码仓库私有也不会替你保护最终的公开网页。[GitHub 上推已有代码](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)

## 4. 让腾讯云和 1Panel 自动更新网站

把 1Panel 的静态站点当成展示柜，它只读取已经排好的网页。这里用**出站拉取**：腾讯云每隔几分钟问 GitHub 有没有新成品，下载并核对后再放进展示柜。**不用给 GitHub 配置服务器 SSH 密钥，也不用为了自动部署放宽 SSH 入站。** 下文服务器命令以已有 1Panel、支持 `sudo` 的 Ubuntu 22.04/24.04 或 Debian 12 为例，需要 systemd 247 或更新版。先检查实际系统，不在 Mac 或 Windows PowerShell 里执行这些 Linux 命令。

### 4.1 先用一张测试页确认 1Panel 的目录

不熟悉域名、IP 和 A 记录的区别，可以先看 [[网络与部署/域名概念入门/域名概念入门.md|域名概念入门]]。

1. 看腾讯云实例实际地域。中国大陆节点公开上线前先按[腾讯云备案指引](https://cloud.tencent.com/document/product/243/39038)核对备案或接入要求。具备条件后，在域名 DNS 添加指向该实例公网 IPv4 的 `A` 记录；没有已验证的 IPv6 不加 `AAAA`。CVM 安全组或轻量应用服务器防火墙、系统防火墙只按需放行访客的 `80/443`，不要动管理端口的权限。[腾讯云安全组说明](https://cloud.tencent.com/document/product/213/15377)
2. **1Panel 网页** → 网站 → 创建网站 → **静态网站**，填博客域名，给它独立代号，例如 `my-blog`。在该站的「配置 → 网站目录」看根目录和运行目录，在「默认文档」确认 `index.html`。面板实际取文件的文件夹叫 **文档根目录**。如果配置里显示的是 OpenResty **容器内**路径，用网站列表的目录链接到文件管理器核对实际的**宿主机**路径，不能把容器路径照抄进脚本。[创建静态网站](https://1panel-dev.github.io/docs/v2/user_manual/websites/website_create/) · [目录和默认文档](https://1panel-dev.github.io/docs/v2/user_manual/websites/website_config_basic/)
3. 用面板文件管理器，在该文档根目录创建 `where-am-i.txt`，内容写 `my-blog-test`，从浏览器访问你域名的 `/where-am-i.txt`。在腾讯云终端也能用绝对路径读到同一个文件才继续。这一步能发现「文件放到了另一层目录」「域名进了别的网站」等问题。证书模块按指引申请或导入匹配域名的证书，绑定到该静态站；从公网确认 HTTPS 测试页正常再启用跳转。[1Panel 证书申请](https://1panel-dev.github.io/docs/v2/user_manual/websites/certificate_create/)

> [!warning] 只对新建、专用的博客文档根目录启用自动镜像
> 同步会删除不在新版产物里的旧网页，例如刚才的测试页。不要选 1Panel 安装目录、整个 `sites`、别的网站或有手工上传内容的共用目录。不要把备份、凭据、源代码放进去。

### 4.2 建一个只负责发布的账户

**腾讯云 Linux 终端。** 先检查 `cat /etc/os-release` 和 `systemctl --version`，确认符合本章条件。下面 `WEBROOT` 是实际测试通过的目录；把示例换掉，再逐行检查。`blogdeploy` 是专用的 Linux 服务账户，不是服务器登录账号。

```bash
sudo apt update
sudo apt install gh rsync acl
gh --version
sudo useradd --system --user-group --no-create-home --shell /usr/sbin/nologin blogdeploy

WEBROOT='/改成你刚验证通过的宿主机文档根目录'
sudo realpath -e -- "$WEBROOT"
sudo cat -- "$WEBROOT/where-am-i.txt"
```

若 `useradd` 报账号已存在，先核对它确实是本教程的专用账号，再继续。`realpath` 输出必须是测试通过的绝对路径；若有链接或多余斜杠，把 `WEBROOT` 改成实际规范化路径后再验证。系统自带的 `gh` 如果太旧不认命令，按 [GitHub CLI 官方 Linux 安装说明](https://github.com/cli/cli/blob/trunk/docs/install_linux.md)安装，而不是装第三方上传插件。

**确认路径、且只装了新建测试站内容之后**才做备份、标记和授权。ACL 是给单个账户加权限，不改全站用户。备份目录命令会打印其位置，请记下：

```bash
BACKUP=$(sudo mktemp -d /var/backups/blog-before.XXXXXX) &&
sudo cp -a -- "$WEBROOT" "$BACKUP/index" &&
printf '备份：%s\n' "$BACKUP"
```

```bash
sudo touch -- "$WEBROOT/.blog-deploy-managed"
sudo setfacl -m u:blogdeploy:rwx -- "$WEBROOT"
sudo -u blogdeploy test -w "$WEBROOT" && echo '发布目录可写'
```

如果最后不显示「可写」，先用 `namei -l "$WEBROOT"` 找到具体不能穿过的父目录，由管理员只在那一级对 `blogdeploy` 补目录穿越权限（`--x`），重新验证。不要递归改整个 OpenResty 目录的所有权，也不要 `chmod 777`。

### 4.3 发一个只读令牌，保存到服务器

在 GitHub → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** 建立有到期日的令牌。`Resource owner` 选博客仓库所属账号；仓库访问只选这个博客；**Repository permissions → Actions：Read-only**，不加写权限。组织仓库可能需要管理员批准。它只用来读成功的运行和下载产物，不是 GitHub Actions Secrets、也不是腾讯云密码。[GitHub 令牌管理](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) · [下载权限](https://docs.github.com/en/rest/actions/artifacts#download-an-artifact)

在服务器登录终端运行下列命令。`read -s` 会隐藏输入。在提示处粘贴令牌并按回车，**不要把令牌写进命令、聊天、配置示例或仓库**。文件由 root 持有，systemd 运行时只把读取权限交给该服务。

```bash
sudo -v
sudo install -d -m 0755 /etc/blog-deploy
sudo bash -c 'umask 077; read -rsp "GitHub 只读令牌: " token; echo; test -n "$token" && printf "%s\n" "$token" > /etc/blog-deploy/github-token'
sudo chmod 0600 /etc/blog-deploy/github-token
```

`sudoedit /etc/blog-deploy/settings`，保存下面两行；把示例换成第三章仓库与本章实际路径。后面的配置和脚本同样用 `sudoedit 路径` 保存，不需要把脚本传进博客仓库。

```ini
BLOG_REPO=OWNER/my-blog
WEBROOT="/改成你刚验证通过的宿主机文档根目录"
```

### 4.4 把发布脚本装上，先演练再打开定时器

保存为 `/usr/local/bin/blog-pull`。脚本只查 `blog.yml` 在 `main` 上 **推送且成功**的运行。它先把产物放进临时目录，不执行下载的任何文件；只有首页存在、构建标识吻合时，才镜像网页。`--dry-run` 只列出计划，不写网站。

```bash
#!/usr/bin/env bash
set -euo pipefail
die() { printf '%s\n' "$*" >&2; exit 1; }

: "${BLOG_REPO:?未配置 BLOG_REPO}" "${WEBROOT:?未配置 WEBROOT}"
: "${STATE_DIRECTORY:?请通过 systemd 启动}" "${CREDENTIALS_DIRECTORY:?缺少令牌}"
state="$STATE_DIRECTORY"
[[ "$BLOG_REPO" =~ ^[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+$ ]] || die '仓库应为 OWNER/REPO'
[[ "$WEBROOT" == /* && "$WEBROOT" != / && "$(realpath -e -- "$WEBROOT")" == "$WEBROOT" ]] || die '站点路径不正确'
[[ -d "$WEBROOT" && -w "$WEBROOT" && -f "$WEBROOT/.blog-deploy-managed" ]] || die '缺少站点标记或写权限'

dry=0
case "${1:-}" in
  '') ;;
  --dry-run) dry=1 ;;
  *) die '仅支持无参数或 --dry-run' ;;
esac

export GH_PROMPT_DISABLED=1
export GH_TOKEN="$(<"$CREDENTIALS_DIRECTORY/github-token")"
[[ -n "$GH_TOKEN" ]] || die '令牌文件为空'

latest=$(gh api --hostname github.com --method GET \
  "repos/$BLOG_REPO/actions/workflows/blog.yml/runs" \
  -f branch=main -f event=push -f status=success -F per_page=1 \
  --jq '.workflow_runs[0] | select(. != null) | [.id, .head_sha] | @tsv')
[[ -n "$latest" ]] || die 'main 还没有成功的 Build blog'
read -r run sha <<< "$latest"
[[ "$run" =~ ^[0-9]+$ && "$sha" =~ ^[0-9a-f]{40}$ ]] || die '运行号或提交号不正确'

if [[ "$dry" -eq 0 && -f "$state/live" && "$(<"$state/live")" == "$run $sha" ]]; then
  echo "已发布 ${run}，跳过"
  exit 0
fi

incoming=$(mktemp -d "$state/incoming.XXXXXX")
trap 'rm -rf -- "$incoming"' EXIT
gh run download "$run" --repo "github.com/$BLOG_REPO" --name blog-dist --dir "$incoming"
unset GH_TOKEN
[[ -s "$incoming/index.html" && -f "$incoming/__build.txt" ]] || die '产物缺少首页或版本文件'
[[ -z "$(find "$incoming" -type l -print -quit)" ]] || die '拒绝含软链接的产物'
[[ "$(<"$incoming/__build.txt")" == "$sha" ]] || die '产物提交号与构建不一致'

sync_web() {
  rsync -rc --delay-updates --delete-delay --chmod=D755,F644 \
    --exclude='/.blog-deploy-managed' --exclude='/.well-known/' --exclude='/.user.ini' \
    "$@" -- "$incoming/" "$WEBROOT/"
}

if [[ "$dry" -eq 0 ]]; then
  sync_web
  printf '%s %s\n' "$run" "$sha" > "$state/live.next"
  mv -- "$state/live.next" "$state/live"
  echo "已发布 $run $sha"
else
  sync_web --dry-run --itemize-changes
  echo "演练通过，未写站点：$run $sha"
fi
```

[成功运行查询](https://docs.github.com/en/rest/actions/workflow-runs#list-workflow-runs-for-a-workflow) · [单一产物下载](https://cli.github.com/manual/gh_run_download) · [rsync 同步选项](https://download.samba.org/pub/rsync/rsync.1.html)。同步排除证书挑战目录 `.well-known/`、可能由面板管理的 `.user.ini` 和站点标记。延迟更新减少新旧文件混杂，不代表整站原子切换。

保存服务文件 `/etc/systemd/system/blog-deploy.service`。服务首次必须带 `--dry-run`，`StateDirectory` 是 systemd 为服务准备的状态存储，和公网目录分开。

```ini
[Unit]
Description=Pull the latest successful Fuwari build
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
User=blogdeploy
EnvironmentFile=/etc/blog-deploy/settings
LoadCredential=github-token:/etc/blog-deploy/github-token
StateDirectory=blog-deploy
StateDirectoryMode=0700
ExecStart=/usr/local/bin/blog-pull --dry-run
TimeoutStartSec=120
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=full
UMask=0022
```

```bash
sudo chmod 0755 /usr/local/bin/blog-pull
sudo bash -n /usr/local/bin/blog-pull
sudo systemd-analyze verify /etc/systemd/system/blog-deploy.service
sudo systemctl daemon-reload
sudo systemctl start blog-deploy.service
sudo journalctl -u blog-deploy.service -n 60 --no-pager
```

在日志里看见「演练通过」才算通过；预计会新增首页、文章文件等，并删除测试页。如果列出其他站点文件、大量意外删除或运行失败，**不要打开定时器**。演练通过后，编辑同一份服务，只去掉 `ExecStart` 末尾的 ` --dry-run`，重新运行 `daemon-reload` 和 `start`。查看日志有「已发布」，再从浏览器打开官网首页和文章。服务是执行一次就退出的，成功后状态显示 `inactive` 并不等于失败。[systemd 服务环境与凭据](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#LoadCredential=)

最后保存定时文件 `/etc/systemd/system/blog-deploy.timer`：

```ini
[Unit]
Description=Check for a new Fuwari build every five minutes

[Timer]
OnBootSec=2min
OnUnitActiveSec=5min
Unit=blog-deploy.service

[Install]
WantedBy=timers.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now blog-deploy.timer
systemctl list-timers --all blog-deploy.timer
```

看到定时器的下一次触发时间，才算自动发布接上。真实更新时间还要加上 GitHub 的排队、构建与下载，不承诺精确五分钟。[systemd.timer 触发规则](https://man7.org/linux/man-pages/man5/systemd.timer.5.html)

## 5. 验证第二次部署并练习回退

第一次上线只能证明网站开得出来。第二次才证明自动化在工作：**不碰 1Panel、不手动上传，只推一条文章修改，看公网出现新内容。**

### 5.1 做一次真正的更新

在本机 `main` 的 `src/content/posts/first-post/index.md` 末尾加一句容易识别的话，例如「这行文字由第二次自动部署发布」。按第一章命令本地构建一次，然后从项目目录执行：

```bash
git diff -- src/content/posts/first-post/index.md
git add -- src/content/posts/first-post/index.md
git commit -m "Verify automatic blog deployment"
git push
git rev-parse HEAD
```

记下最后输出的完整提交号。GitHub 的 Actions 页面应显示同一个提交的绿色运行。在该次构建结束后等服务器定时下载，不提前手动执行发布，才能验证定时器真的在工作。打开公网文章，看文字更新；再比较 `__build.txt`。以下 `blog.example.com` 换成自己的域名：

```bash
# macOS
curl --fail --silent --show-error https://blog.example.com/__build.txt
```

```powershell
# Windows PowerShell
Invoke-RestMethod 'https://blog.example.com/__build.txt'
```

两个提交号相同、网页又有新文字，才算整条链路打通。如果用了 CDN，再考虑缓存；先不要把所有失败都归为缓存。

### 5.2 哪里出错就检查哪一段

| 看到的现象 | 先检查哪一站 |
| --- | --- |
| 本机起不来，提示旧 Content Collections | 是不是在 Astro 7 的旧目录？检查 `package.json` 和锁文件；回到干净模板。 |
| 本机好了，GitHub 构建红色 | Actions 点进第一个失败的步骤；查锁文件有没有一起提交、Linux 上图片路径大小写是否一致。 |
| Actions 绿色，但没有 `blog-dist` | 确认点的是 `Build blog`，不是上游自带检查；看上传步骤和保留期。 |
| 产物存在，服务器报 `401`/`403`/`404` | 用下方日志核对令牌到期、仓库选择、Actions 读权限、工作流文件名和组织批准；404 也可能是权限隐藏了私有仓库。 |
| 服务器下载超时 | 在主机检查到 GitHub 的 HTTPS 出站和 DNS。不要关闭证书校验、暴露管理端口或把令牌发给别人排查。 |
| 服务日志说已发布，公网仍是旧版本或 `403/404` | 对照 `__build.txt`、站点目录和 `index.html`，检查 DNS、1Panel 访问日志、文件的可读权限和缓存。 |

**腾讯云终端：**

```bash
systemctl list-timers --all blog-deploy.timer
sudo journalctl -u blog-deploy.service -n 80 --no-pager
```

脚本检查通过之前不会同步；同步期间失败则要核查线上是否部分更新。正常回退是在 Git 里**新增一个撤销提交**，不重写历史：在本机 `main` 用 `git log --oneline -5` 确认要撤的那一个普通提交，执行 `git revert 提交号`（换成实际提交号），检查构建后 `git push`。撤销提交也会走同样的自动流程。不要对首次基线提交或不确定的合并提交盲目执行。[Git revert](https://git-scm.com/docs/git-revert)

如果旧版含有必须撤下的私人内容，不要回退到那份旧版。

若要紧急停止自动更新，在服务器执行 `sudo systemctl disable --now blog-deploy.timer`，并用 `systemctl status blog-deploy.service` 看是否已有任务在跑；停定时器不会中断已开始的同步。确认服务不在写入后再按先前记录的备份或 1Panel 备份恢复，核对首页和文章。修复原因并验证新构建，才重新启用定时器。如果从备份恢复了旧文件但回到的是同一个构建，先推一个经确认的新提交，避免服务因已记录该运行而跳过部署。

**验证范围：**Mac 上已经实际验证原版模板可安装、首页与文章可打开、`build` 可生成网页。Windows、实际 GitHub Actions 和你的腾讯云 1Panel 仍需按本教程逐关验收。不要以构建绿灯替代公网检查。

## 更新记录

- 2026-12-24：在开头补充 Caddy 的用途、与 Astro 的分工和自动 HTTPS 的条件。
- 2026-12-24：补充 1Panel + OpenResty 静态网站路线，包含建站、上传、HTTPS、验证与更新。
- 2026-12-24：把 1Panel 作为主阅读路线，拆分操作与验收，Caddy 改为可跳过的备选。
- 2026-12-24：补齐 Windows 与 macOS 的本地搭建、首篇文章、域名配置和生产构建；两条上线方案共用本地起步。

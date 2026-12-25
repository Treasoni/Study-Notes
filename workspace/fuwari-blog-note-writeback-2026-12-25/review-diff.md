# 新版替换原笔记：完整差异

```diff
--- 原笔记
+++ 覆盖预览
@@ -1,62 +1,162 @@
 ---
-title: 从零部署个人博客到腾讯云：Astro、Fuwari 与 Caddy
-tags: [个人博客, 云服务器, 静态网站]
+title: 从零搭建 Fuwari 个人博客：Mac 与 Windows 二次开发，GitHub 自动部署到腾讯云
+tags: [个人博客, Astro, Fuwari, GitHub-Actions, 腾讯云]
 created: 2026-12-24
-updated: 2026-12-24
+updated: 2026-12-25
 status: 已定稿
-source_project: personal-blog-astro
+source_project: fuwari-astro-github-deploy
 ---
 
-# 从零部署个人博客到腾讯云：Astro、Fuwari 与 Caddy
-
-**你已经装了 1Panel，就用 OpenResty 部署 Astro 博客，不用再装 Caddy。** 在电脑上把文章构建成 `dist/`，再把它上传到腾讯云；服务器只负责把网页发给访客，不需要运行 Node.js，也不需要数据库。
-
-- **本地还没有博客：** [[#从零搭好本地博客：Windows 和 macOS|先在 Windows 或 Mac 上搭好博客]]。
-- **本地已能预览、用 1Panel：** [[#用 1Panel 部署：OpenResty 静态网站|直接看面板部署步骤]]（推荐）。
-- **不用面板：** [[#动手实践：从本地构建到 HTTPS 上线|看 Caddy 命令行方案]]。命令以 Ubuntu/Debian + systemd 为例，其他发行版不要照抄安装命令。
-
-## 从零搭好本地博客：Windows 和 macOS
-
-**第一次先做到：浏览器能打开 Fuwari 首页，你能改一篇文章。** 这部分全部在自己的电脑操作；还不用改域名，不用打开 1Panel，也不用登录腾讯云。下面先做共同的准备，再按你的系统选一组命令，**不需要两组都跑**。
-
-### 1. 安装 Node.js，下载 Fuwari 模板
-
-1. 打开本机终端，输入 `node --version`。如果找不到命令，可在 [Node.js 官方下载页](https://nodejs.org/en/download)选择 **Node.js 22 LTS**。Windows 选与你电脑架构匹配的 `.msi`（常见 PC 是 x64，ARM 设备选 ARM64）；Mac 选 `.pkg`。安装后关闭并重新打开终端，再检查一次。[Node.js 22 官方安装包](https://nodejs.org/download/release/latest-v22.x/)
-2. 打开 [Fuwari 的 GitHub 仓库](https://github.com/saicaca/fuwari)，点 **Code → Download ZIP**。下载后先解压，把解压出来的**项目文件夹**改名为 `my-blog`，放在「下载」目录。不需要先注册 GitHub 或安装 Git。
-3. 打开 `my-blog`：如果同一层能看到 `package.json` 和 `astro.config.mjs`，这就是博客项目目录。如果打开后只有一个 `fuwari-main` 子文件夹，要再进入一层。这不是 Obsidian 库，也不是服务器网站目录。
-
-### 2. 启动博客：选你的系统
-
-**Windows：打开 PowerShell。** 如果你的「下载」目录在 OneDrive 或别的盘，从资源管理器复制 `my-blog` 的实际完整路径，替换第一行。然后逐行运行；如果第一行就报错，先纠正路径，不要继续安装。
+# 从零搭建 Fuwari 个人博客：Mac 与 Windows 二次开发，GitHub 自动部署到腾讯云
+
+**先在 Mac 或 Windows 跑起原版 Fuwari，再用 Claude Code 或 Codex 做一次小改动。** 推到 GitHub 后由 Actions 构建网页，腾讯云主动拉取成品，最后让 1Panel 的 OpenResty 把博客发给访客。第一次上线后再改一行文章、推一次，确认不手动上传也会更新。
+
+| 在哪里做 | 做什么 | 做对时看到什么 |
+| --- | --- | --- |
+| 自己的电脑 | 装原版、写文章、改主题 | 本地首页和文章能打开，构建生成 `dist/index.html` |
+| GitHub | 保存源码、自动构建 | `Build blog` 成功，有 `blog-dist` |
+| 腾讯云 + 1Panel | 取构建产物、提供网页 | 用 HTTPS 打开首页，公网版本与提交号吻合 |
+
+**零基础入口：从第 1 节开始，Mac 和 Windows 的本地命令只选一套。** 如果尚无域名、备案或服务器权限，先完成前三节；本地搭建和 GitHub 构建不必等网站上线。第 4 节是一次性的服务器设置，第一次先演练；以后发文通常只重复第 5 节。
+
+> [!tip] 分清构建和发布
+> `dist/` 是成品，Actions 绿灯代表成品做好了。只有腾讯云下载成功、而且你的域名指向这份成品，访客才会看到新版。
+
+## 目录
+
+1. [[#1. 在本机跑起原版博客|本机跑起原版博客]]
+2. [[#2. 把模板改成自己的博客|写文章、改外观和用 AI 改页脚]]
+3. [[#3. 让 GitHub 产出可以发布的网页|GitHub Actions 构建]]
+4. [[#4. 让腾讯云和 1Panel 自动更新网站|1Panel 与服务器自动部署]]
+5. [[#5. 验证第二次部署并练习回退|验证更新、排错和回退]]
+
+## 1. 在本机跑起原版博客
+
+把 Fuwari 想成已经排好版的博客模板；**Astro** 是把文章和模板排成网页的工具。**Node.js** 负责在电脑上运行构建工具，**pnpm** 负责按清单安装这些工具的依赖。第一步只看本机，不碰 GitHub 或腾讯云。
+
+1. 安装 [Node.js 22.x 的当前补丁版](https://nodejs.org/download/release/latest-v22.x/)和 [Git](https://git-scm.com/downloads)。按系统和 CPU 架构选安装包，装完重开终端。Windows 用 **PowerShell**；macOS 用「终端」。`node --version` 应显示 `v22.x.x`，`git --version` 应显示 Git 版本。如果已有工具但版本不同，先确认当前终端用的是哪个版本，不必为了本教程移除原有工具。
+2. 下载 [Fuwari 原版 ZIP（固定修订）](https://github.com/saicaca/fuwari/archive/6d39b0dec41282e7852e23e032998a5789abee28.zip)，先解压，再把含 `package.json`、`pnpm-lock.yaml`、`astro.config.mjs` 的那一层改名为 `my-blog-clean`，放入个人主目录下的 `Downloads`。如果 Downloads 在 OneDrive 或别的盘，把命令第一行换成真实路径。已有旧项目先保留，不覆盖。
+
+这份 [Fuwari 快照](https://github.com/saicaca/fuwari/commit/6d39b0dec41282e7852e23e032998a5789abee28) 用 Astro `5.13.10` 和 pnpm `9.14.4`。`package.json` 是依赖清单，`pnpm-lock.yaml` 是已经选好的具体版本；[`--frozen-lockfile`](https://pnpm.io/cli/install#--frozen-lockfile) 不让安装时改写后者。**不要执行 `pnpm update`、`astro upgrade` 或删锁文件**来处理安装失败。
+
+**macOS：**
+
+```bash
+cd "$HOME/Downloads/my-blog-clean" &&
+ls package.json pnpm-lock.yaml astro.config.mjs &&
+npx --yes pnpm@9.14.4 install --frozen-lockfile &&
+npx --yes pnpm@9.14.4 dev
+```
+
+**Windows PowerShell：**
 
 ```powershell
-Set-Location "$HOME\Downloads\my-blog"
-Get-ChildItem package.json, astro.config.mjs
-npx.cmd --yes pnpm@9.14.4 install
+Set-Location "$HOME\Downloads\my-blog-clean" -ErrorAction Stop
+Get-Item package.json, pnpm-lock.yaml, astro.config.mjs -ErrorAction Stop
+npx.cmd --yes pnpm@9.14.4 install --frozen-lockfile
+if ($LASTEXITCODE -ne 0) { throw '安装失败，先看终端报错' }
 npx.cmd --yes pnpm@9.14.4 dev
 ```
 
-Windows 这里显式运行 Node.js 附带的 `npx.cmd`。若 `npx` 报 `npx.ps1` 无法运行，照上面用 `npx.cmd`，不需要修改 PowerShell 执行策略。[Microsoft：PowerShell 的命令查找规则](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_command_precedence)
-
-**macOS：打开「终端」。** 项目如果不在 Downloads，可以输入 `cd` 加一个空格，再把 `my-blog` 文件夹从 Finder 拖入终端，按回车。
-
-```bash
-cd "$HOME/Downloads/my-blog"
-ls package.json astro.config.mjs
-npx --yes pnpm@9.14.4 install
-npx --yes pnpm@9.14.4 dev
-```
-
-前两行只是确认你在博客项目里；`install` 下载博客需要的工具包，第一次要联网。这里用 `npx` 调用[模板指定的 pnpm 版本](https://github.com/saicaca/fuwari/blob/main/package.json)，不用全局安装 pnpm。若你下载的新版本在 `package.json` 的 `packageManager` 里写了别的 pnpm 版本，把命令里的 `9.14.4` 相应替换。
-
-**成功标志：**终端出现本地访问地址，通常是 `http://localhost:4321/`。用浏览器打开它，看到 Fuwari 首页就搭好了。终端必须保持运行；按 `Ctrl+C` 可以停止。这个地址只用于本地查看，别人还不能通过它访问你的博客。[Fuwari 启动与构建命令](https://github.com/saicaca/fuwari#getting-started)
-
-### 3. 先改一篇文章，确认自己的修改有效
-
-在 VS Code 用「打开文件夹」打开 `my-blog`。进入 `src/content/posts/`，打开一篇模板文章，先改一行正文并保存，再回浏览器看变化。站名和导航可以之后去 `src/config.ts` 改。想新建文章，在项目目录的另一个终端运行 `npx.cmd --yes pnpm@9.14.4 new-post hello`（Windows）或 `npx --yes pnpm@9.14.4 new-post hello`（Mac），再打开生成的 Markdown 文件。[Fuwari 创建文章](https://github.com/saicaca/fuwari#-getting-started)
-
-### 4. 准备上线时：填正式域名，生成发布文件
-
-**只在本地练习，可以先不填域名。** 确定正式地址后，打开项目里的 `astro.config.mjs`，找到 `site` 和 `base`。假设访客打开 `https://blog.example.com/` 就看到首页，在**原配置文件**里改成下面这样，其余内容保留：
+`npx` 只是临时调用指定版本的 pnpm，不需要全局安装 pnpm。PowerShell 用 `npx.cmd` 明确选中命令，不必为了执行 `npx.ps1` 更改系统执行策略。[Microsoft 命令查找规则](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_command_precedence)
+
+**验收一：**打开终端显示的地址，通常是 `http://localhost:4321/`。看到 Fuwari 首页，再点开一篇示例文章。`npm warn Unknown project config` 本身不等于安装失败。若出现 `LegacyContentConfigError` 或要求安装 `@astrojs/markdown-remark`，先核对你是不是进了旧的 Astro 7 项目；不要边看旧目录边补包。[Astro 6](https://docs.astro.build/en/guides/upgrade-to/v6/#removed-legacy-content-collections) / [Astro 7 迁移说明](https://docs.astro.build/en/guides/upgrade-to/v7/)
+
+**验收二：**在 `dev` 窗口按 `Ctrl+C`，仍在同一目录跑一次构建（把源文件变成成品网页）：
+
+| 系统 | 构建 | 构建成功后预览 |
+| --- | --- | --- |
+| macOS | `npx --yes pnpm@9.14.4 build` | `npx --yes pnpm@9.14.4 preview` |
+| Windows | `npx.cmd --yes pnpm@9.14.4 build` | `npx.cmd --yes pnpm@9.14.4 preview` |
+
+看到 `dist/index.html`，并能在 `preview` 地址打开页面，就拿到了第一份可发布的静态网页。`preview` 不是公网服务。原版跑通后，才从旧博客复制你自己的文章和相对配图；不要复制旧配置、依赖目录或锁文件。原版在 Mac 上已实测通过；Windows 命令按 PowerShell 写，尚未在 Windows 实机执行。
+
+## 2. 把模板改成自己的博客
+
+先用模板提供的配置改站名，再让 AI 改一个真正的 Astro 组件。这样出了问题，容易分清是配置没填对，还是代码改坏了。
+
+### 2.1 写第一篇文章、改站名
+
+用编辑器打开 `my-blog-clean`，不是它的上一级，也不是 Obsidian 库。另开终端，在项目目录运行对应一行；`new-post` 是 Fuwari 提供的建文章命令。[Fuwari 上手说明](https://github.com/saicaca/fuwari#getting-started)
+
+```bash
+# macOS
+npx --yes pnpm@9.14.4 new-post first-post/index
+```
+
+```powershell
+# Windows PowerShell
+npx.cmd --yes pnpm@9.14.4 new-post first-post/index
+```
+
+把自己的 JPEG 图片放进 `src/content/posts/first-post/`，实际文件名用 `cover.jpg`（大小写与扩展名都要一致）。打开同一个目录的 `index.md`，写入下面内容。两个 `---` 中间叫 **frontmatter**，也就是标题、日期、封面这些文章信息。日期可改成实际发布日期。
+
+```markdown
+---
+title: 我的第一篇博客
+published: 2026-12-25
+description: 用 Fuwari 搭建个人博客的第一天
+image: ./cover.jpg
+tags: [博客]
+category: 实战
+draft: false
+---
+
+这是我的第一篇博客。下一步，我要让它从 GitHub 自动上线。
+```
+
+在 `src/config.ts` 只改已有字段：`siteConfig.title` 写站名，`subtitle` 写副标题，`lang` 可填 `zh_CN`；`profileConfig.name` 和 `bio` 改成公开署名和简介；`navBarConfig.links` 里的 `GitHub` 外链改成你的公开地址，或先删除那一个对象。不要把示例片段当成整份配置替换。保存后开 `dev`，从首页点新文章，核对站名、封面和导航。第一次上线前，把不打算公开的样例文章移到项目外备份；`draft: true` 不能让文件从 Git 历史消失。[模板的配置文件](https://github.com/saicaca/fuwari/blob/6d39b0dec41282e7852e23e032998a5789abee28/src/config.ts)
+
+### 2.2 先在本机留一个能回去的版本
+
+Git 的 **commit** 像给一批修改拍快照。用 Finder 或资源管理器把模板自带的 `.github/workflows/biome.yml` 和 `build.yml` 移到项目外另存：它们是上游检查，这篇教程会写自己的发布流程。两个系统的 Git 命令相同，以下在全新项目根目录执行。
+
+```bash
+git init -b main
+git status --short --untracked-files=all
+```
+
+先确认待提交文件不含 `.env*`、密钥、私人原图、整个笔记库或缓存。模板已忽略 `dist/` 和 `node_modules/`；你若有额外本机文件，先补 `.gitignore`，不要靠私有仓库兜底。确认文件列表后再运行：
+
+```bash
+git add -- .
+git diff --cached --stat
+git diff --cached
+git commit -m "Set up my Fuwari blog"
+```
+
+差异页按 `q` 退出。若 Git 要求作者身份，在**这个仓库**里用 `git config user.name "你的公开署名"` 和 `git config user.email "你选择公开的邮箱"`，或填 GitHub 提供的 `noreply` 邮箱，再提交。此时没有推到网络。[GitHub 上传本地项目指南](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)
+
+### 2.3 让 Claude Code 或 Codex 改一次页脚
+
+二选一。按 [Claude Code 安装说明](https://code.claude.com/docs/en/setup) 或 [Codex CLI 说明](https://learn.chatgpt.com/docs/codex/cli) 装好工具、登录，然后在这个博客目录运行 `claude` 或 `codex`；不用两套都装。先用 `git switch -c footer-note` 新建分支（与 `main` 隔开的改动副本）。把下面这段发给你选的工具：
+
+```text
+先说明计划，再只改 src/components/Footer.astro。
+在现有页脚里加一行「这里记录我的学习与实践」。保持原来的布局、RSS、Sitemap 和 Astro/Fuwari 链接。
+不加依赖、不升级模板、不修改锁文件或部署配置、不接触凭据、不提交、不推送。
+完成后告诉我改了哪一段以及我如何本地验证。
+```
+
+以后要让规则在每次打开项目时都生效，可以把上面的限制写进博客根目录的 [`CLAUDE.md`](https://code.claude.com/docs/en/memory) 或 [`AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md)，只写规则，不放秘密。不要在整个文档目录启动 AI，也不要给它部署令牌。
+
+**自己验收，不看 AI 的「已完成」就提交：**`git status --short` 应只看到页脚改动；用 `git diff -- src/components/Footer.astro` 看实际修改。开 `dev` 翻到页脚，确认首页和文章页都能看到新文案、原有链接仍在。再按第一章对应系统的命令跑 `build`。验收通过后：
+
+```bash
+git add -- src/components/Footer.astro
+git commit -m "Add a personal footer note"
+git switch main
+git merge --ff-only footer-note
+```
+
+如果结果不满意，先停在分支检查差异，不要合并。这就是以后每次二次开发的基本动作：小改动 → 本机验证 → 自己合并。
+
+## 3. 让 GitHub 产出可以发布的网页
+
+**GitHub Actions** 像一位只负责施工的工人：你把已检查的修改推到 `main`，它在 GitHub 提供的临时电脑上安装依赖并构建。它把 `dist/` 打包成一次构建的**产物（artifact）**。这时还没上线，腾讯云下一章来取这份成品。
+
+### 3.1 填正式地址，写构建流程
+
+在 `astro.config.mjs` 原位置修改 `site` 和 `base`，其余配置保留。下面假设博客用独立子域名，网址打开就是首页。`blog.example.com` 只是占位，不要原样提交：
 
 ```js
@@ -65,251 +165,312 @@
 ```
 
-- `site` 是正式网址，把 `blog.example.com` 换成你自己的域名。它用于生成站点地图等链接，**不会替你解析域名或创建 1Panel 网站**。
-- `base` 是**网址里的路径前缀**，不是磁盘目录。主页直接用域名打开就留 `/`；只有计划把整站放在 `https://blog.example.com/notes/` 时才考虑 `/notes`。[Astro 的 `site` 与 `base`](https://docs.astro.build/en/reference/configuration-reference/#site)
-
-保存后，在项目目录生成要上传的网页。可以先在正在运行 `dev` 的窗口按 `Ctrl+C`，然后选对应的两条命令。第一条成功之后再执行第二条。
-
-**Windows PowerShell：**
+`site` 用于 RSS、站点地图等链接；`base` 是网址里的路径前缀，不是服务器的文件夹。改完再跑一次本机构建并预览；检查首页、文章、封面和 `dist/` 中没有不打算公开的文件。[Astro `site` 配置](https://docs.astro.build/en/reference/configuration-reference/#site)
+
+新建 `.github/workflows/blog.yml`，完整复制下面内容。Windows 保存成 UTF-8，确认文件扩展名是 `.yml` 而不是 `.yml.txt`。这是 Linux 构建脚本，Mac、Windows 用户写同一份，不要把里面的 `npx` 改成 `npx.cmd`。
+
+```yaml
+name: Build blog
+on:
+  push:
+    branches: [main]
+
+permissions:
+  contents: read
+
+concurrency:
+  group: blog-main
+  cancel-in-progress: true
+
+jobs:
+  build:
+    runs-on: ubuntu-latest
+    timeout-minutes: 15
+    steps:
+      - uses: actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd # v6.0.2
+        with:
+          persist-credentials: false
+      - uses: actions/setup-node@48b55a011bda9f5d6aeb4c2d9c7362e8dae4041e # v6.4.0
+        with:
+          node-version: '22'
+      - name: Install and build
+        run: |
+          npx --yes pnpm@9.14.4 install --frozen-lockfile
+          npx --yes pnpm@9.14.4 build
+          test -s dist/index.html
+          printf '%s\n' "$GITHUB_SHA" > dist/__build.txt
+      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
+        with:
+          name: blog-dist
+          path: dist/
+          if-no-files-found: error
+          retention-days: 14
+          overwrite: true
+```
+
+工作流只上传网页，不需要服务器地址、SSH 密钥或 1Panel 密码。`__build.txt` 是有意公开的源码提交号，不含密码，用来确认公网显示的版本；其他本地配置不进产物。固定动作的完整提交哈希是为避免版本标签移动；这些版本分别来自 [checkout](https://github.com/actions/checkout/releases/tag/v6.0.2)、[setup-node](https://github.com/actions/setup-node/releases/tag/v6.4.0)、[upload-artifact](https://github.com/actions/upload-artifact/releases/tag/v7.0.2)。[GitHub Actions 安全说明](https://docs.github.com/en/actions/reference/security/secure-use)
+
+### 3.2 第一次推送到独立仓库
+
+在 GitHub 新建仓库，示例名 `my-blog`，建议先选 **Private**，不勾选添加 README、许可证或 `.gitignore`，因为本地已经有第一次提交。复制页面给的 HTTPS 地址。以下两种本地系统通用，先检查当前分支必须是 `main`，替换 `OWNER` 后再推送：
+
+```bash
+git status --short
+git branch --show-current
+git add -- astro.config.mjs .github/workflows/blog.yml
+git diff --cached
+git commit -m "Build the blog on GitHub Actions"
+git remote add origin https://github.com/OWNER/my-blog.git
+git push -u origin main
+```
+
+若已有 `origin`，先 `git remote -v` 核对它指向哪个仓库，不要覆盖或强推；认证选择 Git 提供的浏览器登录或凭据管理流程，不要把个人访问令牌放进 URL。GitHub 的 **Actions → Build blog** 显示成功后，在此次运行页面确认有 `blog-dist`。绿色只证明构建成功，**公网有更新要等第四章**。源码仓库私有也不会替你保护最终的公开网页。[GitHub 上推已有代码](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)
+
+## 4. 让腾讯云和 1Panel 自动更新网站
+
+把 1Panel 的静态站点当成展示柜，它只读取已经排好的网页。这里用**出站拉取**：腾讯云每隔几分钟问 GitHub 有没有新成品，下载并核对后再放进展示柜。**不用给 GitHub 配置服务器 SSH 密钥，也不用为了自动部署放宽 SSH 入站。** 下文服务器命令以已有 1Panel、支持 `sudo` 的 Ubuntu 22.04/24.04 或 Debian 12 为例，需要 systemd 247 或更新版。先检查实际系统，不在 Mac 或 Windows PowerShell 里执行这些 Linux 命令。
+
+### 4.1 先用一张测试页确认 1Panel 的目录
+
+不熟悉域名、IP 和 A 记录的区别，可以先看 [[网络与部署/域名概念入门/域名概念入门.md|域名概念入门]]。
+
+1. 看腾讯云实例实际地域。中国大陆节点公开上线前先按[腾讯云备案指引](https://cloud.tencent.com/document/product/243/39038)核对备案或接入要求。具备条件后，在域名 DNS 添加指向该实例公网 IPv4 的 `A` 记录；没有已验证的 IPv6 不加 `AAAA`。CVM 安全组或轻量应用服务器防火墙、系统防火墙只按需放行访客的 `80/443`，不要动管理端口的权限。[腾讯云安全组说明](https://cloud.tencent.com/document/product/213/15377)
+2. **1Panel 网页** → 网站 → 创建网站 → **静态网站**，填博客域名，给它独立代号，例如 `my-blog`。在该站的「配置 → 网站目录」看根目录和运行目录，在「默认文档」确认 `index.html`。面板实际取文件的文件夹叫 **文档根目录**。如果配置里显示的是 OpenResty **容器内**路径，用网站列表的目录链接到文件管理器核对实际的**宿主机**路径，不能把容器路径照抄进脚本。[创建静态网站](https://1panel-dev.github.io/docs/v2/user_manual/websites/website_create/) · [目录和默认文档](https://1panel-dev.github.io/docs/v2/user_manual/websites/website_config_basic/)
+3. 用面板文件管理器，在该文档根目录创建 `where-am-i.txt`，内容写 `my-blog-test`，从浏览器访问你域名的 `/where-am-i.txt`。在腾讯云终端也能用绝对路径读到同一个文件才继续。这一步能发现「文件放到了另一层目录」「域名进了别的网站」等问题。证书模块按指引申请或导入匹配域名的证书，绑定到该静态站；从公网确认 HTTPS 测试页正常再启用跳转。[1Panel 证书申请](https://1panel-dev.github.io/docs/v2/user_manual/websites/certificate_create/)
+
+> [!warning] 只对新建、专用的博客文档根目录启用自动镜像
+> 同步会删除不在新版产物里的旧网页，例如刚才的测试页。不要选 1Panel 安装目录、整个 `sites`、别的网站或有手工上传内容的共用目录。不要把备份、凭据、源代码放进去。
+
+### 4.2 建一个只负责发布的账户
+
+**腾讯云 Linux 终端。** 先检查 `cat /etc/os-release` 和 `systemctl --version`，确认符合本章条件。下面 `WEBROOT` 是实际测试通过的目录；把示例换掉，再逐行检查。`blogdeploy` 是专用的 Linux 服务账户，不是服务器登录账号。
+
+```bash
+sudo apt update
+sudo apt install gh rsync acl
+gh --version
+sudo useradd --system --user-group --no-create-home --shell /usr/sbin/nologin blogdeploy
+
+WEBROOT='/改成你刚验证通过的宿主机文档根目录'
+sudo realpath -e -- "$WEBROOT"
+sudo cat -- "$WEBROOT/where-am-i.txt"
+```
+
+若 `useradd` 报账号已存在，先核对它确实是本教程的专用账号，再继续。`realpath` 输出必须是测试通过的绝对路径；若有链接或多余斜杠，把 `WEBROOT` 改成实际规范化路径后再验证。系统自带的 `gh` 如果太旧不认命令，按 [GitHub CLI 官方 Linux 安装说明](https://github.com/cli/cli/blob/trunk/docs/install_linux.md)安装，而不是装第三方上传插件。
+
+**确认路径、且只装了新建测试站内容之后**才做备份、标记和授权。ACL 是给单个账户加权限，不改全站用户。备份目录命令会打印其位置，请记下：
+
+```bash
+BACKUP=$(sudo mktemp -d /var/backups/blog-before.XXXXXX) &&
+sudo cp -a -- "$WEBROOT" "$BACKUP/index" &&
+printf '备份：%s\n' "$BACKUP"
+```
+
+```bash
+sudo touch -- "$WEBROOT/.blog-deploy-managed"
+sudo setfacl -m u:blogdeploy:rwx -- "$WEBROOT"
+sudo -u blogdeploy test -w "$WEBROOT" && echo '发布目录可写'
+```
+
+如果最后不显示「可写」，先用 `namei -l "$WEBROOT"` 找到具体不能穿过的父目录，由管理员只在那一级对 `blogdeploy` 补目录穿越权限（`--x`），重新验证。不要递归改整个 OpenResty 目录的所有权，也不要 `chmod 777`。
+
+### 4.3 发一个只读令牌，保存到服务器
+
+在 GitHub → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** 建立有到期日的令牌。`Resource owner` 选博客仓库所属账号；仓库访问只选这个博客；**Repository permissions → Actions：Read-only**，不加写权限。组织仓库可能需要管理员批准。它只用来读成功的运行和下载产物，不是 GitHub Actions Secrets、也不是腾讯云密码。[GitHub 令牌管理](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) · [下载权限](https://docs.github.com/en/rest/actions/artifacts#download-an-artifact)
+
+在服务器登录终端运行下列命令。`read -s` 会隐藏输入。在提示处粘贴令牌并按回车，**不要把令牌写进命令、聊天、配置示例或仓库**。文件由 root 持有，systemd 运行时只把读取权限交给该服务。
+
+```bash
+sudo -v
+sudo install -d -m 0755 /etc/blog-deploy
+sudo bash -c 'umask 077; read -rsp "GitHub 只读令牌: " token; echo; test -n "$token" && printf "%s\n" "$token" > /etc/blog-deploy/github-token'
+sudo chmod 0600 /etc/blog-deploy/github-token
+```
+
+`sudoedit /etc/blog-deploy/settings`，保存下面两行；把示例换成第三章仓库与本章实际路径。后面的配置和脚本同样用 `sudoedit 路径` 保存，不需要把脚本传进博客仓库。
+
+```ini
+BLOG_REPO=OWNER/my-blog
+WEBROOT="/改成你刚验证通过的宿主机文档根目录"
+```
+
+### 4.4 把发布脚本装上，先演练再打开定时器
+
+保存为 `/usr/local/bin/blog-pull`。脚本只查 `blog.yml` 在 `main` 上 **推送且成功**的运行。它先把产物放进临时目录，不执行下载的任何文件；只有首页存在、构建标识吻合时，才镜像网页。`--dry-run` 只列出计划，不写网站。
+
+```bash
+#!/usr/bin/env bash
+set -euo pipefail
+die() { printf '%s\n' "$*" >&2; exit 1; }
+
+: "${BLOG_REPO:?未配置 BLOG_REPO}" "${WEBROOT:?未配置 WEBROOT}"
+: "${STATE_DIRECTORY:?请通过 systemd 启动}" "${CREDENTIALS_DIRECTORY:?缺少令牌}"
+state="$STATE_DIRECTORY"
+[[ "$BLOG_REPO" =~ ^[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+$ ]] || die '仓库应为 OWNER/REPO'
+[[ "$WEBROOT" == /* && "$WEBROOT" != / && "$(realpath -e -- "$WEBROOT")" == "$WEBROOT" ]] || die '站点路径不正确'
+[[ -d "$WEBROOT" && -w "$WEBROOT" && -f "$WEBROOT/.blog-deploy-managed" ]] || die '缺少站点标记或写权限'
+
+dry=0
+case "${1:-}" in
+  '') ;;
+  --dry-run) dry=1 ;;
+  *) die '仅支持无参数或 --dry-run' ;;
+esac
+
+export GH_PROMPT_DISABLED=1
+export GH_TOKEN="$(<"$CREDENTIALS_DIRECTORY/github-token")"
+[[ -n "$GH_TOKEN" ]] || die '令牌文件为空'
+
+latest=$(gh api --hostname github.com --method GET \
+  "repos/$BLOG_REPO/actions/workflows/blog.yml/runs" \
+  -f branch=main -f event=push -f status=success -F per_page=1 \
+  --jq '.workflow_runs[0] | select(. != null) | [.id, .head_sha] | @tsv')
+[[ -n "$latest" ]] || die 'main 还没有成功的 Build blog'
+read -r run sha <<< "$latest"
+[[ "$run" =~ ^[0-9]+$ && "$sha" =~ ^[0-9a-f]{40}$ ]] || die '运行号或提交号不正确'
+
+if [[ "$dry" -eq 0 && -f "$state/live" && "$(<"$state/live")" == "$run $sha" ]]; then
+  echo "已发布 ${run}，跳过"
+  exit 0
+fi
+
+incoming=$(mktemp -d "$state/incoming.XXXXXX")
+trap 'rm -rf -- "$incoming"' EXIT
+gh run download "$run" --repo "github.com/$BLOG_REPO" --name blog-dist --dir "$incoming"
+unset GH_TOKEN
+[[ -s "$incoming/index.html" && -f "$incoming/__build.txt" ]] || die '产物缺少首页或版本文件'
+[[ -z "$(find "$incoming" -type l -print -quit)" ]] || die '拒绝含软链接的产物'
+[[ "$(<"$incoming/__build.txt")" == "$sha" ]] || die '产物提交号与构建不一致'
+
+sync_web() {
+  rsync -rc --delay-updates --delete-delay --chmod=D755,F644 \
+    --exclude='/.blog-deploy-managed' --exclude='/.well-known/' --exclude='/.user.ini' \
+    "$@" -- "$incoming/" "$WEBROOT/"
+}
+
+if [[ "$dry" -eq 0 ]]; then
+  sync_web
+  printf '%s %s\n' "$run" "$sha" > "$state/live.next"
+  mv -- "$state/live.next" "$state/live"
+  echo "已发布 $run $sha"
+else
+  sync_web --dry-run --itemize-changes
+  echo "演练通过，未写站点：$run $sha"
+fi
+```
+
+[成功运行查询](https://docs.github.com/en/rest/actions/workflow-runs#list-workflow-runs-for-a-workflow) · [单一产物下载](https://cli.github.com/manual/gh_run_download) · [rsync 同步选项](https://download.samba.org/pub/rsync/rsync.1.html)。同步排除证书挑战目录 `.well-known/`、可能由面板管理的 `.user.ini` 和站点标记。延迟更新减少新旧文件混杂，不代表整站原子切换。
+
+保存服务文件 `/etc/systemd/system/blog-deploy.service`。服务首次必须带 `--dry-run`，`StateDirectory` 是 systemd 为服务准备的状态存储，和公网目录分开。
+
+```ini
+[Unit]
+Description=Pull the latest successful Fuwari build
+Wants=network-online.target
+After=network-online.target
+
+[Service]
+Type=oneshot
+User=blogdeploy
+EnvironmentFile=/etc/blog-deploy/settings
+LoadCredential=github-token:/etc/blog-deploy/github-token
+StateDirectory=blog-deploy
+StateDirectoryMode=0700
+ExecStart=/usr/local/bin/blog-pull --dry-run
+TimeoutStartSec=120
+NoNewPrivileges=yes
+PrivateTmp=yes
+ProtectSystem=full
+UMask=0022
+```
+
+```bash
+sudo chmod 0755 /usr/local/bin/blog-pull
+sudo bash -n /usr/local/bin/blog-pull
+sudo systemd-analyze verify /etc/systemd/system/blog-deploy.service
+sudo systemctl daemon-reload
+sudo systemctl start blog-deploy.service
+sudo journalctl -u blog-deploy.service -n 60 --no-pager
+```
+
+在日志里看见「演练通过」才算通过；预计会新增首页、文章文件等，并删除测试页。如果列出其他站点文件、大量意外删除或运行失败，**不要打开定时器**。演练通过后，编辑同一份服务，只去掉 `ExecStart` 末尾的 ` --dry-run`，重新运行 `daemon-reload` 和 `start`。查看日志有「已发布」，再从浏览器打开官网首页和文章。服务是执行一次就退出的，成功后状态显示 `inactive` 并不等于失败。[systemd 服务环境与凭据](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#LoadCredential=)
+
+最后保存定时文件 `/etc/systemd/system/blog-deploy.timer`：
+
+```ini
+[Unit]
+Description=Check for a new Fuwari build every five minutes
+
+[Timer]
+OnBootSec=2min
+OnUnitActiveSec=5min
+Unit=blog-deploy.service
+
+[Install]
+WantedBy=timers.target
+```
+
+```bash
+sudo systemctl daemon-reload
+sudo systemctl enable --now blog-deploy.timer
+systemctl list-timers --all blog-deploy.timer
+```
+
+看到定时器的下一次触发时间，才算自动发布接上。真实更新时间还要加上 GitHub 的排队、构建与下载，不承诺精确五分钟。[systemd.timer 触发规则](https://man7.org/linux/man-pages/man5/systemd.timer.5.html)
+
+## 5. 验证第二次部署并练习回退
+
+第一次上线只能证明网站开得出来。第二次才证明自动化在工作：**不碰 1Panel、不手动上传，只推一条文章修改，看公网出现新内容。**
+
+### 5.1 做一次真正的更新
+
+在本机 `main` 的 `src/content/posts/first-post/index.md` 末尾加一句容易识别的话，例如「这行文字由第二次自动部署发布」。按第一章命令本地构建一次，然后从项目目录执行：
+
+```bash
+git diff -- src/content/posts/first-post/index.md
+git add -- src/content/posts/first-post/index.md
+git commit -m "Verify automatic blog deployment"
+git push
+git rev-parse HEAD
+```
+
+记下最后输出的完整提交号。GitHub 的 Actions 页面应显示同一个提交的绿色运行。在该次构建结束后等服务器定时下载，不提前手动执行发布，才能验证定时器真的在工作。打开公网文章，看文字更新；再比较 `__build.txt`。以下 `blog.example.com` 换成自己的域名：
+
+```bash
+# macOS
+curl --fail --silent --show-error https://blog.example.com/__build.txt
+```
 
 ```powershell
-npx.cmd --yes pnpm@9.14.4 build
-npx.cmd --yes pnpm@9.14.4 preview
-```
-
-**macOS 终端：**
-
-```bash
-npx --yes pnpm@9.14.4 build
-npx --yes pnpm@9.14.4 preview
-```
-
-**区别别搞反：**`dev` 是改文章时用的本地开发预览，`build` 才生成 `dist/`，`preview` 用来检查刚生成的网页。看到 `dist/index.html`，并且生产预览里的首页、文章、图片和搜索都正常，才进入后面的上传步骤。上线前检查 `dist/`、图片、RSS 和搜索结果没有私人资料，不上传整个项目或 Obsidian 库。
-
-## 先搞清楚三个操作地点
-
-把 `dist/` 想成已经印好的书：Markdown 文章、主题和构建工具是排版车间，腾讯云服务器是书架，**只把印好的书放上去**。正式名称是「静态部署」：构建工具事先把文章变成 HTML、CSS、JavaScript 和图片文件，访客打开网站时，服务器直接把现成文件发出去。
-
-| 地点 | 做什么 | 看见什么算成功 |
-| --- | --- | --- |
-| **腾讯云控制台** | 查实例资料、管理入站规则，确认上线条件。 | 找到公网 IP、地域、系统和正确的网络控制入口。 |
-| **本地终端** | 构建博客、预览网页。 | 出现 `dist/index.html`，预览里能看见首页和文章。 |
-| **1Panel 或服务器终端** | 上传网页、设置网站目录和 HTTPS。 | 能用正式域名打开首页和文章。 |
-
-域名像书店招牌，**DNS 解析**负责把招牌名称换成服务器的 IP 地址；**HTTPS**让浏览器建立加密连接，证书让浏览器核对访问的是不是这个域名。能登录服务器，不代表网站端口已开放；域名解析成功，也不代表证书和网页已就绪。每一层单独验收，排错会快很多。
-
-如果还分不清域名、IP 和 DNS 记录，可以先看 [[网络与部署/域名概念入门/域名概念入门.md|域名概念入门]]，再回到你选的路线配置域名和 HTTPS。
-
-## 上线前：确认服务器、域名和端口
-
-在腾讯云控制台的实例详情记下 **实例类型、地域、系统镜像、公网 IPv4、登录账号**。不要凭 `4 核 4 GB` 判断它是 CVM 还是轻量应用服务器：两种实例的端口设置入口不同。登录账号也以实际镜像和控制台为准，不固定用 `root` 或 `ubuntu`。
-
-| 实例类型 | 去哪里改入站规则 |
+# Windows PowerShell
+Invoke-RestMethod 'https://blog.example.com/__build.txt'
+```
+
+两个提交号相同、网页又有新文字，才算整条链路打通。如果用了 CDN，再考虑缓存；先不要把所有失败都归为缓存。
+
+### 5.2 哪里出错就检查哪一段
+
+| 看到的现象 | 先检查哪一站 |
 | --- | --- |
-| CVM 云服务器 | 打开实例绑定的 [安全组](https://cloud.tencent.com/document/product/213/112610)，检查入站规则。 |
-| Lighthouse 轻量应用服务器 | 打开实例详情的 [防火墙](https://cloud.tencent.com/document/product/1207/44577/)，检查或添加实例规则。 |
-
-- **远程登录**：SSH 常用 TCP `22`，如果你的实例改过，用实际端口。管理入口尽量只允许自己的来源 IP，并使用已绑定的密钥。先试通新会话，再收紧旧规则；别在唯一能用的远程会话里贸然修改 SSH 和防火墙。[腾讯云 SSH 登录说明](https://cloud.tencent.com/document/product/213/35700)
-- **公开网站**：准备正式上线时，允许公网访问 TCP `80` 和 `443`，并确认 Linux 的系统防火墙也放行。云端规则和系统防火墙是两道门，只开一道不够。不要为了排错放开全部端口，也不需要把本地开发端口或 Caddy 的管理端口公开。
-- **域名与备案**：如果是中国大陆节点，正式用域名上线前先检查实例和域名的备案资格，并完成所需 ICP 备案；已有备案但接入商不同，先核对是否要做接入备案。用香港或海外节点不走中国大陆 ICP 备案流程。大陆站点上线后，按要求展示备案信息并办理公安备案。没有域名或备案没好，可以先本地构建和预览，暂不做公开解析与开放网站。[是否需要备案](https://cloud.tencent.com/document/product/243/19630) · [腾讯云备案流程](https://cloud.tencent.com/document/product/243/39038)
-
-## 用 1Panel 部署：OpenResty 静态网站
-
-**顺序：建静态网站 → 本地构建 → 上传 `dist/` 内容 → 绑域名和证书 → 验收。** OpenResty 只负责传输已生成的文件，换 Web 服务器不影响主题和动效。你的 4 核、4 GB、8 Mbps 实例可以先用这套方案，不必为第一版升级。
-
-菜单以 1Panel v2 为例。还没有博客项目时，先[[#从零搭好本地博客：Windows 和 macOS|在自己的电脑跑起来]]；准备公开上线时再[[#上线前：确认服务器、域名和端口|核对地域、备案与端口]]。
-
-### 1. 确认 OpenResty 运行，创建静态站点
-
-1. **应用商店 → 已安装**：确认 OpenResty 正在运行；没有才安装。默认网站端口是 HTTP `80`、HTTPS `443`。[安装 OpenResty](https://docs.fit2cloud.com/1panel/user_manual/appstore/openresty/)
-2. **网站 → 创建网站 → 静态网站**：主域名填 `blog.example.com`（换成真实域名，不带 `https://`），代号填 `blog`。还没有证书就先不启用 HTTPS。**不选**运行环境或反向代理，也不用创建数据库或 FTP 账号。[1Panel 创建静态网站](https://docs.fit2cloud.com/1panel/user_manual/websites/website-create/)
-
-> [!warning] 端口被占用时先查已有服务
-> 不要为了安装 OpenResty 就关停已有网站，也不要让 Caddy 和 OpenResty 同时监听同一个地址和端口。
-
-### 2. 本地构建，在面板上传网页
-
-先按[[#4. 准备上线时：填正式域名，生成发布文件|本地准备上线步骤]]检查 `site`、`base` 并构建。**已经有 `dist/index.html` 才继续上传**；如果只是运行了 `dev`，还没有生成上传所需的文件。
-
-1. **本地**：确认首页、文章和搜索都能打开，检查没有私人文件，再退出预览。
-2. **1Panel → 对应站点 → 配置 → 基本 → 网站目录**：记下**运行目录**，以你的面板显示为准。[1Panel 网站目录与默认文档](https://docs.fit2cloud.com/1panel/user_manual/websites/website-config-basic/)
-3. **1Panel → 系统 → 文件**：把 `dist/` **里面的内容**打包，上传到运行目录以外的暂存位置；解压检查后，把公开产物按原有层级复制进运行目录。不上传源码或整个 Obsidian 库，不把压缩包留在公开目录。
-
-```text
-网站运行目录/
-├── index.html      ← 首页在这一层，不是「运行目录/dist/index.html」
-├── _astro/         ← 构建输出中有就完整保留
-└── 其他文章、图片和搜索文件
-```
-
-**这一步做对的标志：**运行目录直接包含你生成的 `index.html`。若新站点有面板欢迎页，确认没有动到其他站点后再替换默认首页。遇到 `403`，检查默认文档和 OpenResty 用户的读取权限，不要用 `777`。
-
-### 3. 域名解析、证书与 HTTPS 验收
-
-1. **DNS 管理台**：核对上方的备案要求后，把 `blog` 的 A 记录指向腾讯云公网 IPv4。确认云端和系统防火墙均放行网站的 TCP `80/443`，先用 `http://你的域名` 打开首页。1Panel 的管理端口不是博客端口。
-2. **1Panel → 网站 → 证书**：创建或选择 Let's Encrypt ACME 账户，申请覆盖博客域名的证书。走 HTTP 验证时，公网 TCP `80` 必须可达；可按需开启自动续签。[1Panel 申请证书](https://docs.fit2cloud.com/1panel/user_manual/websites/certificate-create/) · [HTTP 验证端口要求](https://letsencrypt.org/docs/challenge-types/#http-01-challenge)
-3. **1Panel → 对应站点 → 配置 → 基本 → HTTPS**：选中已签发的证书并启用 HTTPS。先确认 HTTPS 可用，再启用 HTTP 跳转。[网站 HTTPS 配置](https://docs.fit2cloud.com/1panel/user_manual/websites/website-config-basic/)
-
-**这一步做对的标志：**从外网打开 HTTPS 首页和一篇文章，刷新文章也能看到正文；图片和搜索正常；输入 HTTP 地址会跳到 HTTPS。
-
-| 现象 | 先检查 |
-| --- | --- |
-| 出现面板欢迎页 | 域名是否绑定到正确站点，运行目录里是不是你构建的首页。 |
-| 首页返回 `404` | `index.html` 是否多套了一层 `dist/`。 |
-| 证书申请失败 | 域名是否指向正确公网 IP，TCP `80` 能否从外网访问。 |
-
-### 4. 以后发文章：先备份，再发布
-
-**改 Markdown → 本地构建并预览 → 备份 → 上传 → 从外网复查。** 备份放在公开运行目录之外，别只把新文件盖在旧目录里，否则已删除的文章可能还可以访问。
-
-- **支持切换运行目录时**：先把新版放在当前公开目录之外的另一个可选目录，检查后切换；新版有问题就切回旧目录。
-- **不支持切换时**：先备份，再完整替换站点文件；有问题就恢复旧文件。
-
-无论用哪种方式，都不要回退到含有已撤下私人内容的版本。
-
-**走完这一节就够了。** 已经在用 1Panel，不用再执行下面的 Caddy 命令。
-
-## 动手实践：从本地构建到 HTTPS 上线
-
-**以下是不用 1Panel 时的 Caddy 命令行方案。**
-
-> [!note] Caddy 是什么？
-> Caddy 是和 Nginx 同类的 Web 服务器。这里 **Astro 负责生成网页，Caddy 负责把网页发给访客**：你在本地把 Markdown 构建成 `dist/`，上传后告诉 Caddy 用哪个域名、从哪个目录读文件。[静态文件指南](https://caddyserver.com/docs/quick-starts/static-files)
->
-> 正式域名指向服务器、相关端口可达且证书验证通过后，Caddy 能[自动申请和续期 HTTPS 证书](https://caddyserver.com/docs/automatic-https)。
-
-下面的 `203.0.113.10`、`blog.example.com` 和 `ubuntu` 都是**示例**。把它们换成控制台上的真实信息。`r01` 是首次发布的版本名，以后换成 `r02`；不要把整页不同环境的命令一次性贴到同一个终端。只想理解原理可跳过代码；实际部署按下面顺序执行。
-
-### 1. 本地终端：先用 SSH 登录服务器
-
-先确认密钥已绑定到实例。下面假设私钥在本地 `~/.ssh/tencent-blog.pem`；已有 SSH 配置的，也可以用你自己的可登录方式。
-
-```bash
-SERVER_IP='203.0.113.10'
-SSH_USER='ubuntu'
-SSH_KEY="$HOME/.ssh/tencent-blog.pem"
-
-chmod 600 "$SSH_KEY"
-ssh -i "$SSH_KEY" "$SSH_USER@$SERVER_IP"
-```
-
-首次出现主机指纹时，先通过可信渠道核对再接受；如果曾经能登录、现在却提示主机身份变了，先查实例是否重装或 IP 是否换过，不要直接跳过校验。非默认端口在 `ssh` 后加 `-p 实际端口`。
-
-进入后，下列命令是在**服务器终端**执行的：
-
-```bash
-id -un
-cat /etc/os-release
-sudo -v
-sudo ss -ltnp
-```
-
-**成功标志：**当前账号和发行版都与你预期一致，且能获得所需的管理员权限。做完请 `exit` 回到本地终端，或保留远程窗口并另开一个本地窗口。
-
-> [!warning] 先检查 80 和 443 是否已被占用
-> 如果已有 Nginx、Apache、Caddy 或其他应用在监听，先理清旧站用途和端口归属；不要停止已有服务或覆盖原配置。下文假设这是一个你可以用来运行 Caddy 的实例。
-
-### 2. 本地终端：创建博客并生成 `dist/`
-
-还没创建博客时，先看[[#从零搭好本地博客：Windows 和 macOS|本地起步]]，确保能预览首页和文章；然后按[[#4. 准备上线时：填正式域名，生成发布文件|准备上线步骤]]设置正式地址并构建。拿到 `dist/index.html` 后再走下面的上传流程，不要在服务器终端重复安装构建工具。
-
-**上传前再检查一次：**删掉不想保留的模板示例后重新构建；Obsidian 文章的双链、图片和附件先在本地预览核对。在 Mac 里可运行 `find ./dist -type l -print` 查看是否有符号链接；按本手册使用 `scp -r` 前，确认产物没有指向外部文件的符号链接，因为 `scp -r` 会跟随链接。[OpenSSH `scp` 手册](https://man.openbsd.org/scp)
-
-### 3. 本地终端上传，服务器终端发布
-
-先把 `dist` 放进登录用户自己的**暂存目录**，不直接覆盖正在访问的网站。下面在**本地终端**、博客项目目录内执行。如果换了本地终端，重新设置第 1 步的三个变量。暂存目录存在时这段会停止，不继续覆盖；失败重试可改用新的版本名，并在后续路径中保持一致。
-
-```bash
-ssh -i "$SSH_KEY" "$SSH_USER@$SERVER_IP" 'mkdir -p "$HOME/blog-upload" && mkdir "$HOME/blog-upload/r01"' &&
-scp -i "$SSH_KEY" -r ./dist "$SSH_USER@$SERVER_IP:blog-upload/r01/"
-```
-
-自定义端口时，`ssh` 用小写 `-p`，`scp` 用大写 `-P`。上传后再次 SSH 进入服务器。下列命令在**服务器终端**执行，用新的版本目录接收产物，最后统一目录和文件权限：目录可进入、文件可读，但不是人人可写。不要为了消除权限错误使用 `chmod 777`。
-
-```bash
-test -f "$HOME/blog-upload/r01/dist/index.html" &&
-sudo install -d -m 0755 /srv/blog/releases &&
-sudo test ! -e /srv/blog/releases/r01 &&
-sudo cp -R -- "$HOME/blog-upload/r01/dist" /srv/blog/releases/r01 &&
-sudo find /srv/blog/releases/r01 -type d -exec chmod 0755 {} + &&
-sudo find /srv/blog/releases/r01 -type f -exec chmod 0644 {} + &&
-ls -l /srv/blog/releases/r01/index.html
-```
-
-**成功标志：**最后一行列出 `/srv/blog/releases/r01/index.html`，不是 `/srv/blog/releases/r01/dist/index.html`。如果提示目录已存在，不要直接覆盖或删除在线版本；先确认它是正在用的版本还是失败留下的目录，再选择一个没用过的版本名。
-
-### 4. 服务器终端：安装 Caddy，指向刚上传的版本
-
-以下适用于启用了发行版常规软件源、有 `caddy` 软件包的 Ubuntu/Debian。先检查上一节的端口占用，因为安装包可能立即启动服务。若没有安装候选版本，或使用其他发行版，转看 [Caddy 官方安装说明](https://caddyserver.com/docs/install)，不要随便添加第三方软件源。[Ubuntu 软件包](https://packages.ubuntu.com/noble/caddy) · [Debian 软件包](https://packages.debian.org/trixie/caddy)
-
-```bash
-sudo apt update
-apt-cache policy caddy
-sudo apt install caddy
-caddy version
-systemctl status caddy --no-pager
-sudo -u caddy test -r /srv/blog/releases/r01/index.html && echo 'Caddy 可以读取首页'
-```
-
-确认实际发布条件及 DNS 后再加载正式域名配置，避免在解析未生效时反复试签。新站备份现有配置再编辑；如果同一个 Caddy 已经服务其他网站，只新增本站配置块，不替换原有块。
-
-```bash
-sudo cp /etc/caddy/Caddyfile "/etc/caddy/Caddyfile.pre-blog.$(date +%Y%m%d-%H%M%S)"
-sudo nano /etc/caddy/Caddyfile
-```
-
-将以下站点块加入 `Caddyfile`，把 `blog.example.com` 换成你打算让访客访问的域名。`root` 要对准含首页的版本目录；`file_server` 才是把目录里的网页发给访客的开关。[静态文件指令](https://caddyserver.com/docs/caddyfile/directives/file_server) · [Caddy 服务用法](https://caddyserver.com/docs/running#linux-service)
-
-```caddyfile
-blog.example.com {
-    root * /srv/blog/releases/r01
-    file_server
-}
-```
-
-### 5. 域名管理台与服务器终端：解析、重载、验收
-
-在**实际托管域名 DNS 的服务商**添加记录。假设主域名为 `example.com`，主机记录填写 `blog`，记录类型选 `A`，记录值填写实例的公网 IPv4。只写 IP，不加 `https://`、端口或路径；如果服务器没有对外可用的 IPv6，不新增 `AAAA`，同时确认这个子域没有错误的旧 IPv6 解析。先在**本地终端**核对 `nslookup blog.example.com`（或 `dig +short A blog.example.com`）返回预期 IP。[云解析 DNS 说明](https://cloud.tencent.com/document/product/302/2589)
-
-确认腾讯云入站 TCP 80/443 和 Linux 防火墙都配好。如服务器的 Ubuntu UFW **已经启用**，用 `sudo ufw status` 检查规则，再按需要运行 `sudo ufw allow 80/tcp` 与 `sudo ufw allow 443/tcp`。如果不认识当前防火墙，先核对发行版或镜像文档，不为放行两个端口而关闭防火墙或对远程服务器贸然启用一套新规则。
-
-回到**服务器终端**，检查配置通过再重载；不要每次改配置都停服务。如果服务没运行，先看日志找原因，解决后再启动。
-
-```bash
-sudo caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile &&
-sudo systemctl reload caddy
-sudo journalctl -u caddy -n 80 --no-pager
-```
-
-配置校验通过只说明这一份配置能被加载，不能证明公网和证书已经正常。正式域名、DNS、网站端口和服务都就绪后，Caddy 才能按默认配置申请和续期证书。[Caddy 自动 HTTPS](https://caddyserver.com/docs/automatic-https) · [配置校验](https://caddyserver.com/docs/command-line#caddy-validate)
-
-最后回到**本地终端或换手机流量从外网测试**：
-
-```bash
-BLOG_HOST='blog.example.com'
-curl -I "http://$BLOG_HOST/"
-curl -fsS -o /dev/null -w '%{http_code}\n' "https://$BLOG_HOST/"
-```
-
-**成功标志：**HTTP 返回跳转到 HTTPS，HTTPS 首页返回 `200` 且浏览器没有证书警告。再点进一篇文章、刷新文章深链接、打开图片并试一次站内搜索。发现证书报错时不要用 `curl -k` 把错误压掉，那样没有验证安全连接。[curl 参数说明](https://curl.se/docs/manpage.html)
-
-## 打不开时，按错误位置排查
-
-| 症状 | 先看什么 |
-| --- | --- |
-| `ssh` 一直超时 | 核对实例运行状态、公网 IP、SSH 端口、云端入站规则和系统防火墙。若报 `Permission denied`，连接已经到了认证阶段，先查账号、密钥或绑定关系，不是继续开端口。 |
-| 域名查不到或查到旧 IP | 检查记录是否加在正确的 DNS 管理商，`blog` 是否拼错，再核对原有 `A` 或 `AAAA`。改完以实际查询结果为准，不靠反复刷新猜测。 |
-| 域名能解析，但 HTTPS 失败 | 先看 `systemctl status caddy`，再查 `journalctl` 中与该域名相关的错误。确认公网 80/443 可达、没有被其他服务占用、配置中的域名和解析一致。遇到临时签发问题先查日志，不连续重启或反复试签。 |
-| HTTPS 正常，但首页 404 | 先查 `root` 和 `index.html` 是否在同一层，再用 `sudo -u caddy test -r` 检查实际权限。若只坏在某篇文章或资源，再核对它在构建产物里的路径和 Astro 的站点路径设置。 |
-| 首页正常，文章样式或搜索坏了 | 先用本地生产预览复现。如果本地正常，核对是否传了整个 `dist/`，而不是只传 `index.html`，并在浏览器看失败请求所指的文件是否真的存在。 |
-
-如果这些检查还不能定位，用**一个具体失败现象**找帮助，例如“SSH 正常，域名 A 记录正确，Caddy 日志显示 443 被占用”。带上脱敏的错误行，别贴私钥、账号密码或完整云控制台截图。
-
-## 以后发文章：新建一版，不覆盖旧版
-
-第一次上线后，发文章不是重新装服务。**改 Markdown → 本地重新构建 → 上传到新的版本目录 → 检查内容和权限 → 切换网站目录 → 验收。** 举例：用第 3 步把目录名里的 `r01` 改成 `r02`，确认 `/srv/blog/releases/r02/index.html` 存在。然后只把本站 Caddyfile 的 `root` 从 `r01` 改成 `r02`，按第 5 步校验并重载。域名、证书、Caddy 的数据目录都不用改。
-
-如果新版打不开或内容不对，把 `root` 改回 `r01`，重新校验、重载，然后从外网确认原首页和文章恢复。新旧目录分开，已从新版删掉的文件就不会因为覆盖式上传而留在线上；但如果旧版含有必须撤下的隐私内容，**不要回退到含该内容的版本**。旧版本只留在独立目录，不放进正在对外提供的目录下。
-
-建议先用测试文章做一次 `r01 → r02 → r01` 演练，不等到正式故障才尝试。能验证新版出现、旧版恢复，就已经跑通最重要的更新闭环。**这之后再换封面和动效**，改坏了也有上一版可恢复。
+| 本机起不来，提示旧 Content Collections | 是不是在 Astro 7 的旧目录？检查 `package.json` 和锁文件；回到干净模板。 |
+| 本机好了，GitHub 构建红色 | Actions 点进第一个失败的步骤；查锁文件有没有一起提交、Linux 上图片路径大小写是否一致。 |
+| Actions 绿色，但没有 `blog-dist` | 确认点的是 `Build blog`，不是上游自带检查；看上传步骤和保留期。 |
+| 产物存在，服务器报 `401`/`403`/`404` | 用下方日志核对令牌到期、仓库选择、Actions 读权限、工作流文件名和组织批准；404 也可能是权限隐藏了私有仓库。 |
+| 服务器下载超时 | 在主机检查到 GitHub 的 HTTPS 出站和 DNS。不要关闭证书校验、暴露管理端口或把令牌发给别人排查。 |
+| 服务日志说已发布，公网仍是旧版本或 `403/404` | 对照 `__build.txt`、站点目录和 `index.html`，检查 DNS、1Panel 访问日志、文件的可读权限和缓存。 |
+
+**腾讯云终端：**
+
+```bash
+systemctl list-timers --all blog-deploy.timer
+sudo journalctl -u blog-deploy.service -n 80 --no-pager
+```
+
+脚本检查通过之前不会同步；同步期间失败则要核查线上是否部分更新。正常回退是在 Git 里**新增一个撤销提交**，不重写历史：在本机 `main` 用 `git log --oneline -5` 确认要撤的那一个普通提交，执行 `git revert 提交号`（换成实际提交号），检查构建后 `git push`。撤销提交也会走同样的自动流程。不要对首次基线提交或不确定的合并提交盲目执行。[Git revert](https://git-scm.com/docs/git-revert)
+
+如果旧版含有必须撤下的私人内容，不要回退到那份旧版。
+
+若要紧急停止自动更新，在服务器执行 `sudo systemctl disable --now blog-deploy.timer`，并用 `systemctl status blog-deploy.service` 看是否已有任务在跑；停定时器不会中断已开始的同步。确认服务不在写入后再按先前记录的备份或 1Panel 备份恢复，核对首页和文章。修复原因并验证新构建，才重新启用定时器。如果从备份恢复了旧文件但回到的是同一个构建，先推一个经确认的新提交，避免服务因已记录该运行而跳过部署。
+
+**验证范围：**Mac 上已经实际验证原版模板可安装、首页与文章可打开、`build` 可生成网页。Windows、实际 GitHub Actions 和你的腾讯云 1Panel 仍需按本教程逐关验收。不要以构建绿灯替代公网检查。
 
 ## 更新记录
```

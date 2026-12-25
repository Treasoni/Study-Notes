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

# 已核验素材：从 Fuwari 双平台到腾讯云静态发布

检索日期：2026-12-25。下面均为一手来源（官方文档、仓库或工具手册）；滚动文档未使用不明发布日期。没有在用户的 GitHub 仓库、Windows 或生产服务器执行操作。

## 来源清单

| ID | 来源与发布者 | 日期或版本、证据位置 |
| --- | --- | --- |
| F | [Fuwari 锁定快照](https://github.com/saicaca/fuwari/commit/6d39b0dec41282e7852e23e032998a5789abee28) / saicaca；[README](https://github.com/saicaca/fuwari#readme) | 6d39b0d；`package.json` scripts/dependencies、`src/config.ts`、`src/components/Footer.astro`、`scripts/new-post.js` 和 `src/content/posts/guide/`。 |
| N | [Node.js 下载](https://nodejs.org/en/download)、[pnpm install](https://pnpm.io/cli/install#--frozen-lockfile)、[PowerShell 命令优先级](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_command_precedence) | 滚动；22.x 选项、保留锁文件、显式指定扩展名。 |
| V | [Astro 6 迁移](https://docs.astro.build/en/guides/upgrade-to/v6/#removed-legacy-content-collections)、[Astro 7 迁移](https://docs.astro.build/en/guides/upgrade-to/v7/) | v6/v7，旧内容集合与 Markdown 处理器改动。 |
| AI | [Claude Code 安装](https://code.claude.com/docs/en/setup)和[项目指令](https://code.claude.com/docs/en/memory)；[Codex CLI](https://learn.chatgpt.com/docs/codex/cli)和[AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | 滚动；打开项目、项目级规则、原生 Windows。 |
| G | [GitHub 导入项目](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)、[安全用法](https://docs.github.com/en/actions/reference/security/secure-use)、[Actions 语法](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) | 滚动；空仓库、最小权限、固定 action 提交、push 分支和并发行为。 |
| U | [checkout 6.0.2](https://github.com/actions/checkout/releases/tag/v6.0.2)、[setup-node 6.4.0](https://github.com/actions/setup-node/releases/tag/v6.4.0)、[upload-artifact 7.0.2](https://github.com/actions/upload-artifact/releases/tag/v7.0.2) 和[整目录示例](https://github.com/actions/upload-artifact#upload-an-entire-directory) | 固定发行，默认归档；可设置保留期、空产物报错、隐藏文件默认不上传。 |
| A | GitHub [Workflow Runs API](https://docs.github.com/en/rest/actions/workflow-runs#list-workflow-runs-for-a-workflow)、[Artifacts API](https://docs.github.com/en/rest/actions/artifacts#download-an-artifact)、[细粒度令牌](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) | 滚动；单工作流查找、查询 `branch/event/status`、下载需要仓库 Actions 读权限。 |
| CLI | [gh run list](https://cli.github.com/manual/gh_run_list)、[gh run download](https://cli.github.com/manual/gh_run_download)、[gh 环境变量](https://cli.github.com/manual/gh_help_environment)、[Linux 安装](https://github.com/cli/cli/blob/trunk/docs/install_linux.md) | 滚动；不进入源码库也能指定 `--repo`，单个制品展开到 `--dir`，令牌从 `GH_TOKEN` 读取。 |
| P | 1Panel v2 [创建站点](https://1panel-dev.github.io/docs/v2/user_manual/websites/website_create/#4)、[网站配置](https://1panel-dev.github.io/docs/v2/user_manual/websites/website_config_basic/)、[证书申请](https://1panel-dev.github.io/docs/v2/user_manual/websites/certificate_create/) | v2，第 4 节静态站、目录/默认文档/HTTPS；操作名因面板版本可不同。 |
| T | 腾讯云 [配置安全组](https://cloud.tencent.com/document/product/213/15377)、[备案前置](https://cloud.tencent.com/document/product/243/39038)、[备案资源](https://cloud.tencent.com/document/product/243/18908) | 厂商说明；大陆节点、适用资源、80/443。 |
| S | [systemd.exec](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html)、[systemd.timer](https://man7.org/linux/man-pages/man5/systemd.timer.5.html)、[rsync](https://download.samba.org/pub/rsync/rsync.1.html) | `LoadCredential` 需要 systemd 247+；状态目录、定时，排除、校验和、延迟同步。 |

核心采集 snapshots 已读取：`.cache/research/eba6024633e7da0e4a3a00932a54ebab463b4ae3ac514e69398a05085acedf34/body.md` 是列表参数；`.cache/research/815b73a2d344ba20f98f561a960aef59f06248e2c11a3cd58b1cbb6585235ddb/body.md` 是 `--dir`；`.cache/research/1dcb4488ee8b5bd6a51a203c5b8ffd62d6de1503c2bde9e66984b7f5fc55627b/body.md` 是第 140–178 行静态网站；`.cache/research/b7b1e8c5d63fb6c16fd6e5f1d0dead99d59d8847b00f51eaf88772ecc63e5d78/body.md` 为版本依赖。无 Trafilatura 时使用成功的结构化正文，已用网页工具交叉复核。

## 结论与来源

1. F/N/V：快照版本 Astro 5.13.10、pnpm 9.14.4，主题仍用 `src/content/config.ts`。先用官方 Node 22 LTS 当前补丁、`install --frozen-lockfile`；Windows PowerShell 显式 `npx.cmd`；macOS `npx`。实际 Mac 对同一快照的 dev 首页、文章和 build 测试成功；环境 Node 26，不等于 Node 22 或 Windows 已实测。模板示例用 `pnpm new-post first-post/index` 创建目录；封面采用同目录 `./cover.jpg`。
2. F/AI/G：`src/config.ts` 的 `siteConfig`、`navBarConfig`、`profileConfig` 控外观；`Footer.astro` 可只加一句短文本，保留版权、RSS、Sitemap。Codex 或 Claude Code 二选一，只许改此文件，用户先看差异、编译、预览再提交。上传独立仓库，默认私有作为源码管理；线上生成物却是公开的。移走原模板自带 `biome.yml` / `build.yml` 到项目外备份可避免混淆，发布只用 `blog.yml`。
3. G/U/A：工作流只在 `main` push 构建；`contents: read`、checkout 不留持久凭据；同一并发组取消多余旧构建。上传确切 `dist/`、名为 `blog-dist`，设置 `if-no-files-found: error`、14 天保留期。记录产物对应提交，有助于诊断。不把管理凭据给 CI。
4. P/T：首次上线先创建单独的静态站，验证 DNS 和 HTTPS、站点真正读取的宿主机目录，运行目录只是站点根下被服务的一层。用实际目录与探针而不是猜 `/opt/1panel`；根域或子域根路径的 `base` 是 `/`。大陆公网前按腾讯云核对备案。保留面板和 SSH 的既有管理访问限制。
5. A/CLI/S：主机用 Actions 只读细粒度令牌，从指定 `blog.yml` 的 `main` push 最新成功运行下载 `blog-dist`，解到状态目录内 mktemp 路径再检查 `index.html` 和构建标识。由专用 Linux 用户和 systemd timer 运行，只写新建、专用、有哨兵的静态目录，不执行下载内容。令牌通过 `LoadCredential` 传递。`rsync --checksum --delay-updates --delete-delay` 同步；不全站原子切换，先保留证书挑战目录与哨兵，测试运行计划与权限。`git revert` 产生新可审核提交回退，首次/紧急可暂停定时器并从独立备份恢复。构建、下载失败发生在写目录前，不应清空原站；同步中断需要检查现场。

## 覆盖与缺口

- 在官方源码中核对过首页模板、文章目录、Footer、上游工作流和站点默认配置。中国大陆节点到 Github 的实际出站质量、用户面板版本/运行路径、证书及计划配额须用户现场确认。若出站失败，不关闭 TLS 校验、不改成让公网 runner 登录生产机，先修连通性。
- Windows 预览、GitHub 真正运行 Actions、1Panel 写入与 systemd 定时均不宣称已执行。发布脚本可用临时目录和替身模拟正常/未变化/拒绝空产物路径；模拟不能替代授权部署测试。
- 只重用旧教程的概念和必要提示，不复制两套不同部署方式。

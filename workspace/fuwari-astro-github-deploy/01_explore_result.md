# 探测结果：Fuwari 双平台与腾讯云自动部署

2026-12-25 查阅公开资料。三组先验证路线是否成立，再按需要深查；无可用资料的步骤不承诺已实测。

## 候选来源

| 方向 | 来源 | 层级 / 日期 | 帮助 / 评分 |
| --- | --- | --- | --- |
| 本地 | [Fuwari 原仓库](https://github.com/saicaca/fuwari) | 一手，上游 README | 启动、创建文章、构建与配置入口；5 |
| 本地 | [实测快照 6d39b0d](https://github.com/saicaca/fuwari/commit/6d39b0dec41282e7852e23e032998a5789abee28) | 一手，固定修订 | 锁定与旧主题匹配的 Astro 5/pnpm；5 |
| 本地 | [安装 Node.js](https://nodejs.org/en/download) | 官方，滚动 | macOS 和 Windows 安装与版本选择；4 |
| 本地 | [PowerShell 命令优先级](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_command_precedence) | 官方，滚动 | Windows 显式调用 `npx.cmd`；4 |
| 协作 | [Claude Code 安装](https://code.claude.com/docs/en/setup) | 官方，滚动 | 原生 Windows 及 macOS 按平台安装；5 |
| 协作 | [Claude 项目指令](https://code.claude.com/docs/en/memory) | 官方，滚动 | `CLAUDE.md` 的职责；4 |
| 协作 | [Codex 项目指令](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | 官方，滚动 | `AGENTS.md`；5 |
| 协作 | [上传本地代码到 GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github) | 官方，滚动 | 空仓库、首推、敏感文件提醒；5 |
| 发布 | [1Panel v2 创建网站](https://1panel-dev.github.io/docs/v2/user_manual/websites/website_create/) | 官方，v2 | 面板的静态网站选择及代号；5 |
| 发布 | [GitHub Actions 制品接口](https://docs.github.com/en/rest/actions/artifacts?apiVersion=2022-11-28) | 官方，API 版本 2022-11-28 | 读权限、过期行为；5 |
| 发布 | [GitHub CLI 查找工作流运行](https://cli.github.com/manual/gh_run_list) | 官方，滚动 | 筛选 main 的成功运行；5 |
| 发布 | [GitHub CLI 下载构建产物](https://cli.github.com/manual/gh_run_download) | 官方，滚动 | 服务器取指定运行的单一产物；5 |
| 发布 | [腾讯云网站备案前置](https://cloud.tencent.com/document/product/243/39038) | 官方，滚动 | 位于中国大陆时在公开上线前核对备案；5 |

## 方向选择

同一份博客源码、两套本地命令、一条腾讯云部署主线。AI 在本机帮忙改代码，GitHub Actions 在云端构建；腾讯云主机定时主动拉取已成功构建的静态产物，1Panel 的 OpenResty 提供网页。选定出站拉取，是为了不让 GitHub runner 登录生产机，不新增 SSH 入站规则，并把凭据权限限于读取一个仓库的 Actions。用户已选腾讯云而非 GitHub Pages。

## 下一步与缺口

- 核实 1Panel 站点主目录、HTTPS 与容器/宿主之间的路径区别；不硬编码面板安装位置。
- 核实 `GH_TOKEN`、上传动作版本、保留期、最小权限，以及脚本在产物缺失时的行为；官方源不能证明用户主机到 GitHub 的连通性。
- macOS 原版已验证，Windows 和实际 1Panel 部署端到端未验证。文稿需标明，提供可观察的检查点。

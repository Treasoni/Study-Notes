# 本地起步补充：核验范围

- 核对时间：2026-12-24。[Node.js 22 安装包](https://nodejs.org/download/release/latest-v22.x/) 提供 Windows 平台相应架构的 `.msi` 和 macOS 的 `.pkg`。PowerShell 可用带扩展名的命令选择对应入口；本次用 `npx.cmd`，不要求改变系统脚本执行策略。[Microsoft 命令规则](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_command_precedence)
- [Fuwari 官方说明](https://github.com/saicaca/fuwari#getting-started)及[模板配置](https://github.com/saicaca/fuwari/blob/main/package.json)支持安装依赖、开发预览、创建 Markdown 文章及生产构建。选择 ZIP 下载的方式以免零基础读者额外安装 Git；示例中的 `pnpm@9.14.4` 来自核对时的模板 `packageManager` 字段，不假设未来永远是同一版本。
- [Astro 配置](https://docs.astro.build/en/reference/configuration-reference/#site)区分正式站点 URL 和部署路径前缀：根路径不必填写子路径，配置不代替 DNS 或服务器部署。本补丁没有在读者的 Mac、Windows 或云服务器上实测。

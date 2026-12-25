# Docker 精简更新：事实核对

核对日期：2026-12-25。范围为影响日常实践的命令、网络和权限；应用未实际部署，未访问用户的任何 Docker 环境。原始字节保存在 recovered/docker/。各组的 sources.json 记录逐篇去向；changes.diff 提供旧文和精简稿的逐行比较。

| 已核对内容 | 修订去向及结论 | 来源 |
| --- | --- | --- |
| Compose 安装与命令 | 01：Desktop 与 Linux 插件分开，新装以 docker compose 为主。将 pull、up、restart 分开，明确 down -v 的数据风险。 | [安装](https://docs.docker.com/compose/install/)、[pull](https://docs.docker.com/reference/cli/docker/compose/pull/)、[up](https://docs.docker.com/reference/cli/docker/compose/up/)、[restart](https://docs.docker.com/reference/cli/docker/compose/restart/)、[down](https://docs.docker.com/reference/cli/docker/compose/down/) |
| Docker Hub 与代理 | 02：Docker Hub 的 registry mirror 不等于第三方仓库代理；Daemon 代理与应用代理分层，Desktop 设置不同。移除特定第三方站点永久可用等暗示。 | [镜像缓存](https://docs.docker.com/docker-hub/image-library/mirror/)、[Daemon 代理](https://docs.docker.com/engine/daemon/proxy/)、[CLI 代理配置](https://docs.docker.com/engine/cli/proxy/) |
| Compose 服务名、目录挂载 | 03、08：同网络服务按名称访问；bind 源路径在引擎主机上，默认不传播后续挂载。远端文件先在宿主机验证，能只读就只读。 | [Compose 网络](https://docs.docker.com/compose/how-tos/networking/)、[目录绑定](https://docs.docker.com/engine/storage/bind-mounts/)、[Rclone mount](https://rclone.org/commands/rclone_mount/) |
| GHCR、Misskey | 04：包写权限与目标包授权同时核对；Misskey 依所选版本的配置模板操作。Suwayomi 只保留持久化检查。 | [GitHub Container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)、[Misskey Compose](https://misskey-hub.net/en/docs/for-admin/install/guides/docker/) |
| Music Tag Web、OpenList、slskd | 05–07、09：只引入已证实的用途或权限结构；具体版本的激活条件、默认值、外部资源和网络参数须按环境核对。 | [Music Tag Web](https://github.com/xhongc/music-tag-web)、[OpenList WebDAV](https://doc.oplist.org/guide/advanced/webdav)、[slskd 项目](https://github.com/slskd/slskd) |

未解决：不确认历史第三方镜像站仍可用，不把历史个人参数或开发版镜像当推荐；保留第三方服务、许可证及具体应用升级路径供按所用版本复查。新稿未再依赖历史图片或跨目录的旧双链。通读后未见需要修改已逐组审阅的正文；未做真实应用部署和 Obsidian 渲染验证。

# 批量修订计划

不增加正式笔记。导航跳过。每篇保留框架和核心内容，补回能直接用的操作细节。

- 01 `docker/01 Docker Compose 安装与运维.md`：更新：安装路线、可复现的本地 Compose 示例、配置与应用升级回滚分开讲。
- 02 `docker/02 Docker 镜像拉取排错.md`：更新：按镜像域名分诊，给 DNS、TLS、鉴权三类可验证线索。
- 03 `docker/03 Docker 网络与文件权限.md`：更新：同一 Compose 网络示例、短/长挂载语义与 UID/GID 排查。
- 04 `docker/04 Docker 自托管案例.md`：更新：补 GHCR 发布授权和 403 分流，补 Misskey、Suwayomi 各自部署与备份清单。
- 05 `docker/05 Music Tag Web 上手.md`：更新：补媒体/数据/待处理目录落位、单条写入验证与后台任务边界。
- 06 `docker/06 Music Tag Web 批处理.md`：更新：补批量预演、碰撞规则、暂停与复原、数据库诊断。
- 07 `docker/07 OpenList 和 WebDAV.md`：更新：补账号、虚拟目录、WebDAV 最小测试与常见 HTTP 状态判断。
- 08 `docker/08 Rclone 挂载给 Docker.md`：更新：补 Rclone 远端验证、FUSE 挂载、Compose 只读绑定与重启顺序。
- 09 `docker/09 slskd 运维速览.md`：更新：补 Web/UI 与协议入出站的分工、共享扫描与恢复验证。
- moc `docker/Docker MOC.md`：跳过，导航只提供入口。

第一批：01、02、03；第二批：04、05、06；第三批：07、08、09。共用 Docker 官方资料，应用资料只读必要条目。
交付目标为这 9 个已存在的同名文件；逐份以 original.md 保护基线，待用户审阅差异后才覆盖，不覆盖导航。

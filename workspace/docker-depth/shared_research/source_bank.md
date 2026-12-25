# Docker 深度修订来源库

核对时间：2026-12-25。仅针对本轮新增段落；独立应用还按所选版本复核真实参数。

- 01、03、08：[Compose 服务配置](https://docs.docker.com/reference/compose-file/services/)、[默认网络](https://docs.docker.com/compose/how-tos/networking/)、[目录绑定](https://docs.docker.com/engine/storage/bind-mounts/)。服务名比容器 IP 稳定；发布端口和服务间通信是两层。绑定挂载在 Engine 主机定位源路径，默认可写；测试使用只读输入与明确存在的宿主目录。
- 01、02：[Compose 安装](https://docs.docker.com/compose/install/)、[Docker 的 Linux 安装后配置](https://docs.docker.com/engine/install/linux-postinstall/)、[守护进程代理](https://docs.docker.com/engine/daemon/proxy/)。对 Linux 与 Desktop 分开指引；客户端可执行不代表服务端已启动或当前账号有权访问。守护进程代理应在引擎层配置，Desktop 不使用同一字段。
- 04：[GitHub Container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)、[Misskey Compose](https://misskey-hub.net/en/docs/for-admin/install/guides/docker/)。区分仓库包的权限、Actions 运行令牌和本机认证；应用以目标版本的模板与数据库迁移约束为准。漫画库原始例子只作历史迁移核对，不保证当前镜像路径。
- 05、06：[Music Tag Web 项目](https://github.com/xhongc/music-tag-web) 与历史同目录分册第 2、4、5 章及 FAQ。文件元数据、媒体库视图和后台文件操作分别验证；历史三目录是案例，并非任意版本的承诺。
- 07、08：[OpenList WebDAV](https://doc.oplist.org/guide/advanced/webdav)、[Rclone mount](https://rclone.org/commands/rclone_mount/)。端点通常是与 Web UI 同源的 /dav/，读写权限各自受限。先列远端，再启动 FUSE 挂载，再启动 bind mount 的容器，按层检查。
- 09：[slskd 项目](https://github.com/slskd/slskd)、[Docker 专用说明](https://github.com/slskd/slskd/blob/master/docs/docker.md)。官方快速开始区分 Web 界面与对等监听，并展示 /app 应用目录；本轮只带有适用条件的值，不照搬管理端口公开设置。

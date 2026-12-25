---
title: "OpenList 和 WebDAV"
tags: [docker]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: docker-consolidation
---

# OpenList 和 WebDAV

OpenList 像把多个网盘入口放进同一份目录；WebDAV 是给文件管理器或 Rclone 读写这个目录用的 HTTP 协议。**先证实 OpenList 能浏览目标目录，再测试 WebDAV**，这样出错时知道是网盘驱动还是账号权限。

## 最短验证路径

1. 按目标版本部署 OpenList，确认应用数据目录已挂载、有备份，管理员密码已经更换。旧笔记的镜像口味和运行身份存在版本差异，别覆盖现有数据。
2. 添加一个存储驱动，用不同的虚拟路径区分来源，例如 `/cloud-a`；先从 OpenList 界面打开一份测试文件。区分存储驱动的虚拟路径、远端原路径和宿主机路径。
3. 给专门的 WebDAV 用户分配最小权限；只读只授权读取。确需改文件时，另授权 WebDAV 管理及实际要做的创建、重命名或删除等权限。
4. 在所选部署地址下验证 WebDAV（直接部署通常为 `/dav/`；若有反向代理或子路径，再核对实际 URL）。先列目录、再试读一个小文件；只在测试目录验证写入。

## 部署时把三个路径写清

例如看到 `./data:/opt/openlist/data`，左边是宿主机真正备份的目录，右边是容器里应用的配置位置；后台设置的 `/cloud-a` 则是用户看到的虚拟目录，三者不是同一个路径。OpenList 官方 Docker 安装示例中的 WebDAV 和网页由同一 OpenList 入口提供，不用为 DAV 另起一个容器。

按 [OpenList Docker 安装文档](https://doc.oplist.org/guide/installation/docker)，**高于 v4.1.0（不含 v4.1.0）** 的官方镜像改用内置 UID/GID 1001，旧的 `PUID/PGID` 写法不能直接沿用；文档也允许显式指定运行身份。跨这条边界升级时，先备份数据，核对镜像身份和目录权限。如果日志报不可写，不要先把数据目录开放给所有人。

## 最小验证：一个测试账号、一个小目录

用非管理员试读。例如以 `reader` 为测试用户名，curl 会提示输入密码，不在命令里贴密码。测试地址只替换成你自己的可信 HTTPS 地址：

```bash
curl --user reader --request PROPFIND --header 'Depth: 1' https://files.example.com/dav/
```

| 现象 | 下一步 |
| --- | --- |
| 目录能列出，但具体存储打不开 | 从后台用同一用户可访问的路径区分驱动故障、令牌过期或用户授权范围。 |
| 401 或 403 | 优先查是认证没通过，还是用户已有登录但没获相应权限；反向代理也可能先于 OpenList 拒绝请求。 |
| 404 或 405 | 核对 `/dav/` 路由和代理是否支持 DAV 方法；浏览器能打开 Web UI 不能证明 DAV 方法已透传。 |
| 读成功而写失败 | 依次查 OpenList 管理权限、该文件操作权限以及底层驱动是否支持写入。先测独立目录，不给只读账号补全权限。 |

界面能浏览不代表当前 WebDAV 用户能读；能读不代表能删。对外使用可信 HTTPS，不把管理员账号或网盘令牌放进播放器的公开配置。[OpenList WebDAV 文档](https://doc.oplist.org/guide/advanced/webdav)

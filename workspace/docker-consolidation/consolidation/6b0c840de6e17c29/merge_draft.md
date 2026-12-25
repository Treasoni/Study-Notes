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

界面能浏览不代表当前 WebDAV 用户能读；能读不代表能删。对外使用可信 HTTPS，不把管理员账号或网盘令牌放进播放器的公开配置。[OpenList WebDAV 文档](https://doc.oplist.org/guide/advanced/webdav)

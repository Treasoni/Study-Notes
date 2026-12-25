---
title: "Docker Compose 安装与运维"
tags: [docker]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: docker-consolidation
---

# Docker Compose 安装与运维

用一份 `compose.yaml` 记下服务怎么启动、监听哪个端口、数据放哪。**先确认用的是哪份配置，再改镜像或端口；更新容器前先备份数据。**

镜像像可重复使用的安装包；容器是用它启动的实例。Compose 像一份部署清单，负责让多个容器按清单运行。卷（volume）是 Docker 管理的独立数据位置，不应把要长期保留的数据只留在容器可写层。

## 安装入口

| 环境 | 做法 | 装好后怎么确认 |
| --- | --- | --- |
| Windows 或 macOS | 用 Docker Desktop；Windows 选 WSL 2（Windows 提供的 Linux 环境）时，核对系统版本与后端要求 | 启动 Desktop，执行 `docker version`、`docker compose version` |
| Linux 服务器 | 按对应发行版安装 Docker Engine 和 Compose 插件；Debian/Ubuntu 与 RPM 系的安装步骤不能混用 | `docker version` 看到 Client 与 Server；再看 Compose 版本 |
| 从旧教程迁移 | 以 `docker compose` 为主；旧版独立 `docker-compose` 不当作新装默认 | 检查脚本里的命令和目标机器实际安装方式 |

## 动手实践（新手可先只查表）

在项目目录操作；下面假设服务名为 `app`。

| 操作 | 命令或注意项 |
| --- | --- |
| 核对生效配置 | `docker compose config --quiet`。如用非默认文件，所有命令带同一组 `-f` 参数；注意完整配置输出可能含敏感值。 |
| 拉镜像并应用配置 | `docker compose pull app` 后再 `docker compose up -d app`。pull 只拉取、不启动；up 检测配置或镜像变化后可以重建，已有挂载会保留。 |
| 查看状态与日志 | `docker compose ps`；`docker compose logs --tail 100 app`。还要实测首页或健康接口。 |
| 改了端口或环境变量 | 用 `up -d` 应用变更；`restart` 只是重启现有容器。默认不必先删容器。 |
| 升级失败 | 恢复旧的镜像标签或摘要与配置后重建；如果应用升级过数据库结构，按应用规则恢复兼容的备份，不能假设换回镜像就能回滚。 |

长期服务用验证过的版本，记录镜像、配置和备份位置。不要把 `docker compose down -v` 当成普通重启；它会删除项目定义的命名卷和附着的匿名卷（不含外部卷）。本地构建的服务看 `build:`，不要把拉取仓库镜像当成重新构建。

[Compose 安装](https://docs.docker.com/compose/install/) · [up](https://docs.docker.com/reference/cli/docker/compose/up/) · [pull](https://docs.docker.com/reference/cli/docker/compose/pull/)

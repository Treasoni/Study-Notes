---
title: Docker 知识索引
created: 2026-04-06
updated: 2026-09-18
tags: [docker, MOC, 索引]

---

# Docker 知识索引

> [!info] 概述
> 本索引整理了 Docker 相关的所有笔记，按主题分类，方便快速查找。

---

## 快速导航

| 我想... | 推荐阅读 |
|---------|----------|
| 查 Docker / Compose 常用命令 | [[Docker与DockerCompose命令速查]] |
| 安装 Docker Desktop (Windows) | [[Windows-DockerDesktop安装指南-国内网络版]] |
| 安装 Docker (Linux) | [[Linux-Docker与DockerCompose安装指南-国内网络版]] |
| 加速拉取镜像 | [[DockerDesktop镜像加速器配置]] \| [[镜像加速器vs代理-概念对比]] \| [[厚浪镜像HLmirror使用指南]] |
| 配置容器代理 | [[docker进行代理]] |
| 理解 Docker 网络 | [[Docker网络结构详解]] |
| 更新容器版本 | [[docker容器如何更新]] |
| 解决权限问题 | [[docker里的GID和UID]] |
| 让容器读写宿主机文件 | [[Docker容器服务访问宿主机文件]] |
| 把网盘挂载给容器（OpenList → WebDAV → Rclone） | [[OpenList网盘挂载-00-总目录]] |
| 批量整理音乐文件的标签与封面 | [[MusicTagWeb-00-总目录]] |
| 排查常见错误 | [[docker/docker容器如何更新#配置修改与镜像更新\|docker容器搭建错误的知识讲解]] \| [[docker镜像拉取DNS解析超时排错]] |
| 向 GHCR 推送镜像 | [[GHCR 推送镜像权限配置]] |
| 部署一个完整自建服务（Misskey） | [[使用DockerCompose部署Misskey]] |

---

## 一、入门与安装

### 安装指南
- [[Windows-DockerDesktop安装指南-国内网络版]] - Windows Docker Desktop 国内网络环境安装指南
- [[Linux-Docker与DockerCompose安装指南-国内网络版]] - Linux 服务器 Docker + Docker Compose 国内安装实战指南（Ubuntu/Debian + CentOS/RHEL 双轨） #docker

### 命令速查
- [[Docker与DockerCompose命令速查]] - Docker 与 Docker Compose 命令入门速查（镜像/容器/网络/卷/Compose 编排/排错） #docker #docker-compose

### 基础概念
- [[docker里的GID和UID]] - **核心概念**：容器进程 UID/GID 与宿主目录属主怎么对账；三种解法（`chown` / `user:` / `PUID`·`PGID`）+ 排查三步 + 常见坑 #docker #权限 #UID

---

## 二、网络配置

### 镜像加速
- [[DockerDesktop镜像加速器配置]] - Mac/Windows 镜像加速器配置方法
- [[镜像加速器vs代理-概念对比]] - **核心概念**：镜像加速器与代理的区别和选择
- [[厚浪镜像HLmirror使用指南]] - **前缀重写式加速器（厚浪 HLmirror）**：三类机制分野 + 注册→令牌→`docker login`→改地址→`docker pull` 全链路 + compose/k8s 改写代价与 5 个常见坑 #docker #镜像加速 #前缀重写
- [[docker镜像拉取DNS解析超时排错]] - 镜像拉取 DNS 解析超时实战排错（systemd-resolved 超时 / 失效源占首位） #docker #排错

### 代理配置
- [[docker进行代理]] - 容器内代理配置、HTTP/SOCKS5 区别

### 网络原理
- [[Docker网络结构详解]] - Bridge/Host/Overlay 等网络模式详解

---

## 三、容器管理

### 更新与维护
- [[docker容器如何更新]] - 容器更新、镜像版本切换、回滚方法
- [[docker/docker容器如何更新#配置修改与镜像更新|docker容器搭建错误的知识讲解]] - docker compose 配置修改后的行为

---

## 四、实战应用

### 媒体服务
- [[如何搭建漫画库]] - Suwayomi 漫画服务器搭建指南

### 技巧与工具
- [[docker/如何搭建漫画库#GitHub 文件直链与 Raw 地址|github文件直链方式]] - GitHub raw 链接的格式和用途

### 挂载与文件访问
- [[Docker容器服务访问宿主机文件]] - 容器读写宿主机文件的挂载选型、权限对齐与安全边界完整实战 #docker #挂载 #权限 #安全
- [[SMB挂载-00-总目录]] - **5 册系列总目录**：SMB/CIFS 共享挂载到 Linux 服务器（协议选型 → 手动挂载 → 凭据与开机自动挂载 → 排错 → 容器内挂载）；只有第 5 册与本目录相关 #smb #cifs #nas #挂载 #实战笔记
- [[SMB挂载-05-容器内挂载]] - 第 5 册：容器内直接挂 CIFS 的争议（`SYS_ADMIN`+`DAC_READ_SEARCH` 仍报 `mount error 13`；`--privileged` 可行但被版主反对）与两条替代路径（宿主机挂载 + bind mount / 本地驱动 named volume），**全册为社区经验** #docker #smb #挂载 #容器

### 网盘聚合与挂载
- [[OpenList网盘挂载-00-总目录]] - **6 册系列总目录**：OpenList 聚合网盘 → 开 WebDAV → Rclone 挂载到本地 → 映射给 Docker 容器 #docker #openlist #webdav #rclone #网盘
- [[OpenList网盘挂载-01-OpenList部署]] - 第 1 册：用 Docker 跑起 OpenList，数据持久化
- [[OpenList网盘挂载-02-网盘聚合]] - 第 2 册：存储模型与挂入第一个网盘
- [[OpenList网盘挂载-03-WebDAV服务]] - 第 3 册：开 WebDAV 权限、拿到连接参数表
- [[OpenList网盘挂载-04-Rclone挂载]] - 第 4 册：rclone mount、VFS 缓存档、开机自启
- [[OpenList网盘挂载-05-Docker映射]] - 第 5 册：bind mount 映射给容器、运行身份
- [[OpenList网盘挂载-06-排障速查]] - 第 6 册：链路各段「症状 → 原因 → 动作」

### 音乐标签与整理
- [[MusicTagWeb-00-总目录]] - **总览、两篇实操与三篇附录**：自托管音乐标签编辑器（Music Tag Web），Docker Compose 部署 → 首次登录与 V2 激活 → 刮削与标签编辑 → 整理与批处理；附录含播放生态、进阶配置、排错 FAQ #docker #MusicTagWeb #音乐管理 #实战笔记

### 自托管文件共享
- [[slskd自托管Soulseek客户端/README|slskd：自托管 Soulseek 客户端]] - **4 册系列总目录**：slskd 自托管 Soulseek 客户端实战（部署与运行 → 账号与共享机制 → 日常使用与配置详解 → 安全与进阶速览），含端口三线语义、容器运行身份、配置源合并陷阱、公网部署最小动作清单 #docker #slskd #soulseek #自托管

### 自建服务部署
- [[使用DockerCompose部署Misskey]] - **完整自建实战（6 章）**：三份产物落位 → `compose.yml`/`default.yml`/`docker.env` 逐份拆解 → 构建·初始化·启动 → 升级流程与 NAS 遗留约束 #docker #docker-compose #misskey #自建服务

### CI 与镜像推送
- [[GHCR 推送镜像权限配置]] - GitHub Actions 向 GHCR 推送镜像的权限配置完整指南（Classic PAT + Secret + Workflow 兜底 + 排错） #docker #GitHub-Actions #GHCR

---

## 五、知识关系图

```
                    ┌─────────────────────────────────────────────────────────────┐
                    │                    Docker 知识体系                           │
                    └─────────────────────────────────────────────────────────────┘
                                               │
            ┌──────────────────────────────────┼──────────────────────────────────┐
            │                                  │                                  │
            ▼                                  ▼                                  ▼
    ┌───────────────┐                 ┌───────────────┐                 ┌───────────────┐
    │   安装入门    │                 │   网络配置    │                 │   容器管理    │
    └───────┬───────┘                 └───────┬───────┘                 └───────┬───────┘
            │                                 │                                 │
            │                                 │                                 │
    ┌───────▼───────┐                 ┌───────▼───────┐                 ┌───────▼───────┐
    │ Windows 安装  │                 │ 镜像加速器    │                 │ 容器更新      │
    │ 指南          │                 │ vs 代理       │◄───────────────│ 故障排查      │
    └───────────────┘                 └───────┬───────┘                 └───────────────┘
            │                                 │                                 │
            │                        ┌────────┴────────┐                       │
            │                        │                 │                       │
            │                 ┌──────▼──────┐   ┌──────▼──────┐                │
            │                 │ 镜像加速配置 │   │ 容器代理    │                │
            │                 └─────────────┘   └─────────────┘                │
            │                                                                   │
            └───────────────────────────────────────────────────────────────────┘
                                                │
                                        ┌───────▼───────┐
                                        │ 网络结构详解  │
                                        └───────────────┘
```

---

## 六、学习路径建议

### 新手入门
1. [[Windows-DockerDesktop安装指南-国内网络版]] - 安装 Docker
2. [[DockerDesktop镜像加速器配置]] - 配置镜像加速
3. [[docker里的GID和UID]] - 理解权限问题

### 网络进阶
1. [[镜像加速器vs代理-概念对比]] - 理解两种加速方案
2. [[docker进行代理]] - 配置容器代理
3. [[Docker网络结构详解]] - 深入网络原理

### 运维实践
1. [[docker容器如何更新]] - 容器更新流程
2. [[docker/docker容器如何更新#配置修改与镜像更新|docker容器搭建错误的知识讲解]] - 问题排查

---

## 七、外部关联

- [[../linux/WSL-Windows子系统forLinux]] - WSL 是 Docker Desktop 的底层环境
- [[../外网如何使用代理进行翻墙]] - 代理基础概念

---

## 更新日志

- 2026-09-18：新增 [[SMB挂载-05-容器内挂载]]（[[SMB挂载-00-总目录|SMB/CIFS 挂载到 Linux]] 5 册系列之第 5 册：容器内直挂 CIFS 的两说并存与两条替代路径——宿主机挂载 + bind mount / 本地驱动 named volume；全册为社区经验，无 Docker 官方依据）
- 2026-09-15：新增 [[使用DockerCompose部署Misskey]]（Misskey 自建部署 6 章完整实战：产物落位 / 编排文件 / 应用配置与不可变项 / 数据库口令 / 构建初始化启动 / 升级与 NAS 遗留约束）
- 2026-09-14：新增 [[slskd自托管Soulseek客户端/README|slskd：自托管 Soulseek 客户端]]（自托管 Soulseek 客户端实战，4 册系列：部署与运行 → 账号与共享机制 → 日常使用与配置详解 → 安全与进阶速览）
- 2026-09-14：新增 [[MusicTagWeb-00-总目录]]（自托管音乐标签编辑器 Music Tag Web 实战，8 册系列：项目定位 → 部署 → 首次登录与激活 → 刮削与标签编辑 → 整理与批处理，附附录 A 播放生态 / B 进阶配置 / C 排错 FAQ）
- 2026-09-14：重写 [[docker里的GID和UID]]（原为 4 节口语化小文，现为完整入门指南：概念 → 根因 → 三招解法 → 排查三步 → 常见坑；修正「PUID/PGID 是通用做法」的事实错误，补 frontmatter）
- 2026-09-14：新增 [[厚浪镜像HLmirror使用指南]]（前缀重写式加速器完整指南：三类机制分野 / 全链路实操 / compose·k8s 改写代价 / 常见坑）；同日在 [[镜像加速器vs代理-概念对比]] 顶部补「镜像加速器不止一类」订正块
- 2026-09-12：更新 [[OpenList网盘挂载-03-WebDAV服务]]（新增 §3.6「反向对照：OpenList 也能当 WebDAV 客户端」——补「地址/账号填谁的」方向对照，附坚果云、群晖 NAS、另一台 OpenList 三个实例；第 2 册 §2.6 加交叉双链）
- 2026-09-12：新增 [[OpenList网盘挂载-00-总目录]]（OpenList → WebDAV → Rclone → Docker 全链路实战，6 册系列）
- 2026-08-29：新增 [[Docker容器服务访问宿主机文件]]（容器读写宿主机文件的挂载/权限/安全完整实战）
- 2026-08-28：新增 [[docker镜像拉取DNS解析超时排错]]（镜像拉取 DNS 解析超时实战排错）
- 2026-08-08：新增 [[Docker与DockerCompose命令速查]]（Docker 与 Docker Compose 命令入门速查）
- 2026-08-08：更新镜像加速器相关笔记（修正 `~/.docker/daemon.json` 对 Docker Desktop 无效的误导；标记 USTC/NJU 等失效镜像源）
- 2026-08-08：新增 [[GHCR 推送镜像权限配置]]（CI 推送 GHCR 权限配置指南）
- 2026-08-04：新增 [[Linux-Docker与DockerCompose安装指南-国内网络版]]（12 篇笔记）
- 2026-05-14：更新索引（11 篇笔记）
- 2026-04-06：创建 MOC 索引

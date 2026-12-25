---
title: "Home Assistant 三种部署方式对比与选型"
tags:
  - 智能家居/HomeAssistant
  - 学习笔记
  - 部署方式
  - MOC
created: 2026-08-05
updated: 2026-12-25
status: 已完成
source_project: home-assistant-deployment-methods
type: study-note
---

# Home Assistant 01 部署选型与首次安装

**先选 HAOS 或 Container，再走对应路线。** 看完后，你应该能解释谁负责更新、找到正确的安装入口，并从手机或电脑打开自己的 HA。

## 先选安装方式：你愿意自己管多少东西？

把 Home Assistant（HA）想成家里的中控室。**Core** 是中控程序，负责设备状态和自动化；**Supervisor** 是管理员，负责调度系统更新和 Apps；**HAOS** 把操作系统、管理员和中控程序装成一套。装进虚拟机（VM）相当于在现有服务器里给 HAOS 一台独立电脑，它仍是 HAOS。

| 你的情况 | 建议 | 要承担的维护 |
| --- | --- | --- |
| 新手、独占小主机，想用图形界面管理 | HAOS 裸机 | 主机硬件、备份和家中网络 |
| 有 Proxmox 等虚拟化平台，还想用 Apps | HAOS 虚拟机 | 虚拟网卡、磁盘、USB 直通 |
| 已有 Linux Docker 主机，愿意管理伴生服务 | Home Assistant Container | Linux、容器重建、配置和独立服务的数据 |

旧资料的「三种」把 HAOS 虚拟机、Container 与 Supervised 放在一起比较。现在只把 **HAOS 和 Container** 当作新装选择：Core（独立 Python 安装方式）和 Supervised 从 **2025.12** 起不再获官方支持。这里说的 Core 安装方式，不是指系统里的 Core 程序消失了。[安装方式说明](https://www.home-assistant.io/installation/how-home-assistant-runs/) · [2025.12 支持变更](https://www.home-assistant.io/blog/2025/12/03/release-202512/#core-and-supervised-installation-methods-and-32-bit-systems)

## 路线 A：安装 HAOS，首次能登录就算过关

1. **找对镜像。** 从[官方安装入口](https://www.home-assistant.io/installation/)选设备类型；实体机、板卡和各虚拟化平台要用对应镜像。优先选稳定的存储和有线网。
2. **实体机：** 按平台文档确认引导要求；通用 x86-64 从 UEFI 启动，按文档处理 Secure Boot。安装前确认不会写错目标盘，刷写会覆盖盘中数据。
3. **虚拟机：** 下载对应平台的虚拟磁盘镜像，解压、导入、挂到 VM 并设为启动盘。用 Linux/KVM、VMware 或 NAS 自带平台时，不混用磁盘格式和硬件控制器设置。用桥接网卡让 VM 拿到局域网地址。需要 USB 协调器时再做直通，在 HA 中验证设备可见。
4. **首次引导：** 打开 `http://homeassistant.local:8123`；名称打不开时从路由器查 IP，打开该 IP 的 8123 端口。看到创建账户或恢复备份页面，说明 Web 服务已起来。先注册所有者或恢复已有备份，再接一台灯或传感器。

> [!tip] 验收点
> 手机和电脑在同一局域网都能登录；界面能显示一个实体（例如 `light.living_room`），控制后能看到真实状态变化。默认不把端口直接转发到公网上。

## 路线 B：Linux Container，用一份 Compose 管配置

Compose 是容器的启动清单。最重要的是把持久目录挂到 `/config`，其中不仅有 `configuration.yaml`，也有隐藏目录 `.storage` 等数据。删除容器不是删除配置，但挂错目录会像「系统变成了新的」。

### 动手实践（新手可跳过）

下面是仅用于本机 Linux、无额外 USB 或蓝牙需求的起步示例。先建好宿主机的 `./config`，在同一项目目录放 `compose.yaml`：

```yaml
services:
  homeassistant:
    image: ghcr.io/home-assistant/home-assistant:stable
    restart: unless-stopped
    stop_grace_period: 60s
    network_mode: host
    environment:
      TZ: Asia/Shanghai
    volumes:
      - ./config:/config
```

```bash
docker compose config
docker compose up -d
docker compose ps
docker compose logs --tail 100 homeassistant
```

从局域网访问宿主机 IP 的 8123 端口。Linux 的 host 网络直接使用宿主网络，不再配 `ports`；若改为 bridge（容器自有网络），端口映射只解决访问 Web，不保证自动发现正常。USB 可优先使用设备稳定路径 `/dev/serial/by-id/…`，再按文档映射；蓝牙通向宿主 BlueZ，按需加 D-Bus 和所需能力。本精简模板不是官方全功能模板，不为普通 Web 起步默认加全特权。生产不要依赖会漂移的 `stable` 标签，换成自己验证过的具体版本。[Linux 安装](https://www.home-assistant.io/installation/linux/) · [蓝牙配置](https://www.home-assistant.io/integrations/bluetooth/)

## 迁移和国内网络：先保留一条能退回去的路

- **迁移：** 先记录当前安装方式、版本、USB 绑定、第三方依赖与备份范围；导出备份和恢复所需密钥。旧 Supervised 需要 Apps 时优先迁 HAOS；保留 Linux 宿主可用 HAOS VM 或 Container。恢复后查实体、自动化、USB 和外置数据库。旧实例先下线或隔离，避免两套自动化同时控制设备。
- **镜像：** 先用官方镜像和可验证来源。HAOS-CN 是社区发行方案，不等同于官方 HAOS；只有评估发布者、镜像完整性、更新来源、回到官方的操作后，再用隔离环境测试，不把它当默认路线。
- **换源：** 区分基础镜像仓库、HAOS Supervisor 管理的组件下载、系统更新和 HACS 的 GitHub 下载。一个「加速地址」解决不了全部问题。旧文改宿主配置、替换组件源和测得的速度均不当作现行通用步骤。

## 快速自检

不想维护 Docker、又想把现有服务器留给其他服务，选什么？选 HAOS 虚拟机，Apps 和 Supervisor 都保留，同时不接管宿主系统。

## 深入查原文

[旧版选型决策树](../../../../homeassistant/%E4%B8%89%E7%A7%8D%E9%83%A8%E7%BD%B2%E6%96%B9%E5%BC%8F%E5%AF%B9%E6%AF%94%E4%B8%8E%E9%80%89%E5%9E%8B/06_%E9%80%89%E5%9E%8B%E5%86%B3%E7%AD%96%E6%A0%91%E4%B8%8E%E5%BB%BA%E8%AE%AE.md) · [HAOS 各平台安装原文](../../../../homeassistant/haos-deploy/%E9%83%A8%E7%BD%B2%20HAOS%20%E8%AF%A6%E7%BB%86%E6%95%99%E7%A8%8B.md) · [Container 深入教程](../../../../homeassistant/docker-ha/Docker%20%E9%83%A8%E7%BD%B2%20Home%20Assistant%20%E5%AE%8C%E5%85%A8%E6%8C%87%E5%8D%97.md)

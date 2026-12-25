---
title: "Linux Container 最小部署"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# Linux Container 最小部署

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

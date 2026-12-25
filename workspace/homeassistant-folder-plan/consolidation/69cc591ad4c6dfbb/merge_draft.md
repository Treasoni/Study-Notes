---
title: "Linux Container 安装：先把 /config 留住"
tags:
  - 智能家居/HomeAssistant
  - 部署方式
created: 2026-12-25
updated: 2026-12-25
type: study-note
---

# Linux Container 安装：先把 /config 留住

## 路线 B：Linux Container，用一份 Compose 管配置

选这条路，实际是让 Docker 跑 Home Assistant Core，宿主系统和配套服务由你自己维护。这里按 **Linux Docker Engine + Compose** 整理，不把这套 host 网络和设备挂载直接搬到 Docker Desktop。Docker 版没有 Supervisor，管理入口是 `docker compose`，不是 HAOS 的 `ha` 命令。

### 先选对宿主目录

Compose 像容器的启动清单。容器可以重建，真正要保留的是映射到 `/config` 的宿主目录：

- **首次安装：** 在项目目录创建一个新的 `config/`，不要把不相干的旧目录挂进去。启动后确认宿主目录里生成了配置，别只看容器显示在运行。
- **已有实例：** 先确认上一实例实际挂载的目录并做好备份，再指向同一个宿主持久目录。不要把现有 `docker run` 的实例和新 Compose 实例同时连到同一份配置或同时控制设备；先停旧实例，再切换。旧容器先留着，不用为了换编排方式而删除数据。
- **确认保存范围：** `configuration.yaml` 是配置入口，隐藏目录 `.storage` 保存界面配置的一部分，`custom_components/` 则存放自定义集成。备份检查整个 `/config`，不要只复制一个 YAML；存放在外部数据库或独立服务中的数据要另行处理。

### 动手实践（新手可跳过）

在宿主项目目录保存 `compose.yaml`。这是原主篇的最小模板，用于 Linux 局域网起步，**不包含 USB 或蓝牙权限**；`./config` 与 `compose.yaml` 放在同一个项目目录。若复用绝对配置路径，要显式替换模板中的挂载。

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

先看渲染后的 Compose 配置是不是指向预期目录，再启动。最后从同一局域网浏览器打开 **宿主机 IP 的 8123 端口**，看到创建账户或登录页，再验证宿主 `config/` 中的文件、重启后登录与配置是否保留。若旧实例迁来却出现全新向导，先停下来核对挂载，不在空目录里重新配置。

### 联网、接设备与更新怎么选

| 情形 | 做法 |
| --- | --- |
| 界面打不开 | 先看容器是不是正常启动、宿主 8123 是否已有进程占用；再查客户端地址和宿主防火墙。仅对需要的局域网访问放行，不照抄全网放行命令 |
| 界面能开，但找不到局域网设备 | Linux 的 host 模式共享宿主网络，不再加 `ports:`；bridge 模式映射端口通常只能保证 Web 可达，不能用它推断 mDNS/SSDP 发现也正常 |
| 接 Zigbee / Z-Wave 串口 | 宿主有 `/dev/serial/by-id/` 稳定路径时优先用它；在 Compose 的 `devices` 中只映射需要的设备，并确认容器看到的路径及权限。不要为解决一个串口错误直接启用全特权 |
| 需要宿主蓝牙 | 蓝牙不是普通串口。先确认宿主的 BlueZ 蓝牙服务和适配器，再按[蓝牙配置](https://www.home-assistant.io/integrations/bluetooth/)补 D-Bus 挂载及所需权限；不把蓝牙挂载放进无蓝牙需求的默认模板 |
| 拉镜像失败或要上线 | `ghcr.io` 和 Docker Hub 是不同仓库，Docker Hub 加速不代表 `ghcr.io` 可用。先确认具体镜像来源和拉取错误；`stable` 是浮动标签，长期运行记录并使用实际验证过的标签，升级前做备份，不把只换回旧镜像当成数据回滚 |

[原笔记所引的 Linux 安装说明](https://www.home-assistant.io/installation/linux/)

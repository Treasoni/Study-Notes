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

选型先看你想把多少维护工作交给 HA，再看手头有没有合适的设备。新装只在 **Home Assistant OS（HAOS）** 和 **Home Assistant Container** 之间选；HAOS 裸机和 HAOS 虚拟机是同一种安装方式的两种落地形态。

### Core、Supervisor 和 Apps 分别做什么

把 Home Assistant（HA）想成家里的中控室。**Core** 是中控程序，负责设备状态和自动化；**Supervisor** 是管家，负责管理 HAOS 的更新和 **Apps**（旧称 Add-ons）。Apps 是由管家启动和管理的配套服务，不是运行在 Core 里的设备集成。HAOS 把系统、管家和中控程序装在一起；Container 则是在你自己管理的 Linux 宿主上运行 Core。

### 三种常见部署形态对比

| 比较项 | HAOS 裸机 | HAOS 虚拟机 | Home Assistant Container |
| --- | --- | --- | --- |
| 适合什么环境 | 有专用设备，不想维护虚拟化或 Docker | 有 Proxmox、VMware 等平台，要让物理机继续跑其他服务 | 已有常开的 Linux Docker 主机，愿意自行运维 |
| Supervisor 和 Apps | 有 | 有 | 无；需要配套服务时另行部署和维护 |
| 系统与更新 | HAOS 内管理更新；自己维护硬件和网络 | HAOS 内管理更新；还要维护虚拟化宿主、磁盘和网卡 | 自己维护 Linux、镜像和容器重建 |
| 备份与恢复 | 做 HA 备份并留一份异机副本 | 同左；虚拟机快照可辅助手动回退，不替代异机备份 | 备份 HA 配置与持久化数据；独立服务的数据也要另管 |
| 无线设备与协调器 | 先确认设备兼容，接入需要的硬件与服务 | 同左；USB 协调器还要做直通并验证 | 不自带托管服务；用到 Thread 或 Z-Wave 时，先确认外部服务、网络和硬件接法 |
| 资源和共存 | 占用一台物理设备 | 为 HAOS 分配虚拟机资源；其他服务仍可跑在同一物理机上 | 与其他容器共存；给 HA 和配套服务一起留容量 |

### 按三步做选择

1. **先问：我是否依赖 HA 自己管理的 Apps？** 依赖，或是不想维护配套服务，就选 HAOS。有专用设备选裸机；要复用现有服务器并保留宿主控制权，选 HAOS 虚拟机。不要把「宿主要跑别的业务」误当成排除 HAOS 虚拟机的理由。
2. **否则再问：我是否已经会维护 Docker？** 有常开的 Linux 主机，而且愿意管网络、设备映射、备份和更新，就选 Container。若只是想省事，不必为 HA 额外引入 Docker。
3. **最后查：这个方案能否接设备、能否恢复？** 先验证手上的协调器能接入，再确认备份从哪里取、如何还原。资源紧张时按实际负载和配套服务估算，不拿旧文的空闲内存数字当配置门槛。

### 旧 Supervised 怎么处理

旧资料把 HAOS、Container 与 Supervised 放在一起比较。Supervised 曾在用户自己管理的 Linux 上同时提供 Core 和 Supervisor；按原笔记所引的支持变更，Supervised 与 Core 的独立 Python 安装方式从 **2025.12** 起不再获官方支持，不作为新装选项。这里的 Core 指一种旧安装方式，不是说中控程序消失了。已有 Supervised 的读者可先看下方「迁移和国内网络」一节。[安装方式说明](https://www.home-assistant.io/installation/how-home-assistant-runs/) · [2025.12 支持变更](https://www.home-assistant.io/blog/2025/12/03/release-202512/#core-and-supervised-installation-methods-and-32-bit-systems)

## 路线 A：安装 HAOS，首次能登录就算过关

实体机是把 **HAOS 写进一块专用盘**；虚拟机是**把已经装好 HAOS 的虚拟硬盘接到一台空 VM 上**。两条路线不共用镜像，但都以局域网内能进入初始化向导为验收起点。

### 准备镜像、存储和网络

1. 从[官方安装入口](https://www.home-assistant.io/installation/)按设备选镜像，不拿一份镜像到处试。虚拟机按平台选择对应磁盘格式；如发布页提供校验值，下载后与官方值核对，再解压或导入。
2. 长期运行优先选可靠的 SSD，给数据库、媒体和备份留空间。旧 VM 教程用 **2 vCPU、2–4 GB 内存和至少 32 GB 磁盘**作为规划参考；不要把它当成所有硬件的统一要求。实际按平台文档、负载和磁盘增长留余量。
3. 先备有线局域网和能联网的环境。虚拟机优先用接入正确局域网网段的桥接网卡；这里的桥接是让 VM 在家里网络上获得自己的地址，不是 Docker 的 bridge 模式。

### 实体机：写入目标盘，然后从它启动

- **通用 x86-64：** 用对应的官方整盘镜像；把启动模式设为 UEFI，按[通用 x86-64 安装说明](https://www.home-assistant.io/installation/generic-x86-64)处理 Secure Boot。用镜像写入工具选本地下载的镜像和目标盘，**确认目标盘可清空**，再写入。整盘镜像写完即可用来启动，不会再弹出一个安装器。
- **板卡：** 选对应型号镜像和受支持的启动介质，按该型号的安装步骤操作；不要照抄 x86-64 的固件或刷盘步骤。
- **找不到启动盘：** 先检查有没有选错物理盘、固件是不是 UEFI、镜像写入有没有成功，再检查启动顺序。通用 x86-64 旧案例可在固件菜单查看 EFI 分区里的 `\EFI\BOOT\bootx64.efi`，不要用别人的盘符直接改引导项。

### 虚拟机：导入 HAOS 磁盘，不要从空盘启动

通用顺序：**新建 VM → 设好 EFI/UEFI → 导入并挂载解压后的 HAOS 磁盘 → 将该盘设为启动盘 → 接好局域网再开机**。如果向导创建了空白盘，确认 VM 没有先从那块空盘启动。

| 平台 | 镜像和导入 | 启动前要核对 |
| --- | --- | --- |
| Proxmox VE / KVM | 取对应的 `qcow2` 镜像，解压后导入 VM 存储；导入为「未使用的磁盘」时还要挂到 VM | 用 OVMF（UEFI）；把实际 HAOS 磁盘设为首选启动项。旧案例各有 SATA 与 VirtIO SCSI 配法，按所选方案核对控制器、盘号与启动顺序，不混搭 |
| VMware Workstation | 解压出 `vmdk` 文件本身；添加为已有虚拟磁盘，不是添加包含它的文件夹 | 固件选 EFI，并确认 HAOS 盘为启动盘；旧版本无相应界面选项时，旧案例使用 `.vmx` 的 `firmware = "efi"` |
| 群晖 VMM | 用当前 VMM 支持的磁盘/设备导入方式；旧案例以 VMDK/OVA 为例 | 对照向导检查 UEFI、磁盘控制器和虚拟交换机；旧案例使用 SATA 和 Open vSwitch，不把这套参数照搬到其他平台 |
| VirtualBox / Hyper-V | 分别取平台对应的 VDI / VHDX | 用平台对应的 EFI 启动设置，确认启动盘与网络接入正确 |

需要接 Zigbee 或 Z-Wave 的 USB 协调器时，先确认宿主认得设备，再在 VM 设置中明确分配给 HAOS，不要让宿主上的另一套服务同时占用。进 HA 后验证设备可见、重启后仍可用。至于不带硬件的纯软件验证，先完成登录再接也行。

### 首次登录与安装验收

1. 开机后先看设备或 VM 是否分到 IP，再访问 `http://homeassistant.local:8123`。如果名称解析失败，直接用路由器或控制台查到的 IP 加 `:8123`。打不开时先判断是开机失败、没拿到地址，还是服务尚未就绪。
2. 首启要下载组件。如果已经能访问但一直在准备，优先查日志、网络、DNS 和系统时间；镜像下载慢不等于写盘失败，不用反复重装。
3. 看到引导页后，新装选创建账户，迁移则按已有备份流程恢复。用同一局域网内的电脑或手机登录，再接一台灯或传感器，确认能读到状态或执行后反馈变化。有 USB 设备，再做一次可见性验证。不把这一安装入口直接开放到公网。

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

## 迁移和国内网络：先保留一条能退回去的路

换安装方式不是把旧实例删掉重来。先准备**可以恢复的备份**，在新实例验证业务，再决定何时切换。备份、加密应急包和外部服务的数据不默认在同一个文件里。

| 旧环境或目标 | 迁移前要确认 |
| --- | --- |
| 独立 Python Core → Container 或 HAOS | 记录实际配置目录、数据库和自定义组件；用目标版本验证恢复，不能只拷 `configuration.yaml` |
| Supervised → HAOS 或 Container | 要保留托管 Apps 时优先评估 HAOS；要继续用原 Linux 宿主，可用 HAOS VM。改用 Container 时，先为仍需要的服务准备独立运行环境 |
| 换硬件或架构，例如旧 32 位系统 | 先确认设备能运行目标系统；检查 USB、镜像架构及含原生依赖的组件，不能假设备份能补上目标硬件和软件支持 |
| HAOS 裸机 ↔ VM，或 Docker 换宿主 | 单独记录 USB 分配、网络地址、挂载目录与外置数据库；新实例恢复后逐项复验 |

1. **备份并试恢复：** 记下旧版本、实体、关键规则、外置依赖和备份范围。导出备份与配套密钥；外置数据库、broker 等按其要求另备。条件允许时先用隔离目标测试，不接管真实设备。
2. **切换：** 正式接管前做最后一次备份。旧实例先停用或隔离，再在新实例按支持路线恢复。不要让两套自动化同时控制同一设备，也不要让两套实例共写一份数据库。
3. **验收和退出：** 核对登录、实体回报、一条低影响自动化、USB/蓝牙及外部服务；没有通过就停新实例，按事先准备的回退方案处理，不销毁旧数据。版本和数据回退见运维篇。

### 镜像慢时，先辨认出错的是哪一层

系统安装镜像、Supervisor 拉取组件、Apps 镜像、HACS 下载与 GitHub 授权并不是同一条路径。先查错误中的源和域名，再查本机网络、DNS、时钟与存储；一个加速地址不可能解决所有层的问题。官方镜像是默认路线；HAOS-CN 是社区发行方案，应另查发布者、完整性、更新去向和回到官方的路径后再隔离评估。旧笔记中的代理清单、测速、替换系统文件和 Supervised 安装脚本只保留历史背景，不当作通用流程。

## 快速自检

不想维护 Docker、又想把现有服务器留给其他服务，选什么？选 HAOS 虚拟机，Apps 和 Supervisor 都保留，同时不接管宿主系统。

## 深入查原文

备份、回退和现场诊断：[[homeassistant/ha-command/Home Assistant ha 命令使用|日常运维与排障速查]]。

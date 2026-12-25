# 合并草稿

> 以下片段按来源排列，待核对重复、冲突与链接。

## 来源 · Home Assistant 三种部署方式对比与选型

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

[旧版选型决策树](%E4%B8%89%E7%A7%8D%E9%83%A8%E7%BD%B2%E6%96%B9%E5%BC%8F%E5%AF%B9%E6%AF%94%E4%B8%8E%E9%80%89%E5%9E%8B/06_%E9%80%89%E5%9E%8B%E5%86%B3%E7%AD%96%E6%A0%91%E4%B8%8E%E5%BB%BA%E8%AE%AE.md) · [HAOS 各平台安装原文](haos-deploy/%E9%83%A8%E7%BD%B2%20HAOS%20%E8%AF%A6%E7%BB%86%E6%95%99%E7%A8%8B.md) · [Container 深入教程](docker-ha/Docker%20%E9%83%A8%E7%BD%B2%20Home%20Assistant%20%E5%AE%8C%E5%85%A8%E6%8C%87%E5%8D%97.md)

## 来源 · 01_三种部署方式全景

# 第一章：三种部署方式全景

选 HA 部署方式时，网上常见的「HAOS / Docker Container / Supervised 三选一」框架在 2025 年后已过时：Supervised 不再是官方正式路径。这一章先厘清 Core、Supervisor、OS、Add-on 四个概念的关系，再给出官方视角下的部署全景，为后续对比与选型打地基。

## 1.1 核心概念澄清

四个名词分属不同层级：主程序、管家、操作系统、托管容器。

- **Home Assistant Core**：HA 的应用本体，集成、自动化、前端都运行在此进程，可跑在容器或操作系统中；是「HA 本身」，不具备系统管理能力。
- **Supervisor**：Docker 之上的容器管理器「管家」，负责 Add-on 商店、快照备份、自动更新，HAOS 的省心正源于它；Container 方式没有此组件。
- **HAOS**：专为 HA 定制的嵌入式极简 Linux，只读文件系统、无 apt、独占整机，内建 Core + Supervisor。
- **Add-on**：Supervisor 托管的 Docker 容器（Thread、Z-Wave、ESPHome 等），经商店一键安装，可加第三方源；区别于 Core 内运行的「集成」。

关系图：

```text
HAOS（嵌入式只读 Linux）
├── Supervisor（管家）
│   ├── Add-on 容器（Thread / Z-Wave / ESPHome …）
└── Core（HA 主程序本体）
```

HAOS 三层全有；Container 只有 Core；Supervised 在自管理 Linux 上装 Supervisor + Core。

## 1.2 官方对三种方式的定位

| 部署方式 | 官方定位 | 正式支持 | 维护难度 |
|---------|---------|---------|---------|
| HAOS | recommended for most users，most convenient | ✅ 推荐 | 低 |
| Container | 支持，仅限 Core | ✅ | 中（需 Docker） |
| Supervised | 曾「only for advanced users」 | ⚠️ 已弃用 | 高（Expert） |

- **HAOS**：官方推荐给大多数用户，最省心——Supervisor 全托管 Add-on、约每 8 小时自动更新、一键快照备份。
- **Container**：官方支持但仅 Core，无 Supervisor/Add-on/OTA，Thread、Z-Wave 开箱不支持。
- **Supervised**：历史定位「only for advanced users」，已随弃用失效（见 1.4）。

## 1.3 官方安装分类：只有两条正式路径

官方安装文档的正式分类只有 **HA OS** 和 **Container**，Supervised 不在其列。由此，「三选一」教程基于过时框架需警惕；真正权衡的是「全托管（HAOS）」与「自托管 Core（Container）」两条主线；Supervised 章节的意义在理解历史与迁移，而非推荐。

## 1.4 关键纠偏：先破除过期认知

**ADR-0014 已 revert**：该 ADR 曾定义 Supervised 为官方支持的安装方式，现标记 **reverted**（已撤销）；网上大量教程基于这份已撤销的正式支持，属过期认知。

**弃用时间线**：

| 时间 | 事件 |
|------|------|
| 2025-05-22 | 公告弃用 Core、Supervised 及 32 位系统 |
| 2025.6 起 | 受影响系统显示「支持将在六个月后结束」通知 |
| 2025.12 | 官方支持终止（supervised-installer 标注 unsupported with HA OS 2025.12.0） |

弃用后仍可继续使用更新，但官方不再接受问题报告、移除端用户文档。使用率数据也解释了清理动因：Core 约 2.5%、Supervised 约 3.3%。

**正确视角**：把「三选一」改写为「**官方两条路径 + 一条弃用中的旧路径**」：正式路径为 **HAOS**（全托管）与 **Container**（自托管 Core）；旧路径为 **Supervised**（仅 Debian）。

## 本章小结

- 四概念层级：Core 主程序、Supervisor 管家、HAOS 内建两者的只读系统、Add-on 托管容器。
- 官方正式路径只有 HAOS 与 Container，「三选一」已过时。
- HAOS 官方推荐（most convenient）；Container 仅 Core；Supervised 已弃用。
- ADR-0014 已 revert，Supervised 支持于 2025.12 终止。
- 阅读视角：官方两条路径 + 一条弃用中的旧路径。

---

> [[Home Assistant 三种部署方式对比与选型|⬅ 返回索引]]　·　[[02_核心对比表|下一篇]]

## 来源 · 02_核心对比表

# 第二章：核心对比表

把三种部署方式放进同一张表横向比较，是选型决策最快的一条路。这一章先用一张十维对比总表把 HAOS、Container、Supervised 的差异一次摆平，再拆出两条最核心的权衡轴，最后给出三个「看一眼就能决定大多数场景」的速查要点。

## 2.1 十维对比总表

下表数据基于官方文档与社区实践交叉验证，一行一个维度，覆盖定位、功能、资源与维护四个层面。

| 维度 | HAOS VM | Docker Container | HA Supervised |
|------|---------|------------------|---------------|
| 官方定位 | 推荐（most users） | 支持 | 已弃用（2025.12 终止） |
| 含 Supervisor | ✅ | ❌ | ✅ |
| Add-on 商店 | ✅ | ❌ | ✅ |
| 自动更新 OS/Core | ✅（约每 8h 检查） | ❌（手动 pull） | 部分（Supervisor 停更） |
| 托管快照备份 | ✅ | ❌ | ❌ |
| Thread/Z-Wave 集成 | ✅（Add-on） | ❌ 开箱不支持 | ✅ |
| 可与其他服务共存 | ❌ 独占 | ✅ | ⚠️ 会被标记 Unsupported |
| 资源占用 | 2-4GB（推荐 4GB） | 空闲约 300-400MB | 视宿主 |
| 维护难度 | 低 | 中（需 Docker 技能） | 高（Expert） |
| 底层系统 | 只读嵌入式 OS | 自己管理的 Linux | 必须 Debian（无衍生版） |
| 更新方式 | Supervisor 自动 | docker pull 重建 | Supervisor（已停更） |

读表顺序建议，不要逐行看，而是按三个「块」扫：

- **功能块**（含 Supervisor / Add-on 商店 / 自动更新 / 托管快照备份 / Thread-Z-Wave）：HAOS 全 ✅，Container 全 ❌，Supervised 半 ✅。这一块决定了「这个部署方式能干什么」。
- **资源与维护块**（资源占用 / 维护难度 / 可共存）：HAOS 最重但最省心，Container 最轻但要全手动，Supervised 维护成本最高且官方已退出。
- **系统与生命线块**（官方定位 / 底层系统 / 更新方式）：HAOS 只读独占、官方推荐；Container 完全自管、官方支持；Supervised 被锁死在纯 Debian 且处于弃用边缘。

## 2.2 最核心差异：功能完整性 vs 灵活性

十一个维度里，绝大多数差异都能被一条主线解释：**功能完整性**与**灵活可控性**的此消彼长。

- **功能完整性**指「全托管能力」：Supervisor、Add-on 商店、自动更新、托管快照备份、Thread/Z-Wave 开箱即用，本质是把运维职责交给系统本身。
- **灵活可控性**指「你自己能决定什么」：能否与其他服务共存、能否随意装系统组件、备份反代更新是否由你掌控。

三个端点的取舍：

- **HAOS 端**：功能完整、零维护，代价是独占整机、只读系统、无 apt，无法在宿主机上跑任何其他服务。
- **Container 端**：轻量灵活、可共存，代价是无 Add-on、备份/反代/更新全手动，需要 Docker 技能。
- **Supervised 端**：理论上是「全功能 + 宿主控制权」的兼得解，但官方已弃用，宿主约束极严（仅 Debian 无衍生版、必须专用于 HA），实际被排除在正式路径之外。

### 两条轴如何交叉

把「功能完整性」作横轴、「灵活可控性」作纵轴，三者的位置一目了然：

| | 功能完整 | 功能精简 |
|---|---|---|
| 高灵活（自管理） | Supervised（理论） | **Container** |
| 低灵活（托管） | **HAOS** | —（无意义） |

- **右下格是 Container**：功能精简 + 高灵活，把 HA 当作一个普通容器与 NAS/VPS 上其他服务共存。
- **左下格是 HAOS**：功能完整 + 低灵活，用「独占整机」换「零维护 + 全功能」。
- **左上格是 Supervised**：它承诺的正是这个格子，但官方弃用 + 严格宿主约束让这个位置名存实亡，选它等于选中右上角的「无意义」风险。
- **右上格无意义**：功能精简还不灵活，没有任何理由选它。

再叠加一条子轴：**省心 ↔ 资源占用**。HAOS 用 2-4GB 内存换省心；Container 用约 300-400MB 的空闲占用换手动维护。两条轴交叉后，选型本质是在「多花钱买省心、全功能」与「少花钱自己维护」之间选一个落点。

## 2.3 决策关键差异速查

如果只记三条差异，就能覆盖大多数选型场景：

1. **最核心功能差异**：Container 无 Add-on 商店、无 Thread/Z-Wave 开箱支持、无自动更新——这三项是它与 HAOS 之间最本质的功能缺失。需要 Add-on 生态、Thread 或 Z-Wave 集成，就只能走 HAOS（Supervised 已不推荐）；只需要 HA 核心自动化与集成，Container 完全够用。
2. **资源量级分水岭**：HAOS 虚拟机推荐 4GB 内存（最低 2GB），Container 空闲约 300-400MB，两者差了一个量级以上。这是「独占一台设备」与「共存在 NAS/VPS 上」的资源边界。
3. **维护成本阶梯**：低（HAOS，Supervisor 全托管）→ 中（Container，需 Docker 技能、手动更新与备份）→ 高（Supervised，Expert 级、仅 Debian 且已弃用）。维护阶梯与官方支持状态严格正相关，选型时应当把「官方支持的终止时间」也算进长期成本。

一句话收束：想要全功能 + 低维护 → **HAOS**；想要低占用 + 高灵活且能接受手动维护 → **Container**；官方在这两者之间不再提供推荐的中间态。

## 本章小结

- 十维对比总表一次看清三者的定位、功能、资源与维护差异。
- 核心权衡轴：功能完整性 ↔ 灵活可控，省心 ↔ 资源占用，两轴交叉后只有两个有效落点（HAOS / Container）。
- 最核心功能差异：Container 缺 Add-on / Thread / Z-Wave / 自动更新。
- 资源分水岭：HAOS 推荐 4GB vs Container 空闲约 300-400MB。
- 维护阶梯：低 / 中 / 高，与官方支持状态正相关。

接下来逐方式深挖，先讲官方推荐的 HAOS 虚拟机。

---

> [[Home Assistant 三种部署方式对比与选型|⬅ 返回索引]]　·　[[01_三种部署方式全景|上一篇]]　·　[[03_HAOS虚拟机详解|下一篇]]

## 来源 · 06_选型决策树与建议

# 第六章：选型决策树与建议

前五章把 HAOS、Docker Container、Supervised 各自的特性、维护方式和适用场景都拆开了，但「知道区别」和「做出选择」之间还差一步：当三者的信息同时摆在面前，该按什么顺序问自己问题、哪些组合其实是陷阱？这一章把前面拆散的信息收拢成一张完整的决策树，配合典型用户画像与不推荐组合，最后落到三条权衡原则，帮你得到一个可执行的选型答案。

## 6.1 决策树（完整版）

选型不是选「最好的方式」，而是选「最适合你的方式」。先把问题按重要性排序：省心程度 > 资源约束 > 特殊需求。下面是完整决策树：

```text
开始：先想清楚你更在意「省心的功能完整」还是「灵活的控制权」

┌─ 主线一：想省心、功能完整，愿意让一台设备专职跑 HA？
│   ├─ 是 → HAOS
│   │       ├─ 已有 Proxmox / VMware / VirtualBox 等平台 → HAOS 虚拟机（社区主流）
│   │       ├─ 有闲置专用硬件（树莓派 / 工控机 / NUC）   → HAOS 直接刷机
│   │       └─ 都没有 → 专门为 HA 开一台 VM，跑 HAOS
│   └─ 否 → 进入主线二
│
├─ 主线二：已有一台常开的 Docker 主机（NAS / VPS），想与其他服务共存？
│   ├─ 是 → Docker Container（只跑 Core）
│   │       ├─ 需要 Add-on / Thread / Z-Wave？→ 此路没有这些，回到主线一
│   │       └─ 能接受手动备份 / 反代 / 更新  → 就是它
│   └─ 否 → 进入主线三
│
└─ 主线三：必须保留 Add-on，又坚持要宿主的系统控制权？
    ├─ 是 → 谨慎评估 Supervised（官方已弃用）
    │       ⚠️ 仅支持 Debian 12 无衍生版、宿主须专机专用、易被标 Unsupported
    │       → 现实最优解：Proxmox 里跑 HAOS VM，宿主控制权交给物理机
    └─ 否 → 默认回到主线一 → HAOS
```

### 主线一：省心与功能完整优先 → HAOS

这一支的回答是「愿意为 HA 专门准备一台设备（物理机或 VM）」。得到的是最完整的体验：Add-on 商店、Thread / Z-Wave 开箱支持、自动更新、托管快照备份，全由 Supervisor 包办。剩下的分叉只取决于你手头有什么：有虚拟化平台就建 HAOS VM，有闲置硬件就刷机，两者都没有就为 HA 开一台 VM——VM 的好处是以后还能用宿主机的快照做整机备份（第三章 3.5 节）。

### 主线二：已有 Docker 主机 → Container

如果你的 NAS / VPS 上已经跑着其他容器，不想再开一台设备，Container 是唯一让 HA 与其他服务共存的方式。代价是功能减配：无 Add-on、无自动更新、无托管备份，Thread / Z-Wave 开箱不支持。走这条线的前提是你能接受「自己维护」——定期备份 /config、手动拉镜像更新、自己配反代。

### 主线三：Add-on 与宿主控制权都要 → 谨慎评估 Supervised

这是决策树里唯一的「陷阱分支」。Supervised 曾在完整 Linux 上同时提供 Add-on 与宿主控制权，但它已被官方弃用（2025.12 终止支持）、仅支持 Debian 12 无衍生版、宿主稍有改动就易被判 Unsupported/Unhealthy。如果你确实两者都要，社区的现实解法不是硬上 Supervised，而是在 Proxmox 等虚拟化平台上跑 HAOS VM——把「宿主系统控制权」放在 HAOS 所在 VM 的物理机层面，HA 内部仍享受完整的 Add-on 生态。

> [!warning] 决策树的关键提醒
> 三条主线不是并列的「三选一」，而是有优先级的漏斗：**先问能否接受独占设备，再问是否有 Docker 主机，最后才轮到 Supervised**。绝大多数人会落在主线一或主线二。

## 6.2 典型用户画像建议

| 用户画像 | 推荐方式 | 一句话理由 |
|---------|---------|-----------|
| NAS / 已有 Docker 主机的用户 | Container | 复用现有资源、空闲仅约 300-400MB、可共存 |
| 有 Proxmox / VMware 环境的用户 | HAOS VM | 社区主流做法，功能完整 + 虚拟化快照 / 迁移优势 |
| 有专用硬件（树莓派 / 工控机 / NUC） | HAOS 刷机 | 刷完即用、零维护，硬件物尽其用 |
| 只想零维护跑 HA 的用户 | HAOS VM | 全托管，自动更新 + 一键备份，无需 Docker 技能 |
| 老 Supervised 用户 | 迁移到 HAOS / Container | 官方支持已终止，需主动迁移（第七章详述） |

逐类展开：

- **NAS / 已有 Docker 主机的用户** → Container。群晖、威联通或自建 NAS 上通常已经跑着大量容器，HA 作为其中一个即可。Core 空闲占用约 300-400MB，几乎无感。前提是你已经具备 Docker 操作习惯，愿意手动处理备份与更新。
- **有 Proxmox / VMware 环境的用户** → HAOS VM。这是社区老用户的主流做法：在虚拟化平台里给 HA 一个专用 VM，其他杂项服务放独立的 LXC / VM，不塞进 HA。既享受 HAOS 的功能完整，又用 VM 隔离性保住宿主机的可控性。
- **有专用硬件的用户** → HAOS 直接刷机。闲置树莓派 4/5、工控机或 NUC 直接刷 HAOS 镜像，开机即用。适合不想折腾虚拟化、有一台设备愿意专职跑 HA 的人。
- **只想零维护跑 HA 的用户** → HAOS VM。不论硬件从哪来，只要目标是「装上就不管」，HAOS 的全托管就是最短路径。
- **老 Supervised 用户** → 尽快规划迁移。Supervised 官方支持已于 2025.12 终止，弃用后仍可继续使用与更新，但官方不再接受问题报告。目标状态：需要宿主控制权就迁到 Proxmox 上的 HAOS VM，否则迁到 Container（第七章给完整路径）。

## 6.3 不推荐的组合与原因

三种典型「看上去合理、实际踩坑」的组合：

| 组合 | 为什么不推荐 |
|------|-------------|
| 新用户直接上 Supervised | 已弃用、仅支持 Debian 12、维护难度 Expert，新手极易在安装与合规上耗尽耐心 |
| 在共享宿主上跑 Supervised | Supervisor 要求宿主「专用于 HA」，共享宿主上几乎必然被判 Unsupported/Unhealthy |
| 要 Add-on / Thread / Z-Wave 却选 Container | Container 没有 Supervisor，这些功能开箱不支持，选了就是功能缺失 |

逐个说明：

- **新用户直接上 Supervised**。Supervised 的定位一直是「only for advanced users」，现在更是官方弃用状态。新用户没有 Docker / Linux 排障经验，在安装（纯 Debian、依赖清单）、维护（宿主改动即 Unsupported）、更新（Supervisor 已停更）三个环节都会受挫。新用户的两个正确答案是 HAOS（要省心）或 Container（要共存），没有第三个。
- **在共享宿主上跑 Supervised**。Supervised 的宿主约束非常严格：必须专用于 HA，不得安装额外软件。你不可能在一台既跑 Plex 又跑 NAS 服务的机器上装 Supervised 还保持 Supported 状态。如果你的目标是「和其他服务共存」，Container 才是为此设计的。
- **要 Add-on / Thread / Z-Wave 却选 Container**。这是最常见的「功能预期错配」。Add-on 商店、Thread、Z-Wave 都是 Supervisor 层提供的，Container 只有裸 Core，这些开箱不支持。想要这些能力，选 HAOS；能放弃这些能力，才轮到 Container。

> [!tip] 反推选型法
> 与其正向背决策树，不如反向排除：先问「我绝对不能失去什么」。如果答案是 Add-on 生态 → 排除 Container；如果答案是宿主共存 → 排除 HAOS；如果两者都要 → 排除 Supervised，改用「物理机 + HAOS VM」的组合。

## 6.4 决策背后的权衡原则

前面所有建议，底层都是三条权衡原则在起作用。理解它们，才能在遇到「画像没覆盖到的情况」时自己推答案。

### 功能完整性 ↔ 灵活可控

这是最核心的一条轴。HAOS 站在功能完整一端：Add-on 生态、自动更新、托管备份全部内置，代价是系统只读、独占整机、不可自由扩展。Container 站在灵活可控一端：宿主是你的、想跑什么跑什么，代价是 HA 的功能要靠自己一点点补齐。**没有「既完整又灵活」的免费午餐**——Supervised 曾经试图兼得，结果是在宿主约束和弃用状态中两边都不讨好。

### 省心程度 ↔ 资源占用

第二条轴是运维成本与硬件成本的交换。HAOS 用约 4GB 内存换「装上就不管」，Container 用约 300-400MB 内存换「样样自己来」。注意这条轴不是「越省心越好」：如果你的宿主资源紧张，省心的代价可能反过来变成性能瓶颈；如果你的时间紧张，省内存的代价可能变成每周一次的维护负担。选型的本质是**拿你富余的资源，换你稀缺的资源**——富余的是硬件，就换省心；富余的是时间，就换轻量。

### 官方支持生命周期

第三条原则最容易被忽略，但对长期选择影响最大。官方对安装方式的支持会随时间变化：ADR-0014 被 revert、Supervised / Core 在 2025.12 终止支持，都是活生生的例子。**选择时应优先落在官方正式路径内**（HAOS / Container），因为弃用状态意味着：不再有问题修复、端用户文档移除、社区与生态逐渐离心。反过来，当官方文档说某条路「recommended」时，选它的长期风险最低。

> [!summary] 三条原则合起来看
> 功能完整与灵活可控不可兼得；省心与轻量不可兼得；而「官方是否长期支持」决定了前两条权衡是否值得下注。落点：默认 HAOS，除非你有明确的共存需求 → Container；Supervised 只作为理解历史与迁移的参照。

## 本章小结

- 决策树是有优先级的漏斗：先问能否接受独占设备（→HAOS），再问是否有 Docker 主机（→Container），最后才评估 Supervised（默认不选）。
- 典型画像：NAS / Docker 用户 → Container；Proxmox / VMware 用户 → HAOS VM；专用硬件 → 刷机；零维护需求 → HAOS VM；老 Supervised 用户 → 主动迁移。
- 三大不推荐组合：新用户直接 Supervised、共享宿主跑 Supervised、要 Add-on 却选 Container。
- 三条权衡原则：功能完整 ↔ 灵活可控、省心 ↔ 资源占用、官方支持生命周期决定长期风险。
- 核心落点：默认 HAOS；有共存需求再考虑 Container；Supervised 作为弃用旧路径仅作参考。

选型落定后，旧用户还差最后一步——从旧方式迁移到新方式。

---

> [[Home Assistant 三种部署方式对比与选型|⬅ 返回索引]]　·　[[05_HASupervised详解|上一篇]]　·　[[07_迁移路径与操作|下一篇]]

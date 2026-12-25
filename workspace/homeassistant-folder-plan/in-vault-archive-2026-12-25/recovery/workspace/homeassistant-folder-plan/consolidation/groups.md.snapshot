# 候选知识分组

仅供评审。逐组核对原文、独有内容与冲突，无需合并的来源可单独保留。

## 8e7b7845a3d6677d · 对照原文，评估合并或补充
共同线索：homeassistant、习笔、学习、家居、方式、智能、笔记、署方、能家、部署、1、2
风险：版本或参数差异待核实：0%、2%、2.5%、20%、3%、3.3%、4%、5%、6%、7%、8%、80%；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/Home Assistant 三种部署方式对比与选型.md
- 重合候选 · L73 迁移和国内网络：先保留一条能退回去的路 · - **迁移：** 先记录当前安装方式、版本、USB 绑定、第三方依赖与备份范围；导出备份和恢复所需密钥。旧 Supervised 需要 Apps 时优先迁 HAOS；保留 Linux 宿主可用 HAOS VM 或 Container。恢复后查实体、自动化、USB 和外置数据库。旧实例先下线或隔离，避免两套自动化同时控制设备。 - **镜像：** 先用官方镜
- 独有内容候选 · L33 路线 A：安装 HAOS，首次能登录就算过关 · 1. **找对镜像。** 从[官方安装入口](https://www.home-assistant.io/installation/)选设备类型；实体机、板卡和各虚拟化平台要用对应镜像。优先选稳定的存储和有线网。 2. **实体机：** 按平台文档确认引导要求；通用 x86-64 从 UEFI 启动，按文档处理 Secure Boot。安装前确认不会写错目标

### /Users/zhqznc/Documents/项目/homeassistant/三种部署方式对比与选型/01_三种部署方式全景.md
- 重合候选 · L20 1.1 核心概念澄清 · - **Home Assistant Core**：HA 的应用本体，集成、自动化、前端都运行在此进程，可跑在容器或操作系统中；是「HA 本身」，不具备系统管理能力。 - **Supervisor**：Docker 之上的容器管理器「管家」，负责 Add-on 商店、快照备份、自动更新，HAOS 的省心正源于它；Container 方式没有此组件。 - **
- 独有内容候选 · L20 1.1 核心概念澄清 · - **Home Assistant Core**：HA 的应用本体，集成、自动化、前端都运行在此进程，可跑在容器或操作系统中；是「HA 本身」，不具备系统管理能力。 - **Supervisor**：Docker 之上的容器管理器「管家」，负责 Add-on 商店、快照备份、自动更新，HAOS 的省心正源于它；Container 方式没有此组件。 - **

### /Users/zhqznc/Documents/项目/homeassistant/三种部署方式对比与选型/02_核心对比表.md
- 重合候选 · L20 2.1 十维对比总表 · | 维度 | HAOS VM | Docker Container | HA Supervised | |------|---------|------------------|---------------| | 官方定位 | 推荐（most users） | 支持 | 已弃用（2025.12 终止） | | 含 Supervisor | ✅ | ❌ | 
- 独有内容候选 · L73 2.3 决策关键差异速查 · 1. **最核心功能差异**：Container 无 Add-on 商店、无 Thread/Z-Wave 开箱支持、无自动更新——这三项是它与 HAOS 之间最本质的功能缺失。需要 Add-on 生态、Thread 或 Z-Wave 集成，就只能走 HAOS（Supervised 已不推荐）；只需要 HA 核心自动化与集成，Container 完全够用。 2

### /Users/zhqznc/Documents/项目/homeassistant/三种部署方式对比与选型/06_选型决策树与建议.md
- 重合候选 · L70 6.2 典型用户画像建议 · - **NAS / 已有 Docker 主机的用户** → Container。群晖、威联通或自建 NAS 上通常已经跑着大量容器，HA 作为其中一个即可。Core 空闲占用约 300-400MB，几乎无感。前提是你已经具备 Docker 操作习惯，愿意手动处理备份与更新。 - **有 Proxmox / VMware 环境的用户** → HAOS VM。这
- 独有内容候选 · L70 6.2 典型用户画像建议 · - **NAS / 已有 Docker 主机的用户** → Container。群晖、威联通或自建 NAS 上通常已经跑着大量容器，HA 作为其中一个即可。Core 空闲占用约 300-400MB，几乎无感。前提是你已经具备 Docker 操作习惯，愿意手动处理备份与更新。 - **有 Proxmox / VMware 环境的用户** → HAOS VM。这

## b49e49e6b2a7ec25 · 主笔记与案例双链
共同线索：≈故障、≈配置、haos、homeassistant、习笔、学习、家居、智能、笔记、能家、部署、1
风险：含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/01_绪论.md
- 重合候选 · L80 1.4 学习路线图与前置知识（呼应既有选型笔记） · | 章节 | 主题 | 一句话目标 | |------|------|-----------| | 第 1 章 | 绪论 | 建立双路线心智模型 + 概念澄清（加载项 vs 集成），明确本文边界 | | 第 2 章 | 部署前置准备 | 平台、存储、固件、镜像、工具链一次备齐 | | 第 3 章 | 官方原版安装实战 | 实体机 + VMware / PVE
- 独有内容候选 · L23 1.1 国内网络环境下的部署痛点 · - **ghcr.io 拉取慢/被墙**：HAOS 首次启动需要从 ghcr.io 拉取约 700MB 的核心与镜像，国内网络下可能耗时数小时甚至直接失败。 - **Add-on 商店加载失败**：官方加载项的镜像同样托管在 ghcr.io，商店打不开、加载项装不上，是国内用户的高频问题。 - **时间不同步**：证书校验、自动化、OTA 更新都依赖系统时间

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/02_部署前置准备.md
- 重合候选 · L23 2.1 部署平台与硬件选型 · | 平台 | 适用场景 | 关键要求 | |------|---------|---------| | 实体机 x86-64 | 迷你主机 / NUC / 旧 PC 专机专用 | x86-64 架构；UEFI 引导；存储优先 SSD | | VMware Workstation | 已在 Windows 上跑虚拟机 | 网络选 Bridged 桥接；固件改 
- 独有内容候选 · L39 2.2 存储介质：SSD 优先原则 · 根因是写入频率：HA 数据库每秒钟约产生 **15 次写入**，microSD 闪存寿命远低于这个负载，实际使用数月就会损坏。这不是卡的质量问题，而是「介质不匹配」（[Best SSD for Home Assistant in 2026](https://evezone.evetech.co.za/deep-dives/best-ssd-for-home-

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/03_官方原版HAOS安装实战.md
- 重合候选 · L239 本章 Checklist · - [ ] 实体机：已开 UEFI、关 Secure Boot，用 balenaEtcher / Disks 刷入 `haos_generic-x86-64-{ver}.img.xz` - [ ] 实体机：遇 target is busy 时已卸载 Swap 分区；引导失败时已指定 `\EFI\BOOT\bootx64.efi` - [ ] VMware：虚
- 独有内容候选 · L45 3.1 实体机 x86-64 刷写与 UEFI 引导 · > [!warning] 坑：target is busy > Disks 恢复时报 "target is busy"，是因为目标盘的 Swap 分区仍被 Live 系统占用。先卸载目标盘所有分区并关闭 swap，再重新执行恢复： > ```bash > umount /dev/sdX* ; swapoff /dev/sdX1 > ``` > 这里 `sdX

### /Users/zhqznc/Documents/项目/homeassistant/三种部署方式对比与选型/03_HAOS虚拟机详解.md
- 重合候选 · L209 本章小结 · - HAOS 是只读、无 apt、独占整机的嵌入式 Linux，内建 Core + Supervisor，是官方定位 most users 的推荐方式。 - 虚拟机部署硬性要求：最低 2GB / 2vCPU / 32GB（推荐 4GB）、必须启用 UEFI（VirtualBox 勾 EFI，KVM 用非 secureboot 的 OVMF）、镜像按平台选 q
- 独有内容候选 · L133 3.5 Proxmox 推荐配置（社区实践） · - **q35 + UEFI**：3.3 节已说明 HAOS 强制 UEFI。Proxmox 默认机型 i440fx 是兼容老系统的芯片组，虽然也能挂 OVMF，但社区一致推荐 q35——它是现代芯片组，PCIe、热插拔、UEFI 支持更完整，与 HAOS 引导的兼容性最稳。 - **kvm64 vs host**：`kvm64` 是对齐虚拟化的通用 CPU

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/部署 HAOS 详细教程.md
- 重合候选 · L17 部署 HAOS 详细教程：国内源 + 稳定运行 · > [!summary] 全文摘要 > 本文是一篇面向国内网络环境的 [[01_绪论|HAOS]] 专项部署实操教程，聚焦「怎么装、怎么配国内源、怎么稳定运行」三件事。全篇 9 章沿「安装 → 加速 → 对比 → 稳定 → 排障 → 生态」主线展开：先备齐平台、存储、固件、镜像与工具链，再走通官方原版 HAOS 在实体机、VMware、PVE、群晖 VMM 
- 独有内容候选 · L17 部署 HAOS 详细教程：国内源 + 稳定运行 · > [!summary] 全文摘要 > 本文是一篇面向国内网络环境的 [[01_绪论|HAOS]] 专项部署实操教程，聚焦「怎么装、怎么配国内源、怎么稳定运行」三件事。全篇 9 章沿「安装 → 加速 → 对比 → 稳定 → 排障 → 生态」主线展开：先备齐平台、存储、固件、镜像与工具链，再走通官方原版 HAOS 在实体机、VMware、PVE、群晖 VMM 

## 69cc591ad4c6dfbb · 对照原文，评估合并或补充
共同线索：≈配置、docker、家居、小结、智能、本章、章小、能家、部署、compose、官方、1
风险：版本或参数差异待核实：1ms、3 分钟、v1；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/01_为什么是Docker版_部署架构与能力边界.md
- 重合候选 · L72 本章小结 · - 官方只正式支持 HAOS 与 HA Container 两种方式；Supervised 已弃用（2025），新装不要选。 - Container 版的能力边界 = 无 Supervisor：无 Add-on Store、无 ha CLI、无内置备份，全部自管。 - 「缺失」不等于「做不到」：addon 本质是容器镜像，整个 Docker Hub 就是你的
- 独有内容候选 · L23 第一章：为什么是 Docker 版 —— 部署架构与能力边界 · 在动手之前，先回答一个最关键的问题：**同样是 Home Assistant，为什么选 Docker Container 版？** 很多读者是从 HAOS 入门的，习惯了界面里点一点就装好的 Add-on 商店，换到 Docker 版后会猛然发现「怎么啥都没有」。本章帮你认清 Docker 版在三种部署方式中的定位与能力边界，建立「缺什么、补什么」的全局观—

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/02_快速起跑_docker-run部署与config目录结构.md
- 重合候选 · L56 二、官方 docker run 命令与逐参数拆解 · | 参数 | 作用 | 一句话白话 | |------|------|-----------| | `-d` | detached，容器后台运行，不占终端 | 把 App 放后台跑，别挡着终端 | | `--name homeassistant` | 给容器命名，后续 `docker logs/exec/restart` 都用它 | 给容器起个名字，找人好找
- 独有内容候选 · L56 二、官方 docker run 命令与逐参数拆解 · | 参数 | 作用 | 一句话白话 | |------|------|-----------| | `-d` | detached，容器后台运行，不占终端 | 把 App 放后台跑，别挡着终端 | | `--name homeassistant` | 给容器命名，后续 `docker logs/exec/restart` 都用它 | 给容器起个名字，找人好找

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/03_工程化部署_docker-compose完整配置与三大关键决策.md
- 重合候选 · L50 3.1 一份可直接抄的官方 compose.yaml · - **`network_mode: host`** 是全文最关键的一行，也是本章决策一的主角。 - **`privileged: true`** 官方示例默认带上，但它是一把「万能钥匙」，3.4 会讲如何用更精确的设备映射替代它。 - **`TZ: Asia/Shanghai`** 必须是时区数据库名称（tz database），第二章强调过，写成 `UT
- 独有内容候选 · L80 用 by-id 稳定路径，别用 ttyUSB0 · USB 设备的枚举名（`/dev/ttyUSB0`、`/dev/ttyACM0`）按插入顺序分配，重启机器或换个 USB 口就可能漂移——你以为插的是同一个设备，路径却悄悄变了。Linux 为每个 USB 串口在 `/dev/serial/by-id/` 下建立了按厂商序列号命名的稳定链接，用 `ls -l /dev/serial/by-id/` 查看，输出

### /Users/zhqznc/Documents/项目/homeassistant/三种部署方式对比与选型/04_DockerContainer详解.md
- 重合候选 · L14 第四章：Docker Container 详解 · 上一章的 HAOS 虚拟机是官方推荐的全托管方案，但它独占整机、无法与别的服务共存。如果你手里已经有一台 NAS 或 VPS，想把 HA 塞进去而不是再开一台机器，Docker Container 就是官方两条正式路径里更轻的那条。这一章回答三个问题：Container 版到底少了什么、官方 compose 模板每一行在做什么、以及日常升级和踩坑怎么处理。
- 独有内容候选 · L199 4.5 优点 / 缺点 / 适用场景 · - **最适合**：手里已有群晖 / 威联通 / 自建 NAS 或 VPS，不想为 HA 独占一台机器。Core 的空闲占用约 300-400MB，在 NAS 上几乎无感。 - **最不适合**：想要 Add-on 商店、Thread / Z-Wave 开箱支持、零维护体验的用户——这些正是 HAOS 的强项（第三章）。 - **定位提醒**：Contain

### /Users/zhqznc/Documents/项目/homeassistant/三种部署方式对比与选型/08_部署实操附录.md
- 重合候选 · L225 本章小结 · - 8.1：官方 compose 模板原样可用，蓝牙 / 时区 / USB 直通 / privileged 全在一份 yaml 里；升级 = `docker compose pull && up -d`，回滚 = 改 tag 重建。 - 8.2：Proxmox 部署 HAOS VM 首选一键脚本；手动流程 = 下载 → `xz -d` 解压 → `qm cr
- 独有内容候选 · L225 本章小结 · - 8.1：官方 compose 模板原样可用，蓝牙 / 时区 / USB 直通 / privileged 全在一份 yaml 里；升级 = `docker compose pull && up -d`，回滚 = 改 tag 重建。 - 8.2：Proxmox 部署 HAOS VM 首选一键脚本；手动流程 = 下载 → `xz -d` 解压 → `qm cr

## 777400b56979c162 · 对照原文，评估合并或补充
共同线索：≈配置、1、2、3、homeassistant、≈故障、习笔、学习、官方、家居、智能、本章
风险：版本或参数差异待核实：0.5%、0.95%、1.5 分钟、10 秒、120 秒、1ms、2.5%、3.3%、30 秒、500ms、50ms、V2；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/04_手动配置国内源.md
- 重合候选 · L435 本章 Checklist · - [ ] 会识别宿主 shell 与加载项容器（提示符 / `systemctl` 是否可用） - [ ] 能说出三层换源各管什么：Docker（容器镜像）/ Supervisor（ghcr 组件）/ OTA（系统固件） - [ ] 知道 `registry-mirrors`（4.2）只对 docker.io 生效，对 ghcr.io 无效 - [ ] 官
- 独有内容候选 · L38 0 先看这里：三层换源速查 · > [!note] 先读：改系统文件要进「宿主 shell」，不是加载项 > 本章要改的都是**系统级配置文件**，`ha` 命令（如 `ha core restart`）只能控制服务，不能编辑 `/etc/` 下的文件。真正能改文件的是**宿主 shell**，只有两个入口： > - **VM 控制台 `login`**（零配置、随时可用）：控制台输入 `

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/05_HAOS-CN极速版.md
- 重合候选 · L16 第五章：HAOS-CN 极速版——一键国内化替代方案 · > [!summary] 本章讲什么 > 前四章走的是「官方原版 + 手动配置国内源」路线：每一项源都可解释、可掌控，但都要自己动手。本章介绍替代路线 **HAOS-CN 极速版**（官方英文名「Home Assistant OS Turbo」）——一个面向国内网络环境改造再分发的社区开源版本。读完你会搞清楚三件事：它凭什么能「装完即用」（内置加速机制）、怎
- 独有内容候选 · L130 5.5 风险清单与使用边界 · > [!warning] 风险清单 > 1. **非官方发行版**：端点配置经私有构建脚本注入，公开仓库不可见完整生成过程，信任模型依赖项目方。 > 2. **校验和缺口**：系统镜像未列 SHA256，无法自行验证镜像完整性。 > 3. **版本标注不一致**：ihost、rpi5 两处已确认标注与镜像不符。 > 4. **完整包为公测**：存在「装完进不

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/06_双路线对比与选型建议.md
- 重合候选 · L21 6.1 双路线精简对比表 · | 维度 | 官方原版 HAOS（手动国内源） | HAOS-CN 极速版 | | ---- | ---- | ---- | | 来源 | Home Assistant 官方 | 社区开源再发行（ha-china/HAOS-CN） | | 国内源 | 需手动配置（Docker / Supervisor / Add-on / NTP / DNS） | 内置（1
- 独有内容候选 · L16 第六章：双路线对比与选型建议 · > [!summary] 本章讲什么 > 把官方原版（手动国内源）与 [[05_HAOS-CN极速版|HAOS-CN]] 极速版放到同一张表里做最终决策。到这里你不缺更多细节，缺的是「我到底该选哪条」。本章给出一张精简对比表、三档场景化建议和迁移与备路策略，帮你五分钟锁定路线。选型（HAOS vs Docker vs Supervised）已在 [[Home

### /Users/zhqznc/Documents/项目/homeassistant/三种部署方式对比与选型/05_HASupervised详解.md
- 重合候选 · L14 第五章：HA Supervised 详解（含弃用现状） · 前两章讲完了官方两条正式路径——HAOS（全托管）与 Container（轻量 Core）。这一章补上第三条：HA Supervised。它曾在完整 Linux 上同时提供 Supervisor 与 Add-on，理论上兼得「全功能」与「宿主控制权」，但官方支持已于 2025.12 终止。这一章回答：它到底是什么、安装器在做什么、为什么被弃用、社区怎么看，以
- 独有内容候选 · L136 BYPASS_OS_CHECK：社区流传，官方不背书 · > [!warning] 不要臆造细节，也不要指望官方兜底 > BYPASS_OS_CHECK 的记载主要来自社区指南，**官方文档不背书、不保证、不负责**。目前能确认的事实只有两点：一是这个变量确实被社区多次提及；二是即使绕过成功，系统也几乎必然被判 Unsupported / Unhealthy，官方支持随之失效。至于它在某个具体版本怎么生效、会不会被

### /Users/zhqznc/Documents/项目/homeassistant/三种部署方式对比与选型/07_迁移路径与操作.md
- 重合候选 · L14 第七章：迁移路径与操作 · 第六章帮你做出了部署方式选型，但如果你已经跑着一套 Home Assistant，换方式不是「删掉重装」，而是一次有讲究的迁移。官方给出的原则出奇地简单——备份、下载、在新系统初始化时恢复。这一章把这条官方原则落到每条迁移路径上，讲清 Core→Container、Supervised→HAOS、32 位→64 位分别怎么走，以及跨架构迁移的可行性边界和迁移
- 独有内容候选 · L107 本章小结 · - 官方迁移原则：备份 → 下载 → 初始化时恢复，恢复动作发生在新系统首次初始化向导。 - Core 用户首选 Container，独占设备则 HAOS；Supervised 用户推荐 HAOS，需要宿主控制权就在 VM 里跑。 - 32 位设备：重装 64 位系统后恢复备份即可保留硬件。 - 备份可在任意安装方式之间、甚至跨架构恢复；HA Cloud 订

## c12f6143dc3ce99f · 主笔记与案例双链
共同线索：≈故障、≈配置、ha、homeassistant、习笔、命令、学习、家居、智能、笔记、能家、小结
风险：版本或参数差异待核实：1%、4%、5%、6%、7%、8%、80%、85%、86%、89%、9%、90%；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/ha-command/01_认识 ha 命令.md
- 重合候选 · L35 19 个顶层命令组 · | 命令组 | 职责 | 使用频率 | |--------|------|---------| | `ha core` | 管理 Core（Home Assistant Python 应用本体） | 高频 | | `ha supervisor` | 管理 Supervisor（管理/编排层） | 高频 | | `ha addons` | 管理 Addon（开
- 独有内容候选 · L19 第一章：认识 ha 命令 · 当你想在终端里管理 Home Assistant，却不知道 `ha` 到底能干什么、为什么敲下去提示 `command not found`，这一章就是你的起点。我们会先讲清楚 `ha` 命令的本质、它只活在哪些环境里、怎么进到能敲它的终端，最后给出全局 flags 速查，为后面几章的实战打底。

### /Users/zhqznc/Documents/项目/homeassistant/ha-command/02_核心命令组实战.md
- 重合候选 · L222 本章小结 · - `ha core` 管 Core 本体：`info` 查版本、`check` 校验配置、`logs -f` 看日志、`restart --safe-mode` 安全重启、`update --version` 升级/降级。 - `ha supervisor` 管编排层：`update` 是升级第一步、`options --channel` 切渠道、`rel
- 独有内容候选 · L19 第二章：核心命令组实战 —— core / supervisor / addons · 第一章我们认识了 `ha` 的骨架。这一章进入真正的日常高频操作：管 Core、管 Supervisor、管 Addon。这三个命令组几乎覆盖了 80% 的日常运维场景，尤其是看日志、重启、升级。读完这章，你会对"房子"（Core）和"物业公司"（Supervisor）分别能干什么心里有数，也会掌握 addon 的安装、升级与日志查看。

### /Users/zhqznc/Documents/项目/homeassistant/ha-command/03_系统级命令组.md
- 重合候选 · L98 数据盘管理（高危） · > [!warning] datadisk wipe 不可逆 > `ha os datadisk wipe` 会删除数据盘上的**所有数据**，且要求输入 `YES` 确认。这条命令是**本地终端专用**，SSH 终端里执行不了，必须用 HAOS 系统控制台（第一章提到的键盘+屏幕直连）操作。执行后如果数据还在，多半是坏盘，需要更换存储介质；部分硬件还要求按
- 独有内容候选 · L19 第三章：系统级命令组 —— host / os / network / hardware · 第二章讲的是应用层。这一章再往下沉一层，摸到硬件和系统：宿主机（host）的开关机、操作系统（os）的升级与数据盘管理、网络（network）的静态 IP 配置、硬件（hardware）信息查看。这几组命令的权限边界更高，**一旦误操作影响面是整个设备**，所以这一章我会特别标注哪些命令要谨慎。

### /Users/zhqznc/Documents/项目/homeassistant/ha-command/08_完整速查表.md
- 重合候选 · L46 ha core · | 命令 | 用途 | |------|------| | `ha core check` | 校验配置语法 | | `ha core info [--raw-json]` | 版本/状态 | | `ha core logs [-f] [--lines N]` | Core 日志 | | `ha core restart [-s/--safe-mode] [
- 独有内容候选 · L156 ha backups · | 命令 | 用途 | |------|------| | `ha backups` / `ha backups list` | 列出备份 | | `ha backups new --name [--password] [-a/--app] [-f/--folders] [-l/--location] [--homeassistant-exclude-dat

### /Users/zhqznc/Documents/项目/homeassistant/ha-command/Home Assistant ha 命令使用.md
- 重合候选 · L44 按症状找故障边界 · | 症状 | 第一步 | 暂时别做 | | --- | --- | --- | | 找不到 `homeassistant.local` | 从路由器查 IP；确认 VM 网卡在合适的局域网，一并记录 8123 端口可达性 | 直接重装或开放公网端口 | | 8123 不响应 | 查主机、容器/管理层是否活着，再看 Core 日志；某些 HAOS 环境可看 O
- 独有内容候选 · L44 按症状找故障边界 · | 症状 | 第一步 | 暂时别做 | | --- | --- | --- | | 找不到 `homeassistant.local` | 从路由器查 IP；确认 VM 网卡在合适的局域网，一并记录 8123 端口可达性 | 直接重装或开放公网端口 | | 8123 不响应 | 查主机、容器/管理层是否活着，再看 Core 日志；某些 HAOS 环境可看 O

## b130f2730172b35c · 对照原文，评估合并或补充
共同线索：≈配置、≈故障、命令、家居、智能、本章、能家、homeassistant、升级、备份、恢复、习笔
风险：版本或参数差异待核实：10 分钟、90%、v2、v4；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/07_更新回滚与备份_运维三件套.md
- 重合候选 · L242 本章小结 · - **升级** = `docker compose pull homeassistant` + `docker compose up -d`，升完用 `docker logs` 验证版本；Docker 版不要点界面里的更新按钮。 - **升级前顺序很重要**：先更 HACS/custom_components 并在旧版本验证，再动 core；`check_
- 独有内容候选 · L176 7.5 备份：先关门，再收拾房间 · > [!tip] 大白话：先关门，再收拾房间 > 想象你一边开着门窗一边收拾房间，风把窗外的树叶吹进来、房间一直有人进出，你永远收拾不干净。 > 备份同理：HA 运行时会不停写 `.storage` 和数据库，直接打包就像边收拾边有人捣乱，抓到的可能是写到一半的坏文件。先 `docker stop` 等于先关门，收拾出来的才是完整干净的状态。[Home As

### /Users/zhqznc/Documents/项目/homeassistant/ha-command/05_备份与恢复.md
- 重合候选 · L171 本章小结 · 下一章把所有命令串成日常运维流程：标准的升级顺序、版本指定、配置修改生效链路，以及远程调用 `ha` 命令的方法。
- 独有内容候选 · L37 备份加密与密钥 · - 备份用 **AES-128 加密**，加密密钥只保存在 emergency kit（应急套件）里，Nabu Casa 不存。 - 如果你更换了密钥，**旧的备份只能拿旧密钥解密**——所以换密钥前要想清楚，旧备份要不要留着。 - 恢复时的 `--password` 参数是**备份加密密钥**（Web UI 里配置的那个），不是你的用户登录密码。这是恢复操

### /Users/zhqznc/Documents/项目/homeassistant/ha-command/06_升级与运维流程.md
- 重合候选 · L157 本章小结 · - 标准升级顺序：**备份 → `ha supervisor update` → `ha core update --backup` → `ha os update`**，Core 先于 OS。 - 版本指定用 `--version`；落后超 6 个版本分批升，每 6 版一确认，每到一版立刻备份作检查点。 - 配置生效链路是 `ha core options
- 独有内容候选 · L157 本章小结 · - 标准升级顺序：**备份 → `ha supervisor update` → `ha core update --backup` → `ha os update`**，Core 先于 OS。 - 版本指定用 `--version`；落后超 6 个版本分批升，每 6 版一确认，每到一版立刻备份作检查点。 - 配置生效链路是 `ha core options

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/07_稳定运行保障.md
- 重合候选 · L158 本章 Checklist · - [ ] 已理解 TF 卡损坏根因是 15 次写入/秒的负载与介质不匹配 - [ ] 已按平台选好 SSD（Pi4 → USB SATA / Pi5 → PCIe NVMe / 迷你主机 → 内置盘） - [ ] 已完成一次「备份 → 写 SSD → 恢复」迁移 - [ ] 已配置 Google Drive 备份插件，设置世代保留参数 - [ ] 已按 3
- 独有内容候选 · L158 本章 Checklist · - [ ] 已理解 TF 卡损坏根因是 15 次写入/秒的负载与介质不匹配 - [ ] 已按平台选好 SSD（Pi4 → USB SATA / Pi5 → PCIe NVMe / 迷你主机 → 内置盘） - [ ] 已完成一次「备份 → 写 SSD → 恢复」迁移 - [ ] 已配置 Google Drive 备份插件，设置世代保留参数 - [ ] 已按 3

## fa3046b79ae7062e · 主笔记与案例双链
共同线索：≈故障、≈配置、homeassistant、习笔、学习、家居、排障、智能、本章、笔记、能家、core
风险：版本或参数差异待核实：2 分钟、90%、v4、v6；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/ha-command/04_诊断命令组.md
- 重合候选 · L136 本章小结 · - `ha info` 是系统总览第一命令：一个输出里含 arch/channel/docker/hassos/homeassistant/supervisor/timezone 等关键字段，排障前先敲它。 - `ha jobs info` 看后台任务队列；`done: null` 堆积是已知 bug，用 `ha jobs reset` 清掉；`Anothe
- 独有内容候选 · L31 ha info：系统总览 · | 字段 | 含义 | 排障价值 | |------|------|---------| | `arch` | 架构（aarch64/amd64/x86_64） | 确认系统架构是否被官方支持 | | `channel` | 更新渠道（stable/beta/dev） | 判断当前是否在激进渠道 | | `docker` | Docker 版本 | 过低版本

### /Users/zhqznc/Documents/项目/homeassistant/ha-command/07_常见坑与排障.md
- 重合候选 · L184 本章小结 · - 11 条坑高度集中在四类：环境不对（坑 1/11）、任务卡住（坑 2/7）、备份恢复误操作（坑 5/6）、命令文档过时（坑 9）。 - `command not found` 先判断部署方式；Supervised 用 `docker exec -it hassio_cli bash`。 - 备份 `--password` 是加密密钥不是登录密码；part
- 独有内容候选 · L184 本章小结 · - 11 条坑高度集中在四类：环境不对（坑 1/11）、任务卡住（坑 2/7）、备份恢复误操作（坑 5/6）、命令文档过时（坑 9）。 - `command not found` 先判断部署方式；Supervised 用 `docker exec -it hassio_cli bash`。 - 备份 `--password` 是加密密钥不是登录密码；part

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/08_故障排查手册与长期运维.md
- 重合候选 · L198 本章 Checklist · - [ ] 能识别 1001–1005 错误码并知道大致方向 - [ ] 遇到无 IP 会跑 `network update enp1s0 --ipv4-method auto` - [ ] 数据库损坏时会用 `.recover` 重建 - [ ] 知道 8123 / 8124 / 4357 三个端口各管什么 - [ ] 重启只走「设置 → 系统 → 硬件」
- 独有内容候选 · L198 本章 Checklist · - [ ] 能识别 1001–1005 错误码并知道大致方向 - [ ] 遇到无 IP 会跑 `network update enp1s0 --ipv4-method auto` - [ ] 数据库损坏时会用 `.recover` 重建 - [ ] 知道 8123 / 8124 / 4357 三个端口各管什么 - [ ] 重启只走「设置 → 系统 → 硬件」

## 1c485eacbf1342df · 主笔记与案例双链
共同线索：≈配置、加速、国内、hacs、小结、更新、04_hacs、_docker、assistant、docker、home、三种
风险：版本或参数差异待核实：15 分钟、1ms、5 分钟；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/04_HACS安装_Docker三种路径与国内加速.md
- 重合候选 · L118 4.4 国内加速：下载可以加速，授权必须直连 · 1. **gh-proxy 前缀代理**：在原始 GitHub 地址前拼代理前缀。`ghproxy.com` 已于 2025 年起失效；截至 2026-08 实测可用的是 `gh-proxy.com`、`ghproxy.net`（`mirror.ghproxy.com`、`ghfast.top` 也已失效）。写法是把原 URL 整个拼在代理域名后面，例如 `
- 独有内容候选 · L118 4.4 国内加速：下载可以加速，授权必须直连 · 1. **gh-proxy 前缀代理**：在原始 GitHub 地址前拼代理前缀。`ghproxy.com` 已于 2025 年起失效；截至 2026-08 实测可用的是 `gh-proxy.com`、`ghproxy.net`（`mirror.ghproxy.com`、`ghfast.top` 也已失效）。写法是把原 URL 整个拼在代理域名后面，例如 `

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/05_HACS首次配置与常用仓库实战.md
- 重合候选 · L51 5.3 国内「两段论」：下载可加速，授权必须直连 · - **下载/更新阶段可以加速**：第四章配置的 gh-proxy 前缀、hacs-china 极速版、HACS 3.x「选项」里填的 GitHub API 代理，都作用在这一段。 - **首次授权必须直连 GitHub**：Device flow 走的是 `github.com/login/device`，没有任何代理能替你做授权。这是账号安全边界，绕不开
- 独有内容候选 · L75 5.5 常用仓库清单 · | 类别 | 名称 | GitHub 仓库 | 用途 | |---|---|---|---| | 前端卡片 | Mushroom Cards | `piitaya/lovelace-mushroom` | 现代化仪表盘卡片，触控友好，替代默认卡片 | | 前端卡片 | Mini Media Player | `piitaya/mini-media-playe

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/06_国内稳定运行_版本锁定与镜像加速策略.md
- 重合候选 · L24 第六章：国内稳定运行 —— 版本锁定与镜像加速策略 · HACS 配置完成、常用仓库装好之后，你的 HA 已经从「能用」进入了「要长期用」的阶段。本章解决稳定运行的核心问题：**锁版本、双镜像源、升级刻意为之**。做到这三点，HA 不会在某个清晨突然「坏掉」——真正让系统不稳定的，往往不是功能，而是你手里那个不受控的版本。
- 独有内容候选 · L30 一、`stable` 是浮动标签：今天能用，明天未必 · > [!tip] 大白话 > 把 `stable` 想成「最新款手机」——你买的是今天的旗舰，但厂家每个月都发新款，标签永远指向最新那台。Home Assistant 每月发布一次，任何一次升级都可能带破坏性变更（2026.1 / 2026.4 / 2026.6 / 2026.8 都有过实测案例）。所以用 `stable` 等于你的版本一直在悄悄变，哪天它自

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/update_plan.md
- 重合候选 · L18 需要更新 · | 位置 | 现状 | 更新为 | |------|------|--------| | 4.4 第 1 条 | 推荐 `mirror.ghproxy.com`、`ghfast.top` 替代 | 两者均已失效；实测可用名单改为 `gh-proxy.com` / `ghproxy.net` | | 4.4 第 2 条 | `get.hacs.vip` 标注「
- 独有内容候选 · L11 保留 · - 4.1 全部（HACS 是什么 / Docker 版为何手动装，未过时） - 4.2 全部（官方脚本 `get.hacs.xyz` 域名 2026-08-08 实测仍存活，6 步逻辑不变） - 4.3 三条路径（逻辑不变；路径二/三示例用的是直连 GitHub，加速前缀统一在 4.4 讲） - 4.4 大白话说明、高频坑警示（「代理域名可用性易变」已被本

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/update_report.md
- 重合候选 · L9 变更摘要 · 1. **4.4 第 1 条（gh-proxy 前缀代理）** - 移除已失效的 `mirror.ghproxy.com`、`ghfast.top`（2026-08-08 实测拒连） - 实测可用名单更新为 `gh-proxy.com` / `ghproxy.net`，示例命令保留 `gh-proxy.com` 2. **4.4 第 2 条（hacs-chi
- 独有内容候选 · L23 未处理风险 · - **API 代理端点未完整验证**：`ghapi-cf.hacs.vip/api`、`hacs-china.chrome7.com/api` 仅验证到服务器层响应（裸路径 404 属正常，代理前缀只在 `/api/...` 子路径生效），完整功能需在 HACS「选项」里填真实集成列表测试。 - **代理域名时效性**：gh-proxy 类免费服务随时可能

## 7658319fb52ef923 · 对照原文，评估合并或补充
共同线索：≈配置、国内、教程、hacs、家居、智能、能家、docker、部署、assistant、home、什么
风险：版本或参数差异待核实：10 分钟、1ms、3 分钟、30 分钟、30 秒、40%、5 秒、60 秒、70%、99%、v1.27.1.3、v1.33.0.3；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/08_Docker部署addon_把DockerHub变成你的AddonStore.md
- 重合候选 · L175 8.5 常见 addon 的完整 compose：五个服务逐段拆解 · - **homeassistant**：就是全篇主线的那个服务，`network_mode: host` 保住 mDNS/SSDP/UPnP 设备发现，`/run/dbus` 给蓝牙用 [A3]。生产环境把 `:stable` 换成第七章的固定版本 tag。 - **mosquitto**：独立 `eclipse-mosquitto` 镜像比官方 addon
- 独有内容候选 · L175 8.5 常见 addon 的完整 compose：五个服务逐段拆解 · - **homeassistant**：就是全篇主线的那个服务，`network_mode: host` 保住 mDNS/SSDP/UPnP 设备发现，`/run/dbus` 给蓝牙用 [A3]。生产环境把 `:stable` 换成第七章的固定版本 tag。 - **mosquitto**：独立 `eclipse-mosquitto` 镜像比官方 addon

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/09_addon通信网络架构与权限避坑.md
- 重合候选 · L134 五、权限与互斥避坑清单 · - **设备映射用稳定路径**：USB 设备映射 `/dev/serial/by-id/xxx:/dev/ttyACM0`，不要用 `/dev/ttyUSB0`——换 USB 口就会漂移，重插拔后 HA / Z2M 找不到设备。 - **权限组**：容器访问串口需要宿主 `dialout` 组权限，compose 里加 `group_add: ["dialo
- 独有内容候选 · L134 五、权限与互斥避坑清单 · - **设备映射用稳定路径**：USB 设备映射 `/dev/serial/by-id/xxx:/dev/ttyACM0`，不要用 `/dev/ttyUSB0`——换 USB 口就会漂移，重插拔后 HA / Z2M 找不到设备。 - **权限组**：容器访问串口需要宿主 `dialout` 组权限，compose 里加 `group_add: ["dialo

### /Users/zhqznc/Documents/项目/homeassistant/docker-ha/Docker 部署 Home Assistant 完全指南.md
- 重合候选 · L25 学习路径 · | 章 | 标题 | 内容 | |----|------|------| | 1 | [[01_为什么是Docker版_部署架构与能力边界\|为什么是 Docker 版]] | 部署架构与能力边界：无 Supervisor 的全局观 | | 2 | [[02_快速起跑_docker-run部署与config目录结构\|快速起跑]] | `docker run
- 独有内容候选 · L25 学习路径 · | 章 | 标题 | 内容 | |----|------|------| | 1 | [[01_为什么是Docker版_部署架构与能力边界\|为什么是 Docker 版]] | 部署架构与能力边界：无 Supervisor 的全局观 | | 2 | [[02_快速起跑_docker-run部署与config目录结构\|快速起跑]] | `docker run

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/09_HACS安装与国内源.md
- 重合候选 · L16 第九章：HACS 安装与国内源——第三方集成商店与 GitHub 源加速 · > [!summary] 本章讲什么 > 前八章解决了 HAOS 的安装、镜像与 OTA 国内源，但还差最后一环：**第三方集成（custom_components）的安装渠道**。官方 Add-on 商店装的是加载项，第三方集成（米家、Localtuya、天气卡片、floorplan 等）要靠 **HACS**（Home Assistant Communi
- 独有内容候选 · L163 9.7 风险与信任模型 · > [!warning] HACS 极速版风险清单 > 1. **第三方修改版**：在官方集成上改动网络层，公开仓库可见，但建议自行审一遍关键 diff； > 2. **覆盖官方集成**：与官方 HACS 共用配置，但想切回官方版需用官方脚本重装（`get.hacs.xyz`）； > 3. **公益代理不可控**：免费节点有请求限额与失效风险，涉及敏感数据的

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/update_plan.md
- 重合候选 · L9 Stale Map · | 现有内容 | 处理 | 去向 | |---------|------|------| | 顶部 summary / 0 速查 / 时效性 / 先读 | 保留+重构 | 新 0 先看这里（三层速查表）+ 先读 | | 4.1 Supervisor 镜像源（docker.json registries_mirror） | 保留 | 新 4.3 Supervi
- 独有内容候选 · L9 Stale Map · | 现有内容 | 处理 | 去向 | |---------|------|------| | 顶部 summary / 0 速查 / 时效性 / 先读 | 保留+重构 | 新 0 先看这里（三层速查表）+ 先读 | | 4.1 Supervisor 镜像源（docker.json registries_mirror） | 保留 | 新 4.3 Supervi

## 5a2964fed4055e34 · 独立保留
共同线索：无可靠词项
风险：未自动发现，仍需人工核实

### /Users/zhqznc/Documents/项目/homeassistant/haos-deploy/update_report.md
- 重合候选 · L3 Update Report — 04_手动配置国内源.md · 更新日期：2026-08-07 更新方式：patch-in-place（重写替代） 更新者：Claude（note-updater 流程）
- 独有内容候选 · L9 变更摘要 · - 标题改为「第四章：HAOS 国内换源（Docker / Supervisor / OTA 三层全解）」 - 新增 4.1「三层换源的区别」：容器镜像层 / HA 组件层 / 系统固件层大对比表 + 三个误区 - 4.2 Docker 换源：更新 2026 实测镜像源（毫秒 docker.1ms.run、轩辕 docker.xuanyuan.me 等），补

## 37564583fcd3a3b0 · 主笔记与案例双链
共同线索：≈配置、≈异步、≈故障、homeassistant、习笔、学习、开发、成开、笔记、集成、1、骨架
风险：版本或参数差异待核实：0%、4%、5%、6%、7%、8%、81%、85%、86%、87%、88%、89%；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/01_认识HomeAssistant自定义集成.md
- 重合候选 · L87 本章小结 · - 自定义集成是独立于 HA 官方发行包的集成，能力与内置集成对等，区别主要在代码位置和维护方。 - 自定义集成住在 `custom_components/<domain>/`，**目录名即 domain**；最小文件集是 `manifest.json` + `__init__.py`。 - 本笔记是实战笔记，主线为：搭环境 → 骨架与 manifest →
- 独有内容候选 · L38 custom_components 的生态位置 · > [!tip] 大白话：把 HA 想成一家公司 > 内置集成是「正式员工」，住在总部大楼 `homeassistant/components/`；自定义集成是「外聘员工」，住在另一栋楼 `custom_components/`。两边工牌不同、工位不同，但都在为公司干活。所以自定义集成和内置集成能力对等，只是"居住地"不同——也因此，外聘员工需要随身带一张更

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/02_开发环境搭建.md
- 重合候选 · L17 第 2 章：开发环境搭建 · 第 1 章我们认识了自定义集成住在哪（`custom_components/<domain>`）、成品长什么样（一个带 config flow + sensor + coordinator 的最小集成）。但「看懂了图纸」和「真能动手焊」之间还差一套顺手的工具链。这一章的目标很具体：**搭好一个能跑起 HA 源码、改代码立刻生效、还能下断点调试的开发环境**，
- 独有内容候选 · L71 2.2 devcontainer 配置里到底藏了什么 · - **`appPort` 把容器内的 8123 映射到宿主机**，所以你浏览器访问 `localhost:8123` 就能看到 HA；`5683/udp` 是给 Shelly 设备发现预留的。 - **`postCreateCommand` / `postStartCommand`** 分别执行 `script/setup` 和 `script/boots

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/03_集成骨架与manifest.md
- 重合候选 · L75 3.2 manifest.json：集成的「入职登记表」 · - **`domain`**：唯一标识，小写下划线，**不可改**，且必须与目录名一致。它是集成在 HA 内的「身份证号」。 - **`name`**：集成显示名，用户在前端看到的名称。 - **`version`**：自定义集成（含覆盖内置集成）**必填**，格式需符合 AwesomeVersion（CalVer 或 SemVer，如 `2026.8.1`
- 独有内容候选 · L75 3.2 manifest.json：集成的「入职登记表」 · - **`domain`**：唯一标识，小写下划线，**不可改**，且必须与目录名一致。它是集成在 HA 内的「身份证号」。 - **`name`**：集成显示名，用户在前端看到的名称。 - **`version`**：自定义集成（含覆盖内置集成）**必填**，格式需符合 AwesomeVersion（CalVer 或 SemVer，如 `2026.8.1`

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/04_ConfigFlow配置流程.md
- 重合候选 · L146 4.2 async_step_user：表单流程的两段式 · 1. **schema 先做类型校验**：`vol.Required(CONF_HOST): str` 表示 host 必填且必须是字符串。类型不对，voluptuous 在进入 `async_step_user` 之前就会拦下，并在对应字段下显示错误。 2. **`validate_input` 做真实校验**：类型对不代表能连上，这里真的去连一次设备。这
- 独有内容候选 · L146 4.2 async_step_user：表单流程的两段式 · 1. **schema 先做类型校验**：`vol.Required(CONF_HOST): str` 表示 host 必填且必须是字符串。类型不对，voluptuous 在进入 `async_step_user` 之前就会拦下，并在对应字段下显示错误。 2. **`validate_input` 做真实校验**：类型对不代表能连上，这里真的去连一次设备。这

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/HA集成开发指南.md
- 重合候选 · L40 动手实践（新手可跳过） · 1. `async_setup_entry` 建好客户端和协调器，先 `await coordinator.async_config_entry_first_refresh()`，把协调器放入 `entry.runtime_data`，再等待 `async_forward_entry_setups` 加载平台。循环中不直接调用阻塞 I/O。 2. 传感器读取
- 独有内容候选 · L40 动手实践（新手可跳过） · 1. `async_setup_entry` 建好客户端和协调器，先 `await coordinator.async_config_entry_first_refresh()`，把协调器放入 `entry.runtime_data`，再等待 `async_forward_entry_setups` 加载平台。循环中不直接调用阻塞 I/O。 2. 传感器读取

## 14656f78097ae61c · 主笔记与案例双链
共同线索：≈配置、≈异步、homeassistant、≈故障、习笔、学习、小结、开发、成开、笔记、集成、1
风险：版本或参数差异待核实：10 秒、100%、30 秒、60 秒、v0.1.0；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/05_Entity平台与Sensor实体.md
- 重合候选 · L107 5.3 身份三件套：has_entity_name / unique_id / device_info · - **`has_entity_name=True`**：官方强制项。开启后 friendly_name 由设备名与实体名拼接，避免「PM2.5 / PM2.5 / PM2.5」这种到处重名的混乱。 - **`unique_id`**：实体在 entity registry 里的主键。有了它，HA 才能在重启后记住用户对它的改名、隐藏、归属区域；没有它，每次
- 独有内容候选 · L181 5.4 声明式实体写法：SensorEntityDescription + value_fn · - `@dataclass(frozen=True)`：描述类不可变，安全、可哈希，符合声明式风格。 - `value_fn`：描述里声明「这个 key 怎么从 coordinator 的数据里取值」，实体类不再写 if/else 分支。它不一定是 lambda：当取值逻辑变复杂（单位换算、字段缺失时的兜底值），可以抽成命名函数，在描述里引用函数名即可。 -

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/06_DataUpdateCoordinator数据轮询.md
- 重合候选 · L17 第 6 章：DataUpdateCoordinator 数据轮询 · 第 5 章我们把 sensor 实体比作「柜台展示员」，让它们把数据摆上货架。但一个关键问题悬而未决：**货架上的货从哪来？** 实体属性 getter 是禁止做网络请求的，如果让每个实体各拉各的数据，既重复又混乱。这一章解决数据来源问题：用一个 `DataUpdateCoordinator` 统一轮询外部 API，把结果缓存在内存里，所有实体共享同一份。这
- 独有内容候选 · L298 6.6 架构铁律：集成要薄，协议放独立 PyPI 库 · 为什么这条规则被官方定为「铁律」，而不是「建议」？至少有三个现实理由：一是**可复用**，同一个协议库可以被多个集成、甚至非 HA 项目共用，不用每次重写一遍认证握手；二是**可版本化**，库独立发版，API 变更时只需升级 `requirements` 里的版本号，集成代码一行不改；三是**安全与审核**，HACS 和官方审查时，协议代码越少、越集中在独立

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/07_测试与调试.md
- 重合候选 · L17 第 7 章：测试与调试 · 上一章我们给集成装上了 DataUpdateCoordinator 这个「仓库统一收货员」，实体能共享一份轮询数据并对外暴露 sensor。功能看起来能跑，但你心里其实没底：这个集成真的对吗？万一某天数据读错、状态没更新，怎么及时发现？写代码时人可以靠眼睛看，但集成一旦跑起来，状态、服务、注册表之间的联动关系是肉眼盯不过来的；手动在 UI 里点一遍，也只能验
- 独有内容候选 · L17 第 7 章：测试与调试 · 上一章我们给集成装上了 DataUpdateCoordinator 这个「仓库统一收货员」，实体能共享一份轮询数据并对外暴露 sensor。功能看起来能跑，但你心里其实没底：这个集成真的对吗？万一某天数据读错、状态没更新，怎么及时发现？写代码时人可以靠眼睛看，但集成一旦跑起来，状态、服务、注册表之间的联动关系是肉眼盯不过来的；手动在 UI 里点一遍，也只能验

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/08_HACS分发.md
- 重合候选 · L154 本章小结 · - `hacs.json` 是 HACS 的「上架登记表」：`name` 必填，`content_in_root`/`zip_release`/`homeassistant`/`hacs`/`persistent_directory` 按需可选。 - `manifest.json` 至少要有 6 个字段：`domain`/`documentation`/`i
- 独有内容候选 · L154 本章小结 · - `hacs.json` 是 HACS 的「上架登记表」：`name` 必填，`content_in_root`/`zip_release`/`homeassistant`/`hacs`/`persistent_directory` 按需可选。 - `manifest.json` 至少要有 6 个字段：`domain`/`documentation`/`i

### /Users/zhqznc/Documents/项目/homeassistant/ha-integration/09_常见坑与最佳实践.md
- 重合候选 · L26 常见坑：10 个高发事故 · | # | 症状 | 原因 | 修法 | |---|------|------|------| | 1 | HA 启动校验失败，集成在「设置 → 设备与服务」里不出现 | manifest 缺 `version`，而它是自定义集成必填项 | 补 `"version": "0.0.1"`，用 CalVer 或 SemVer，保证 AwesomeVersion 
- 独有内容候选 · L26 常见坑：10 个高发事故 · | # | 症状 | 原因 | 修法 | |---|------|------|------| | 1 | HA 启动校验失败，集成在「设置 → 设备与服务」里不出现 | manifest 缺 `version`，而它是自定义集成必填项 | 补 `"version": "0.0.1"`，用 CalVer 或 SemVer，保证 AwesomeVersion 

## 1878cf8fc0f41277 · 对照原文，评估合并或补充
共同线索：≈配置、assistant、home、部署、haos、1、2、3、4、一键、交付、键部
风险：版本或参数差异待核实：10 分钟、1ms、300 秒、5 分钟、5 秒、600 秒、v1、v2、v7；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/01_系统架构与部署选型.md
- 重合候选 · L57 1.1 四层架构总览 · - **用户交互层**：用户唯一能感知的一层。微信、HA App、Web、语音音箱都挂在这里，只负责把用户的话转成一条「意图」，不直接碰设备。 - **智能体层**：系统的「大脑」。Agent 以自定义 Add-on 形态跑在 HAOS 的 Supervisor 里（FastAPI 代码与 Container 版完全复用），接收自然语言，用 DeepSeek
- 独有内容候选 · L57 1.1 四层架构总览 · - **用户交互层**：用户唯一能感知的一层。微信、HA App、Web、语音音箱都挂在这里，只负责把用户的话转成一条「意图」，不直接碰设备。 - **智能体层**：系统的「大脑」。Agent 以自定义 Add-on 形态跑在 HAOS 的 Supervisor 里（FastAPI 代码与 Container 版完全复用），接收自然语言，用 DeepSeek

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/02_国内镜像链与Docker基础设施.md
- 重合候选 · L226 本章小结 · - 主路径是 HAOS：交付形态 = 预建 VM 镜像（`haos_ova-{version}` 解压得到 qcow2 / vdi / vmdk / vhdx）/ 预刷迷你主机 / 定制盒子；部署动作 = 建 UEFI 虚拟机挂镜像开机（或插盒开机），没有传统 install.sh。 - HAOS-CN 提供国内镜像与加速（ota.hasscn.top），把
- 独有内容候选 · L226 本章小结 · - 主路径是 HAOS：交付形态 = 预建 VM 镜像（`haos_ova-{version}` 解压得到 qcow2 / vdi / vmdk / vhdx）/ 预刷迷你主机 / 定制盒子；部署动作 = 建 UEFI 虚拟机挂镜像开机（或插盒开机），没有传统 install.sh。 - HAOS-CN 提供国内镜像与加速（ota.hasscn.top），把

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/03_一键部署install脚本与docker编排.md
- 重合候选 · L467 3.5 常见坑与排错 · - **以为配了 daemon.json 就能拉 ghcr**：`registry-mirrors` 只对 Docker Hub 生效。HA 镜像拉不动，必须走 3.4.1 ④ 的「整体替换镜像名前缀」，这是第 2 章认知在脚本里的落地。 - **没给 pull 加 timeout**：官方 ghcr 直连在大陆会长时间挂起。没有 `timeout 300`
- 独有内容候选 · L467 3.5 常见坑与排错 · - **以为配了 daemon.json 就能拉 ghcr**：`registry-mirrors` 只对 Docker Hub 生效。HA 镜像拉不动，必须走 3.4.1 ④ 的「整体替换镜像名前缀」，这是第 2 章认知在脚本里的落地。 - **没给 pull 加 timeout**：官方 ghcr 直连在大陆会长时间挂起。没有 `timeout 300`

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/HAOS交付流程图.md
- 重合候选 · L54 步骤拆解 · | 步骤 | 用户动作 | 背后的开发侧准备 | 对应章节 | |------|---------|-----------------|---------| | ① 交付 | 导入 ova / 插上预刷盒子 | 构建预建镜像（UEFI 虚拟机 / 刷机） | [[03_一键部署install脚本与docker编排\|第 3 章 3.1-3.2]] | | ②
- 独有内容候选 · L73 5 分钟承诺的时间线 · > [!note] 5 分钟承诺的边界 > ①-④ 全后台 / 半后台，可进 5 分钟；⑤ 中 OAuth 类（官方米家、涂鸦扫码）依赖用户品牌账号授权，属于「必须人工」档，产品上承诺「被引导完成」而不是「无人值守」。⑥ 之后由自动更新 + 快照负责长期稳定，不改变承诺范围。

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/系统架构图.md
- 重合候选 · L85 分层说明 · | 层 | 职责 | 关键组件 | 备注 | |----|------|----------|------| | ① 用户交互层 | 多入口触达 | 微信 / HA App / Web / 语音 | MVP 用微信 + Web，不做语音硬件 | | ② 智能体层 | 自然语言 → 设备控制 | FastAPI + DeepSeek Function Call
- 独有内容候选 · L85 分层说明 · | 层 | 职责 | 关键组件 | 备注 | |----|------|----------|------| | ① 用户交互层 | 多入口触达 | 微信 / HA App / Web / 语音 | MVP 用微信 + Web，不做语音硬件 | | ② 智能体层 | 自然语言 → 设备控制 | FastAPI + DeepSeek Function Call

## e4918d54717fbda4 · 对照原文，评估合并或补充
共同线索：≈配置、assistant、home、自动、1、2、3、4、≈断线、产品、动化、小结
风险：版本或参数差异待核实：2%、3%、4%、5 分钟、5%、6%、7%、8%、80%、81%、83%、84%；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/04_无头onboarding自动化.md
- 重合候选 · L284 本章小结 · - HAOS 首次启动的浏览器引导（建账号 / 位置 / 分析）= 5 个后台动作，可以用 onboarding API 整段脚本化；HAOS 与 Container 通用，接口未文档化，必须版本探测 + 失败回退浏览器引导。 - HAOS 是主交付形态：开机引导（可 API 自动化）→ Add-on Store 一键装 Agent → 填 `.env` →
- 独有内容候选 · L28 第四章 首次启动：HAOS 引导 / onboarding / Add-on 安装 · 第 1、2 章确定了交付形态是「HAOS 为主 + Container 为辅」，第 3 章把它落成预建镜像 / 预刷主机 / 定制盒子。用户把盒子插电开机之后，面对的第一样东西，是 HAOS 的首次启动引导：浏览器打开 `homeassistant.local:8123`，一路建账号、设位置、选分析。对技术人这顺手就能点完，但对「非技术用户」这是第一堵墙——

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/05_跨品牌接入矩阵.md
- 重合候选 · L35 5.1 接入矩阵总览 · | 品牌 | 集成 | 接入方式 | 人工环节 | 时效性风险 | | --- | ---------------------------------- | ----------------------------------------------- | ---------------- | --------------------------------
- 独有内容候选 · L35 5.1 接入矩阵总览 · | 品牌 | 集成 | 接入方式 | 人工环节 | 时效性风险 | | --- | ---------------------------------- | ----------------------------------------------- | ---------------- | --------------------------------

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/07_场景模板与自动化.md
- 重合候选 · L27 第七章 场景模板与自动化：packages 与 Blueprint · 第 6 章的 AI 智能体解决了「一句话控制设备」，但真实家庭里最高频的动作不是对话，而是例行场景：进门开灯、离家全关、睡前切夜灯。这些场景不该每次都让用户开口说一遍，而应该在触发条件满足时自动执行。本章进入核心平台层的自动化引擎，解决「场景怎么模板化、怎么复制到多个客户」的 YAML 工程问题——这是把单机系统变成可交付产品的最后一层能力。
- 独有内容候选 · L320 本章小结 · - custom_components 标准布局 = `config/custom_components/<domain>/`（`__init__.py` + `manifest.json` + `config_flow.py`）；无 HACS 无自动更新，manifest version 必须对齐 tag 并由 CI 校验防漂移；token / 网关 ke

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统.md
- 重合候选 · L51 先配品牌、再做自动化；别押注私有 onboarding 接口 · 1. 走浏览器首次引导（onboarding），逐品牌核对具体型号、区域、网关、官方集成，是否依赖云、是否需人工登录。旧矩阵里的米家、涂鸦、美的、格力、海尔、华为只是调研起点，不承诺所有设备可用。 2. 从一只灯或插座开始。在 UI 记录成功的实体 ID，确认 HA 操作是否到达真实设备，再做一条自动化：门打开 → 仅天黑时 → 开指定走廊灯。**触发器**
- 独有内容候选 · L51 先配品牌、再做自动化；别押注私有 onboarding 接口 · 1. 走浏览器首次引导（onboarding），逐品牌核对具体型号、区域、网关、官方集成，是否依赖云、是否需人工登录。旧矩阵里的米家、涂鸦、美的、格力、海尔、华为只是调研起点，不承诺所有设备可用。 2. 从一只灯或插座开始。在 UI 记录成功的实体 ID，确认 HA 操作是否到达真实设备，再做一条自动化：门打开 → 仅天黑时 → 开指定走廊灯。**触发器**

## 7cd291005da1700c · 对照原文，评估合并或补充
共同线索：≈故障、1、2、3、4、assistant、home、小结、本章、章小、08、2026
风险：版本或参数差异待核实：5 分钟、V3、V4、v0.4.8、v4；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/06_AI智能体FastAPI与DeepSeek.md
- 重合候选 · L186 6.5 安全设计：把「口子」收窄成「接口」 · - **专用受限 HA 用户 + LLAT**：为 Agent 单独建一个 HA 用户，用它生成 Long-Lived Access Token，不要用管理员主号。注意 LLAT 默认无 scope，**等同全管理员权限**，所以「受限用户」才是真正的隔离手段——让这个用户只能看到、控制这一批设备。`.env` 里的 `HA_TOKEN` 就是它。 - **
- 独有内容候选 · L186 6.5 安全设计：把「口子」收窄成「接口」 · - **专用受限 HA 用户 + LLAT**：为 Agent 单独建一个 HA 用户，用它生成 Long-Lived Access Token，不要用管理员主号。注意 LLAT 默认无 scope，**等同全管理员权限**，所以「受限用户」才是真正的隔离手段——让这个用户只能看到、控制这一批设备。`.env` 里的 `HA_TOKEN` 就是它。 - **

### /Users/zhqznc/Documents/项目/homeassistant/ai-smart-home-system/08_产品化复制与时效性风险.md
- 重合候选 · L192 本章小结 · - 三层分离复制策略 = 模板层（镜像构建配方 + Add-on 仓库 + 场景包，可入库）→ 客户层（`.env` + `entity_map.yaml`，不入库）→ 运行时层（HAOS 上 Supervisor 托管），把客户差异隔离到最小范围，密钥永不混入模板。 - 分发以 HAOS 为主：预建 VM 镜像 / 预刷主机 / 盒子（主渠道）+ Add-
- 独有内容候选 · L168 8.4 待实测与产品决策事项（9 项） · | # | 事项 | 要实测/决策什么 | 影响范围 | 追踪来源 | |---|------|----------------|----------|----------| | 1 | HAOS-CN 依赖与镜像链大陆实测 | `haos` 安装源 / 镜像站在中国大陆家庭宽带的真实可用性 | 镜像构建配方、首次引导默认值 | HAOS-CN 镜像站 / 

## d162e43cba1b4062 · 独立保留
共同线索：无可靠词项
风险：未自动发现，仍需人工核实

### /Users/zhqznc/Documents/项目/homeassistant/Home Assistant MOC.md
- 重合候选 · L9 Home Assistant MOC · 从部署开始，日常问题查运维；需要写集成或做跨品牌项目时，再看进阶笔记。
- 独有内容候选 · L13 部署指南 · - [[homeassistant/Home Assistant 三种部署方式对比与选型|部署选型与首次安装]] — 选 HAOS 或 Container，完成第一次登录。 - [[homeassistant/ha-command/Home Assistant ha 命令使用|日常运维与排障速查]] — CLI、HACS、备份恢复和故障表。 - [[home

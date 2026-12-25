---
title: "Home Assistant 中 ha 命令的使用"
tags:
  - 智能家居/HomeAssistant
  - HA/ha命令
  - 学习笔记
  - MOC
created: 2026-08-06
updated: 2026-12-25
status: 已完成
source_project: home-assistant-ha-command
type: study-note
---

# Home Assistant 02 日常运维与排障速查

**遇到问题，先确定是 HAOS 还是 Container，再看哪一层出错。** 平时先把备份与恢复练熟，临时查命令、升级、HACS 和 MQTT 时回来看表。

## 先确认平台，再选命令

CLI 是终端里的命令入口。HAOS 的 `ha` 管 OS、Supervisor 和 Core；Container 平时用 Web 界面或 `docker compose`。先在「设置 → 关于」确认安装类型，不要因为宿主机找不到 `ha` 就装一个同名工具。

| 想查什么 | HAOS | Linux Container（Compose 服务名为 homeassistant） |
| --- | --- | --- |
| 版本与运行状态 | `ha info`，再用 `ha core info` 对照 Core | `docker compose ps`、`docker compose images` |
| HA 本体日志 | `ha core logs` | `docker compose logs --tail 100 homeassistant` |
| 管理层与主机 | `ha supervisor logs` / `ha host logs`；网络硬件先看状态，不急着改设置 | 没有 Supervisor；查看 Linux 宿主和 Docker 层的日志 |
| 改 YAML 后校验 | 在有权限的终端运行 `ha core check` | `docker compose exec homeassistant python -m homeassistant --script check_config --config /config` |
| 只重启 HA 本体 | 配置检查通过后才用 `ha core restart` | 对需要重启的实例执行相应的 Compose 重启，先确认项目和服务名 |

挑命令时从查看到修改：先确认是哪一层，再看设备上的 `ha --help` 或子命令帮助。重启 Core、重启主机、关机是不同影响范围。旧文中的 `ha addons` 和新版文档中的 `ha apps` 不要按字面批量改脚本或 API 路径；以该实例实际支持为准。

[HAOS 常用任务](https://www.home-assistant.io/common-tasks/os/) · [Container 配置检查](https://www.home-assistant.io/common-tasks/container/#configuration-check) · [Apps 名称变更](https://www.home-assistant.io/blog/2026/02/04/release-20262/#add-ons-are-now-called-apps)

## 升级前先准备恢复，别把换回旧镜像当回滚

HA 备份像打包设备清单和规则，虚拟机快照像给整台机器拍照；前者便于迁移，后者有时便于回退。两者互补，**同一块盘上的快照不等于离机备份**。

1. **准备恢复材料。** 在「设置 → 系统 → 备份」核对打包范围，做一份备份并复制到独立存储。把对应的加密应急包和密钥另存。不要假定 HA 备份包含外置数据库、MQTT、Zigbee2MQTT 或媒体等独立数据；按服务要求另备，记下恢复顺序。Container 同时确认宿主持久目录与 Compose 定义，不能只备单个 YAML。
2. **准备更新。** 阅读对应版本说明，记下当前版本、目标版本和依赖约束。不套用固定的升级顺序。HAOS 从界面按需要逐项更新；Container 保存原配置，记录镜像标签，核验 Compose 后再拉取并按该清单重建。
3. **更新后验收。** 模拟一次登录，核对一个实体的真实状态、一条低影响自动化、外部依赖和日志。失败先保留现场数据与首个错误，不先删库。
4. **区分代码与数据回退。** 配置或数据库升级后，旧镜像可能读不回新版数据。需要回退时按「兼容版本 + 同一时间点的数据」配套还原。先在隔离环境验证备份、密钥和日志，再决定是否覆盖生产实例；同时留一份失败现场副本。如果只有旧镜像、没有升级前数据，不算具备完整的回退方案。

[官方备份与恢复](https://www.home-assistant.io/common-tasks/general/backups/)

## 按症状找故障边界

| 症状 | 先做什么 | 不要先做什么 |
| --- | --- | --- |
| 找不到 `homeassistant.local` | 在路由器或 VM 控制台查 IP，确认接到正确网段，再试 IP 的 8123 | 重装或开放公网端口 |
| 8123 无响应 | 先判明主机是否在线，再看 Core 和管理层日志；HAOS 若有 Observer，可在局域网诊断 | 反复断电或把诊断端口公开 |
| 首启卡在准备或下载 | 从第一个失败日志识别仓库、网络、DNS 或时钟，核对可用空间 | 一口气替换多个源或关闭校验 |
| 改 YAML 后进入安全模式或部分集成失效 | 看首个异常、核对最近更新，用对应平台的配置检查；怀疑第三方集成时先隔离变量 | 批量删 `.storage`、集成或数据库 |
| Supervisor 提示任务冲突 | 查看作业与日志，判断任务是否仍有进展 | 强制清队列或重启整机 |
| 数据库或磁盘疑似异常 | 保留现有数据与日志，优先从离机备份在隔离实例恢复 | 在唯一副本上直接修复或覆盖 |

### 案例：首启显示网络问题

如果页面能开，却反复显示 Core 安装中，先记下页面时间和日志中的失败域名，再区分取不到 IP、域名解析失败、TLS 时钟问题，还是下载正在缓慢推进。下面是旧记录中的提示界面，仅用来识别症状，不代表界面、DNS 值或等待时长在其他版本相同。

![[homeassistant/haos-deploy/assets/08_故障排查手册与长期运维/file-20260807000941023.png]]

### 最小巡检清单

定期打开一次 HA、核对时间与磁盘空间、检查最近一次离机备份能否取得；每次升级前再测一次恢复材料是否配套。报错时记录安装类型、版本、首个错误和最近改动，发出日志前遮掉账号、令牌、地址和设备标识。[系统信息说明](https://www.home-assistant.io/more-info/system-information/)

## HACS 不等于 Apps，安装也不等于授权成功

**HACS** 用来管理社区集成和界面组件，不会给 Container 补出 HAOS 的 Apps。选择[HACS 官方安装说明](https://www.hacs.xyz/docs/use/download/download/)中与平台匹配的路线：HAOS 走相应 App 获取流程；Container 检查文件是否落在实际持久化的 `/config`。随后重启 Core、添加 HACS 集成并完成 GitHub 授权；先只安装一个有维护记录的条目作验证。

- **能下载但找不到 HACS：** 看 `/config/custom_components/hacs/` 里是否有 `manifest.json`，解压目录是否套多一层，Core 日志是否加载失败。
- **能添加但授权没完成：** 分开确认下载包和 GitHub 设备授权。能够下载并不表示能够授权，不把第三方免授权改版当官方步骤。
- **拉镜像失败：** 查报错指向的是 Docker Hub 还是 `ghcr.io`。只采用自己能核对来源和版本的镜像；旧镜像站清单、测速和历史版本记录不搬进教程。升级时先保留上述恢复材料。

[Docker 镜像说明](https://docs.docker.com/docker-hub/image-library/mirror/)

## MQTT、Node-RED 这类伴生服务应该放哪？

MQTT broker 是一个消息中转站，HA 的 MQTT 集成是连接它的客户端，两者不是同一个东西。类似地，Node-RED 是可视化流程服务，需要显式连到 HA，不能只装 HACS 就得到它。

| 要做什么 | HAOS | Container |
| --- | --- | --- |
| 跑 broker 或 Node-RED | 选可信、兼容的 App；也可以用独立服务 | 用上游维护的独立容器，单独保存服务配置和数据 |
| 让双方连上 | 核对 App 文档给出的可达地址、端口和凭据 | host 网络的 HA 和 bridge 中的独立容器不要互填各自的 `localhost`；从发起方确认实际可达的服务地址 |
| 限制权限 | 按需授权，区分设备接入与管理员凭据 | broker 不开匿名，服务不乱暴露端口，不把 Docker socket 当解决通信问题的捷径 |

不要把依赖 Supervisor 的 App 镜像当作普通 Docker 镜像直接抄用。先只验证一条无副作用的消息或只读状态，确认日志和持久化，再接正式自动化。

## 操作前自检

更新后看不到设备时，先记录 Core 错误和新旧版本；需要退回时，确认旧镜像与旧数据能配套恢复，而不是先删容器或数据库。

## 深入查原文

重装、换环境和切换前的检查：[[homeassistant/Home Assistant 三种部署方式对比与选型|部署选型与首次安装]]。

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

CLI 是终端里的命令入口。HAOS 的 `ha` 管 OS、Supervisor 和 Core；Container 平时用 Web 界面或 `docker compose`，不要因宿主缺 `ha` 就装一个同名工具。读取日志时对应正确层级：

| 想看什么 | HAOS | Linux Container |
| --- | --- | --- |
| 安装类型与版本 | 设置 → 关于；终端 `ha info` | 设置 → 关于；`docker compose images` |
| HA 本体日志 | `ha core logs` | `docker compose logs --tail 100 homeassistant` |
| 管理层/主机日志 | `ha supervisor logs` / `ha host logs` | 没有 Supervisor；按宿主和 Docker 的日志排查 |
| 改 YAML 后校验 | `ha core check` | `docker compose exec homeassistant python -m homeassistant --script check_config --config /config` |

2026.2 界面把 Add-ons 改称 Apps。当前文档已用 `ha apps`，旧笔记常写 `ha addons`；不要据此改写 API 路径或批量搜索替换脚本。先用设备上的 `ha --help` 和子命令的 `--help` 核对。不要把重启 Core、重启 HAOS 主机、关机当成同一个操作。[HAOS 常用任务](https://www.home-assistant.io/common-tasks/os/) · [Container 配置检查](https://www.home-assistant.io/common-tasks/container/#configuration-check) · [Apps 改名说明](https://www.home-assistant.io/blog/2026/02/04/release-20262/#add-ons-are-now-called-apps)

## 升级前先准备恢复，别把换回旧镜像当回滚

把备份想成把家中设备清单、自动化和设置打包；虚拟机快照像给整间机房拍照。两者互补，不要把同一块坏盘上的快照当离机备份。

1. **备份先行：** 打开「设置 → 系统 → 备份」，核对范围、做一次备份并复制到别处。加密备份的应急包另存，保留与该备份匹配的密钥。Container 的外置数据库、MQTT、Zigbee2MQTT 等独立服务，不假定已被 HA 备份收录；单独按一致性要求备份。
2. **更新：** HAOS 从界面选择更新，先读发布说明和前置条件，逐项做，不套用旧文固定升级顺序。Container 记录旧镜像版本、锁定计划版本，先核验 Compose，再 `docker compose pull homeassistant`、`docker compose up -d homeassistant`。
3. **验收和恢复：** 检查登录、一个实体状态、一条自动化、日志和外部依赖。数据库结构升级后，只换镜像可能启动不了。以 Container 还是旧版本时的备份为准：恢复到对应的兼容镜像，再恢复匹配的数据。内置数据库选包含数据库的备份；外置数据库用同一回退点的独立备份。优先在隔离目标验证。保留新实例的备份，确认要覆盖的数据后再恢复。

[官方备份与恢复](https://www.home-assistant.io/common-tasks/general/backups/)

## 按症状找故障边界

| 症状 | 第一步 | 暂时别做 |
| --- | --- | --- |
| 找不到 `homeassistant.local` | 从路由器查 IP；确认 VM 网卡在合适的局域网，一并记录 8123 端口可达性 | 直接重装或开放公网端口 |
| 8123 不响应 | 查主机、容器/管理层是否活着，再看 Core 日志；某些 HAOS 环境可看 Observer（4357，诊断） | 反复整机断电 |
| 首启拉取卡住 | 记下失败的仓库或主机名，分别查网络、DNS、时钟和存储；先解决一个明确错误 | 一口气换多个源或关闭校验 |
| 界面起来，某个集成失败 | 看 Core 首个异常，记近一次改动；怀疑自定义集成时，确认后用安全模式隔离 | 修改 `.storage` 或盲删集成 |
| Supervisor 提示任务冲突 | 查当前任务和日志，区分正在执行与卡住 | 默认重置任务队列或强制重启 |
| 疑似数据库或磁盘损坏 | 先保存现有证据，检查 I/O；优先用离机备份恢复，不在唯一副本上修复 | 在线覆盖或直接删除数据库 |

上报时提供安装类型、版本、复现时间、首个错误和最近改动；先遮掉账号、令牌、内网地址和设备识别信息。[系统信息说明](https://www.home-assistant.io/more-info/system-information/)

## HACS 不等于 Apps，安装也不等于授权成功

**HACS** 是第三方内容管理集成，常用来获取自定义集成和界面组件，不会在 Container 中补出 HAOS 的 Apps。安装 HACS 参照[官方安装页](https://www.hacs.xyz/docs/use/download/download/)的 HAOS 或 Container 标签：HAOS 用 Get HACS App 获取；Container 按官方步骤把它写到持久化配置。下载后按说明重启、在「设备与服务」添加 HACS，再完成 GitHub 验证。

- **重启后找不到 HACS：** 看正确的 `/config/custom_components/hacs/` 下是否有 `manifest.json`，检查多套一层目录以及 Core 日志。
- **能添加但无法完成：** 分别验证下载阶段和 GitHub 授权阶段；代理能拉下载包，不代表设备授权接口可用。不要把第三方免授权改版当官方版本。
- **容器镜像下载失败：** `registry-mirrors` 对应 Docker Hub，不会自动代理 `ghcr.io`。优先核对原仓库，备用镜像只有确定可信且能核对版本/摘要时才考虑。旧笔记中的镜像测速和版本示例不沿用。[Docker 镜像说明](https://docs.docker.com/docker-hub/image-library/mirror/)

## MQTT、Node-RED 这类伴生服务应该放哪？

| 要做的事 | HAOS | Container |
| --- | --- | --- |
| 运行 MQTT broker（转发消息的服务） | 安装可信的 broker App，再接 HA 的 MQTT 集成 | 跑独立维护的 broker 容器，持久化数据，设置独立凭据，再接 MQTT 集成 |
| 用 Node-RED 做可视化流程 | 选兼容 App 或独立服务 | 使用项目自己的独立镜像与文档；显式配置访问 HA 的 URL 和认证 |
| 控制连接范围 | 按 App 所需权限开启，不把管理员令牌四处传 | 只暴露确实需要的端口，不开匿名 broker，不把 Docker socket 交给无关容器 |

HAOS App 镜像可能依赖 Supervisor 环境，不能保证拿相同镜像在普通 Docker 中直接跑。HA 容器用 host、伴生服务用 bridge 时，从伴生容器访问 HA 要用可达的宿主地址；容器内 `localhost` 指它自己。验证先从单条无副作用的测试消息开始。

## 操作前自检

更新后看不到设备时，先记录 Core 错误和新旧版本；需要退回时，确认旧镜像与旧数据能配套恢复，而不是先删容器或数据库。

## 深入查原文

[旧 CLI 完整速查表](../../../../homeassistant/ha-command/08_%E5%AE%8C%E6%95%B4%E9%80%9F%E6%9F%A5%E8%A1%A8.md) · [完整故障案例与截图](../../../../homeassistant/haos-deploy/08_%E6%95%85%E9%9A%9C%E6%8E%92%E6%9F%A5%E6%89%8B%E5%86%8C%E4%B8%8E%E9%95%BF%E6%9C%9F%E8%BF%90%E7%BB%B4.md) · [旧换源修订报告](../../../../homeassistant/haos-deploy/update_report.md)

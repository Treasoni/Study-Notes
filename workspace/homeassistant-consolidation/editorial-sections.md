<!-- group:01 -->
## 先选安装方式：你愿意自己管多少东西？

把 Home Assistant（HA）想成家里的中控室。**Core** 是中控程序，负责设备状态和自动化；**Supervisor** 是管理员，负责调度系统更新和 Apps；**HAOS** 把操作系统、管理员和中控程序装成一套。装进虚拟机（VM）相当于在现有服务器里给 HAOS 一台独立电脑，它仍是 HAOS。

| 你的情况 | 建议 | 要承担的维护 |
| --- | --- | --- |
| 新手、独占小主机，想用图形界面管理 | HAOS 裸机 | 主机硬件、备份和家中网络 |
| 有 Proxmox 等虚拟化平台，还想用 Apps | HAOS 虚拟机 | 虚拟网卡、磁盘、USB 直通 |
| 已有 Linux Docker 主机，愿意管理伴生服务 | Home Assistant Container | Linux、容器重建、配置和独立服务的数据 |

旧资料的「三种」把 HAOS 虚拟机、Container 与 Supervised 放在一起比较。现在只把 **HAOS 和 Container** 当作新装选择：Core（独立 Python 安装方式）和 Supervised 从 **2025.12** 起不再获官方支持。这里说的 Core 安装方式，不是指系统里的 Core 程序消失了。[安装方式说明](https://www.home-assistant.io/installation/how-home-assistant-runs/) · [2025.12 支持变更](https://www.home-assistant.io/blog/2025/12/03/release-202512/#core-and-supervised-installation-methods-and-32-bit-systems)
<!-- group:02 -->
## 路线 A：安装 HAOS，首次能登录就算过关

1. **找对镜像。** 从[官方安装入口](https://www.home-assistant.io/installation/)选设备类型；实体机、板卡和各虚拟化平台要用对应镜像。优先选稳定的存储和有线网。
2. **实体机：** 按平台文档确认引导要求；通用 x86-64 从 UEFI 启动，按文档处理 Secure Boot。安装前确认不会写错目标盘，刷写会覆盖盘中数据。
3. **虚拟机：** 下载对应平台的虚拟磁盘镜像，解压、导入、挂到 VM 并设为启动盘。用 Linux/KVM、VMware 或 NAS 自带平台时，不混用磁盘格式和硬件控制器设置。用桥接网卡让 VM 拿到局域网地址。需要 USB 协调器时再做直通，在 HA 中验证设备可见。
4. **首次引导：** 打开 `http://homeassistant.local:8123`；名称打不开时从路由器查 IP，打开该 IP 的 8123 端口。看到创建账户或恢复备份页面，说明 Web 服务已起来。先注册所有者或恢复已有备份，再接一台灯或传感器。

> [!tip] 验收点
> 手机和电脑在同一局域网都能登录；界面能显示一个实体（例如 `light.living_room`），控制后能看到真实状态变化。默认不把端口直接转发到公网上。
<!-- group:03 -->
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
<!-- group:04 -->
## 迁移和国内网络：先保留一条能退回去的路

- **迁移：** 先记录当前安装方式、版本、USB 绑定、第三方依赖与备份范围；导出备份和恢复所需密钥。旧 Supervised 需要 Apps 时优先迁 HAOS；保留 Linux 宿主可用 HAOS VM 或 Container。恢复后查实体、自动化、USB 和外置数据库。旧实例先下线或隔离，避免两套自动化同时控制设备。
- **镜像：** 先用官方镜像和可验证来源。HAOS-CN 是社区发行方案，不等同于官方 HAOS；只有评估发布者、镜像完整性、更新来源、回到官方的操作后，再用隔离环境测试，不把它当默认路线。
- **换源：** 区分基础镜像仓库、HAOS Supervisor 管理的组件下载、系统更新和 HACS 的 GitHub 下载。一个「加速地址」解决不了全部问题。旧文改宿主配置、替换组件源和测得的速度均不当作现行通用步骤。
<!-- group:05 -->
## 先确认平台，再选命令

CLI 是终端里的命令入口。HAOS 的 `ha` 管 OS、Supervisor 和 Core；Container 平时用 Web 界面或 `docker compose`，不要因宿主缺 `ha` 就装一个同名工具。读取日志时对应正确层级：

| 想看什么 | HAOS | Linux Container |
| --- | --- | --- |
| 安装类型与版本 | 设置 → 关于；终端 `ha info` | 设置 → 关于；`docker compose images` |
| HA 本体日志 | `ha core logs` | `docker compose logs --tail 100 homeassistant` |
| 管理层/主机日志 | `ha supervisor logs` / `ha host logs` | 没有 Supervisor；按宿主和 Docker 的日志排查 |
| 改 YAML 后校验 | `ha core check` | `docker compose exec homeassistant python -m homeassistant --script check_config --config /config` |

2026.2 界面把 Add-ons 改称 Apps。当前文档已用 `ha apps`，旧笔记常写 `ha addons`；不要据此改写 API 路径或批量搜索替换脚本。先用设备上的 `ha --help` 和子命令的 `--help` 核对。不要把重启 Core、重启 HAOS 主机、关机当成同一个操作。[HAOS 常用任务](https://www.home-assistant.io/common-tasks/os/) · [Apps 改名说明](https://www.home-assistant.io/blog/2026/02/04/release-20262/#add-ons-are-now-called-apps)
<!-- group:06 -->
## 升级前先准备恢复，别把换回旧镜像当回滚

把备份想成把家中设备清单、自动化和设置打包；虚拟机快照像给整间机房拍照。两者互补，不要把同一块坏盘上的快照当离机备份。

1. **备份先行：** 打开「设置 → 系统 → 备份」，核对范围、做一次备份并复制到别处。加密备份的应急包另存，保留与该备份匹配的密钥。Container 的外置数据库、MQTT、Zigbee2MQTT 等独立服务，不假定已被 HA 备份收录；单独按一致性要求备份。
2. **更新：** HAOS 从界面选择更新，先读发布说明和前置条件，逐项做，不套用旧文固定升级顺序。Container 记录旧镜像版本、锁定计划版本，先核验 Compose，再 `docker compose pull homeassistant`、`docker compose up -d homeassistant`。
3. **验收和恢复：** 检查登录、一个实体状态、一条自动化、日志和外部依赖。数据库结构升级后，只换镜像可能启动不了。恢复方案是兼容版本加升级前数据，优先在隔离目标验证。保留新实例的备份，确认要覆盖的数据后再恢复。

[官方备份与恢复](https://www.home-assistant.io/common-tasks/general/backups/)
<!-- group:07 -->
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
<!-- group:08 -->
## HACS 不等于 Apps，安装也不等于授权成功

**HACS** 是第三方内容管理集成，常用来获取自定义集成和界面组件，不会在 Container 中补出 HAOS 的 Apps。安装 HACS 参照[官方安装页](https://www.hacs.xyz/docs/use/download/download/)的 HAOS 或 Container 标签：HAOS 用 Get HACS App 获取；Container 按官方步骤把它写到持久化配置。下载后按说明重启、在「设备与服务」添加 HACS，再完成 GitHub 验证。

- **重启后找不到 HACS：** 看正确的 `/config/custom_components/hacs/` 下是否有 `manifest.json`，检查多套一层目录以及 Core 日志。
- **能添加但无法完成：** 分别验证下载阶段和 GitHub 授权阶段；代理能拉下载包，不代表设备授权接口可用。不要把第三方免授权改版当官方版本。
- **容器镜像下载失败：** `registry-mirrors` 对应 Docker Hub，不会自动代理 `ghcr.io`。优先核对原仓库，备用镜像只有确定可信且能核对版本/摘要时才考虑。旧笔记中的镜像测速和版本示例不沿用。[Docker 镜像说明](https://docs.docker.com/docker-hub/image-library/mirror/)
<!-- group:09 -->
## MQTT、Node-RED 这类伴生服务应该放哪？

| 要做的事 | HAOS | Container |
| --- | --- | --- |
| 运行 MQTT broker（转发消息的服务） | 安装可信的 broker App，再接 HA 的 MQTT 集成 | 跑独立维护的 broker 容器，持久化数据，设置独立凭据，再接 MQTT 集成 |
| 用 Node-RED 做可视化流程 | 选兼容 App 或独立服务 | 使用项目自己的独立镜像与文档；显式配置访问 HA 的 URL 和认证 |
| 控制连接范围 | 按 App 所需权限开启，不把管理员令牌四处传 | 只暴露确实需要的端口，不开匿名 broker，不把 Docker socket 交给无关容器 |

HAOS App 镜像可能依赖 Supervisor 环境，不能保证拿相同镜像在普通 Docker 中直接跑。HA 容器用 host、伴生服务用 bridge 时，从伴生容器访问 HA 要用可达的宿主地址；容器内 `localhost` 指它自己。验证先从单条无副作用的测试消息开始。
<!-- group:10 -->
## 历史记录：手动换源

旧修订报告记录的是当时对多个下载层的排查和验证边界。保留原文用于追溯，不把其社区源、测试日期与系统改动并入常用教程；当前网络问题按「先确认失败的下载层，再选恢复动作」查阅运维速查。
<!-- group:11 -->
## 从一个传感器开始：骨架和配置表单

把集成当成翻译员：一边听懂设备 API，一边把它的温度交给 HA。**domain** 是翻译员的固定名字；**配置条目（config entry）** 是用户添加的一台设备或一个账号；**实体（entity）** 是 HA 里能看到的一个功能或读数。

| 放在测试实例的 `custom_components/my_monitor/` | 责任 |
| --- | --- |
| `manifest.json` | domain 与目录名一致；描述名称、版本、依赖及连接类型；启用 `config_flow` |
| `config_flow.py` | 展示表单、测试连接、给设备稳定 ID，避免重复添加 |
| `__init__.py` | 每条配置建立运行对象，转发到对应平台；卸载时清理连接和监听 |
| `coordinator.py`、`sensor.py` | 共享刷新结果；把结果变成显示在 HA 的传感器 |

先在独立实验实例里用一个固定温度或模拟 API 验证流程，再接真机。Core 仓库开发可按官方教程准备 Dev Container，和线上 HA 运行环境不要混用。

表单顺序：填地址 → 测试连接 → 得到设备稳定 ID → 拒绝重复 → 生成配置条目。连接失败给出可理解的表单错误。区分 `entry.data` 的连接信息与 `entry.options` 的可选行为；掉线先重试，凭据失效应引导重新认证。用官方教程的本地化方案验证表单文案，不把 Core 仓库的构建流程当成自定义目录的安装流程。[官方入门教程](https://contributors.home-assistant.io/core/integrations/create/) · [Config Flow](https://contributors.home-assistant.io/core/integrations/config-flow/) · [Manifest](https://contributors.home-assistant.io/core/integrations/manifest/)
<!-- group:12 -->
## 共享刷新、测试与分发

多个实体读同一台设备时，用 **DataUpdateCoordinator** 像值班员一样集中取数，而不是每个实体各请求一次。一次读回温湿度，实体属性只是从缓存取值；网络错误不伪造为 0。

### 动手实践（新手可跳过）

1. `async_setup_entry` 建好客户端和协调器，先 `await coordinator.async_config_entry_first_refresh()`，把协调器放入 `entry.runtime_data`，再等待 `async_forward_entry_setups` 加载平台。循环中不直接调用阻塞 I/O。
2. 传感器读取共享数据，使用稳定的 `unique_id` 与 `device_info` 关联设备；失败时区分网络暂时不可达与授权失效。卸载时检查平台、监听和连接是否被清理。
3. 用 pytest 在测试环境验证「表单成功和失败」「重复设备」「首刷失败重试」「刷新后实体状态」「卸载后无残留」。禁止对真实家居或真实账户运行单元测试。日志及错误样本去除令牌、地址和设备标识。
4. 最后做社区分发：仓库内用正确的目录结构与 `hacs.json`，检查 manifest 和版本，做 hassfest 与 HACS 校验，打一个明确版本，并在干净实例实测安装、升级和卸载。通过校验不代表自动获得收录。

[数据获取](https://contributors.home-assistant.io/core/integrations/fetching-data/) · [配置条目生命周期](https://contributors.home-assistant.io/core/integrations/config-entries/) · [HACS 发布要求](https://www.hacs.xyz/docs/publish/integration/)
<!-- group:13 -->
## 跨品牌系统先交付一条可靠的链路

把 HA 看成统一插线板：各品牌设备先接入 HA，再由规则或 AI 去按同一套开关。**先交付「一台灯可手动控制且离线可验证」**，然后再增加自动化、AI 和模板复制。不要把「镜像导入快」写成「所有设备五分钟接入」。

```text
设备 / 品牌账号 → 官方或经审查的社区集成 → HA 实体 → 自动化
                                             ↘ 受限 AI 工具（可选）
```

HAOS 适合交付预建环境和经审查的 App；已有 Linux 部署基础则用 Container 加独立 AI 服务，与 HA 分开升级和备份。交付模板只固定版本、非敏感默认值和空白实体映射；客户账号、设备绑定、授权与密钥留给每个实例首次配置。镜像、磁盘、网络准备与客户首次引导分别验收。
<!-- group:14 -->
## 先配品牌、再做自动化；别押注私有 onboarding 接口

1. 走浏览器首次引导（onboarding），逐品牌核对具体型号、区域、网关、官方集成，是否依赖云、是否需人工登录。旧矩阵里的米家、涂鸦、美的、格力、海尔、华为只是调研起点，不承诺所有设备可用。
2. 从一只灯或插座开始。在 UI 记录成功的实体 ID，确认 HA 操作是否到达真实设备，再做一条自动化：门打开 → 仅天黑时 → 开指定走廊灯。**触发器**是启动条件（门打开），**条件**是再判断一次（天黑），**动作**才控制设备。
3. 第二个房间重复同样流程时再做 Blueprint（带输入的可复用自动化模板），让操作者选门磁和灯；packages 则适合按场景把多个 YAML 配置放在一起管理。
4. 断网检查本地设备与云设备的差别，测试手动覆盖、断电恢复和状态回报。私有引导接口可能随版本变更，不作为教程承诺或生产依赖。

[自动化触发器](https://www.home-assistant.io/docs/automation/trigger/)
<!-- group:15 -->
## AI 只提议动作，执行权限留在服务端

用固定工具把自然语言变成受控请求。例如「客厅暗一点」→ 解析出唯一允许的灯 → 限幅亮度 → 调用 HA action → 查询状态复核。映射不唯一时追问；遇到超时不宣称执行成功。

| 环节 | 约束 |
| --- | --- |
| 输入与解析 | 模型只返回约定结构；固定动作、实体与参数范围，不接收任意 URL、脚本或自由文本命令 |
| 执行 | 先开放读状态或一盏测试灯，不暴露门锁、警报、加热等高影响设备；令牌和 API Key 只在服务端受控保存 |
| 验证与重试 | 把请求通过、HA 接受、设备状态更新分开；设备超时要提示不确定，不盲目重试 |
| 运维和复制 | 模型不可用时手动开关和普通自动化仍能用；版本、成本和延迟单独复测；每个部署独立生成凭据和权限 |

在测试环境中用 HA 的 `POST /api/services/<domain>/<service>` 调用动作；写 `/api/states/…` 只是改变 HA 中看到的状态，不等于真实设备被控制。FastAPI / DeepSeek 和旧章节延迟数据都是案例实现，不绑定为唯一方案。[官方 REST API](https://contributors.home-assistant.io/core/internals/rest-api/)

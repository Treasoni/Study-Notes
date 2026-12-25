---
title: "先确认平台，再选命令"
tags:
  - 智能家居/HomeAssistant
created: 2026-12-25
updated: 2026-12-25
type: study-note
---

# 先确认平台，再选命令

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

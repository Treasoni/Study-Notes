---
title: "CLI 高频检查与使用范围"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# CLI 高频检查与使用范围

CLI 是终端里的命令入口。HAOS 的 `ha` 管 OS、Supervisor 和 Core；Container 平时用 Web 界面或 `docker compose`，不要因宿主缺 `ha` 就装一个同名工具。读取日志时对应正确层级：

| 想看什么 | HAOS | Linux Container |
| --- | --- | --- |
| 安装类型与版本 | 设置 → 关于；终端 `ha info` | 设置 → 关于；`docker compose images` |
| HA 本体日志 | `ha core logs` | `docker compose logs --tail 100 homeassistant` |
| 管理层/主机日志 | `ha supervisor logs` / `ha host logs` | 没有 Supervisor；按宿主和 Docker 的日志排查 |
| 改 YAML 后校验 | `ha core check` | `docker compose exec homeassistant python -m homeassistant --script check_config --config /config` |

2026.2 界面把 Add-ons 改称 Apps。当前文档已用 `ha apps`，旧笔记常写 `ha addons`；不要据此改写 API 路径或批量搜索替换脚本。先用设备上的 `ha --help` 和子命令的 `--help` 核对。不要把重启 Core、重启 HAOS 主机、关机当成同一个操作。[HAOS 常用任务](https://www.home-assistant.io/common-tasks/os/) · [Container 配置检查](https://www.home-assistant.io/common-tasks/container/#configuration-check) · [Apps 改名说明](https://www.home-assistant.io/blog/2026/02/04/release-20262/#add-ons-are-now-called-apps)

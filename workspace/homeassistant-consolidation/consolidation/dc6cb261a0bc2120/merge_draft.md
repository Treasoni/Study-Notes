---
title: "选型：HAOS、Container 与历史路线"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# 选型：HAOS、Container 与历史路线

把 Home Assistant（HA）想成家里的中控室。**Core** 是中控程序，负责设备状态和自动化；**Supervisor** 是管理员，负责调度系统更新和 Apps；**HAOS** 把操作系统、管理员和中控程序装成一套。装进虚拟机（VM）相当于在现有服务器里给 HAOS 一台独立电脑，它仍是 HAOS。

| 你的情况 | 建议 | 要承担的维护 |
| --- | --- | --- |
| 新手、独占小主机，想用图形界面管理 | HAOS 裸机 | 主机硬件、备份和家中网络 |
| 有 Proxmox 等虚拟化平台，还想用 Apps | HAOS 虚拟机 | 虚拟网卡、磁盘、USB 直通 |
| 已有 Linux Docker 主机，愿意管理伴生服务 | Home Assistant Container | Linux、容器重建、配置和独立服务的数据 |

旧资料的「三种」把 HAOS 虚拟机、Container 与 Supervised 放在一起比较。现在只把 **HAOS 和 Container** 当作新装选择：Core（独立 Python 安装方式）和 Supervised 从 **2025.12** 起不再获官方支持。这里说的 Core 安装方式，不是指系统里的 Core 程序消失了。[安装方式说明](https://www.home-assistant.io/installation/how-home-assistant-runs/) · [2025.12 支持变更](https://www.home-assistant.io/blog/2025/12/03/release-202512/#core-and-supervised-installation-methods-and-32-bit-systems)

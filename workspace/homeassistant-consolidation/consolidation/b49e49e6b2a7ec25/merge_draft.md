---
title: "HAOS 安装与硬件准备"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# HAOS 安装与硬件准备

1. **找对镜像。** 从[官方安装入口](https://www.home-assistant.io/installation/)选设备类型；实体机、板卡和各虚拟化平台要用对应镜像。优先选稳定的存储和有线网。
2. **实体机：** 按平台文档确认引导要求；通用 x86-64 从 UEFI 启动，按文档处理 Secure Boot。安装前确认不会写错目标盘，刷写会覆盖盘中数据。
3. **虚拟机：** 下载对应平台的虚拟磁盘镜像，解压、导入、挂到 VM 并设为启动盘。用 Linux/KVM、VMware 或 NAS 自带平台时，不混用磁盘格式和硬件控制器设置。用桥接网卡让 VM 拿到局域网地址。需要 USB 协调器时再做直通，在 HA 中验证设备可见。
4. **首次引导：** 打开 `http://homeassistant.local:8123`；名称打不开时从路由器查 IP，打开该 IP 的 8123 端口。看到创建账户或恢复备份页面，说明 Web 服务已起来。先注册所有者或恢复已有备份，再接一台灯或传感器。

> [!tip] 验收点
> 手机和电脑在同一局域网都能登录；界面能显示一个实体（例如 `light.living_room`），控制后能看到真实状态变化。默认不把端口直接转发到公网上。

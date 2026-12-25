---
title: "备份、升级与恢复"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# 备份、升级与恢复

把备份想成把家中设备清单、自动化和设置打包；虚拟机快照像给整间机房拍照。两者互补，不要把同一块坏盘上的快照当离机备份。

1. **备份先行：** 打开「设置 → 系统 → 备份」，核对范围、做一次备份并复制到别处。加密备份的应急包另存，保留与该备份匹配的密钥。Container 的外置数据库、MQTT、Zigbee2MQTT 等独立服务，不假定已被 HA 备份收录；单独按一致性要求备份。
2. **更新：** HAOS 从界面选择更新，先读发布说明和前置条件，逐项做，不套用旧文固定升级顺序。Container 记录旧镜像版本、锁定计划版本，先核验 Compose，再 `docker compose pull homeassistant`、`docker compose up -d homeassistant`。
3. **验收和恢复：** 检查登录、一个实体状态、一条自动化、日志和外部依赖。数据库结构升级后，只换镜像可能启动不了。以 Container 还是旧版本时的备份为准：恢复到对应的兼容镜像，再恢复匹配的数据。内置数据库选包含数据库的备份；外置数据库用同一回退点的独立备份。优先在隔离目标验证。保留新实例的备份，确认要覆盖的数据后再恢复。

[官方备份与恢复](https://www.home-assistant.io/common-tasks/general/backups/)

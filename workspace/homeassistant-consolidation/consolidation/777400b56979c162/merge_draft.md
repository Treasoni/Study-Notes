---
title: "迁移与第三方镜像信任"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# 迁移与第三方镜像信任

- **迁移：** 先记录当前安装方式、版本、USB 绑定、第三方依赖与备份范围；导出备份和恢复所需密钥。旧 Supervised 需要 Apps 时优先迁 HAOS；保留 Linux 宿主可用 HAOS VM 或 Container。恢复后查实体、自动化、USB 和外置数据库。旧实例先下线或隔离，避免两套自动化同时控制设备。
- **镜像：** 先用官方镜像和可验证来源。HAOS-CN 是社区发行方案，不等同于官方 HAOS；只有评估发布者、镜像完整性、更新来源、回到官方的操作后，再用隔离环境测试，不把它当默认路线。
- **换源：** 区分基础镜像仓库、HAOS Supervisor 管理的组件下载、系统更新和 HACS 的 GitHub 下载。一个「加速地址」解决不了全部问题。旧文改宿主配置、替换组件源和测得的速度均不当作现行通用步骤。

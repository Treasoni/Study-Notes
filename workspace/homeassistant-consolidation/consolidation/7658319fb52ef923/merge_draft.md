---
title: "HAOS 上的 HACS 与伴生服务"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# HAOS 上的 HACS 与伴生服务

| 要做的事 | HAOS | Container |
| --- | --- | --- |
| 运行 MQTT broker（转发消息的服务） | 安装可信的 broker App，再接 HA 的 MQTT 集成 | 跑独立维护的 broker 容器，持久化数据，设置独立凭据，再接 MQTT 集成 |
| 用 Node-RED 做可视化流程 | 选兼容 App 或独立服务 | 使用项目自己的独立镜像与文档；显式配置访问 HA 的 URL 和认证 |
| 控制连接范围 | 按 App 所需权限开启，不把管理员令牌四处传 | 只暴露确实需要的端口，不开匿名 broker，不把 Docker socket 交给无关容器 |

HAOS App 镜像可能依赖 Supervisor 环境，不能保证拿相同镜像在普通 Docker 中直接跑。HA 容器用 host、伴生服务用 bridge 时，从伴生容器访问 HA 要用可达的宿主地址；容器内 `localhost` 指它自己。验证先从单条无副作用的测试消息开始。

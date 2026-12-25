---
title: "MQTT、Node-RED 这类伴生服务应该放哪？"
tags:
  - 智能家居/HomeAssistant
created: 2026-12-25
updated: 2026-12-25
type: study-note
---

# MQTT、Node-RED 这类伴生服务应该放哪？

MQTT broker 是一个消息中转站，HA 的 MQTT 集成是连接它的客户端，两者不是同一个东西。类似地，Node-RED 是可视化流程服务，需要显式连到 HA，不能只装 HACS 就得到它。

| 要做什么 | HAOS | Container |
| --- | --- | --- |
| 跑 broker 或 Node-RED | 选可信、兼容的 App；也可以用独立服务 | 用上游维护的独立容器，单独保存服务配置和数据 |
| 让双方连上 | 核对 App 文档给出的可达地址、端口和凭据 | host 网络的 HA 和 bridge 中的独立容器不要互填各自的 `localhost`；从发起方确认实际可达的服务地址 |
| 限制权限 | 按需授权，区分设备接入与管理员凭据 | broker 不开匿名，服务不乱暴露端口，不把 Docker socket 当解决通信问题的捷径 |

不要把依赖 Supervisor 的 App 镜像当作普通 Docker 镜像直接抄用。先只验证一条无副作用的消息或只读状态，确认日志和持久化，再接正式自动化。

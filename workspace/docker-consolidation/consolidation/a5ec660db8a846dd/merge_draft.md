---
title: "Docker 镜像拉取排错"
tags: [docker]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: docker-consolidation
---

# Docker 镜像拉取排错

先看**到底是谁连不上**。拉镜像失败通常发生在 Docker 引擎访问仓库时；给容器内的应用填代理，不会替引擎解决这个问题。

把仓库想成取货仓、代理想成出门经过的中转站。镜像站负责代存或代取镜像，代理则代你走一段网络；两者不是同一层。

| 现象 | 优先检查 |
| --- | --- |
| `lookup`、`no such host` 或 DNS 超时 | 从引擎所在环境核对报错中实际域名；Linux 可用 `getent hosts <域名>`，排除失效镜像域名或 DNS 上游故障。Docker Desktop 的引擎在虚拟化环境里，宿主机解析成功只是线索。 |
| 域名能解但连接超时 | 核对引擎所在网络的出站路由与代理。Linux Engine 看 daemon（Docker 后台进程）配置；Docker Desktop 走设置界面的代理配置，不照搬 Engine 的 daemon 代理字段。 |
| Docker Hub 慢 | `registry-mirrors` 对应 Docker Hub 的缓存镜像，不会给任意第三方仓库加速。另一类服务要求在镜像名里加服务商前缀，属于换仓库地址，权限、可信度和可用性要单独核对。 |
| HTTP 401/403 | 说明已收到服务器的 HTTP 响应，不等于拉取权限正常。核对登录目标、令牌作用域、仓库可见性及镜像名。 |
| 拉取正常、容器内程序访问外网失败 | 看容器自己的代理配置，并确认程序支持相应环境变量。不要把容器内的 `127.0.0.1` 当宿主机地址。 |

## 动手实践（可跳过）

记下原镜像全名、实际报错域名和失败时间。一次只调整一个变量，重试同一条 `docker pull`；保留原配置以便恢复。不要为了绕过超时关闭 TLS 校验，也不要复制旧教程的镜像源地址或访问令牌。

[Docker Hub 镜像](https://docs.docker.com/docker-hub/image-library/mirror/) · [Engine 代理](https://docs.docker.com/engine/daemon/proxy/) · [容器与构建的代理变量](https://docs.docker.com/engine/cli/proxy/)

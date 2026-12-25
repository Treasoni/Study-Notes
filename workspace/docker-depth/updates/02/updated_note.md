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

### 从报错中的域名往回查

同样是 Docker Hub 镜像，可能在仓库域名、认证域名或层文件下载域名失败。不要先记忆“必改哪组 DNS”；抄下**实际报错中的域名**，再在引擎所在 Linux 主机检查该域名，而不是在你的客户端电脑检查另一个域名。如果有 Desktop、远程 context 或代理，中间每一层的网络都可能不同。

### 识别两种看起来很像的“拉不下来”

- 报 `x509`：优先核对系统时间、域名与证书是否匹配，是否经过组织代理。仅在确认来源可信并按组织流程授权后配置 CA，不关闭证书校验。
- 报 `manifest unknown` 或 `no matching manifest`：前者优先核对镜像名和标签，后者核对仓库是否提供引擎平台对应的变体（如 arm64 对 amd64）。这是镜像内容兼容问题，换 DNS 往往无效。

记下原镜像全名、实际报错域名和失败时间。一次只调整一个变量，重试同一条 `docker pull`；保留原配置以便恢复。不要为了绕过超时关闭 TLS 校验，也不要复制旧教程的镜像源地址或访问令牌。

以下用 Docker Hub 仓库入口演示；其他镜像仓库换成实际域名：

```bash
getent ahosts registry-1.docker.io
curl -sS -o /dev/null -w '%{http_code}\n' --connect-timeout 5 https://registry-1.docker.io/v2/
docker pull hello-world
```

第一条只检查 Linux 的名称解析；第二条若收到了 401，说明这个探测请求至少得到 HTTP 响应，不代表镜像鉴权通过；第三条才验证完整拉取链路。若最小镜像能拉、目标镜像不能，重点对比仓库、标签、平台和访问权限，不继续叠加代理配置。要恢复旧设置，先记录改动是通过 Desktop 界面、Engine 配置，还是系统服务环境完成的。

[Docker Hub 镜像](https://docs.docker.com/docker-hub/image-library/mirror/) · [Engine 代理](https://docs.docker.com/engine/daemon/proxy/) · [容器与构建的代理变量](https://docs.docker.com/engine/cli/proxy/)

---
title: "Docker 网络与文件权限"
tags: [docker]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: docker-consolidation
---

# Docker 网络与文件权限

一个服务跑起来后，常见故障只有三类入口：**能不能连到服务、能不能看到文件、能不能操作文件**。按这个顺序查，别一开始就给容器提权。

把容器想成有独立门牌的房间；发布端口是在宿主机开一个对外入口。挂载像给房间接上储物柜；看到柜子不等于有钥匙。Linux 文件用 UID/GID（用户及用户组的数字编号）判定访问，显示名称相同不代表编号相同。

| 症状 | 检查点 |
| --- | --- |
| Web 容器连不上数据库 | 同一 Compose 默认网络用服务名和容器内端口，例如 `db:5432`；不写固定容器 IP。 |
| 浏览器打不开服务 | 核对宿主机发布端口、应用实际监听地址、防火墙及访问端点，数据库通常不需要发布给外部。 |
| 容器里读不到文件 | 需要现成宿主目录时用 bind mount（目录绑定）；需要 Docker 管理持久数据时用 named volume（命名卷）；临时数据才考虑 tmpfs（内存文件系统）。绑定到已有路径会遮住镜像原有内容。 |
| 能看到文件但 `Permission denied` | 比对容器进程的 UID/GID、宿主目录属主和模式；必要时查 SELinux 或用户命名空间。Compose 的 `user:` 不是所有镜像的通用修复；`PUID/PGID` 仅在镜像明确支持时生效。 |

## 动手实践（可跳过）

### 一张图看三个地址

```text
宿主机浏览器 -> 127.0.0.1:8080 -> 容器 web:80
同一项目的 worker ---------------> web:80
Linux 宿主机 ./html -------------> web:/usr/share/nginx/html（只读）
```

浏览器访问发布端口；同网的其他容器访问服务名和内部端口。这里的 `web` 是 Compose 服务名，不是宿主机名。即使重建后容器 IP 变化，仍通过服务名访问；应用要在连接失效后重新查询并重连。若两个服务不在同一网络，加宿主机端口映射不是默认修法，先确认它们是否应共享网络。

执行 `docker compose exec app id` 查看进程所用身份（若应用自行降权，另查实际应用进程），再在 Linux 宿主机对照目标目录的 `ls -ldn`。先把权限缩到必要目录，输入目录能只读就只读；不要用 `chmod 777` 或特权模式掩盖问题。

### 用长写法看清绑定方向

先在测试项目内创建 `html/index.html`。以下用 Compose 长写法，在宿主目录写错时不自动创建空目录：

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "127.0.0.1:8080:80"
    volumes:
      - type: bind
        source: ./html
        target: /usr/share/nginx/html
        read_only: true
        bind:
          create_host_path: false
```

打开本机 8080 应得到测试页面。页面还是错的，先查挂载源与目标（`docker inspect "$(docker compose ps -q web)" --format '{{json .Mounts}}'`），再看目标目录有没有文件。如果目录可见但打不开，检查进程对父目录是否有遍历权限、文件是否可读。要写入则另查挂载有没有设为只读；只读和 UID/GID 不匹配是两类问题。只给必要目录授予最小权限，不递归改掉整个共享盘的属主。[Compose 服务配置](https://docs.docker.com/reference/compose-file/services/)

[Compose 网络](https://docs.docker.com/compose/how-tos/networking/) · [Docker 目录绑定](https://docs.docker.com/engine/storage/bind-mounts/)

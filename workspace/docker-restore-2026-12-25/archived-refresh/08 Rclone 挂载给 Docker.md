---
title: "Rclone 挂载给 Docker"
tags: [docker]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: docker-consolidation
---

# Rclone 挂载给 Docker

Rclone 先把 WebDAV 目录呈现成宿主机目录，再由 Docker 把这个目录绑定进容器。像把一个网盘入口接到本地文件架、再把文件架交给应用；**先确认宿主机能读文件，才排查容器**。

## 分段检查

| 阶段 | 验收办法 |
| --- | --- |
| Rclone 远端定义完成 | `rclone lsf remote:` 能列出测试目录；失败先查 URL、认证、TLS 和服务端权限。 |
| 宿主机出现真实挂载 | 用 Linux 的 `findmnt -T /mnt/cloud` 确认目标对应实际挂载，并读取一份小文件。只看到空目录不代表挂载成功。 |
| 容器可见 | 将实际已挂载的宿主目录 bind 到容器；无写入需求用只读，核对容器实际进程能列目录和打开文件。 |
| 重启后仍可用 | 让挂载先于应用启动；若容器先绑定了空目录，先核实挂载再重建容器。只有确需传递启动后发生的子挂载时，才检查 Linux 的挂载传播配置。 |

## 动手实践：在 Linux 先挂后绑

在实际运行 Docker Engine 的 Linux 主机操作。假设 `rclone config` 中已用 OpenList 的 **WebDAV URL** 和只读测试账号创建 remote，名字是 `openlist`：

```bash
rclone lsf openlist:cloud-a --max-depth 1
mkdir -p "$HOME/mnt/cloud-a"
rclone mount openlist:cloud-a "$HOME/mnt/cloud-a" --read-only
```

第三条在前台保持运行，另开终端执行 `findmnt --mountpoint "$HOME/mnt/cloud-a"`，再读取一个小文件。用实际挂载点的绝对路径替换下例的源目录。示例只演示要添加给现有应用的配置片段：

```yaml
volumes:
  - type: bind
    source: /home/example/mnt/cloud-a
    target: /library
    read_only: true
    bind:
      create_host_path: false
```

容器看到空目录时，先确认远端本身是否为空，其次确认 Rclone 进程仍在和挂载点真正生效，最后才检查 FUSE 可访问主体、容器进程身份和挂载顺序。配置了路径存在检查也不代表路径已经挂载：Rclone 没启动时该目录仍可能存在。长期开机启动时让依赖容器等到**挂载检查与读取成功**，不是只等进程启动；撤销时先停消费者，再正常卸载。不要让应用把未挂载时的宿主目录误当写入位置。

## 进阶选项（可跳过）

FUSE 让用户态程序把远端显示为文件系统。使用 `--allow-other` 会增加可访问主体，应确认宿主机策略及目录权限，不当作默认开关。Rclone 的 VFS 缓存（让远程文件更像本地文件的临时缓冲）要按访问模式选，限制缓存空间；远端写入也要考虑网络中断。上面的流程适用于 Linux 宿主机，Docker Desktop 不照搬挂载传播做法。

[Rclone mount 文档](https://rclone.org/commands/rclone_mount/) · [Docker bind mounts](https://docs.docker.com/engine/storage/bind-mounts/)

---
title: "HACS 不等于 Apps，安装也不等于授权成功"
tags:
  - 智能家居/HomeAssistant
created: 2026-12-25
updated: 2026-12-25
type: study-note
---

# HACS 不等于 Apps，安装也不等于授权成功

**HACS** 用来管理社区集成和界面组件，不会给 Container 补出 HAOS 的 Apps。选择[HACS 官方安装说明](https://www.hacs.xyz/docs/use/download/download/)中与平台匹配的路线：HAOS 走相应 App 获取流程；Container 检查文件是否落在实际持久化的 `/config`。随后重启 Core、添加 HACS 集成并完成 GitHub 授权；先只安装一个有维护记录的条目作验证。

- **能下载但找不到 HACS：** 看 `/config/custom_components/hacs/` 里是否有 `manifest.json`，解压目录是否套多一层，Core 日志是否加载失败。
- **能添加但授权没完成：** 分开确认下载包和 GitHub 设备授权。能够下载并不表示能够授权，不把第三方免授权改版当官方步骤。
- **拉镜像失败：** 查报错指向的是 Docker Hub 还是 `ghcr.io`。只采用自己能核对来源和版本的镜像；旧镜像站清单、测速和历史版本记录不搬进教程。升级时先保留上述恢复材料。

[Docker 镜像说明](https://docs.docker.com/docker-hub/image-library/mirror/)

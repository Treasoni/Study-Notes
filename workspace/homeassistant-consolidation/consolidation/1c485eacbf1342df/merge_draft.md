---
title: "HACS、镜像与国内网络"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# HACS、镜像与国内网络

**HACS** 是第三方内容管理集成，常用来获取自定义集成和界面组件，不会在 Container 中补出 HAOS 的 Apps。安装 HACS 参照[官方安装页](https://www.hacs.xyz/docs/use/download/download/)的 HAOS 或 Container 标签：HAOS 用 Get HACS App 获取；Container 按官方步骤把它写到持久化配置。下载后按说明重启、在「设备与服务」添加 HACS，再完成 GitHub 验证。

- **重启后找不到 HACS：** 看正确的 `/config/custom_components/hacs/` 下是否有 `manifest.json`，检查多套一层目录以及 Core 日志。
- **能添加但无法完成：** 分别验证下载阶段和 GitHub 授权阶段；代理能拉下载包，不代表设备授权接口可用。不要把第三方免授权改版当官方版本。
- **容器镜像下载失败：** `registry-mirrors` 对应 Docker Hub，不会自动代理 `ghcr.io`。优先核对原仓库，备用镜像只有确定可信且能核对版本/摘要时才考虑。旧笔记中的镜像测速和版本示例不沿用。[Docker 镜像说明](https://docs.docker.com/docker-hub/image-library/mirror/)

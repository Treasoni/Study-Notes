---
title: "Docker 自托管案例"
tags: [docker]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: docker-consolidation
---

# Docker 自托管案例

这三件事都用到 Docker，却不该套用同一份配置：**GHCR 是放镜像的仓库，Misskey 是多服务应用，Suwayomi 是漫画书架服务**。先选目标，再看各自需要备份什么。

## 推送镜像到 GHCR

GHCR 是 GitHub 的容器镜像仓库；GitHub 的 Raw 链接是普通文件内容，不是镜像地址。用 Raw 链接引用配置快照时，固定到具体提交比指向会变的分支更便于复现。

- 在 GitHub Actions 内使用 `GITHUB_TOKEN` 时检查工作流的 `packages: write`，以及运行仓库是否有权写目标包（已有包尤其要核对关联或 Actions 访问设置）。
- 本地登录与 Actions 令牌是两套场景。用正确的仓库命名空间和官方文档规定的认证方式；不要把令牌写进仓库、命令历史或 Compose 文件。
- [GitHub Container registry 文档](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)

### 推送失败时的三项对照

1. **登录到了哪里**：命令目标是 `ghcr.io`，镜像写成 `ghcr.io/<所有者>/<镜像名>:<版本>`。本机如果用个人访问令牌，按 GitHub 当前文档启用所需的包权限（推送通常需要 classic PAT 的 `write:packages`），通过标准输入交给登录命令，不写进 YAML。
2. **工作流调用了什么权限**：普通测试流程保持只读；负责推送的 job 才配置 `packages: write`。如果它同时需要检出代码，再加 `contents: read`。先核对运行是否真的走了有写权限的触发场景。
3. **目标包是否授权给该仓库**：已有包可能由另一个仓库发布。登录成功、但推送失败时，检查包的 Actions 访问设置与组织策略，不要先换成权限更大的令牌。推送成功后，用实际拉取端身份验证能否访问该包。

## 部署和维护 Misskey

Misskey 是可联邦互通的社交服务。按所选版本拿其配套的 Compose 与应用模板，不混用不同提交的配置；区分 Web 应用、数据库、缓存和进站代理。部署前确定对外域名；升级前备份数据库、配置和媒体数据，并用同版本的文档核对迁移路径。[Misskey Docker Compose 指南](https://misskey-hub.net/en/docs/for-admin/install/guides/docker/)

### Misskey 首装与升级要记录的三块配置

- Compose 文件管**有哪些服务**和它们之间的依赖；Misskey 应用配置管对外 URL、数据库和缓存连接；环境文件提供模板所需变量。名称以选定版本的模板为准，不从另一版单独抄一块。
- 启动后分别看应用、数据库、缓存的状态；先验证站点和 HTTPS，再检查注册与媒体写入。应用能打开、媒体保存失败时，优先定位媒体存储目标或权限。
- 升级前记录源代码版本、配置和数据库备份，确认恢复路径与停机窗口。数据库或媒体目录迁移后不要只换回旧容器。系统还在正常运行但要试新版本时，用隔离测试环境和脱敏备份，而不是让两套实例同时写生产数据。

## 部署漫画书架 Suwayomi

像搬家时先认清书放在哪：固定 Web 入口和持久化目录，再验证重建容器后书架、配置仍在。历史笔记记录了容器目录、端口和扩展管理；实际值以正在使用的镜像为准，不从旧教程安装来路不明的扩展。优先用自己有权访问的资料做测试。

### Suwayomi 迁移验收

上游 Docker 示例中 Web UI 使用容器 4567，应用数据放在 `/home/suwayomi/.local/share/Tachidesk`。请先核对你所用镜像，再把宿主目录持久化到对应位置。若下载目录单独挂载，备份时它与应用目录都要纳入。先在仅可信网络访问界面，用一个有权访问的条目测试，重建容器后确认条目和配置不丢。若界面是空的，先查源目录是否被换成了错误的空目录，再排查扩展。

[Suwayomi 上游 Docker 文档](https://github.com/Suwayomi/Suwayomi-Server-docker)

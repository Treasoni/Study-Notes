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

## 部署和维护 Misskey

Misskey 是可联邦互通的社交服务。按所选版本拿其配套的 Compose 与应用模板，不混用不同提交的配置；区分 Web 应用、数据库、缓存和进站代理。部署前确定对外域名；升级前备份数据库、配置和媒体数据，并用同版本的文档核对迁移路径。[Misskey Docker Compose 指南](https://misskey-hub.net/en/docs/for-admin/install/guides/docker/)

## 部署漫画书架 Suwayomi

像搬家时先认清书放在哪：固定 Web 入口和持久化目录，再验证重建容器后书架、配置仍在。历史笔记记录了容器目录、端口和扩展管理；实际值以正在使用的镜像为准，不从旧教程安装来路不明的扩展。优先用自己有权访问的资料做测试。

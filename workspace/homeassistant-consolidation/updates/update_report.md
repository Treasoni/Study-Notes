# 内容核验与融合更新

核验日期：2026-12-25。只核对影响部署、更新和学习顺序的要点，不以本次资料推断用户当前运行版本。

| 核对项 | 旧资料边界 / 新版处理 | 依据 |
| --- | --- | --- |
| 安装选型 | 旧部分导读仍把 Supervised 当第三个备选；精简版只推荐 HAOS 与 Container，区分 Core 程序和旧安装同名 | [2025.12 发布说明](https://www.home-assistant.io/blog/2025/12/03/release-202512/) |
| Apps 与 HACS | 旧资料多写加载项/Addon，把新版叫 Apps；区分 HACS 自定义内容与 Supervisor 管理的软件。HACS 按实际安装方式下载，不首推改版 | [2026.2 改名](https://www.home-assistant.io/blog/2026/02/04/release-20262/#add-ons-are-now-called-apps) · [HACS 下载](https://www.hacs.xyz/docs/use/download/download/) |
| 镜像与换源 | Docker Hub 镜像不代理 GHCR；已有镜像测速、社区地址、脚本留作历史 | [Docker Hub 镜像文档](https://docs.docker.com/docker-hub/image-library/mirror/) |
| CLI 与回退 | 补 Container 配置检查来源，分离 HAOS 命令；镜像回退和恢复相配套，外置数据库保留同一回退点的备份 | [Container 运维](https://www.home-assistant.io/common-tasks/container/) · [备份与恢复](https://www.home-assistant.io/common-tasks/general/backups/) |
| 集成与 AI | 核对首次刷新、配置条目生命周期及 action API；设备状态写入不等于实际控制 | [数据获取](https://contributors.home-assistant.io/core/integrations/fetching-data/) · [配置条目](https://contributors.home-assistant.io/core/integrations/config-entries/) · [REST API](https://contributors.home-assistant.io/core/internals/rest-api/) |

- 草稿：updates/1a3787051c2bdf51/updated_note.md
- 草稿：updates/b130f2730172b35c/updated_note.md

两份补订均有独立工作区基线、差异、静态检查；P3 已审稿未修改，交付采用补订版。
未实测：硬件/品牌适配、HAOS-CN、镜像吞吐、具体 CLI 环境、恢复耗时及 AI 模型指标。没有使用真实设备、账号或凭据。旧文的特殊场景和历史修订按来源保留，不作为新版默认做法。

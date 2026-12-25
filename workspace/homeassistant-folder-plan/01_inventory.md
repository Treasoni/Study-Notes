# Home Assistant 目录盘点

共 64 份 Markdown 和 1 份附件；含子目录、不包含库内其他笔记。

现有目录页和四篇主笔记均已在原位；其余 59 份 Markdown 与暂停的收尾清单逐份比对，内容未变化。以下为本轮按现状生成的清单，不沿用上一轮的统计时间。

| 目录 | Markdown |
| --- | ---: |
| ai-smart-home-system | 11 |
| docker-ha | 12 |
| ha-command | 9 |
| ha-integration | 10 |
| haos-deploy | 12 |
| 三种部署方式对比与选型 | 8 |
| 根目录 | 2 |

同名但不同路径：`docker-ha/` 与 `haos-deploy/` 各有 `update_plan.md`、`update_report.md`，不能按文件名匹配。重复一级标题：无。

附件：`haos-deploy/assets/08_故障排查手册与长期运维/file-20260807000941023.png`。如归档原排障章，应先核对运维主稿的图片嵌入和路径。

| ID | 目录内路径 | 标题 | 字节 | 修改时间 | YAML / 标题数 |
| --- | --- | --- | ---: | --- | --- |
| H01 | `Home Assistant MOC.md` | Home Assistant MOC | 1290 | 2026-12-25T17:11:24 | yes / 5 |
| H02 | `Home Assistant 三种部署方式对比与选型.md` | Home Assistant 01 部署选型与首次安装 | 6322 | 2026-12-25T17:09:34 | yes / 8 |
| H03 | `ai-smart-home-system/01_系统架构与部署选型.md` | 第一章 系统架构与部署选型：为什么是 HAOS 为主 + Container 为辅 | 13469 | 2026-08-06T11:18:01 | yes / 8 |
| H04 | `ai-smart-home-system/02_国内镜像链与Docker基础设施.md` | 第二章 镜像与交付：HAOS 镜像 / 国内分发 | 14880 | 2026-08-06T11:18:01 | yes / 9 |
| H05 | `ai-smart-home-system/03_一键部署install脚本与docker编排.md` | 第三章 一键交付：预建镜像 / 盒子 / Add-on | 29364 | 2026-08-06T11:18:01 | yes / 21 |
| H06 | `ai-smart-home-system/04_无头onboarding自动化.md` | 第四章 首次启动：HAOS 引导 / onboarding / Add-on 安装 | 16628 | 2026-08-06T11:18:01 | yes / 8 |
| H07 | `ai-smart-home-system/05_跨品牌接入矩阵.md` | 第五章 跨品牌接入矩阵 | 17319 | 2026-08-09T16:45:23 | yes / 22 |
| H08 | `ai-smart-home-system/06_AI智能体FastAPI与DeepSeek.md` | 第六章 AI 智能体：FastAPI + DeepSeek Function Calling | 14765 | 2026-08-06T11:18:01 | yes / 8 |
| H09 | `ai-smart-home-system/07_场景模板与自动化.md` | 第七章 场景模板与自动化：packages 与 Blueprint | 14945 | 2026-08-06T11:18:01 | yes / 9 |
| H10 | `ai-smart-home-system/08_产品化复制与时效性风险.md` | 第八章 产品化复制与时效性风险 | 18590 | 2026-08-06T11:18:01 | yes / 6 |
| H11 | `ai-smart-home-system/HAOS交付流程图.md` | HAOS 交付流程图：预建镜像 → 开机引导 → Add-on 装 Agent → 配品牌 | 3637 | 2026-08-06T11:18:01 | yes / 5 |
| H12 | `ai-smart-home-system/基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统.md` | Home Assistant 04 跨品牌自动化与 AI 实践 | 4587 | 2026-12-25T17:09:35 | yes / 6 |
| H13 | `ai-smart-home-system/系统架构图.md` | 系统架构图：跨品牌 AI 智能家居一键部署系统 | 3602 | 2026-08-06T11:18:01 | yes / 5 |
| H14 | `docker-ha/01_为什么是Docker版_部署架构与能力边界.md` | 第一章：为什么是 Docker 版 —— 部署架构与能力边界 | 6074 | 2026-08-09T16:45:23 | yes / 7 |
| H15 | `docker-ha/02_快速起跑_docker-run部署与config目录结构.md` | 第二章：快速起跑 —— docker run 部署与 config 目录结构 | 9374 | 2026-08-09T16:45:23 | yes / 8 |
| H16 | `docker-ha/03_工程化部署_docker-compose完整配置与三大关键决策.md` | 第三章：工程化部署 —— docker-compose 完整配置与三大关键决策 | 9939 | 2026-08-09T16:45:23 | yes / 10 |
| H17 | `docker-ha/04_HACS安装_Docker三种路径与国内加速.md` | 第四章：HACS 安装 —— Docker 三种路径与国内加速 | 8517 | 2026-08-09T16:45:23 | yes / 10 |
| H18 | `docker-ha/05_HACS首次配置与常用仓库实战.md` | 第五章：HACS 首次配置与常用仓库实战 | 7154 | 2026-08-09T16:45:23 | yes / 7 |
| H19 | `docker-ha/06_国内稳定运行_版本锁定与镜像加速策略.md` | 第六章：国内稳定运行 —— 版本锁定与镜像加速策略 | 5013 | 2026-08-09T16:45:23 | yes / 5 |
| H20 | `docker-ha/07_更新回滚与备份_运维三件套.md` | 第七章：更新、回滚与备份 —— 运维三件套 | 13516 | 2026-08-09T16:45:23 | yes / 9 |
| H21 | `docker-ha/08_Docker部署addon_把DockerHub变成你的AddonStore.md` | 第八章：Docker 部署 addon —— 把 Docker Hub 变成你的 Addon Store | 13418 | 2026-08-09T16:45:23 | yes / 10 |
| H22 | `docker-ha/09_addon通信网络架构与权限避坑.md` | 第九章：addon 与 HA 通信、网络架构与权限避坑 | 10129 | 2026-08-09T16:45:23 | yes / 7 |
| H23 | `docker-ha/Docker 部署 Home Assistant 完全指南.md` | Docker 部署 Home Assistant 完全指南：HACS、国内稳定运行与 Addon 实战 | 2910 | 2026-08-09T16:45:23 | yes / 5 |
| H24 | `docker-ha/update_plan.md` | 更新计划：04_HACS安装_Docker三种路径与国内加速.md | 2079 | 2026-08-09T16:45:23 | no / 7 |
| H25 | `docker-ha/update_report.md` | 更新报告：04_HACS安装_Docker三种路径与国内加速.md | 2061 | 2026-08-09T16:45:23 | no / 4 |
| H26 | `ha-command/01_认识 ha 命令.md` | 第一章：认识 ha 命令 | 8066 | 2026-08-09T16:45:23 | yes / 9 |
| H27 | `ha-command/02_核心命令组实战.md` | 第二章：核心命令组实战 —— core / supervisor / addons | 8137 | 2026-08-09T16:45:23 | yes / 15 |
| H28 | `ha-command/03_系统级命令组.md` | 第三章：系统级命令组 —— host / os / network / hardware | 7104 | 2026-08-09T16:45:23 | yes / 16 |
| H29 | `ha-command/04_诊断命令组.md` | 第四章：诊断命令组 —— info / jobs / resolution | 5978 | 2026-08-09T16:45:23 | yes / 8 |
| H30 | `ha-command/05_备份与恢复.md` | 第五章：备份与恢复 —— backups | 6734 | 2026-08-09T16:45:23 | yes / 12 |
| H31 | `ha-command/06_升级与运维流程.md` | 第六章：升级与运维流程 | 6549 | 2026-08-09T16:45:23 | yes / 8 |
| H32 | `ha-command/07_常见坑与排障.md` | 第七章：常见坑与排障 | 7091 | 2026-08-09T16:45:23 | yes / 14 |
| H33 | `ha-command/08_完整速查表.md` | 第八章：完整速查表（cheat-sheet） | 9863 | 2026-08-09T16:45:23 | yes / 16 |
| H34 | `ha-command/Home Assistant ha 命令使用.md` | Home Assistant 02 日常运维与排障速查 | 7180 | 2026-12-25T17:09:35 | yes / 8 |
| H35 | `ha-integration/01_认识HomeAssistant自定义集成.md` | 第 1 章：认识 Home Assistant 自定义集成 | 5959 | 2026-08-09T16:45:23 | yes / 7 |
| H36 | `ha-integration/02_开发环境搭建.md` | 第 2 章：开发环境搭建 | 9520 | 2026-08-09T16:45:23 | yes / 6 |
| H37 | `ha-integration/03_集成骨架与manifest.md` | 第 3 章：集成骨架与 manifest.json | 12992 | 2026-08-09T16:45:23 | yes / 8 |
| H38 | `ha-integration/04_ConfigFlow配置流程.md` | 第 4 章：Config Flow 配置流程 | 19719 | 2026-08-09T16:45:23 | yes / 11 |
| H39 | `ha-integration/05_Entity平台与Sensor实体.md` | 第 5 章：Entity 平台与 Sensor 实体 | 15121 | 2026-08-09T16:45:23 | yes / 7 |
| H40 | `ha-integration/06_DataUpdateCoordinator数据轮询.md` | 第 6 章：DataUpdateCoordinator 数据轮询 | 21900 | 2026-08-09T16:45:23 | yes / 9 |
| H41 | `ha-integration/07_测试与调试.md` | 第 7 章：测试与调试 | 13649 | 2026-08-09T16:45:23 | yes / 9 |
| H42 | `ha-integration/08_HACS分发.md` | 第 8 章：HACS 分发 | 6484 | 2026-08-09T16:45:23 | yes / 10 |
| H43 | `ha-integration/09_常见坑与最佳实践.md` | 第 9 章：常见坑与最佳实践 | 9508 | 2026-08-09T16:45:23 | yes / 5 |
| H44 | `ha-integration/HA集成开发指南.md` | Home Assistant 03 自定义集成开发 | 4199 | 2026-12-25T17:09:35 | yes / 6 |
| H45 | `haos-deploy/01_绪论.md` | 第一章：绪论——为什么需要「国内源 + 稳定运行」 | 8370 | 2026-08-09T16:45:23 | yes / 6 |
| H46 | `haos-deploy/02_部署前置准备.md` | 第二章：部署前置准备——存储、固件、镜像与工具链 | 7359 | 2026-08-09T16:45:23 | yes / 9 |
| H47 | `haos-deploy/03_官方原版HAOS安装实战.md` | 第三章：官方原版 HAOS 安装实战（实体机 + 虚拟机全平台） | 17213 | 2026-08-09T16:45:23 | yes / 7 |
| H48 | `haos-deploy/04_手动配置国内源.md` | 第四章：HAOS 国内换源（Docker / Supervisor / OTA 三层全解） | 28554 | 2026-08-09T16:45:23 | yes / 10 |
| H49 | `haos-deploy/05_HAOS-CN极速版.md` | 第五章：HAOS-CN 极速版——一键国内化替代方案 | 10128 | 2026-08-09T16:45:23 | yes / 7 |
| H50 | `haos-deploy/06_双路线对比与选型建议.md` | 第六章：双路线对比与选型建议 | 4114 | 2026-08-09T16:45:23 | yes / 5 |
| H51 | `haos-deploy/07_稳定运行保障.md` | 第七章 稳定运行保障——存储、备份与升级 | 7942 | 2026-08-09T16:45:23 | yes / 16 |
| H52 | `haos-deploy/08_故障排查手册与长期运维.md` | 第八章 故障排查手册与长期运维 | 9775 | 2026-08-09T16:45:23 | yes / 17 |
| H53 | `haos-deploy/09_HACS安装与国内源.md` | 第九章：HACS 安装与国内源——第三方集成商店与 GitHub 源加速 | 11397 | 2026-08-09T16:45:23 | yes / 11 |
| H54 | `haos-deploy/update_plan.md` | Update Plan — 04_手动配置国内源.md | 2000 | 2026-08-09T16:45:23 | no / 4 |
| H55 | `haos-deploy/update_report.md` | Update Report — 04_手动配置国内源.md | 2184 | 2026-08-09T16:45:23 | no / 5 |
| H56 | `haos-deploy/部署 HAOS 详细教程.md` | 部署 HAOS 详细教程：国内源 + 稳定运行 | 3946 | 2026-08-09T16:45:23 | yes / 4 |
| H57 | `三种部署方式对比与选型/01_三种部署方式全景.md` | 第一章：三种部署方式全景 | 4292 | 2026-08-06T11:18:01 | yes / 6 |
| H58 | `三种部署方式对比与选型/02_核心对比表.md` | 第二章：核心对比表 | 6318 | 2026-08-06T11:18:01 | yes / 6 |
| H59 | `三种部署方式对比与选型/03_HAOS虚拟机详解.md` | 第三章：HAOS 虚拟机详解 | 14509 | 2026-08-06T11:18:01 | yes / 15 |
| H60 | `三种部署方式对比与选型/04_DockerContainer详解.md` | 第四章：Docker Container 详解 | 10600 | 2026-08-09T16:45:23 | yes / 25 |
| H61 | `三种部署方式对比与选型/05_HASupervised详解.md` | 第五章：HA Supervised 详解（含弃用现状） | 10791 | 2026-08-06T11:18:01 | yes / 13 |
| H62 | `三种部署方式对比与选型/06_选型决策树与建议.md` | 第六章：选型决策树与建议 | 11034 | 2026-08-06T11:18:01 | yes / 12 |
| H63 | `三种部署方式对比与选型/07_迁移路径与操作.md` | 第七章：迁移路径与操作 | 7702 | 2026-08-06T11:18:01 | yes / 12 |
| H64 | `三种部署方式对比与选型/08_部署实操附录.md` | 第八章（附录）：部署实操步骤 | 11929 | 2026-08-06T11:18:01 | yes / 16 |

# 旧笔记盘点

共 64 份 Markdown（含修订历史与目录），1 份非 Markdown。

- 重复 H1：无。更新记录按目录区分。
- 附件：haos-deploy/assets/08_故障排查手册与长期运维/file-20260807000941023.png；原件不变，图片留在原排障手册。
- 风险：章节与汇总篇可能重复；平台生命周期、第三方镜像和安装命令需核验；图示不可当作实测数据。

| ID | 相对路径 | 标题 | 大小 | 修改时间 | 标题数 / YAML |
| --- | --- | --- | --- | --- | --- |
| H01 | Home Assistant MOC.md | Home Assistant MOC | 1734 | 2026-08-09T16:45:23 | 5 / yes |
| H02 | Home Assistant 三种部署方式对比与选型.md | Home Assistant 三种部署方式对比与选型 | 2905 | 2026-08-06T11:18:01 | 6 / yes |
| H03 | ai-smart-home-system/01_系统架构与部署选型.md | 第一章 系统架构与部署选型：为什么是 HAOS 为主 + Container 为辅 | 13469 | 2026-08-06T11:18:01 | 8 / yes |
| H04 | ai-smart-home-system/02_国内镜像链与Docker基础设施.md | 第二章 镜像与交付：HAOS 镜像 / 国内分发 | 14880 | 2026-08-06T11:18:01 | 14 / yes |
| H05 | ai-smart-home-system/03_一键部署install脚本与docker编排.md | 第三章 一键交付：预建镜像 / 盒子 / Add-on | 29364 | 2026-08-06T11:18:01 | 44 / yes |
| H06 | ai-smart-home-system/04_无头onboarding自动化.md | 第四章 首次启动：HAOS 引导 / onboarding / Add-on 安装 | 16628 | 2026-08-06T11:18:01 | 13 / yes |
| H07 | ai-smart-home-system/05_跨品牌接入矩阵.md | 第五章 跨品牌接入矩阵 | 17319 | 2026-08-09T16:45:23 | 31 / yes |
| H08 | ai-smart-home-system/06_AI智能体FastAPI与DeepSeek.md | 第六章 AI 智能体：FastAPI + DeepSeek Function Calling | 14765 | 2026-08-06T11:18:01 | 11 / yes |
| H09 | ai-smart-home-system/07_场景模板与自动化.md | 第七章 场景模板与自动化：packages 与 Blueprint | 14945 | 2026-08-06T11:18:01 | 15 / yes |
| H10 | ai-smart-home-system/08_产品化复制与时效性风险.md | 第八章 产品化复制与时效性风险 | 18590 | 2026-08-06T11:18:01 | 20 / yes |
| H11 | ai-smart-home-system/HAOS交付流程图.md | HAOS 交付流程图：预建镜像 → 开机引导 → Add-on 装 Agent → 配品牌 | 3637 | 2026-08-06T11:18:01 | 5 / yes |
| H12 | ai-smart-home-system/基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统.md | 基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统（实战构建指南） | 4728 | 2026-08-06T11:18:01 | 6 / yes |
| H13 | ai-smart-home-system/系统架构图.md | 系统架构图：跨品牌 AI 智能家居一键部署系统 | 3602 | 2026-08-06T11:18:01 | 5 / yes |
| H14 | docker-ha/01_为什么是Docker版_部署架构与能力边界.md | 第一章：为什么是 Docker 版 —— 部署架构与能力边界 | 6074 | 2026-08-09T16:45:23 | 7 / yes |
| H15 | docker-ha/02_快速起跑_docker-run部署与config目录结构.md | 第二章：快速起跑 —— docker run 部署与 config 目录结构 | 9374 | 2026-08-09T16:45:23 | 12 / yes |
| H16 | docker-ha/03_工程化部署_docker-compose完整配置与三大关键决策.md | 第三章：工程化部署 —— docker-compose 完整配置与三大关键决策 | 9939 | 2026-08-09T16:45:23 | 12 / yes |
| H17 | docker-ha/04_HACS安装_Docker三种路径与国内加速.md | 第四章：HACS 安装 —— Docker 三种路径与国内加速 | 8517 | 2026-08-09T16:45:23 | 21 / yes |
| H18 | docker-ha/05_HACS首次配置与常用仓库实战.md | 第五章：HACS 首次配置与常用仓库实战 | 7154 | 2026-08-09T16:45:23 | 7 / yes |
| H19 | docker-ha/06_国内稳定运行_版本锁定与镜像加速策略.md | 第六章：国内稳定运行 —— 版本锁定与镜像加速策略 | 5013 | 2026-08-09T16:45:23 | 7 / yes |
| H20 | docker-ha/07_更新回滚与备份_运维三件套.md | 第七章：更新、回滚与备份 —— 运维三件套 | 13516 | 2026-08-09T16:45:23 | 26 / yes |
| H21 | docker-ha/08_Docker部署addon_把DockerHub变成你的AddonStore.md | 第八章：Docker 部署 addon —— 把 Docker Hub 变成你的 Addon Store | 13418 | 2026-08-09T16:45:23 | 17 / yes |
| H22 | docker-ha/09_addon通信网络架构与权限避坑.md | 第九章：addon 与 HA 通信、网络架构与权限避坑 | 10129 | 2026-08-09T16:45:23 | 12 / yes |
| H23 | docker-ha/Docker 部署 Home Assistant 完全指南.md | Docker 部署 Home Assistant 完全指南：HACS、国内稳定运行与 Addon 实战 | 2910 | 2026-08-09T16:45:23 | 5 / yes |
| H24 | docker-ha/update_plan.md | 更新计划：04_HACS安装_Docker三种路径与国内加速.md | 2079 | 2026-08-09T16:45:23 | 7 / no |
| H25 | docker-ha/update_report.md | 更新报告：04_HACS安装_Docker三种路径与国内加速.md | 2061 | 2026-08-09T16:45:23 | 4 / no |
| H26 | ha-command/01_认识 ha 命令.md | 第一章：认识 ha 命令 | 8066 | 2026-08-09T16:45:23 | 11 / yes |
| H27 | ha-command/02_核心命令组实战.md | 第二章：核心命令组实战 —— core / supervisor / addons | 8137 | 2026-08-09T16:45:23 | 43 / yes |
| H28 | ha-command/03_系统级命令组.md | 第三章：系统级命令组 —— host / os / network / hardware | 7104 | 2026-08-09T16:45:23 | 33 / yes |
| H29 | ha-command/04_诊断命令组.md | 第四章：诊断命令组 —— info / jobs / resolution | 5978 | 2026-08-09T16:45:23 | 21 / yes |
| H30 | ha-command/05_备份与恢复.md | 第五章：备份与恢复 —— backups | 6734 | 2026-08-09T16:45:23 | 31 / yes |
| H31 | ha-command/06_升级与运维流程.md | 第六章：升级与运维流程 | 6549 | 2026-08-09T16:45:23 | 22 / yes |
| H32 | ha-command/07_常见坑与排障.md | 第七章：常见坑与排障 | 7091 | 2026-08-09T16:45:23 | 30 / yes |
| H33 | ha-command/08_完整速查表.md | 第八章：完整速查表（cheat-sheet） | 9863 | 2026-08-09T16:45:23 | 16 / yes |
| H34 | ha-command/Home Assistant ha 命令使用.md | Home Assistant 中 ha 命令的使用 | 2712 | 2026-08-09T16:45:23 | 4 / yes |
| H35 | ha-integration/01_认识HomeAssistant自定义集成.md | 第 1 章：认识 Home Assistant 自定义集成 | 5959 | 2026-08-09T16:45:23 | 7 / yes |
| H36 | ha-integration/02_开发环境搭建.md | 第 2 章：开发环境搭建 | 9520 | 2026-08-09T16:45:23 | 10 / yes |
| H37 | ha-integration/03_集成骨架与manifest.md | 第 3 章：集成骨架与 manifest.json | 12992 | 2026-08-09T16:45:23 | 10 / yes |
| H38 | ha-integration/04_ConfigFlow配置流程.md | 第 4 章：Config Flow 配置流程 | 19719 | 2026-08-09T16:45:23 | 11 / yes |
| H39 | ha-integration/05_Entity平台与Sensor实体.md | 第 5 章：Entity 平台与 Sensor 实体 | 15121 | 2026-08-09T16:45:23 | 10 / yes |
| H40 | ha-integration/06_DataUpdateCoordinator数据轮询.md | 第 6 章：DataUpdateCoordinator 数据轮询 | 21900 | 2026-08-09T16:45:23 | 20 / yes |
| H41 | ha-integration/07_测试与调试.md | 第 7 章：测试与调试 | 13649 | 2026-08-09T16:45:23 | 15 / yes |
| H42 | ha-integration/08_HACS分发.md | 第 8 章：HACS 分发 | 6484 | 2026-08-09T16:45:23 | 10 / yes |
| H43 | ha-integration/09_常见坑与最佳实践.md | 第 9 章：常见坑与最佳实践 | 9508 | 2026-08-09T16:45:23 | 5 / yes |
| H44 | ha-integration/HA集成开发指南.md | 从零开发 Home Assistant 自定义集成（custom integration） | 2325 | 2026-08-09T16:45:23 | 3 / yes |
| H45 | haos-deploy/01_绪论.md | 第一章：绪论——为什么需要「国内源 + 稳定运行」 | 8370 | 2026-08-09T16:45:23 | 6 / yes |
| H46 | haos-deploy/02_部署前置准备.md | 第二章：部署前置准备——存储、固件、镜像与工具链 | 7359 | 2026-08-09T16:45:23 | 11 / yes |
| H47 | haos-deploy/03_官方原版HAOS安装实战.md | 第三章：官方原版 HAOS 安装实战（实体机 + 虚拟机全平台） | 17213 | 2026-08-09T16:45:23 | 7 / yes |
| H48 | haos-deploy/04_手动配置国内源.md | 第四章：HAOS 国内换源（Docker / Supervisor / OTA 三层全解） | 28554 | 2026-08-09T16:45:23 | 25 / yes |
| H49 | haos-deploy/05_HAOS-CN极速版.md | 第五章：HAOS-CN 极速版——一键国内化替代方案 | 10128 | 2026-08-09T16:45:23 | 7 / yes |
| H50 | haos-deploy/06_双路线对比与选型建议.md | 第六章：双路线对比与选型建议 | 4114 | 2026-08-09T16:45:23 | 5 / yes |
| H51 | haos-deploy/07_稳定运行保障.md | 第七章 稳定运行保障——存储、备份与升级 | 7942 | 2026-08-09T16:45:23 | 19 / yes |
| H52 | haos-deploy/08_故障排查手册与长期运维.md | 第八章 故障排查手册与长期运维 | 9775 | 2026-08-09T16:45:23 | 23 / yes |
| H53 | haos-deploy/09_HACS安装与国内源.md | 第九章：HACS 安装与国内源——第三方集成商店与 GitHub 源加速 | 11397 | 2026-08-09T16:45:23 | 16 / yes |
| H54 | haos-deploy/update_plan.md | Update Plan — 04_手动配置国内源.md | 2000 | 2026-08-09T16:45:23 | 4 / no |
| H55 | haos-deploy/update_report.md | Update Report — 04_手动配置国内源.md | 2184 | 2026-08-09T16:45:23 | 5 / no |
| H56 | haos-deploy/部署 HAOS 详细教程.md | 部署 HAOS 详细教程：国内源 + 稳定运行 | 3946 | 2026-08-09T16:45:23 | 4 / yes |
| H57 | 三种部署方式对比与选型/01_三种部署方式全景.md | 第一章：三种部署方式全景 | 4292 | 2026-08-06T11:18:01 | 6 / yes |
| H58 | 三种部署方式对比与选型/02_核心对比表.md | 第二章：核心对比表 | 6318 | 2026-08-06T11:18:01 | 6 / yes |
| H59 | 三种部署方式对比与选型/03_HAOS虚拟机详解.md | 第三章：HAOS 虚拟机详解 | 14509 | 2026-08-06T11:18:01 | 19 / yes |
| H60 | 三种部署方式对比与选型/04_DockerContainer详解.md | 第四章：Docker Container 详解 | 10600 | 2026-08-09T16:45:23 | 26 / yes |
| H61 | 三种部署方式对比与选型/05_HASupervised详解.md | 第五章：HA Supervised 详解（含弃用现状） | 10791 | 2026-08-06T11:18:01 | 20 / yes |
| H62 | 三种部署方式对比与选型/06_选型决策树与建议.md | 第六章：选型决策树与建议 | 11034 | 2026-08-06T11:18:01 | 12 / yes |
| H63 | 三种部署方式对比与选型/07_迁移路径与操作.md | 第七章：迁移路径与操作 | 7702 | 2026-08-06T11:18:01 | 13 / yes |
| H64 | 三种部署方式对比与选型/08_部署实操附录.md | 第八章（附录）：部署实操步骤 | 11929 | 2026-08-06T11:18:01 | 27 / yes |

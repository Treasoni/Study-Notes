# Home Assistant 文件夹合并计划

**目标：64 篇 Markdown 收拢为 4 篇主笔记 + 1 篇目录。** 这不是强制压缩比例：若独立案例或旧锚点无法无损承接，先保留该篇，再据实调整数量。1 张排障截图不计入笔记篇数，原地保留。

目前已有四篇精简版原位主笔记。问题在于旧章节全部还在，且四篇主笔记仍以「深入查原文」补足关键细节。例如部署篇末尾链接旧决策树和两份专题目录，运维篇仍链接完整速查和带截图的故障案例。应先把关键步骤做成可独立使用的章节，再处理旧稿，不能只改索引或一键归档。

| 保持原路径的主笔记 | 吸收内容 | 待处理旧稿 |
| --- | --- | ---: |
| [[homeassistant/Home Assistant 三种部署方式对比与选型.md\|部署选型与首次安装]] | 选型总览、HAOS 实体机/虚拟机、Docker Compose、首次登录验证和迁移；保留 USB、挂载等关键差异。旧 Supervised 安装和社区换源仅留历史背景。 | 18 |
| [[homeassistant/ha-command/Home Assistant ha 命令使用.md\|日常运维与排障速查]] | 把 CLI 命令、备份还原、升级、HACS、镜像及 HAOS/Container 排障放在一起；按症状和平台区分，保留故障截图及上下文。含 4 份不进入正文的历史更新记录。 | 22 |
| [[homeassistant/ha-integration/HA集成开发指南.md\|自定义集成开发]] | 用同一个最小传感器例子串起 manifest、配置流、实体、数据刷新、测试和 HACS 分发。 | 9 |
| [[homeassistant/ai-smart-home-system/基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统.md\|跨品牌自动化与 AI 实践]] | 折叠重复架构与交付图；保留接入矩阵、代表性场景和 AI 权限/验收边界。历史脚本与私有 onboarding 方案仅归档查阅。 | 10 |
| [[homeassistant/Home Assistant MOC.md\|Home Assistant MOC]] | 四个入口保持清晰；保留客户项目、Inbox，不扩展到客户目录；仅在旧专题有替代入口后撤掉旧目录链接。 | — |

## 推进顺序

1. **先试部署选型小组。** 在工作区对照原部署主篇和「三种部署方式全景」「核心对比表」「选型决策树与建议」这三篇，融合成一张对比表和一条选型路径，核对三篇的独有场景、适用范围和旧锚点。这一批只试做草稿，不动原件。
2. **补齐安装与排障。** HAOS 和 Docker 安装实操仍能各自顺读；CLI 按部署方式查，故障截图和恢复步骤能直接从运维篇找到。然后整理开发与跨品牌实践，并在工作区预览目录。
3. **按批次预览并验收。** 下表的 16 组是编辑/核对单元，不是 16 篇交付稿。一个主篇需要多组合并时，分轮处理，每轮以实际主稿为基线，不重复把同一主稿放进多个正式整理组。四份 `update_plan.md` / `update_report.md` 仅作历史留档，不填入教程；若其旧链接无法合理接续，则先保留。
4. **另行授权后写回。** 先请用户授权全库范围内的引用检查；仅检查与本目录变更有关的引用。正式预览列出主稿和 MOC 差异、链接/标题/块映射、附件检查、库外归档位置及未解决项。用户明确同意覆盖、修链与归档后才执行。不永久删除；保留可恢复的原件和回执，校验主篇、链接、图片及实际篇数。

## 逐组去向

候选原文位置、行号、重合和独有内容见 [[workspace/homeassistant-folder-plan/consolidation/groups.md|分组证据]]。逐篇标记表示建议，未授权写回。版本差异、社区支持与旧命令只标复核，不得当作现行通用操作。

### 01 · 选型总览、对比表和决策（8e7b7845a3d6677d）

去向：**部署选型与首次安装**。试做组；补上用户画像和选择理由，不把不同版本并为一条部署命令。

- H02 · 原位保留主笔记 · [[homeassistant/Home Assistant 三种部署方式对比与选型.md]]
- H57 · 融合后归档候选 · [[homeassistant/三种部署方式对比与选型/01_三种部署方式全景.md]]
- H58 · 融合后归档候选 · [[homeassistant/三种部署方式对比与选型/02_核心对比表.md]]
- H62 · 融合后归档候选 · [[homeassistant/三种部署方式对比与选型/06_选型决策树与建议.md]]

### 02 · HAOS 硬件、实体机和 VM 安装（b49e49e6b2a7ec25）

去向：**部署选型与首次安装**。保留存储、引导、网络与 USB 验证的不同前提。

- H45 · 融合后归档候选 · [[homeassistant/haos-deploy/01_绪论.md]]
- H46 · 融合后归档候选 · [[homeassistant/haos-deploy/02_部署前置准备.md]]
- H47 · 融合后归档候选 · [[homeassistant/haos-deploy/03_官方原版HAOS安装实战.md]]
- H59 · 融合后归档候选 · [[homeassistant/三种部署方式对比与选型/03_HAOS虚拟机详解.md]]
- H56 · 融合后归档候选 · [[homeassistant/haos-deploy/部署 HAOS 详细教程.md]]

### 03 · Linux Container 部署（69cc591ad4c6dfbb）

去向：**部署选型与首次安装**。用 Compose 做可重复部署，保留配置持久化和设备映射的用法。

- H14 · 融合后归档候选 · [[homeassistant/docker-ha/01_为什么是Docker版_部署架构与能力边界.md]]
- H15 · 融合后归档候选 · [[homeassistant/docker-ha/02_快速起跑_docker-run部署与config目录结构.md]]
- H16 · 融合后归档候选 · [[homeassistant/docker-ha/03_工程化部署_docker-compose完整配置与三大关键决策.md]]
- H60 · 融合后归档候选 · [[homeassistant/三种部署方式对比与选型/04_DockerContainer详解.md]]
- H64 · 融合后归档候选 · [[homeassistant/三种部署方式对比与选型/08_部署实操附录.md]]

### 04 · 迁移与镜像来源（777400b56979c162）

去向：**部署选型与首次安装**。合并迁移检查点；第三方镜像和旧版条件显式标注。

- H48 · 融合后归档候选 · [[homeassistant/haos-deploy/04_手动配置国内源.md]]
- H49 · 融合后归档候选 · [[homeassistant/haos-deploy/05_HAOS-CN极速版.md]]
- H50 · 融合后归档候选 · [[homeassistant/haos-deploy/06_双路线对比与选型建议.md]]
- H61 · 融合后归档候选 · [[homeassistant/三种部署方式对比与选型/05_HASupervised详解.md]]
- H63 · 融合后归档候选 · [[homeassistant/三种部署方式对比与选型/07_迁移路径与操作.md]]

### 05 · CLI 高频与诊断命令（c12f6143dc3ce99f）

去向：**日常运维与排障速查**。保留平台限制和独有参数，高频命令集中为表。

- H26 · 融合后归档候选 · [[homeassistant/ha-command/01_认识 ha 命令.md]]
- H27 · 融合后归档候选 · [[homeassistant/ha-command/02_核心命令组实战.md]]
- H28 · 融合后归档候选 · [[homeassistant/ha-command/03_系统级命令组.md]]
- H33 · 融合后归档候选 · [[homeassistant/ha-command/08_完整速查表.md]]
- H34 · 原位保留主笔记 · [[homeassistant/ha-command/Home Assistant ha 命令使用.md]]

### 06 · 备份、升级、回滚和恢复（b130f2730172b35c）

去向：**日常运维与排障速查**。说明恢复验证与备份密钥；区分镜像回退和数据还原。

- H20 · 融合后归档候选 · [[homeassistant/docker-ha/07_更新回滚与备份_运维三件套.md]]
- H30 · 融合后归档候选 · [[homeassistant/ha-command/05_备份与恢复.md]]
- H31 · 融合后归档候选 · [[homeassistant/ha-command/06_升级与运维流程.md]]
- H51 · 融合后归档候选 · [[homeassistant/haos-deploy/07_稳定运行保障.md]]

### 07 · 按症状排障（fa3046b79ae7062e）

去向：**日常运维与排障速查**。保留原图与有效案例，核对图片在主笔记中的可达性。

- H29 · 融合后归档候选 · [[homeassistant/ha-command/04_诊断命令组.md]]
- H32 · 融合后归档候选 · [[homeassistant/ha-command/07_常见坑与排障.md]]
- H52 · 融合后归档候选 · [[homeassistant/haos-deploy/08_故障排查手册与长期运维.md]]

### 08 · HACS、镜像和版本锁定（1c485eacbf1342df）

去向：**日常运维与排障速查**。保留安装/授权失败的区分；过时地址和历史维护记录不进入正文。

- H17 · 融合后归档候选 · [[homeassistant/docker-ha/04_HACS安装_Docker三种路径与国内加速.md]]
- H18 · 融合后归档候选 · [[homeassistant/docker-ha/05_HACS首次配置与常用仓库实战.md]]
- H19 · 融合后归档候选 · [[homeassistant/docker-ha/06_国内稳定运行_版本锁定与镜像加速策略.md]]
- H24 · 历史归档候选 · [[homeassistant/docker-ha/update_plan.md]]
- H25 · 历史归档候选 · [[homeassistant/docker-ha/update_report.md]]

### 09 · HAOS 上的 HACS 与外部伴生服务（7658319fb52ef923）

去向：**日常运维与排障速查**。保留 HAOS Apps、HACS、独立容器区别及部署前提；Docker 目录中的安装入口另指部署主篇。

- H21 · 融合后归档候选 · [[homeassistant/docker-ha/08_Docker部署addon_把DockerHub变成你的AddonStore.md]]
- H22 · 融合后归档候选 · [[homeassistant/docker-ha/09_addon通信网络架构与权限避坑.md]]
- H23 · 融合后归档候选 · [[homeassistant/docker-ha/Docker 部署 Home Assistant 完全指南.md]]
- H53 · 融合后归档候选 · [[homeassistant/haos-deploy/09_HACS安装与国内源.md]]
- H54 · 历史归档候选 · [[homeassistant/haos-deploy/update_plan.md]]

### 10 · HAOS 换源修订报告（5a2964fed4055e34）

去向：**历史归档**。不并进正文，不把无关正文作为旧链接替代品。

- H55 · 历史归档候选 · [[homeassistant/haos-deploy/update_report.md]]

### 11 · 开发环境、骨架与配置流（37564583fcd3a3b0）

去向：**自定义集成开发**。保留最小示例、错误与配置重试条件。

- H35 · 融合后归档候选 · [[homeassistant/ha-integration/01_认识HomeAssistant自定义集成.md]]
- H36 · 融合后归档候选 · [[homeassistant/ha-integration/02_开发环境搭建.md]]
- H37 · 融合后归档候选 · [[homeassistant/ha-integration/03_集成骨架与manifest.md]]
- H38 · 融合后归档候选 · [[homeassistant/ha-integration/04_ConfigFlow配置流程.md]]
- H44 · 原位保留主笔记 · [[homeassistant/ha-integration/HA集成开发指南.md]]

### 12 · 实体、刷新、测试和分发（14656f78097ae61c）

去向：**自定义集成开发**。保留刷新节奏、错误处理和测试关键点，避免重复教材。

- H39 · 融合后归档候选 · [[homeassistant/ha-integration/05_Entity平台与Sensor实体.md]]
- H40 · 融合后归档候选 · [[homeassistant/ha-integration/06_DataUpdateCoordinator数据轮询.md]]
- H41 · 融合后归档候选 · [[homeassistant/ha-integration/07_测试与调试.md]]
- H42 · 融合后归档候选 · [[homeassistant/ha-integration/08_HACS分发.md]]
- H43 · 融合后归档候选 · [[homeassistant/ha-integration/09_常见坑与最佳实践.md]]

### 13 · 交付、架构和图（1878cf8fc0f41277）

去向：**跨品牌自动化与 AI 实践**。用一张图保留分层关系；原平台和网络约束仍可区分。

- H03 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/01_系统架构与部署选型.md]]
- H04 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/02_国内镜像链与Docker基础设施.md]]
- H05 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/03_一键部署install脚本与docker编排.md]]
- H11 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/HAOS交付流程图.md]]
- H13 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/系统架构图.md]]

### 14 · 设备接入、引导和自动化（e4918d54717fbda4）

去向：**跨品牌自动化与 AI 实践**。保留接入方式限制和场景 YAML；原厂交付条件和普通上手步骤分开。

- H06 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/04_无头onboarding自动化.md]]
- H07 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/05_跨品牌接入矩阵.md]]
- H09 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/07_场景模板与自动化.md]]
- H12 · 原位保留主笔记 · [[homeassistant/ai-smart-home-system/基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统.md]]

### 15 · AI 行为边界和持续维护（7cd291005da1700c）

去向：**跨品牌自动化与 AI 实践**。保留可执行权限、异常退回和验收条件；未实测点不转述为保证。

- H08 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/06_AI智能体FastAPI与DeepSeek.md]]
- H10 · 融合后归档候选 · [[homeassistant/ai-smart-home-system/08_产品化复制与时效性风险.md]]

### 16 · 原目录页（d162e43cba1b4062）

去向：**Home Assistant MOC**。原位保留、最后调整，只保留已确认的有效导航。

- H01 · 原位保留目录 · [[homeassistant/Home Assistant MOC.md]]

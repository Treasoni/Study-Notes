# Home Assistant 精简分组与交付计划

64 篇原文全部覆盖。15 组是每组最多五篇的审阅单元，不是交付笔记数量。最终做 4 篇可读成稿 + 1 张工作区索引，原件和附件一律留在原位。分组证据含相对位置、行号、重合和独有片段，见 [候选分组](consolidation/groups.md)。

## 分组和逐篇处置

### dc6cb261a0bc2120：选型：HAOS、Container 与历史路线 → 01 部署

并入支持状态、对比与决策；旧索引保留历史入口。

- H01 留档/索引：homeassistant/Home Assistant MOC.md
- H02 提炼合并：homeassistant/Home Assistant 三种部署方式对比与选型.md
- H57 提炼合并：homeassistant/三种部署方式对比与选型/01_三种部署方式全景.md
- H58 提炼合并：homeassistant/三种部署方式对比与选型/02_核心对比表.md
- H62 提炼合并：homeassistant/三种部署方式对比与选型/06_选型决策树与建议.md

工具提示：版本或参数差异待核实：2.5%、3.3%；含否定或限制条件，核对是否存在冲突

### b49e49e6b2a7ec25：HAOS 安装与硬件准备 → 01 部署

用同一流程讲实体机和 VM；写盘、网络与 USB 区分。

- H45 提炼合并：homeassistant/haos-deploy/01_绪论.md
- H46 提炼合并：homeassistant/haos-deploy/02_部署前置准备.md
- H47 提炼合并：homeassistant/haos-deploy/03_官方原版HAOS安装实战.md
- H59 提炼合并：homeassistant/三种部署方式对比与选型/03_HAOS虚拟机详解.md
- H56 提炼合并：homeassistant/haos-deploy/部署 HAOS 详细教程.md

工具提示：含否定或限制条件，核对是否存在冲突

### 69cc591ad4c6dfbb：Linux Container 最小部署 → 01 部署

合并能力边界、run 与 Compose；交付单一最小验证流程。

- H14 提炼合并：homeassistant/docker-ha/01_为什么是Docker版_部署架构与能力边界.md
- H15 提炼合并：homeassistant/docker-ha/02_快速起跑_docker-run部署与config目录结构.md
- H16 提炼合并：homeassistant/docker-ha/03_工程化部署_docker-compose完整配置与三大关键决策.md
- H60 提炼合并：homeassistant/三种部署方式对比与选型/04_DockerContainer详解.md
- H64 提炼合并：homeassistant/三种部署方式对比与选型/08_部署实操附录.md

工具提示：版本或参数差异待核实：1ms、3 分钟、v1；含否定或限制条件，核对是否存在冲突

### 777400b56979c162：迁移与第三方镜像信任 → 01 部署

保留迁移和 HAOS-CN 的条件与选择，不保留旧 Supervised 安装步骤。

- H48 提炼合并：homeassistant/haos-deploy/04_手动配置国内源.md
- H49 提炼合并：homeassistant/haos-deploy/05_HAOS-CN极速版.md
- H50 提炼合并：homeassistant/haos-deploy/06_双路线对比与选型建议.md
- H61 提炼合并：homeassistant/三种部署方式对比与选型/05_HASupervised详解.md
- H63 提炼合并：homeassistant/三种部署方式对比与选型/07_迁移路径与操作.md

工具提示：版本或参数差异待核实：0.5%、0.95%、1.5 分钟、10 秒、120 秒、1ms、2.5%、3.3%、30 秒、500ms、50ms、V2；含否定或限制条件，核对是否存在冲突

### 1a3787051c2bdf51：CLI 高频检查与使用范围 → 02 运维

提炼只读和低扰动操作，命令路径与 CLI 版本分开核对。

- H26 提炼合并：homeassistant/ha-command/01_认识 ha 命令.md
- H27 提炼合并：homeassistant/ha-command/02_核心命令组实战.md
- H28 提炼合并：homeassistant/ha-command/03_系统级命令组.md
- H33 提炼合并：homeassistant/ha-command/08_完整速查表.md
- H34 提炼合并：homeassistant/ha-command/Home Assistant ha 命令使用.md

工具提示：版本或参数差异待核实：80%、v4；含否定或限制条件，核对是否存在冲突

### b130f2730172b35c：备份、升级与恢复 → 02 运维

合并 HAOS 和 Docker 两条运维流程；旧版本降级不能代替恢复。

- H20 提炼合并：homeassistant/docker-ha/07_更新回滚与备份_运维三件套.md
- H30 提炼合并：homeassistant/ha-command/05_备份与恢复.md
- H31 提炼合并：homeassistant/ha-command/06_升级与运维流程.md
- H51 提炼合并：homeassistant/haos-deploy/07_稳定运行保障.md

工具提示：版本或参数差异待核实：10 分钟、90%、v2、v4；含否定或限制条件，核对是否存在冲突

### fa3046b79ae7062e：按症状排障 → 02 运维

合并诊断、旧故障经验与排查顺序；附件留原地。

- H29 提炼合并：homeassistant/ha-command/04_诊断命令组.md
- H32 提炼合并：homeassistant/ha-command/07_常见坑与排障.md
- H52 提炼合并：homeassistant/haos-deploy/08_故障排查手册与长期运维.md

工具提示：版本或参数差异待核实：2 分钟、90%、v4、v6；含否定或限制条件，核对是否存在冲突

### 1c485eacbf1342df：HACS、镜像与国内网络 → 02 运维

合并重复安装说明；历史测速、镜像、修订日志仅追溯。

- H17 提炼合并：homeassistant/docker-ha/04_HACS安装_Docker三种路径与国内加速.md
- H18 提炼合并：homeassistant/docker-ha/05_HACS首次配置与常用仓库实战.md
- H19 提炼合并：homeassistant/docker-ha/06_国内稳定运行_版本锁定与镜像加速策略.md
- H24 留档/索引：homeassistant/docker-ha/update_plan.md
- H25 留档/索引：homeassistant/docker-ha/update_report.md

工具提示：版本或参数差异待核实：15 分钟、1ms、5 分钟；含否定或限制条件，核对是否存在冲突

### 7658319fb52ef923：HAOS 上的 HACS 与伴生服务 → 02 运维

区分 HACS、HAOS Apps 与独立容器；先认证后连通。

- H21 提炼合并：homeassistant/docker-ha/08_Docker部署addon_把DockerHub变成你的AddonStore.md
- H22 提炼合并：homeassistant/docker-ha/09_addon通信网络架构与权限避坑.md
- H23 提炼合并：homeassistant/docker-ha/Docker 部署 Home Assistant 完全指南.md
- H53 提炼合并：homeassistant/haos-deploy/09_HACS安装与国内源.md
- H54 留档/索引：homeassistant/haos-deploy/update_plan.md

工具提示：版本或参数差异待核实：10 分钟、1ms、3 分钟、30 分钟、30 秒、40%、5 秒、60 秒、70%、99%、v1.27.1.3、v1.33.0.3；含否定或限制条件，核对是否存在冲突

### 5a2964fed4055e34：历史换源修订记录 → 02 运维

独立历史保留，主稿只引用变更风险，不搬运。

- H55 留档/索引：homeassistant/haos-deploy/update_report.md

工具提示：无额外高风险标记；仍需人工回看。

### bcf5f5d7607ef857：集成骨架与表单 → 03 开发

用一条配置条目串起清单、开发环境和错误反馈。

- H35 提炼合并：homeassistant/ha-integration/01_认识HomeAssistant自定义集成.md
- H36 提炼合并：homeassistant/ha-integration/02_开发环境搭建.md
- H37 提炼合并：homeassistant/ha-integration/03_集成骨架与manifest.md
- H38 提炼合并：homeassistant/ha-integration/04_ConfigFlow配置流程.md
- H44 提炼合并：homeassistant/ha-integration/HA集成开发指南.md

工具提示：含否定或限制条件，核对是否存在冲突

### 14656f78097ae61c：数据刷新、实体、测试和分发 → 03 开发

合并协调器、实体、用例和发布质检。

- H39 提炼合并：homeassistant/ha-integration/05_Entity平台与Sensor实体.md
- H40 提炼合并：homeassistant/ha-integration/06_DataUpdateCoordinator数据轮询.md
- H41 提炼合并：homeassistant/ha-integration/07_测试与调试.md
- H42 提炼合并：homeassistant/ha-integration/08_HACS分发.md
- H43 提炼合并：homeassistant/ha-integration/09_常见坑与最佳实践.md

工具提示：版本或参数差异待核实：10 秒、100%、30 秒、60 秒、v0.1.0；含否定或限制条件，核对是否存在冲突

### 1878cf8fc0f41277：交付与架构 → 04 项目

把项目索引、架构图、交付流程合成可复用的路径，保留硬件与版本前提。

- H03 提炼合并：homeassistant/ai-smart-home-system/01_系统架构与部署选型.md
- H04 提炼合并：homeassistant/ai-smart-home-system/02_国内镜像链与Docker基础设施.md
- H05 提炼合并：homeassistant/ai-smart-home-system/03_一键部署install脚本与docker编排.md
- H11 提炼合并：homeassistant/ai-smart-home-system/HAOS交付流程图.md
- H13 提炼合并：homeassistant/ai-smart-home-system/系统架构图.md

工具提示：版本或参数差异待核实：10 分钟、1ms、300 秒、5 分钟、5 秒、600 秒、v1、v2、v7；含否定或限制条件，核对是否存在冲突

### 4e2ff6711bfea6e8：接入、引导与场景 → 04 项目

先人工引导，再接设备与无 AI 自动化；历史版本样例仅供定位。

- H06 提炼合并：homeassistant/ai-smart-home-system/04_无头onboarding自动化.md
- H07 提炼合并：homeassistant/ai-smart-home-system/05_跨品牌接入矩阵.md
- H09 提炼合并：homeassistant/ai-smart-home-system/07_场景模板与自动化.md
- H12 提炼合并：homeassistant/ai-smart-home-system/基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统.md

工具提示：版本或参数差异待核实：5 分钟、V1、V2、V3、V4、v0.4.7、v0.4.8、v4；含否定或限制条件，核对是否存在冲突

### 7cd291005da1700c：AI 行为边界和持续维护 → 04 项目

保留实体映射与工具限制、版本锁定和复制时的密钥隔离。

- H08 提炼合并：homeassistant/ai-smart-home-system/06_AI智能体FastAPI与DeepSeek.md
- H10 提炼合并：homeassistant/ai-smart-home-system/08_产品化复制与时效性风险.md

工具提示：版本或参数差异待核实：5 分钟、V3、V4、v0.4.8、v4；含否定或限制条件，核对是否存在冲突

## 核验与发布边界

- P4 核对 Core/Supervised 生命周期、Apps/HACS、Docker 网络与备份、开发接口和自动化契约；机型适配、镜像速度、第三方设备和 AI 模型不做实测。
- 首批从选型组开始，后续按上表顺序。长脚本、服务级权限、历史目录和附件仅按需回查。
- 工作区交付，不更新原 MOC、不移动原件；如需正式发布和归档，需先明确目标与授权。

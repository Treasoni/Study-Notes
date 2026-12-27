## 学习笔记大纲：《Codecov 是什么、有什么用、什么时候用》

> 笔记类型：概念笔记（含最小实战配置示例）
> 预计总篇幅：2000–3000 字（正文约 2600 字）
> 章节数：4

### 第一章：Codecov 是干嘛的——给覆盖率报告安一个展示台
- **篇幅**：约 550 字
- **覆盖要点**：一句话定位（覆盖率报告与跟踪服务）；在工具链里的位置（测试工具生成报告 → CI 上传 → Codecov 解析展示 → PR 评论 / 状态检查 / 看板）；不是什么（不跑测试、不跑 CI、不直接让 CI 失败、语言无关靠导入报告、不存源码）；覆盖率基础概念（hit / partial / miss，行覆盖率）；生活化类比与「所以……」
- **素材引用**：S1, S2, S10, S14, S15, S19
- **代码示例**：无

### 第二章：Codecov 有什么用——四个看得见的价值
- **篇幅**：约 750 字
- **覆盖要点**：PR 评论与 `35% <72%> (+4%)` 读法；状态检查（`codecov/project` 与 `codecov/patch`、`target`、`threshold`、`informational`、Team 只有 patch）；覆盖率历史与趋势看板（只显示上传过报告的 commit、6 个月窗口）；多语言 / 多报告合并与 Flags / Components；README 徽章；覆盖率口径（partial 按 miss、行覆盖率）；名词扫盲表
- **素材引用**：S1, S3, S4, S5, S10, S11, S20, S21, S22
- **代码示例**：无

### 第三章：怎么把 Codecov 接进项目——最小流程与可照抄的配置（新手可跳过）
- **篇幅**：约 650 字
- **覆盖要点**：前置条件（GitHub App / Team Bot、upload token、会生成覆盖率报告的 CI）；token 规则（私有仓库全部要；公开仓库保护分支默认要；fork PR 无 token 的条件）；用 pytest-cov 生成 `coverage.xml` 并上传的最小 GitHub Actions workflow；`codecov.yml` 放在仓库根、独立于 CI YAML、最小 project / patch 配置、校验命令；不上 Codecov 的本地 / CI 替代看覆盖率方式（term / html / markdown-append）
- **素材引用**：S1, S4, S6, S7, S8, S9, S14, S15
- **代码示例**：有

### 第四章：什么时候用、什么时候不用——场景清单、成本与常见坑
- **篇幅**：约 650 字
- **覆盖要点**：值得用的场景（团队 PR 门禁、开源项目、历史趋势与多语言汇总、私有仓库小团队）；不必用 / 慎用（个人练手、只在本地看、覆盖率不等于测试质量、预算限制、要更完整质量平台）；官方套餐与价格（Developer / Team / Pro / Enterprise，Team 只有 patch，价格以官网为准）；自托管定位；替代品对照（本地报告、Coveralls、SonarQube Cloud）；常见误解与坑（不跑测试、不 fail build、line vs patch、token、`codecov.yml` 放错、上传频率、Team 计划限制）
- **素材引用**：S10, S11, S12, S13, S14, S16, S17, S18
- **代码示例**：无

## 学习路径说明

### 前置要求
- 会用 Git，知道 PR（Pull Request）是什么。
- 对「测试」「覆盖率」有直觉理解即可；不需要会写 CI，第三章示例可跳过。

### 学完能做什么
- 用一两句话向同事说明 Codecov 是干什么的，以及它和本地覆盖率工具、CI 的分工。
- 读懂 PR 上的 Codecov 评论与 `codecov/project`、`codecov/patch` 状态检查。
- 判断自己的项目什么时候值得接入 Codecov、大致该选哪个套餐。
- 能照抄一个最小 GitHub Actions + `codecov.yml` 配置（可选）。

### 建议学习顺序
- 第一章（约 3 分钟）→ 第二章（约 5 分钟）→ 第四章（约 4 分钟）。
- 需要实际接入时再读第三章（约 5 分钟）；只想搞懂名词的话可直接跳过第三章。

# Codecov 探测结果（P1）

- 主题：Codecov 是什么、有什么用、什么时候用
- 检索日期：2026-12-27
- 检索方式：`research:fetch` 抓取官方文档与仓库（正文缓存于 `.cache/research/`），辅以 WebSearch 定位有效页面
- 探测方向：3 个独立视角（定义定位 / 使用方式与产物 / 适用场景与限制）
- 执行方式：未获准委派，当前线程依次探测

## 候选来源

### 视角 A：官方定义与定位（Codecov 是什么、在链路里的位置）

| 编号 | 标题 | URL | 层级 | 相关性 | 日期 | 评分 |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Quick Start | https://docs.codecov.com/docs/quick-start | 官方文档 | 6 步全流程：注册 → 安装 GitHub App → 拿 upload token → CI 上传 → PR 状态检查/评论 → 看看板，是定位 Codecov 的入口 | 页面标注更新约 1 个月前（2026-12 检索） | 5 |
| A2 | Codecov 官网首页 | https://about.codecov.io/ | 官方站点 | 官方定位语与卖点（PR 覆盖率、少调试、防止未测试代码上线等） | 2026-12-27 检索 | 4 |
| A3 | Codecov Coverage Percentages | https://docs.codecov.com/docs/coverage-percentages | 官方文档 | 解释 PR 上的 head / patch / change 三个百分比，以及 `absolute <relative> (change)` 与 `ø` 的含义 | 页面标注更新约 1 年前 | 5 |
| A4 | Self-Hosted Codecov README | https://github.com/codecov/self-hosted | 官方仓库 | 官方一句话定义：通过覆盖率报告提供测试指标与洞察，并介绍 Coverage Diff | 2026-12-27 检索 | 4 |
| A5 | Supported Languages | https://docs.codecov.com/docs/supported-languages | 官方文档 | 说明「语言无关」：Codecov 靠导入测试工具生成的覆盖率报告工作 | 页面标注更新约 1 年前 | 3 |

### 视角 B：使用方式与产物（集成、配置、PR 评论与状态检查）

| 编号 | 标题 | URL | 层级 | 相关性 | 日期 | 评分 |
| --- | --- | --- | --- | --- | --- | --- |
| B1 | Codecov GitHub Action README | https://github.com/codecov/codecov-action | 官方仓库 | action 当前版本（v7/v5）、用法片段；v4 起 token 要求与 fork PR 无 token 规则 | 2026-12-27 检索 | 5 |
| B2 | Getting a Codecov account and uploading coverage | https://docs.codecov.com/docs/github-2-getting-a-codecov-account-and-uploading-coverage | 官方教程 | 安装 GitHub App、把 token 存为 `CODECOV_TOKEN` secret、`pytest --cov-report=xml` + `codecov/codecov-action@v5` 完整示例 | 页面标注更新约 1 年前 | 5 |
| B3 | Status Checks | https://docs.codecov.com/docs/commit-status | 官方文档 | `codecov/project` 与 patch 状态检查的作用，`target` / `threshold` / `informational` 配置项 | 页面标注更新约 1 年前 | 5 |
| B4 | Pull Request Comments | https://docs.codecov.com/docs/pull-request-comments | 官方文档 | PR 评论是什么、展示哪些内容、`comment` 配置与 layout 定制 | 页面标注更新约 1 年前 | 4 |
| B5 | Codecov Tokens | https://docs.codecov.com/docs/codecov-tokens | 官方文档 | 何时需要 token（私有仓库全部；公开仓库保护分支）、仓库级/全局 token、无 token 上传条件 | 页面标注更新约 1 年前 | 4 |
| B6 | Codecov YAML | https://docs.codecov.com/docs/codecov-yaml | 官方文档 | `codecov.yml` 位于仓库根，全局 YAML 与仓库 YAML 的优先级，验证入口 | 页面标注更新约 1 年前 | 4 |
| B7 | pytest-cov Reporting | https://pytest-cov.readthedocs.io/en/latest/reporting.html | 工具官方文档 | Python 侧生成覆盖率报告的命令（`--cov-report=xml:coverage.xml` 等），用于讲清「报告由测试工具生成」 | 2026-12-27 检索 | 4 |
| B8 | Jest Configuring Jest | https://jestjs.io/docs/configuration | 工具官方文档 | JS 侧 `collectCoverage` / `coverageReporters`（含 lcov）/ `coverageThreshold` 配置 | 2026-12-27 检索 | 3 |

### 视角 C：适用场景与限制（什么时候用、成本、替代品、自托管）

| 编号 | 标题 | URL | 层级 | 相关性 | 日期 | 评分 |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | Pricing | https://about.codecov.io/pricing/ | 官方站点 | 套餐与适用对象：Developer 免费（开源项目不限量，或单用户小私有库每月 250 次上传）、Team $5/用户/月（≤10 人，仅 patch coverage 等）、Pro $12/用户/月（project coverage、flags、components 等）、Enterprise 定制；含「user」定义与 14 天试用说明 | 2026-12-27 检索 | 5 |
| C2 | Frequently Asked Questions - Self-Hosted | https://docs.codecov.com/docs/frequently-asked-questions-1 | 官方文档 | 自托管是什么、免费、与云版的区别、不存储源码 | 页面标注更新约 1 年前 | 3 |
| C3 | Self-Hosted Codecov README | https://github.com/codecov/self-hosted | 官方仓库 | 自托管仓库定位为 Docker Compose 的 POC，生产建议走 Helm/Terraform；企业 on-prem 产品已弃用 | 2026-12-27 检索 | 3 |
| C4 | Coveralls Docs | https://docs.coveralls.io/ | 竞品官方文档 | 同类覆盖率服务对照（web-based code coverage service、repo_token、CI 上传流程） | 2026-12-27 检索 | 4 |
| C5 | SonarQube Cloud Test Coverage Overview | https://docs.sonarsource.com/sonarqube-cloud/analyzing-source-code/test-coverage/overview/ | 竞品官方文档 | 配套代码质量平台的覆盖率报告导入方式，用于说明「覆盖率是更大质量体系的一部分」 | 2026-12-27 检索 | 3 |

## 方向选择

按自动模式选定，理由如下：

1. **主线方向：A（定义与定位）+ B（使用方式与产物）+ C（适用场景与限制）三视角合并推进**，与 P0 的三个主问题（是干嘛的 / 有什么用 / 什么时候用）一一对应，不另起新方向。
2. 核心证据集中在官方文档 6–7 篇（A1、A3、B2、B3、B4、B5、B6 与 C1），覆盖「链路定位 → 产物形态 → 成本与限制」；B7/B8 仅用于说明「报告由测试工具生成」，C4/C5 仅用于对比，不深入。
3. 题目聚焦名词理解与判断，不需要学术论文或社区口水战；用户是零基础，P2 优先取官方原始表述与可照抄的最小示例。

### 覆盖缺口（待 P2 补）

- 官方文档未直接回答「什么时候不该用」和「覆盖率 ≠ 测试质量」的论据，需要引入 1–2 个可信的技术文章 / 社区来源（如 coverage 指标的误用讨论）交叉印证。
- 社区常见坑（`codecov.yml` 必须放仓库根、`status` 规则不能写在 action 的 `with:` 里、fork PR 无 token 上传）目前主要来自搜索摘要与官方 token/action 文档，P2 需以官方文档原文核实后再写入笔记。
- 当前定价页面正文为动态渲染，套餐价格以页面可见文案 + 检索摘要交叉确认；写入笔记时标注「以官网为准、检索于 2026-12-27」。

### P2 预计范围

- 核心来源 6–8 篇：A1、A3、B1、B2、B3、B4、B5、B6、C1（各取围绕核心问题的段落与锚点）。
- 补充 2–3 篇：pytest-cov / Jest 各 1 篇（只取生成报告命令）、1 篇可信技术文章（覆盖率指标局限）。
- 预计 `02_deep_research.md`：来源清单 + 结论与来源（按三个核心问题组织）+ 覆盖与缺口 + 最小配置示例（pytest-cov + GitHub Actions + codecov.yml）。

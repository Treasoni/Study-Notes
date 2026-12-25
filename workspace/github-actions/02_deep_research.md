# GitHub Actions - 阶段 2 深度研究

- **阶段**: P2 深度收集
- **检索日期**: 2026-12-25
- **范围**: 只回答 `00_intent.md` 的 5 个核心问题（是什么、能干什么、组成、最小示例、边界）；素材以 GitHub 官方文档为主，Microsoft Learn 教程作交叉验证。
- **抓取方式**: `research:fetch` + docs.github.com 文档 API（API 版本保留表格）。快照在工作区 `sources/`，下文以仓库相对路径回读核对。
- **写作模式**: 大纲模式（默认，auto 确认）。

## 来源清单

| ID | 标题 | 发布者 / 层级 | URL | 快照 | 更新/检索日期 |
| --- | --- | --- | --- | --- | --- |
| S01 | Understanding GitHub Actions | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/get-started/understand-github-actions | `sources/S01_understand-github-actions.md` | 持续更新；检索 2026-12-25 |
| S02 | Workflow syntax for GitHub Actions | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax | `sources/S02_workflow-syntax.md` | 持续更新；检索 2026-12-25 |
| S03 | Quickstart for GitHub Actions | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/get-started/quickstart | `sources/S03_quickstart.md` | 持续更新；检索 2026-12-25 |
| S04 | Billing and usage | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/concepts/billing-and-usage | `sources/S04_billing-and-usage.md` | 持续更新；检索 2026-12-25 |
| S05 | Actions limits | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/reference/limits | `sources/S05_limits.md` | 持续更新；检索 2026-12-25 |
| S06 | Secrets（Security 概念） | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/concepts/security/secrets | `sources/S06_secrets.md` | 持续更新；检索 2026-12-25 |
| S07 | GITHUB_TOKEN（Security 概念） | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/concepts/security/github_token | `sources/S07_github_token.md` | 持续更新；检索 2026-12-25 |
| S08 | Triggering a workflow | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow | `sources/S08_trigger-a-workflow.md` | 持续更新；检索 2026-12-25 |
| S09 | GitHub Actions Runners | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/concepts/runners | `sources/S09_runners.md` | 持续更新；检索 2026-12-25 |
| S10 | Tutorials for GitHub Actions | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/tutorials | `sources/S10_tutorials.md` | 持续更新；检索 2026-12-25 |
| S11 | Workflows（概念） | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows | `sources/S11_workflows.md` | 持续更新；检索 2026-12-25 |
| S12 | How-tos for GitHub Actions | GitHub 官方文档 / T1 | https://docs.github.com/en/actions/how-tos | `sources/S12_how-tos.md` | 持续更新；检索 2026-12-25 |
| S13 | How does GitHub Actions automate development tasks? | Microsoft Learn / T2 | https://learn.microsoft.com/en-us/training/modules/github-actions-automate-tasks/2-github-actions-automate-development-tasks | `sources/S13_learn-automate-tasks.md` | 持续更新；检索 2026-12-25 |
| S14 | GitHub Actions documentation | GitHub 官方文档 / T1 | https://docs.github.com/en/actions | `sources/S14_docs-index.md` | 持续更新；检索 2026-12-25 |

> 说明：`github.com/features/actions` 返回 404，未采用。T1 = 官方产品文档，T2 = 厂商教程。

## 结论与来源

### Q1：GitHub Actions 是什么？

| 编号 | 结论 | 来源与锚点 |
| --- | --- | --- |
| C1 | GitHub Actions 是一个 CI/CD 平台，用来自动化 build、test、deployment 流程。 | S01「Overview」："GitHub Actions is a continuous integration and continuous delivery (CI/CD) platform that allows you to automate your build, test, and deployment pipeline."；S03「Introduction」同句式 |
| C2 | 它不止用于 DevOps：仓库里发生其他事件（如新建 issue）时也能触发工作流。 | S01「Overview」："GitHub Actions goes beyond just DevOps and lets you run workflows when other events happen in your repository."，例：新建 issue 自动打标签 |
| C3 | 工作流跑在 GitHub 提供的 Linux / Windows / macOS 虚拟机上，也可以用自己的 self-hosted runner。 | S01「Overview」："GitHub provides Linux, Windows, and macOS virtual machines to run your workflows, or you can host your own self-hosted runners..." |
| C4 | 官方定位是「在仓库里自动化、定制、执行软件开发工作流」。 | S14 顶栏文案："Automate, customize, and execute your software development workflows right in your repository with GitHub Actions." |
| C5 | Microsoft Learn 的通俗表述：GitHub Actions 是「打包好的脚本」，用于在 GitHub 的软件开发流程里自动执行任务。 | S13「What is GitHub Actions?」："GitHub Actions are packaged scripts to automate tasks in a software-development workflow in GitHub." |

### Q2：它能干什么？（典型用途）

| 编号 | 用途 | 来源与锚点 |
| --- | --- | --- |
| C6 | 官方点名三类典型工作流：为 PR 构建和测试、每次发 release 时部署应用、新 issue 打开时打标签。 | S01「Workflows」；S11「About workflows」同句 |
| C7 | 官方 workflow 模板分五类：CI、Deployments、Automation、Code Scanning、Pages；仓库含 Node.js 等代码时会推荐对应模板。 | S03「Using workflow templates」 |
| C8 | 官方教程覆盖：为 Go/Java/.NET/Node.js/Python/Ruby/Rust/Swift 等构建和测试；用 `GITHUB_TOKEN` 认证；发布包与 Docker 镜像；管理 issue（打标签、关闭不活跃 issue、评论、定时创建 issue）；用 artifacts 存储和共享数据；容器化服务；部署。 | S10（Tutorials 索引各条目） |
| C9 | 官方 how-tos 覆盖：写 workflow、复用自动化、Actions 安全、部署到第三方平台、创建与发布 action、管理 workflow 运行。 | S12（How-tos 索引各条目） |
| C10 | Microsoft Learn 把「代码写完到可用之前」的活清单化：单测、代码质量与合规检查、依赖安全扫描、构建、集成测试、定版本、交付二进制、部署、失败上报。 | S13「Use workflow automation to decrease development time」 |

### Q3：核心组成与配合

| 编号 | 概念 | 结论 | 来源与锚点 |
| --- | --- | --- | --- |
| C11 | Workflow（工作流） | 一个可配置的自动化流程，用仓库里的 YAML 文件定义，放在 `.github/workflows` 目录；一个仓库可以有多个。 | S01「Workflows」；S11「About workflows」 |
| C12 | Event（事件/触发） | 仓库里发生的具体活动，如开 PR、开 issue、push；也可以定时、REST API、手动触发。 | S01「Events」；S11「Workflow triggers」 |
| C13 | Job（任务） | 一组在同一个 runner 上顺序执行的 step；默认 job 之间并行，用 `needs` 声明依赖后串行；可用 `matrix` 以不同变量组合重复跑同一 job。 | S01「Jobs」；S02「jobs」「jobs.<job_id>.needs」「jobs.<job_id>.strategy.matrix」 |
| C14 | Step / Action | 每个 step 要么跑一段命令（`run`），要么运行一个 action（`uses`）；action 是可复用的扩展，可从 GitHub Marketplace 找，也可自己写。 | S01「Jobs」「Actions」；S02「jobs.<job_id>.steps」「jobs.<job_id>.steps[*].uses」 |
| C15 | Runner（执行器） | 触发后实际跑 workflow 的服务器；每个 runner 同一时间只跑一个 job；GitHub-hosted runner 每次运行都在一台新准备的虚拟机里。 | S01「Runners」；S02「jobs.<job_id>.runs-on」 |
| C16 | 一次运行怎么串起来 | 事件发生 → GitHub 在对应 commit/ref 的 `.github/workflows` 里找 `on:` 匹配的 workflow → 触发运行，运行使用该 commit 对应的 workflow 版本。 | S11「Workflow triggers」 |
| C17 | Workflow 最小基本件 | 一个 workflow 必须包含：≥1 个触发事件、≥1 个 job（指定 runner，含 ≥1 个 step）；step 跑脚本或跑 action。 | S11「Workflow basics」 |

### Q4：最小示例长什么样？

| 编号 | 结论 | 来源与锚点 |
| --- | --- | --- |
| C18 | 文件必须放在 `.github/workflows` 目录，文件名任意，扩展名须为 `.yml` 或 `.yaml`。 | S03「Creating your first workflow」及 Note |
| C19 | 官方 quickstart 示例包含 `name`、`run-name`、`on: [push]`、`jobs.<id>.runs-on: ubuntu-latest`，steps 混用 `run:`（shell 命令）和 `uses: actions/checkout@v6`（复用 action）；提交后 Actions 页面可看每次 step 日志。 | S03「Creating your first workflow」「Viewing your workflow results」 |
| C20 | `uses` 建议写版本（Git ref / SHA / Docker tag）；官方认为用 commit SHA 最稳最安全，不写版本可能因 action 作者更新而破坏 workflow。 | S02「jobs.<job_id>.steps[*].uses」 |
| C21 | 定时触发用 `on.schedule` + POSIX cron，默认 UTC，最短间隔 5 分钟，跑在默认分支最新提交上；手动触发用 `on.workflow_dispatch`（可定义 inputs）。 | S02「on.schedule」「on.workflow_dispatch」 |
| C22 | step 各自在独立进程里跑，环境变量修改不会跨 step 保留；但同一 job 的 step 共享 runner 上的工作区和文件。 | S02「jobs.<job_id>.steps」；S01「Jobs」 |

### Q5：边界、费用与安全

| 编号 | 结论 | 来源与锚点 |
| --- | --- | --- |
| C23 | 公开仓库用标准 GitHub-hosted runner 免费；self-hosted runner 免费；私有仓库按账号套餐含每月额度，超出计费。 | S04「About billing for GitHub Actions」 |
| C24 | 并发 job 上限（标准 GitHub-hosted runner）：Free 20、Pro 40、Team 60、Enterprise 500；macOS 并发：Free/Pro/Team 5、Enterprise 50。 | S05「Job concurrency limits for GitHub-hosted runners」表 |
| C25 | 关键硬限制：单 job 执行上限 6 小时（GitHub-hosted）/ 5 天（self-hosted）；workflow run 最长 35 天；matrix 最多 256 个 job；workflow 文件 ≤ 500 KB；每个 run 最多重跑 50 次。 | S05「Existing system limits」表、`Workflow file size` 段 |
| C26 | 免费/入门套餐每月含计算额度：Free $12、Pro $18、Team $18、Enterprise Cloud $300；Artifact 存储：Free 500 MB、Pro 1 GB、Team 2 GB、Enterprise Cloud 50 GB；Cache 每仓库 10 GB。 | S05「Storage limits for all GitHub-hosted runners」表 |
| C27 | Secrets 用于存敏感信息，只有 workflow 里显式引用时才能读到；可设在组织/仓库/环境级别，环境级 secret 可要求审批。 | S06「About secrets」「Organization-level secrets」 |
| C28 | 每个 job 开始时 GitHub 自动生成唯一的 `GITHUB_TOKEN`，权限仅限当前仓库，job 结束即过期；可用 `permissions` 只给最小权限（指定了任一权限时，未指定的默认设为 none）。 | S07「About the GITHUB_TOKEN」「When GITHUB_TOKEN triggers workflow runs」；S02「permissions」 |
| C29 | 用 `GITHUB_TOKEN` 触发的事件通常不会产生新的 workflow run（防递归），例外包括 `workflow_dispatch`、`repository_dispatch` 以及部分 `pull_request` 活动。 | S07「When GITHUB_TOKEN triggers workflow runs」 |

## 冲突与待核对

- **表述差异（非冲突）**：S01/S03 用「CI/CD 平台」定义 GitHub Actions，S13 用「打包好的脚本」作通俗解释；两处可并存，写作用「官方定义 + 一句大白话」处理。
- **数字时效**：S05 明确写了 "These limits are subject to change."，S04/S05 的额度数字均为检索日 2026-12-25 的官方页面值；正文须标注「以官方当前页面为准」。
- 未发现来源间互相矛盾的数字或结论。

## 实践指引（给写作）

1. **开头**：结论先行——用 S01 的官方定义 + 一句大白话（可借用 S13 的「打包好的脚本」），再给一个「不用它 vs 用它」的场景对照。
2. **类比**：建议「流水线 / 工厂」类比：事件=订单来了，workflow=岗位说明书，job=工位，step=工序，runner=临时工位，action=现成工具包。类比后回到 S01 术语。
3. **名词扫盲表**：workflow、event、job、step、runner、action、secret、matrix、artifact，每个一句大白话 + 一句官方原意（S01/S02）。
4. **用途**：按 C6–C10 分类列 5–6 类（CI 测试、构建与发布、自动部署、定时任务、仓库自动化（issue 标签等）、安全扫描），每类给具体可代入例子；可提及工作区已有真实案例 `workspace/fuwari-astro-github-deploy` 仅作参考，不当作来源引用。
5. **最小示例**：直接用 S03 的 `github-actions-demo.yml` 完整文件 + 路径注释，逐段解释 `on`、`jobs`、`runs-on`、`steps`、`run`、`uses`；标注「新手可跳过」。
6. **边界**：C23–C26 用表格呈现「免费/额度/硬限制」；C27–C29 讲 secrets 与 GITHUB_TOKEN 的最小坑。
7. **不适合用的情况**（属于推断，需在正文标注为经验判断）：需要长时间常驻的服务、强交互的 GUI 操作、需要自建内网环境的无托管 runner、完全不能联网的敏感环境。

## 开放问题

1. 中文官方文档（`docs.github.com/zh/actions/...`）是否与英文一致，正文如需中文版链接可在 P3/P4 前补核一次；目前未抓取。
2. 「工作流触发频率限制 / 排队限制」等偏运维的数字是否要进正文？按概念笔记篇幅，拟只在限制表中保留最常用的 5 条。
3. `actions/checkout@v6` 是官网 quickstart 现写版本，正文沿用官方示例版本号即可，无需自行升级。

## 覆盖与缺口

| 核心问题 | 覆盖状态 | 证据 |
| --- | --- | --- |
| Q1 是什么 | 已覆盖 | C1–C5 |
| Q2 能干什么 | 已覆盖 | C6–C10（官方索引 + MS Learn 交叉验证） |
| Q3 组成与配合 | 已覆盖 | C11–C17 |
| Q4 最小示例 | 已覆盖 | C18–C22 |
| Q5 边界/费用/安全 | 已覆盖 | C23–C29 |

**缺口与说明**：
- 官方未集中给出「什么情况下不适合用 GitHub Actions」，写作中标为个人推断/经验判断，不冒充官方口径。
- S09、S11、S12、S14 是概念索引页，细节正文分散在子页；正文引用时只用其中可核对的原文句，不外推到未抓取的子页。
- 未抓取中文官方文档与社区教程；用户偏好官方英文原文，符合 `00_intent.md` 信源偏好。
- 表格数据（C24–C26）来自 docs.github.com 文档 API 版本（`S05_limits.md`），因为 `research:fetch` 的正文提取会丢表格，已在来源标注。

## 下游交接

- **可用来源 ID**: S01–S14，正文引用请带 S 编号 + 章节锚点。
- **核心口径**:
  - 定义用 S01「Overview」原句（可中译并附原文）；
  - 五大组件用 S01「The components of GitHub Actions」；
  - 最小示例用 S03 的 `github-actions-demo.yml` 原文；
  - 费用与限制用 S04/S05，数字附「以官方页面为准」；
  - 安全用 S06/S07/S02「permissions」。
- **等待下一阶段**: P3 大纲生成（大纲模式，`03_outline.md` + `overlap_outline.md` + `writing_sample.md`）。

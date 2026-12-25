# GitHub Actions - 阶段 1 探测结果

- **阶段**: P1 探测式收集
- **检索日期**: 2026-12-25
- **探测方式**: 官方文档优先，`research:fetch` 抓取正文并核对标题与锚点，WebSearch 辅助发现
- **依据**: `00_intent.md`（概念笔记 / 入门 / 零基础 / 核心问题：是什么、能干什么、怎么组成、最小示例、边界）

## 候选来源

### 视角 A：概念与定位（是什么、由什么组成）

| ID | 标题 | URL | 来源层级 | 相关性 | 日期 | 评分 |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Understanding GitHub Actions | https://docs.github.com/en/actions/get-started/understand-github-actions | T1 官方文档 | 官方对定义和五大组件（workflow / event / job / action / runner）的总览，最贴核心问题 1、3 | 持续更新，检索 2026-12-25 | 5 |
| A2 | Workflows | https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows | T1 官方文档 | workflow 的文件位置、触发方式、运行与复用等概念 | 持续更新，检索 2026-12-25 | 4 |
| A3 | GitHub Actions Runners | https://docs.github.com/en/actions/concepts/runners | T1 官方文档 | 解释「谁在跑任务」：GitHub-hosted / self-hosted / larger runners | 持续更新，检索 2026-12-25 | 4 |
| A4 | Workflow syntax for GitHub Actions | https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax | T1 官方文档 | YAML 语法字段参考（`on`、`jobs`、`steps`、`runs-on`、`uses`、`run`），支撑最小示例与逐段解释 | 持续更新，检索 2026-12-25 | 5 |
| A5 | GitHub Actions documentation | https://docs.github.com/en/actions | T1 官方文档 | 官方总入口与文章索引，用于发现其它官方页面 | 持续更新，检索 2026-12-25 | 3 |

### 视角 B：典型用途与场景（能干什么）

| ID | 标题 | URL | 来源层级 | 相关性 | 日期 | 评分 |
| --- | --- | --- | --- | --- | --- | --- |
| B1 | Quickstart for GitHub Actions | https://docs.github.com/en/actions/get-started/quickstart | T1 官方文档 | 从模板到第一个 workflow 的完整上手路径，含真实 YAML 示例 | 持续更新，检索 2026-12-25 | 5 |
| B2 | Tutorials for GitHub Actions | https://docs.github.com/en/actions/tutorials | T1 官方文档 | 官方教程索引，按用例分类（构建、测试、部署、发布等） | 持续更新，检索 2026-12-25 | 4 |
| B3 | How-tos for GitHub Actions | https://docs.github.com/en/actions/how-tos | T1 官方文档 | 官方操作指南索引，覆盖写 workflow、触发、部署、安全等主题 | 持续更新，检索 2026-12-25 | 4 |
| B4 | Triggering a workflow | https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow | T1 官方文档 | 事件触发、定时（schedule）、手动（workflow_dispatch）等触发方式 | 持续更新，检索 2026-12-25 | 4 |
| B5 | How does GitHub Actions automate development tasks? | https://learn.microsoft.com/en-us/training/modules/github-actions-automate-tasks/2-github-actions-automate-development-tasks | T2 厂商教程 | 用场景化语言解释 CI、部署、任务自动化等用途，适合作交叉验证 | 持续更新，检索 2026-12-25 | 3 |

### 视角 C：上手示例与边界（限制、费用、安全）

| ID | 标题 | URL | 来源层级 | 相关性 | 日期 | 评分 |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | Billing and usage | https://docs.github.com/en/actions/concepts/billing-and-usage | T1 官方文档 | 免费额度、计费分钟数、公开/私有仓库差异 | 持续更新，检索 2026-12-25 | 5 |
| C2 | Actions limits | https://docs.github.com/en/actions/reference/limits | T1 官方文档 | 并发、运行时长、工作流数量等硬限制，回答「边界在哪」 | 持续更新，检索 2026-12-25 | 4 |
| C3 | Security in GitHub Actions | https://docs.github.com/en/actions/concepts/security | T1 官方文档 | secrets、`GITHUB_TOKEN`、`permissions` 最小权限，常见坑 | 持续更新，检索 2026-12-25 | 4 |
| C4 | Quickstart for GitHub Actions | https://docs.github.com/en/actions/get-started/quickstart | T1 官方文档 | 最小 `.github/workflows/*.yml` 完整示例（与 B1 同源） | 持续更新，检索 2026-12-25 | 5 |

**去重说明**：C4 与 B1 为同一 URL，仅因两个视角都要用而列出，P2 只计一次。所有候选均为已用 `research:fetch` 实际抓取并确认正文存在的页面（`github.com/features/actions` 已返回 404，未采用）。

**覆盖缺口**：
- 用户偏好的中文资料：官方文档有中文镜像（docs.github.com/zh/actions/...），P2 可补充链接，但正文以英文官方原文为主。
- 「不适合用 GitHub Actions 的情况」官方未集中列出，需结合 limits/security 文档和自己的实践判断，P2 作为推断标注。
- 社区常见坑（YAML 缩进、权限不足、runner 环境差异）暂无官方集中页，P2 可从官方文档各页零散条目归纳并标注来源。

## 方向选择

- **选择方向**: 以「概念与定位 + 典型用途」为主线（视角 A + B），用视角 C 补充最小示例与边界。
- **选择理由**（auto 模式按 P0 目标选定）:
  1. 用户原话是「主要是想知道这个是什么？能干什么？」，核心问题 1、2 对应视角 A、B 的主体；
  2. 核心问题 3（组成与配合）用 A1 + A2 + A3 覆盖，核心问题 4（最小示例）用 B1 + A4 覆盖，核心问题 5（边界）用 C1–C3 覆盖；
  3. 视角 C 不是主线，只在 P2 选 2–3 个核心页面抽取结论，避免超出概念笔记篇幅。
- **P2 预计范围**: 选 5 篇核心源（A1、A4、B1、C1、C3）做深度提取，补充 B4（触发方式）、C2（限制）各取所需段落；每个核心问题至少 1 条官方锚点。

---
title: Codecov 是什么、有什么用、什么时候用
tags:
  - codecov
  - 代码覆盖率
  - 测试
  - CI
  - 概念笔记
  - 入门
created: 2026-12-27
updated: 2026-12-27
status: 已完成
source_project: codecov
note_type: 概念笔记
learning_depth: 入门
---

# Codecov 是什么、有什么用、什么时候用

> [!summary] 一句话看懂
> Codecov 是一个代码覆盖率报告与跟踪服务：它接收测试工具生成的覆盖率报告，把它变成 PR 评论、状态检查和趋势看板——它不跑测试、不跑 CI，只负责把测试结果放到评审者眼前。
>
> **适合谁**：Codecov 零基础、在项目里遇到这个词、想先搞懂「它是干嘛的、有什么用、什么时候用」的读者。

这份笔记按你最初的三个问题排成四章：第一章说清 Codecov 在「测试工具 → CI → Codecov」这条链路上的位置；第二章看它在 PR 里能产出什么；第三章是最小接入流程（只想搞懂名词可以直接跳过）；第四章给出要不要接、选哪个套餐的判断清单与常见坑。

## 目录

- [[#第一章：Codecov 是干嘛的——给覆盖率报告安一个展示台]]
- [[#第二章：Codecov 有什么用——四个看得见的价值]]
- [[#第三章：怎么把 Codecov 接进项目——最小流程与可照抄的配置（新手可跳过）]]
- [[#第四章：什么时候用、什么时候不用——场景清单、成本与常见坑]]

---

## 第一章：Codecov 是干嘛的——给覆盖率报告安一个展示台

Codecov 是一个**代码覆盖率报告与跟踪服务**：它接收测试工具生成的覆盖率报告，解析、保存历史，再把「这次改动让覆盖率涨了还是跌了」展示到 Pull Request 里[^c1-S1][^c1-S2]。它自己不跑测试，也不生成覆盖率报告——这两件事分别由测试工具和 CI 完成[^c1-S10][^c1-S19]。

> [!tip] 大白话
> 把项目想成一家工厂：测试工具是质检员，跑完测试交出一张「体检报告」（哪些代码行被测过、哪些没有）；CI 是每天按时把质检做一遍的流水线；Codecov 是这张体检报告的「回收与展示中心」——它把报告收走，贴到评审者眼前。所以它不管「怎么测」，只管「测完的结果怎么让人看见」[^c1-S1][^c1-S2]。

### 它在工具链里的位置

一次完整的覆盖率流转长这样[^c1-S1][^c1-S8][^c1-S14][^c1-S15]：

| 步骤 | 谁来做 | 产物 / 动作 |
| --- | --- | --- |
| ① 跑测试、量覆盖率 | 测试工具的覆盖率能力，如 pytest-cov、Jest | `coverage.xml`、`lcov.info` 等覆盖率报告 |
| ② 上传报告 | CI 里的 Codecov GitHub Action 或 Codecov CLI | 带着 upload token 把报告发给 Codecov |
| ③ 解析与对比 | Codecov | 解析报告、保存历史、与 base commit 对比 |
| ④ 展示 | Codecov → 代码托管平台 | PR 评论、状态检查（`codecov/project`、`codecov/patch`）、网页看板 |

几个容易混淆的点，先记住[^c1-S10][^c1-S12][^c1-S4][^c1-S19]：

- **Codecov 不跑 CI、不跑测试**：官方 FAQ 原话是「It does not run CI」，它只接收 CI 上传的报告。
- **它不直接让 CI 构建失败**：官方 FAQ 说它用的是 Commit Status（提交状态），不会让构建失败；官方对状态检查的定位是「可用于阻断不达标的 Pull Request」。
- **它几乎语言无关**：Codecov 靠导入测试工具产出的覆盖率报告工作，所以 Python、JavaScript、Go、Java 等都能接。
- **它不存源码**：Codecov 声明不存储源代码、不 clone 仓库，只通过代码托管平台的 API 按需读取。

另外，GitHub 用户要先安装 Codecov GitHub App（官方说没有它 Codecov 无法工作）；GitLab / Bitbucket 则要配置 Team Bot[^c1-S1][^c1-S8]。

### 先补一个词：覆盖率是什么

代码覆盖率衡量「测试套件执行了多少代码」。Codecov 把每一行分成三种状态[^c1-S2][^c1-S10]：

| 状态 | 含义 |
| --- | --- |
| hit（命中） | 这一行被测试执行到了 |
| partial（部分命中） | 只执行了其中一部分分支，还有分支没跑到 |
| miss（未命中） | 这一行完全没被测试执行 |

覆盖率 = hit ÷（hit + partial + miss）；在 Codecov 的计算里，partial 按完全未命中算[^c1-S10]。PR 页面上显示的是**行覆盖率**（line coverage）[^c1-S3]——记住这一点，下一章看 PR 数字时不会绕晕。

下一章看这些结果在真实 PR 里长什么样：一条评论、一个状态检查，以及它们各自在说什么。

[^c1-S1]: Codecov Docs：[Quick Start](https://docs.codecov.com/docs/quick-start)，检索 2026-12-27。
[^c1-S2]: Codecov Docs：[About Code Coverage](https://docs.codecov.com/docs/about-code-coverage)，检索 2026-12-27。
[^c1-S3]: Codecov Docs：[Coverage Percentages](https://docs.codecov.com/docs/coverage-percentages)，检索 2026-12-27。
[^c1-S4]: Codecov Docs：[Status Checks](https://docs.codecov.com/docs/commit-status)，检索 2026-12-27。
[^c1-S8]: Codecov Docs：[Getting a Codecov account and uploading coverage](https://docs.codecov.com/docs/github-2-getting-a-codecov-account-and-uploading-coverage)，检索 2026-12-27。
[^c1-S10]: Codecov Docs：[Frequently Asked Questions](https://docs.codecov.com/docs/frequently-asked-questions)，检索 2026-12-27。
[^c1-S12]: Codecov Docs：[Frequently Asked Questions - Self-Hosted](https://docs.codecov.com/docs/frequently-asked-questions-1)，检索 2026-12-27。
[^c1-S14]: pytest-cov：[Reporting](https://pytest-cov.readthedocs.io/en/latest/reporting.html)，检索 2026-12-27。
[^c1-S15]: Jest：[Configuring Jest](https://jestjs.io/docs/configuration)，检索 2026-12-27。
[^c1-S19]: Codecov Docs：[Supported Languages](https://docs.codecov.com/docs/supported-languages)，检索 2026-12-27。

---

## 第二章：Codecov 有什么用——四个看得见的价值

Codecov 的价值不只是多画一张覆盖率报表，而是把覆盖率放进开发者每天必经的流程：PR 评审、合并前的状态检查、合并后的趋势看板[^c2-S2][^c2-S21]。下面四件事，是你接入后最常看到的产物。

先扫一遍本章会反复出现的词：

| 名词 | 一句大白话 |
| --- | --- |
| PR（Pull Request） | 合并请求，同事在这里评审你的改动 |
| Head / base | PR 改动后的版本 / 改动前的基准版本 |
| Project coverage | 整个项目的覆盖率[^c2-S10] |
| Patch coverage | 只算本次 PR / commit 改动行的覆盖率[^c2-S10] |
| 状态检查（status check） | 代码托管平台在 PR 上显示的通过 / 失败标记[^c2-S4] |
| Upload token | 上传覆盖率报告用的密钥，防止伪造或误传[^c2-S6] |
| `codecov.yml` | 放在仓库根目录的 Codecov 配置文件[^c2-S7] |
| Flags / Components | 把同一仓库按测试类型 / 目录拆块统计[^c2-S1] |

### 1. PR 评论：三个数字看懂这次改动

Codecov 会在 PR 里贴一条评论，概述这个 PR 对覆盖率的影响[^c2-S5]。评论里的覆盖率差写作 `absolute <relative> (change)`，例如 `35% <72%> (+4%)`[^c2-S3]：

| 位置 | 例子 | 怎么读 |
| --- | --- | --- |
| 项目覆盖率（absolute / head） | 35% | 改动后整个项目的行覆盖率是 35%[^c2-S3] |
| Patch 覆盖率（relative） | <72%> | 本次 PR 改动的那些行，有 72% 被测试覆盖[^c2-S3] |
| 变化（change） | (+4%) | 整个项目的覆盖率比 base 提升了 4 个百分点[^c2-S3] |

`ø` 表示「未受影响」或「没有变化」：比如只改了不计入覆盖率的文件，或覆盖率正好没变[^c2-S3]。评论的布局与触发条件可以在 `codecov.yml` 的 `comment` 键下调整[^c2-S5]。

### 2. 状态检查：让覆盖率变成 PR 上的「通过 / 失败」

Codecov 会写两个状态检查[^c2-S4][^c2-S10]：

- `codecov/project`：整个项目的覆盖率；如果用了 Flags / Components，就是对应分块的覆盖率[^c2-S10]。
- `codecov/patch`：只看本次 PR / commit 改动行的覆盖率；PR 里对比 head 与 base，commit 里对比上一个 commit[^c2-S10]。

常用配置项有 `target`（`auto` 表示以 base 覆盖率为目标，也可写 75%、100% 等具体值）、`threshold`（允许下降几个百分点仍算成功）、`informational`（只报告、不阻塞）[^c2-S4]。官方说状态检查「可用于阻断覆盖率不达标的 PR」[^c2-S4]。注意套餐差异：Team 计划只提供 patch 状态检查和 patch 评论，不提供 project coverage 相关检查 / 报告[^c2-S10][^c2-S1][^c2-S11]。

### 3. 趋势看板：看长期，也看哪些代码没被测

合并 PR 后，Codecov 看板能看覆盖率随时间变化的趋势、单个 commit / PR 的覆盖率，以及未测试代码的高亮覆盖视图[^c2-S1]。它有两条使用前提：看板只显示「上传过覆盖率报告」的 commit，刚接入时为空；按官方 FAQ，看板只展示近 6 个月的 commit[^c2-S10]。

### 4. 多语言、多报告合并与徽章

Codecov 可以把同一仓库多语言上传的报告合并成一份；monorepo 或多套测试可以用 Flags（例如 unit / e2e）和 Components（按路径）拆开看[^c2-S11][^c2-S1][^c2-S10]。另外，它能生成 README 覆盖率徽章，以及 bundle 体积徽章[^c2-S20]。颜色区间、四舍五入方式和小数位数可以在 `codecov.yml` 里调整[^c2-S22]。

把四件事并排看：

| 产物 | 在哪看到 | 解决什么问题 |
| --- | --- | --- |
| PR 评论 | Pull Request 页面 | 评审时一眼看到改动行覆盖率与整体变化[^c2-S5][^c2-S3] |
| 状态检查 | Pull Request 状态栏 | 用阈值把「新代码没测试」拦在合并前[^c2-S4] |
| 趋势看板 | Codecov 网页 | 看长期趋势与未测试代码[^c2-S1] |
| 多语言合并 / 徽章 | 看板、README | 多语言汇总与对外展示[^c2-S11][^c2-S20] |

下一章看怎么把这条链路真正接进一个仓库。

[^c2-S1]: Codecov Docs：[Quick Start](https://docs.codecov.com/docs/quick-start)，检索 2026-12-27。
[^c2-S2]: Codecov Docs：[About Code Coverage](https://docs.codecov.com/docs/about-code-coverage)，检索 2026-12-27。
[^c2-S3]: Codecov Docs：[Coverage Percentages](https://docs.codecov.com/docs/coverage-percentages)，检索 2026-12-27。
[^c2-S4]: Codecov Docs：[Status Checks](https://docs.codecov.com/docs/commit-status)，检索 2026-12-27。
[^c2-S5]: Codecov Docs：[Pull Request Comments](https://docs.codecov.com/docs/pull-request-comments)，检索 2026-12-27。
[^c2-S6]: Codecov Docs：[Codecov Tokens](https://docs.codecov.com/docs/codecov-tokens)，检索 2026-12-27。
[^c2-S7]: Codecov Docs：[Codecov YAML](https://docs.codecov.com/docs/codecov-yaml)，检索 2026-12-27。
[^c2-S10]: Codecov Docs：[Frequently Asked Questions](https://docs.codecov.com/docs/frequently-asked-questions)，检索 2026-12-27。
[^c2-S11]: Codecov：[Pricing](https://about.codecov.io/pricing/)，检索 2026-12-27。
[^c2-S20]: Codecov Docs：[Status Badges](https://docs.codecov.com/docs/status-badges)，检索 2026-12-27。
[^c2-S21]: Codecov 官网首页：[about.codecov.io](https://about.codecov.io/)，检索 2026-12-27。
[^c2-S22]: Codecov Docs：[Coverage Configuration](https://docs.codecov.com/docs/coverage-configuration)，检索 2026-12-27。

---

## 第三章：怎么把 Codecov 接进项目——最小流程与可照抄的配置（新手可跳过）

如果只是想搞懂 Codecov 是什么，这一章可以跳过；真要给自己的仓库接上时，照下面的顺序做。示例用 Python + GitHub Actions，其他语言只需要换掉生成覆盖率报告的那条命令。

### 前置准备

1. 仓库在 GitHub / GitLab / Bitbucket 上；GitHub 要先安装 Codecov GitHub App[^c3-S1][^c3-S8]。
2. 有一个会跑测试、能生成覆盖率报告的 CI 环境（还没搭过 CI 可以先看 [[GitHub Actions 入门]]）[^c3-S1]。
3. 在 Codecov 仓库配置页拿到 upload token，存成仓库 Secret `CODECOV_TOKEN`[^c3-S6][^c3-S8]。

Token 的规则先看清[^c3-S6][^c3-S9]：

| 仓库类型 / 分支 | 上传要不要 token |
| --- | --- |
| 私有仓库 | 全部上传都需要 |
| 公开仓库 · 受保护分支（如 `main`） | 默认需要（仓库所有者可关闭 token 验证） |
| 公开仓库 · 未保护分支（如 `forkname:main`） | 可无 token；Action v4+ 对 fork PR 支持 tokenless |

### 第 1 步：让测试工具生成覆盖率报告

pytest-cov 用 `--cov-report` 指定输出格式和路径，XML 报告写文件[^c3-S14]：

```bash
pytest --cov=app --cov-report=xml:coverage.xml
```

跑完后工作目录里会多出一个 `coverage.xml`，里面逐行记录哪些代码是 hit、哪些是 miss，这就是要交给 Codecov 的原料[^c3-S14]。

Jest 默认的 `coverageReporters` 已包含 `lcov`，跑 `jest --coverage` 就会生成 lcov 报告[^c3-S15]。

### 第 2 步：在 CI 里上传

GitHub Actions 最小 workflow（改自官方教程与 Action README）[^c3-S8][^c3-S9]：

```yaml
# .github/workflows/ci.yml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: pip install -r requirements.txt
      # 1. 测试并生成覆盖率报告
      - run: pytest --cov=app --cov-report=xml:coverage.xml
      # 2. 上传报告给 Codecov（token 来自仓库 Secret）
      - uses: codecov/codecov-action@v5
        with:
          token: ${{ secrets.CODECOV_TOKEN }}
          files: ./coverage.xml
```

官方推荐用 Codecov 的 Action / CLI，因为 Action 会自动校验上传工具的完整性[^c3-S1][^c3-S8]。Action README 目前已有 v7 发布说明，示例与官方教程使用 `@v5`，实际以仓库当前推荐为准[^c3-S9][^c3-S8]。这一步要放在 `actions/checkout` 之后[^c3-S9]。流程跑通后，新提交会出现在 Codecov 看板，PR 上也会出现评论与状态检查。

### 第 3 步：按需写 `codecov.yml`

`codecov.yml` 要放在仓库根目录，是独立的配置文件，不是 CI workflow YAML 的一部分；仓库级 YAML 会覆盖全局 YAML；不写它 Codecov 也能按默认配置工作[^c3-S7][^c3-S10]。最小例子（开启 project / patch 状态检查，先用 `informational: true` 只报告不阻塞）[^c3-S4][^c3-S1]：

```yaml
# 仓库根目录 codecov.yml
coverage:
  status:
    project:
      default:
        target: auto
        threshold: 0%
        informational: true
    patch:
      default:
        informational: true
```

改完用官方校验命令确认 YAML 没写错[^c3-S7]：

```bash
curl -X POST --data-binary @codecov.yml https://codecov.io/validate
```

### 不想用 Codecov 时

只想要覆盖率报告的话，pytest-cov 本身就能输出终端 / HTML 报告，甚至把 Markdown 摘要写进 GitHub Actions 的 job summary[^c3-S14]：

```bash
# 只输出 XML 文件，不要终端报告
pytest --cov-report= --cov-report=xml:coverage.xml
# 把 Markdown 摘要写进 GitHub Actions 的 job summary
pytest --cov-report markdown-append:$GITHUB_STEP_SUMMARY
```

第一条里单独写的 `--cov-report=` 是个空值，作用是关掉默认的终端报告，否则会同时输出两份[^c3-S14]。到这里，最小接入就完成了：测试工具出报告、CI 上传、按需加一份 `codecov.yml`。

[^c3-S1]: Codecov Docs：[Quick Start](https://docs.codecov.com/docs/quick-start)，检索 2026-12-27。
[^c3-S4]: Codecov Docs：[Status Checks](https://docs.codecov.com/docs/commit-status)，检索 2026-12-27。
[^c3-S6]: Codecov Docs：[Codecov Tokens](https://docs.codecov.com/docs/codecov-tokens)，检索 2026-12-27。
[^c3-S7]: Codecov Docs：[Codecov YAML](https://docs.codecov.com/docs/codecov-yaml)，检索 2026-12-27。
[^c3-S8]: Codecov Docs：[Getting a Codecov account and uploading coverage](https://docs.codecov.com/docs/github-2-getting-a-codecov-account-and-uploading-coverage)，检索 2026-12-27。
[^c3-S9]: Codecov GitHub Action：[codecov/codecov-action](https://github.com/codecov/codecov-action)，检索 2026-12-27。
[^c3-S10]: Codecov Docs：[Frequently Asked Questions](https://docs.codecov.com/docs/frequently-asked-questions)，检索 2026-12-27。
[^c3-S14]: pytest-cov：[Reporting](https://pytest-cov.readthedocs.io/en/latest/reporting.html)，检索 2026-12-27。
[^c3-S15]: Jest：[Configuring Jest](https://jestjs.io/docs/configuration)，检索 2026-12-27。

---

## 第四章：什么时候用、什么时候不用——场景清单、成本与常见坑

看完它是什么、能做什么，最后一个问题是：我的项目要不要接？可以从「团队需求、预算、对覆盖率的态度」三层判断。

### 更适合用的场景

- **多人协作、走 PR 评审的项目**：评审时最想看「新代码有没有测试」，这正是 PR 评论和 `codecov/patch` 状态检查回答的问题；`codecov/project` 看整个项目[^c4-S10]。
- **开源项目**：Developer 免费计划对开源项目不限上传次数[^c4-S11]，零成本得到 PR 评论、状态检查和公开看板。
- **多语言或 monorepo 仓库**：Codecov 能合并多份报告，并给 monorepo / 多套测试分块统计[^c4-S11]。
- **小团队的私有仓库**：Team 计划 $5/人/月、最多 10 人[^c4-S11]，门槛低。

### 可能不必用、或要谨慎的场景

- **个人练习、本地小项目**：测试工具自带的终端 / HTML 报告就够了，pytest-cov 还能把摘要写进 GitHub Actions 的 job summary[^c4-S14]。
- **需要 project 级长期跟踪**：Team 计划只有 patch 级报告和检查，project 级能力要上到 Pro[^c4-S10][^c4-S11]。
- **把覆盖率当质量门禁**：Google Testing Blog 提醒高覆盖率不代表测试质量高，100% 只是虚假安全感，60% / 75% / 90% 只是参考区间；建议在代码评审里顺带看覆盖率，而不是把它变成打勾任务[^c4-S16]。阈值设太严，容易逼出「为凑数而测」的测试。
- **想要完整质量平台**：Codecov 只管覆盖率，SonarQube Cloud 这类平台把覆盖率报告与其他质量分析放在一起[^c4-S18]；只做覆盖率托管还有 Coveralls 可选[^c4-S17]。

### 成本：四档套餐一眼看懂

| 计划 | 价格 | 关键限制 |
| --- | --- | --- |
| Developer | 免费 | 开源项目不限上传；或单用户私有小仓库，每月最多 250 次上传[^c4-S11] |
| Team | $5 / 人 / 月 | 最多 10 人、每月 2500 次上传；只有 patch 级覆盖率[^c4-S11] |
| Pro | $12 / 人 / 月 | 至少 2 人；增加 project 覆盖率、Flags、Components 等[^c4-S11]；有 14 天试用[^c4-S11] |
| Enterprise | 定制 | 按需联系销售[^c4-S11] |

> [!warning] 价格有时效
> 以上套餐与价格来自 2026-12-27 检索的官网定价页；页面随时会调整，实际以官网当前页面为准[^c4-S11]。

自托管版免费（默认 50 个 seat 的 license），但官方仓库说明它只是 POC 级别的 Docker Compose 部署、未做加固，基于已弃用的 Enterprise 自托管版本[^c4-S12][^c4-S13]，私有化前先评估维护成本。

### 常见坑

1. **以为 Codecov 会跑测试或让 CI 失败**：FAQ 说它不跑 CI，也不让构建失败，只写提交状态[^c4-S10]。
2. **以为接入后看板马上有历史数据**：看板只显示上传过报告的 commit，且只展示近 6 个月的 commit[^c4-S10]。
3. **以为 Team 计划也有 project 检查**：Team 只有 patch coverage[^c4-S10][^c4-S11]。
4. **把 PR 百分比当唯一标准**：partial 按未命中算，数字略严于直觉[^c4-S10]；覆盖率高低更不等于测试好坏[^c4-S16]。

### 一句话总结

Codecov 不是必需品，而是「让覆盖率被看见」的放大器：团队协作、走 PR 评审时很划算；个人项目、只在本地跑测试、或把覆盖率当唯一质量标准的场景，先用好测试工具自带的报告，真有需要再接。

[^c4-S10]: Codecov Docs：[Frequently Asked Questions](https://docs.codecov.com/docs/frequently-asked-questions)，检索 2026-12-27。
[^c4-S11]: Codecov：[Pricing](https://about.codecov.io/pricing/)，检索 2026-12-27。
[^c4-S12]: Codecov Docs：[Frequently Asked Questions - Self-Hosted](https://docs.codecov.com/docs/frequently-asked-questions-1)，检索 2026-12-27。
[^c4-S13]: Codecov Self-Hosted：[README](https://github.com/codecov/self-hosted)，检索 2026-12-27。
[^c4-S14]: pytest-cov：[Reporting](https://pytest-cov.readthedocs.io/en/latest/reporting.html)，检索 2026-12-27。
[^c4-S16]: Google Testing Blog：[Code Coverage Best Practices](https://testing.googleblog.com/2020/08/code-coverage-best-practices.html)，检索 2026-12-27。
[^c4-S17]: Coveralls Docs：[Getting Started](https://docs.coveralls.io/)，检索 2026-12-27。
[^c4-S18]: SonarQube Cloud Docs：[Test Coverage Overview](https://docs.sonarsource.com/sonarqube-cloud/analyzing-source-code/test-coverage/overview/)，检索 2026-12-27。

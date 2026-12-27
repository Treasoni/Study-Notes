# 第二章：Codecov 有什么用——四个看得见的价值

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

## 1. PR 评论：三个数字看懂这次改动

Codecov 会在 PR 里贴一条评论，概述这个 PR 对覆盖率的影响[^c2-S5]。评论里的覆盖率差写作 `absolute <relative> (change)`，例如 `35% <72%> (+4%)`[^c2-S3]：

| 位置 | 例子 | 怎么读 |
| --- | --- | --- |
| 项目覆盖率（absolute / head） | 35% | 改动后整个项目的行覆盖率是 35%[^c2-S3] |
| Patch 覆盖率（relative） | <72%> | 本次 PR 改动的那些行，有 72% 被测试覆盖[^c2-S3] |
| 变化（change） | (+4%) | 整个项目的覆盖率比 base 提升了 4 个百分点[^c2-S3] |

`ø` 表示「未受影响」或「没有变化」：比如只改了不计入覆盖率的文件，或覆盖率正好没变[^c2-S3]。评论的布局与触发条件可以在 `codecov.yml` 的 `comment` 键下调整[^c2-S5]。

## 2. 状态检查：让覆盖率变成 PR 上的「通过 / 失败」

Codecov 会写两个状态检查[^c2-S4][^c2-S10]：

- `codecov/project`：整个项目的覆盖率；如果用了 Flags / Components，就是对应分块的覆盖率[^c2-S10]。
- `codecov/patch`：只看本次 PR / commit 改动行的覆盖率；PR 里对比 head 与 base，commit 里对比上一个 commit[^c2-S10]。

常用配置项有 `target`（`auto` 表示以 base 覆盖率为目标，也可写 75%、100% 等具体值）、`threshold`（允许下降几个百分点仍算成功）、`informational`（只报告、不阻塞）[^c2-S4]。官方说状态检查「可用于阻断覆盖率不达标的 PR」[^c2-S4]。注意套餐差异：Team 计划只提供 patch 状态检查和 patch 评论，不提供 project coverage 相关检查 / 报告[^c2-S10][^c2-S1][^c2-S11]。

## 3. 趋势看板：看长期，也看哪些代码没被测

合并 PR 后，Codecov 看板能看覆盖率随时间变化的趋势、单个 commit / PR 的覆盖率，以及未测试代码的高亮覆盖视图[^c2-S1]。它有两条使用前提：看板只显示「上传过覆盖率报告」的 commit，刚接入时为空；按官方 FAQ，看板只展示近 6 个月的 commit[^c2-S10]。

## 4. 多语言、多报告合并与徽章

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

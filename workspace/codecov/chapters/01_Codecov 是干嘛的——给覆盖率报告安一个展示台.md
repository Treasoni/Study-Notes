# 第一章：Codecov 是干嘛的——给覆盖率报告安一个展示台

Codecov 是一个**代码覆盖率报告与跟踪服务**：它接收测试工具生成的覆盖率报告，解析、保存历史，再把「这次改动让覆盖率涨了还是跌了」展示到 Pull Request 里[^c1-S1][^c1-S2]。它自己不跑测试，也不生成覆盖率报告——这两件事分别由测试工具和 CI 完成[^c1-S10][^c1-S19]。

> [!tip] 大白话
> 把项目想成一家工厂：测试工具是质检员，跑完测试交出一张「体检报告」（哪些代码行被测过、哪些没有）；CI 是每天按时把质检做一遍的流水线；Codecov 是这张体检报告的「回收与展示中心」——它把报告收走，贴到评审者眼前。所以它不管「怎么测」，只管「测完的结果怎么让人看见」[^c1-S1][^c1-S2]。

## 它在工具链里的位置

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

## 先补一个词：覆盖率是什么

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

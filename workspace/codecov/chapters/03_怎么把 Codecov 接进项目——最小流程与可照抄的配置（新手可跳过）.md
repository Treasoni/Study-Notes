# 第三章：怎么把 Codecov 接进项目——最小流程与可照抄的配置（新手可跳过）

如果只是想搞懂 Codecov 是什么，这一章可以跳过；真要给自己的仓库接上时，照下面的顺序做。示例用 Python + GitHub Actions，其他语言只需要换掉生成覆盖率报告的那条命令。

## 前置准备

1. 仓库在 GitHub / GitLab / Bitbucket 上；GitHub 要先安装 Codecov GitHub App[^c3-S1][^c3-S8]。
2. 有一个会跑测试、能生成覆盖率报告的 CI 环境[^c3-S1]。
3. 在 Codecov 仓库配置页拿到 upload token，存成仓库 Secret `CODECOV_TOKEN`[^c3-S6][^c3-S8]。

Token 的规则先看清[^c3-S6][^c3-S9]：

| 仓库类型 / 分支 | 上传要不要 token |
| --- | --- |
| 私有仓库 | 全部上传都需要 |
| 公开仓库 · 受保护分支（如 `main`） | 默认需要（仓库所有者可关闭 token 验证） |
| 公开仓库 · 未保护分支（如 `forkname:main`） | 可无 token；Action v4+ 对 fork PR 支持 tokenless |

## 第 1 步：让测试工具生成覆盖率报告

pytest-cov 用 `--cov-report` 指定输出格式和路径，XML 报告写文件[^c3-S14]：

```bash
pytest --cov=app --cov-report=xml:coverage.xml
```

跑完后工作目录里会多出一个 `coverage.xml`，里面逐行记录哪些代码是 hit、哪些是 miss，这就是要交给 Codecov 的原料[^c3-S14]。

Jest 默认的 `coverageReporters` 已包含 `lcov`，跑 `jest --coverage` 就会生成 lcov 报告[^c3-S15]。

## 第 2 步：在 CI 里上传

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

## 第 3 步：按需写 `codecov.yml`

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

## 不想用 Codecov 时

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

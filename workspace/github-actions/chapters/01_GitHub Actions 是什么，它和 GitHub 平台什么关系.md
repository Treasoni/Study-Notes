## 1. GitHub Actions 是什么，它和 GitHub 平台什么关系

> **一句话看懂**：GitHub Actions 是 GitHub 自带的自动化平台——你把「什么时候做什么」写进仓库，仓库里一发生对应的事，GitHub 就自动在云端替你做完。

### 官方定义与说人话

官方定义偏技术，对照看：左列原文，右列说人话，遮住一列也能读懂 [S01][S13][S14]。

| 官方原文（逐字引用） | 说人话 |
| --- | --- |
| GitHub Actions is a continuous integration and continuous delivery (CI/CD) platform that allows you to automate your build, test, and deployment pipeline. [S01] | GitHub Actions 是一个 CI/CD 平台，能自动完成构建、测试、部署。CI/CD（持续集成与持续交付）指代码一改就自动检查、打包、发布；构建=源码变成可运行程序，测试=自动检查代码，部署=发布上线。 |
| GitHub Actions are packaged scripts to automate tasks in a software-development workflow in GitHub. [S13] | 它像一份「打包好的脚本」：把重复的开发任务自动执行掉。 |
| Automate, customize, and execute your software development workflows right in your repository with GitHub Actions. [S14] | 自动化、定制并执行软件开发流程，而且就在你的仓库里。 |

所以它像**建在仓库里的工厂流水线**：订单来了（push 代码或开 PR），流水线就照说明书开工，不用你守着电脑。

### 它和 GitHub 平台是什么关系？

GitHub 负责托管代码与协作（仓库、提交、PR、Issue）；Actions 是**内嵌在 GitHub 里的自动化引擎** [S01][S11]：

- **流程写在哪**：流程文件直接放进仓库，不用另配服务器（路径见第四章）[S11]。
- **什么时候跑**：仓库里的事就是触发信号，如 push 跑测试、PR 合并后部署；也可定时或手动 [S03][S11]。
- **在哪跑**：机器由 GitHub 提供（临时开的 Linux/Windows/macOS 虚拟机），也可自建服务器，叫 self-hosted runner（自建执行器）[S01]。

### 不用它 vs 用它

| 场景 | 不用 GitHub Actions | 用 GitHub Actions |
| --- | --- | --- |
| 改完 bug 提 PR | 自己拉代码、装依赖、跑测试，再告诉同事结果 | 一 push 或开 PR 就自动跑测试，日志在仓库 Actions 页面看 [S01][S03] |

### 不止 DevOps

官方明确说它「不止 DevOps（开发与运维协作）」：仓库里其他事件也能触发自动化流程，如新建 Issue 自动打标签 [S01]；凡「仓库里发生什么 → 自动做点什么」都能接。

## 参考来源

- [S01] Understanding GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/get-started/understand-github-actions
- [S03] Quickstart for GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/get-started/quickstart
- [S11] Workflows（概念） — GitHub 官方文档 — https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows
- [S13] How does GitHub Actions automate development tasks? — Microsoft Learn — https://learn.microsoft.com/en-us/training/modules/github-actions-automate-tasks/2-github-actions-automate-development-tasks
- [S14] GitHub Actions documentation — GitHub 官方文档 — https://docs.github.com/en/actions

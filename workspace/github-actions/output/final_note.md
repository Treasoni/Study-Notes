---
title: GitHub Actions 入门：它是什么、能干什么、怎么运转
tags:
  - github-actions
  - ci-cd
  - 自动化
  - 概念笔记
  - 入门
created: 2026-12-25
updated: 2026-12-25
status: 已完成
source_project: github-actions
note_type: 概念笔记
learning_depth: 入门
---

# GitHub Actions 入门：它是什么、能干什么、怎么运转

**目录**

- [[#1. GitHub Actions 是什么，它和 GitHub 平台什么关系]]
- [[#2. 它能干什么，六类典型用途与具体例子]]
- [[#3. 七个核心概念如何配合，把一次运行串起来]]
- [[#4. 一个最小 workflow 文件，逐段读懂官方示例]]
- [[#5. 免费额度、硬限制与常见误区，什么情况不适合用]]
- [[#参考来源]]

---

## 1. GitHub Actions 是什么，它和 GitHub 平台什么关系

> [!summary] 一句话看懂
> GitHub Actions 是 GitHub 自带的自动化平台——你把「什么时候做什么」写进仓库，仓库里一发生对应的事，GitHub 就自动在云端替你做完。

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

下一章：把这些场景按用途分成六类，逐类看具体例子。

## 2. 它能干什么，六类典型用途与具体例子

> [!summary] 一句话结论
> 只要需求能说成「仓库里发生某件事时，自动做某件事」，GitHub Actions 基本都能接；官方说法归并起来就是下面六类 [S01][S03][S10][S13]。

| 用途 | 什么时候跑 | 具体例子 |
| --- | --- | --- |
| ① CI 测试 | 每次 push、开 PR | 自动跑单元测试，在 Actions 页面查看通过或失败日志 [S01][S10] |
| ② 构建与发布产物 | push、创建 release（发布版本） | 打包代码，存成 artifact（产物，运行留下的文件），发布 Node.js 包或 Docker 镜像（打包好的运行环境） [S10][S13] |
| ③ 自动部署 | PR 合并后、创建 release 时 | 把最新代码部署到 GitHub Pages 或第三方平台 [S01][S03][S12] |
| ④ 定时任务 | 按时间表（`on.schedule`） | 每天定时跑一次完整测试，或每月自动建 issue [S02][S10] |
| ⑤ 仓库自动化 | 新建 issue、打标签、长期无活动 | 新 issue 自动打标签、自动关闭不活跃 issue [S10][S13] |
| ⑥ 代码安全扫描 | push、开 PR 或定时 | 扫描代码和依赖里已知的安全问题 [S03][S13] |

分类来自几处官方口径：定义里点名三个典型——为 PR 构建测试、发 release 时部署、新 issue 打标签 [S01][S11]；workflow（工作流，写在仓库里的自动化流程）模板分 CI、Deployments、Automation、Code Scanning、Pages 五类 [S03]；教程和 how-tos（操作指南）覆盖发布包、Docker 镜像、第三方平台部署、管理 issue [S10][S12]；微软的 Microsoft Learn 教程列出「代码写完到可用」的任务清单 [S13]。

### ① CI 测试：每次改代码都自动检查

官方 quickstart（快速入门）说的是「推送改动时跑测试」[S03]，教程为 Go、Java、Node.js、Python 等语言备好了现成写法 [S10]。
**场景**：改完 bug 提 PR，workflow 自动跑 `npm test`，通过或失败的结果和日志在仓库 Actions 页面查看。

### ② 构建与发布产物：把代码打成能拿走的东西

构建是把源码编译、打包成可运行的程序 [S13]。教程覆盖发布 Node.js、Java 包和推 Docker 镜像，也教了用 artifact 存取文件 [S10]；artifact 的完整定义见第三章。
**场景**：打 `v1.0` tag，workflow 自动打包成 zip 存成 artifact，运行记录里可下载 [S12]。

### ③ 自动部署：合并后直接上线

官方把「每次创建 release 时部署」列为典型用途 [S01]，quickstart 也提到把合并的 PR 部署到生产环境 [S03]；目的地可以是 GitHub Pages（GitHub 自带的网站托管）或第三方平台 [S03][S12]。
**场景**：博客仓库合并一个 PR 后，自动构建并发布到 GitHub Pages，几分钟后线上就是新文章。

### ④ 定时任务：不等人操作，到点就跑

工作流也能按时间表触发，写法是 `on.schedule`，语法留到第四章 [S02]；教程里的「按计划创建 issue」就是这类 [S10]，Microsoft Learn 也把定时间隔列为触发方式 [S13]。
**场景**：每天早上自动跑一遍完整测试，上班打开仓库的 Actions 页面就知道昨晚代码的状态。

### ⑤ 仓库自动化：把重复的「看仓库」动作交出去

这就是第一章说的「不止 DevOps」：官方例子是新建 issue 自动打标签 [S01]；Microsoft Learn 还提到给 PR 打标签、检查不活跃（stale）的 issue 和 PR [S13]；教程给出打标签、关闭不活跃 issue、加标签后自动评论、定时创建 issue 四个配方 [S10]。
**场景**：新 issue 一开自动贴 `bug` 标签，长期没人理的自动关闭，维护者不用每天翻列表。

### ⑥ 代码安全扫描：每次提交顺手查一遍漏洞

官方模板专门有 Code Scanning 一类 [S03]；Microsoft Learn 把它列进「代码写完到可用」清单：检查代码和依赖是否有已知安全问题 [S13]；how-tos 安全章节还涉及锁定 action 依赖和部署加固 [S12]。
**场景**：新引入的第三方库被自动扫描出已知漏洞并在结果里报出来，赶在合并前修掉。

### 小结：六类共用同一副骨架

六类的差别只在「什么时候跑」和「跑什么命令」，骨架都是同一个 workflow 文件；下一章拆开它的七个核心概念。

## 3. 七个核心概念如何配合，把一次运行串起来

> [!summary] 一句话看懂
> 仓库里的事件触发 workflow，workflow 把活拆成 job 交给 runner，job 里按顺序跑 step；action、secret、matrix、artifact 是让这套骨架更好用的零件 [S01][S11]。

### 先用一条工厂流水线摆好位置

> [!tip] 大白话
> 把仓库想成一家工厂：**事件**是订单来了（有人 push、开 PR、新开 issue）；**workflow** 是写在仓库里的岗位说明书；**job** 是说明书里的一个个工位；**step** 是工位上的工序；**runner** 是临时腾出来干活的机器；**action** 是现成的工具包；**secret** 是上锁的钥匙柜，放密码和令牌。

所以——说明书在官方术语里叫 workflow，工位叫 job，工序叫 step，机器叫 runner [S01]。比喻只帮你记关系：真实 runner 不是固定工位，每次运行都用新准备的虚拟机，跑完即弃 [S01]。secret 的用法与安全坑留到第五章。

### 九个名词扫盲表

| 术语 | 一句大白话 | 官方原意 |
| --- | --- | --- |
| workflow（工作流） | 写在仓库里的自动化流程说明书 | 用仓库中的 YAML 文件定义的可配置自动化流程，放在 `.github/workflows` 目录，一个仓库可以有多个 [S01][S11] |
| event（事件） | 触发开工的「订单」 | 仓库里发生的具体活动，如新建 PR、开 issue、push 提交；也可定时、通过 REST API 或手动触发 [S01][S11] |
| job（任务） | 流水线上的一个工位 | 在同一个 runner 上执行的一组 step；默认并行，用 `needs` 声明依赖后才等前一个完成 [S01][S02] |
| step（步骤） | 工位上的道道工序 | job 里按顺序执行的任务，写在 `steps` 下；用 `run` 跑命令，或用 `uses` 运行一个 action [S01][S02] |
| action（动作） | 现成的工具包 | 预定义、可复用的任务或代码集合，用来减少重复代码；可在 GitHub Marketplace 找，也可以自己写 [S01] |
| runner（执行器） | 临时腾出来的机器 | 触发后真正运行 workflow 的服务器，同一时间只跑一个 job；GitHub 提供托管虚拟机，每次运行都在新准备的虚拟机里 [S01][S09] |
| secret（密钥） | 上锁的钥匙柜 | 存放敏感值（如密码、令牌）的地方，在 workflow 中通过 `secrets` 上下文引用；未设置时取到空字符串 [S02][S06] |
| matrix（矩阵） | 一套工序多开几份 | 用变量组合把同一个 job 复制成多份，如按不同语言版本或操作系统各跑一遍 [S01][S02] |
| artifact（产物） | 运行留下的文件 | 运行中保存、可供下载或共享的数据，如打包结果（第二章已见）[S10] |

### 先记三条规则

**job 默认并行**，只有用 `needs` 声明依赖后才排队；**`matrix`** 按变量组合把同一 job 复制成多份，每份各占一台 runner；**step** 用 `run` 或 `uses`，按顺序跑并共享同一 job 的工作区 [S01][S02]。

### 一次运行怎么串起来

```text
事件 event（仓库活动 / 定时 / 手动 / API）
   │ 带 commit SHA 和 Git ref
   ▼
GitHub 在对应 commit/ref 的 .github/workflows 里找 on: 匹配的文件
   │ 找到就触发运行，并使用该 commit 对应的 workflow 版本
   ▼
workflow ──按 jobs 拆──► job（默认并行；有 needs 才串行）
   │                        │ 按 runs-on 分配
   │                        ▼
   │                    runner（新虚拟机，同时只跑一个 job）
   │                        │ 按 steps 顺序执行
   ▼                        ▼
matrix 把同一 job 复制多份 ─► step（run 命令 / uses action）──► 日志
```

1. **事件发生**：仓库出现活动，自带 commit SHA 和 Git ref [S11]。
2. **找文件、定版本**：GitHub 在对应 commit/ref 的 `.github/workflows` 里找 `on:` 匹配的文件，匹配才触发（有的还要求文件在默认分支上），并使用该 commit/ref 里的 workflow 版本，不会用你本地未提交的改动 [S11]。
3. **派机器**：按 `runs-on` 分配 runner，每个 runner 同一时间只跑一个 job [S01][S02]。
4. **开工**：job 按 `steps` 顺序执行，每步是 `run` 命令或 `uses` action [S01][S02]。
5. **留下结果**：每个 step 的处理过程可在仓库顶部的 Actions 页面查看 [S03]；要带走的文件可存成 artifact [S10]。

### 最小基本件与「谁包含谁」

一个 workflow 至少要有 **≥1 个触发事件**（`on:`）和 **≥1 个 job**（用 `runs-on` 指定 runner，且至少有 1 个 step）[S11]。落到「谁包含谁」：

| 谁 | 包含 / 依赖 | 记法 |
| --- | --- | --- |
| 仓库 | 多个 workflow 文件 | 都放在 `.github/workflows` 下 [S01][S11] |
| workflow | ≥1 个 event（`on:`）+ ≥1 个 job | 少一样都不成立 [S11] |
| job | 一组顺序 step + 一台 runner（`runs-on`） | 默认并行，`needs` 管先后 [S01][S02] |
| step | 一条 `run` 命令或一个 `uses` action | 二选一，按顺序跑 [S01][S02] |
| runner | 一次只跑一个 job 的机器 | 每次运行都是新虚拟机 [S01] |

下一章：把这份关系放进一个真实的最小文件里读。

## 4. 一个最小 workflow 文件，逐段读懂官方示例

> [!summary] 一句话看懂
> 最小 workflow 文件就是仓库里 `.github/workflows/` 下的一份 YAML：用 `on:` 写「什么时候跑」，用 `jobs:` 写「跑什么」；官方最小构成是至少 1 个触发事件 + 至少 1 个 job（指定 runner，且至少有 1 个 step），quickstart 的示例刚好把这两块都演了一遍 [S03][S11]。

> [!tip] 两个入口
> **只想看懂** → 跳过代码块，直接读「逐段拆解」；**想动手** → 照抄「完整示例」提交到仓库 [S03]。

### 文件放哪、叫什么名字

- 必须放在仓库根目录的 `.github/workflows/` 下，GitHub 只在这个目录里找 workflow 文件 [S03]。
- 文件名随意，扩展名须为 `.yml` 或 `.yaml`（YAML 是常用配置文件格式）；官方示例叫 `github-actions-demo.yml`，改成 `ci.yml` 一样能跑 [S03]。
- 在 GitHub 网页上新建文件时，文件名直接填 `.github/workflows/github-actions-demo.yml`，GitHub 会顺带建好两层目录 [S03]。
- 文件要提交进仓库才生效；向分支提交这个文件会触发 `push` 事件并运行它 [S03][S11]。

### 完整示例：官方 quickstart 原文（新手可跳过）

下面代码块逐字照抄 S03「Creating your first workflow」，首行注释标出它该放的位置。不抄代码也能看懂，下一节逐段讲 [S03]。

```yaml
# 文件路径：.github/workflows/github-actions-demo.yml
name: GitHub Actions Demo
run-name: ${{ github.actor }} is testing out GitHub Actions 🚀
on: [push]
jobs:
  Explore-GitHub-Actions:
    runs-on: ubuntu-latest
    steps:
      - run: echo "🎉 The job was automatically triggered by a ${{ github.event_name }} event."
      - run: echo "🐧 This job is now running on a ${{ runner.os }} server hosted by GitHub!"
      - run: echo "🔎 The name of your branch is ${{ github.ref }} and your repository is ${{ github.repository }}."
      - name: Check out repository code
        uses: actions/checkout@v6
      - run: echo "💡 The ${{ github.repository }} repository has been cloned to the runner."
      - run: echo "🖥️ The workflow is now ready to test your code on the runner."
      - name: List files in the repository
        run: |
          ls ${{ github.workspace }}
      - run: echo "🍏 This job's status is ${{ job.status }}."
```

### 逐段拆解

1. **`name` 和 `run-name`**：`name` 是工作流名字，显示在仓库 Actions 页左侧列表（这里是「GitHub Actions Demo」）[S03]；`run-name` 是本次运行显示的名字，示例写成触发人加上「is testing out GitHub Actions」。`${{ github.actor }}` 这类 `${{ }}` 是表达式，运行时替换成实际值，如触发人 `github.actor`、事件名 `github.event_name`、分支 `github.ref` [S03]。
2. **`on: [push]`**：触发条件，方括号里列事件；有多个事件时任意一个发生就触发 [S08]。这里的意思是「有人往仓库 push 就运行」，只写一个事件时也可以简写成 `on: push` [S03][S08]。
3. **`jobs` 下的 `Explore-GitHub-Actions`**：`jobs` 下每个键是一个 job 的 ID（可自取名字）；一个 job 就是一组在同一台 runner 上顺序执行的 step [S01][S02]。`runs-on: ubuntu-latest` 指定用哪类执行器：GitHub 托管的 Ubuntu 最新稳定版虚拟机；换成 Windows 或 macOS 只改这个标签 [S01][S02]。
4. **`steps` 里的两种写法**：每条 `-` 是一个 step，二选一——`run:` 用系统 shell 跑命令行（示例里是几条 `echo`），`uses:` 运行一个 action（示例里是 `actions/checkout@v6`）[S01][S02]。可选的 `name:` 给 step 起显示名（如 `Check out repository code`），不写时默认用 `run` 命令的文本 [S02]；`run: |` 表示下面几行命令放在同一个 shell 里执行 [S02]。

### 三种触发方式

`on:` 不只认 `push`，常见三类 [S01][S11]：

| 触发方式 | 怎么写 | 要点 |
| --- | --- | --- |
| 仓库事件 | `on: [push]`、开 PR、新建 issue 等 | 如向默认分支 push、创建 release、打开 issue；可列多个，任一命中就触发 [S08][S11] |
| 定时 | `on.schedule` + `cron` | 用 POSIX cron 语法（五个字段依次是分、时、日、月、周）；默认按 UTC，也可指定 IANA 时区；最短间隔 5 分钟；跑在默认分支的最新提交上 [S02] |
| 手动 | `on.workflow_dispatch` | 在 Actions 页面手动点运行；可定义 `inputs` 收集参数，但文件须在默认分支上才收得到手动事件 [S02][S08] |

### 为什么先 `checkout`，提交后去哪看

runner 每次运行都是新开的虚拟机，默认没有你的仓库文件 [S01]；`actions/checkout@v6` 是官方 action，作用是把仓库代码拉到 runner 的工作目录，后面步骤才能读到文件（示例里随后用 `ls ${{ github.workspace }}` 列文件）[S01][S03]。示例前三条 `echo` 只是打印事件名、执行器系统、分支和仓库，不需要仓库文件；从 checkout 起，后续步骤才能读代码 [S03]。提交文件后，打开仓库顶部的 **Actions** → 左侧点工作流名 → 点一次运行 → 在 All jobs 下点 job，就能展开每个 step 看日志 [S03]。从 PR 分支提交的，提交本身同样会触发 `push` 事件并运行一次 [S03]。

### 两个容易忽视的细节

- **`uses` 要写版本**：`actions/checkout@v6` 里的 `@v6` 是版本引用，也可以写具体 tag（如 `v6.2.0`）、分支（`main`）或 commit SHA。官方强烈建议写版本，不写可能因 action 作者更新而弄坏你的 workflow；写 commit SHA 最稳、最安全，写主版本 tag 通常能兼顾兼容与关键修复，但是否如此由 action 作者决定 [S02]。
- **step 互相独立，但共享工作区**：每个 step 在 runner 上各自独立的进程里跑，所以前一步改的环境变量不会带到下一步；但同一 job 的 step 共用这台 runner 的工作区和文件，所以 checkout 下来的代码下一步能直接用 [S01][S02]。

### 写 YAML 的缩进提醒（非官方来源，写作经验）

> [!warning] 非官方来源，写作经验
> 下面不是 GitHub 官方原文，是写 YAML 的常见经验：用空格缩进、不要用 Tab；通常每层缩进 2 个空格，同层对齐（`steps` 下每条 `-` 对齐，`uses`/`run` 比 `-` 再缩进两格）；冒号后留一个空格。缩进错了，GitHub 解析文件时会报错。

读到这里，你已经能看懂一个最小的 workflow 文件；下一章看免费额度、硬限制和常见误区。

## 5. 免费额度、硬限制与常见误区，什么情况不适合用

> [!summary] 一句话看懂
> 公开仓库用标准 GitHub-hosted runner 免费，self-hosted runner（自建执行器）也免费；私有仓库按账号套餐每月含一定额度，超出才计费 [S04]。再记住几条硬限制和安全底线，就能判断一个需求适不适合交给 GitHub Actions。

### 费用与额度

费用结论先记住三句 [S04]：

- **公开仓库**用标准 GitHub-hosted runner（GitHub 托管的执行器）：免费。
- 用 **self-hosted runner**：免费（机器和运维成本自己出）。
- **私有仓库**：按账号套餐每月含存储和计算额度，超出部分计费。

常用额度与限制见下表 [S05]：

| 项目 | Free | Pro | Team | Enterprise Cloud |
| --- | --- | --- | --- | --- |
| 每月含计算额度 | $12 | $18 | $18 | $300 |
| Artifact 存储 | 500 MB | 1 GB | 2 GB | 50 GB |
| Cache 存储（每仓库） | 10 GB | 10 GB | 10 GB | 10 GB |
| 总并发 job 上限 | 20 | 40 | 60 | 500 |
| macOS 并发 job 上限 | 5 | 5 | 5 | 50 |

> [!warning] 数字有时效
> 数字为官方页面检索日 2026-12-25 的值，官方注明限制可能变动，**以官方当前页面为准** [S05]。

几条硬限制（同样以官方当前页面为准）[S05]：

| 硬限制 | 值 |
| --- | --- |
| 单个 job 执行时长 | GitHub-hosted 6 小时；self-hosted 5 天 |
| 一次 workflow run 最长 | 35 天（含执行、等待与审批时间） |
| matrix 最多生成的 job 数 | 256 个 / workflow run |
| workflow 文件大小 | 500 KB / 文件，超过不启动运行 |
| 每个 run 最多重跑 | 50 次 |

### 最小安全认知

- **secret（密钥，第三章提过「上锁的钥匙柜」）**：用来存密码、令牌等敏感信息，可设在组织、仓库或环境级别；只有 workflow 里显式引用时才能读到。环境级 secret 还能设置 required reviewers（必需审批人），批准后才可访问 [S06]。
- **GITHUB_TOKEN**：每个 job 开始时 GitHub 自动生成的一枚临时令牌，方便 workflow 认证；它的权限**只限当前仓库**，job 结束即过期 [S07]。
- **`permissions` 最小权限**：在 workflow 里用 `permissions` 给各项权限（如 `contents`、`issues`、`pull-requests`）指定 `read`、`write` 或 `none`。要注意：**一旦指定了任一权限，未指定的权限项默认全部设为 `none`** [S02][S07]。
- **不会无限套娃**：用 `GITHUB_TOKEN` 做的事（如 push 代码）所触发的事件，通常**不会**再产生新的 workflow run；例外是 `workflow_dispatch`、`repository_dispatch` 一定会触发，以及 `pull_request` 的 `opened`、`synchronize`、`reopened` 会以「需审批」状态触发 [S07]。

### 六个常见误区

1. **以为只能做 CI/CD**：官方明确说它不止 DevOps，仓库里其他事件（如新建 issue）也能触发 [S01]。
2. **以为免费只在公开仓库**：私有仓库也有每月含额度，超出才计费 [S04]。
3. **以为文件放好就会跑**：要仓库事件命中文件里 `on:` 写的触发条件才会运行 [S11]。
4. **`uses` 不写版本**：第四章提过，action 作者更新可能弄坏你的 workflow，写版本（最好是 commit SHA）更稳 [S02]。
5. **改了环境变量想传给下一个 step**：每个 step 在独立进程里跑，环境变量修改不会保留到下一步（同一 job 的 step 只共享工作区文件）[S02]。
6. **cron 按本地时间、想多密都行**：第四章提过，定时默认按 UTC，最短间隔 5 分钟 [S02]。

### 什么情况下不适合用（经验判断，非官方口径）

下面 4 条不是官方页面的结论，是按上面的硬限制和运行方式做的经验判断：

| 情况 | 为什么 |
| --- | --- |
| 需要长时间常驻的服务 | GitHub-hosted 单 job 最多 6 小时，到点会被终止 [S05] |
| 强交互的 GUI 操作 | 托管 runner 跑的是无人值守脚本，没人点鼠标、看界面 |
| 需要固定内网或特殊硬件环境 | 托管 runner 是临时开的云端虚拟机，碰不到你内网的机器或特定硬件 |
| 完全不能联网的敏感环境 | 运行通常要从 GitHub 拉代码、装依赖，联网是常态 |

读到这里，五个核心问题就全走完了。合上笔记，试着用一两句话回答验收问题：它是什么、能干什么、最小 workflow 长什么样、什么需求不适合用、公开和私有仓库的免费额度差在哪——哪条答不上来，就回到对应章节再看一遍。

## 参考来源

- [S01] Understanding GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/get-started/understand-github-actions
- [S02] Workflow syntax for GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- [S03] Quickstart for GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/get-started/quickstart
- [S04] Billing and usage — GitHub 官方文档 — https://docs.github.com/en/actions/concepts/billing-and-usage
- [S05] Actions limits — GitHub 官方文档 — https://docs.github.com/en/actions/reference/limits
- [S06] Secrets（Security 概念） — GitHub 官方文档 — https://docs.github.com/en/actions/concepts/security/secrets
- [S07] GITHUB_TOKEN（Security 概念） — GitHub 官方文档 — https://docs.github.com/en/actions/concepts/security/github_token
- [S08] Triggering a workflow — GitHub 官方文档 — https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow
- [S09] GitHub Actions Runners — GitHub 官方文档 — https://docs.github.com/en/actions/concepts/runners
- [S10] Tutorials for GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/tutorials
- [S11] Workflows（概念） — GitHub 官方文档 — https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows
- [S12] How-tos for GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/how-tos
- [S13] How does GitHub Actions automate development tasks? — Microsoft Learn — https://learn.microsoft.com/en-us/training/modules/github-actions-automate-tasks/2-github-actions-automate-development-tasks
- [S14] GitHub Actions documentation — GitHub 官方文档 — https://docs.github.com/en/actions

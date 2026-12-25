## 4. 一个最小 workflow 文件，逐段读懂官方示例

**一句话看懂**：最小 workflow 文件就是仓库里 `.github/workflows/` 下的一份 YAML：用 `on:` 写「什么时候跑」，用 `jobs:` 写「跑什么」；官方最小构成是至少 1 个触发事件 + 至少 1 个 job（指定 runner，且至少有 1 个 step），quickstart 的示例刚好把这两块都演了一遍 [S03][S11]。

> 两个入口：**只想看懂** → 跳过代码块，直接读「逐段拆解」；**想动手** → 照抄「完整示例」提交到仓库 [S03]。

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

下面不是 GitHub 官方原文，是写 YAML 的常见经验：用空格缩进、不要用 Tab；通常每层缩进 2 个空格，同层对齐（`steps` 下每条 `-` 对齐，`uses`/`run` 比 `-` 再缩进两格）；冒号后留一个空格。缩进错了，GitHub 解析文件时会报错。

读到这里，你已经能看懂一个最小的 workflow 文件；下一章看免费额度、硬限制和常见误区。

## 参考来源

- [S01] Understanding GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/get-started/understand-github-actions
- [S02] Workflow syntax for GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- [S03] Quickstart for GitHub Actions — GitHub 官方文档 — https://docs.github.com/en/actions/get-started/quickstart
- [S08] Triggering a workflow — GitHub 官方文档 — https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow
- [S11] Workflows（概念） — GitHub 官方文档 — https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows

## 学习笔记大纲：《GitHub Actions 入门：它是什么、能干什么、怎么运转》

> 笔记类型：概念笔记（结构：概览 → 典型用途 → 核心概念 → 最小示例 → 延伸与边界）
> 预计总篇幅：约 5,550 字（落在意图要求的 4,000–6,000 字区间）
> 章节数：5
> 对应核心问题：第一章 → 问题 1；第二章 → 问题 2；第三章 → 问题 3；第四章 → 问题 4；第五章 → 问题 5
> 写作档位：入门优先（`note-style.md` 全套契约：结论先行、比喻先于术语、术语首次出现即解释、概念与代码分离、抽象概念给可见落点）
> 输出位置：仅工作区成稿（`output/final_note.md`），不发布到 Obsidian、不写 MOC

### 第一章：GitHub Actions 是什么，它和 GitHub 平台什么关系
- **篇幅**：约 1,000 字（重点章，开篇 300 字内要立住「一句话看懂」）
- **覆盖要点**：
  - 结论先行：开篇 3 句内给出「一句话看懂」——GitHub 官方定义（CI/CD 平台，自动化 build/test/deploy）+ 一句大白话（把要做的事写成脚本，交给 GitHub 在云端跑）；CI/CD、构建、部署首次出现各给一句白话
  - 它和 GitHub 平台的关系：GitHub 负责托管代码与协作（仓库、提交、PR、Issue），Actions 是内嵌在其中的自动化引擎——流程文件直接放在仓库里，仓库里发生的事就是触发信号；执行机器由 GitHub 提供（Linux / Windows / macOS 虚拟机，或自建 self-hosted runner）
  - 不止 DevOps：新建 issue 也能触发工作流（如自动打标签），说明它覆盖「仓库里能想到的自动化」，而非只服务于构建部署
  - 可见落点：「不用它 vs 用它」场景对照表（改 bug → 提 PR：手动拉代码跑测试 vs 推送后自动跑并回贴结果）
  - 官方原文与说人话两列对照表（S01「Overview」的定义句、S13 的 packaged scripts 表述），原文逐字、中文另列
  - 引用 S14 顶栏文案说明官方定位：就在你的仓库里自动化、定制、执行软件开发工作流
- **素材引用**：S01「Overview」「Workflows」, S03「Introduction」, S11「About workflows」, S13「What is GitHub Actions?」, S14 顶栏文案
- **代码示例**：无
- **写作提示**：比喻用「工厂流水线 / 订单来了」；不要一上来讲 YAML 或术语；费用与安全不在这里展开（留给第五章）。

### 第二章：它能干什么，六类典型用途与具体例子
- **篇幅**：约 1,250 字（重点章，用户核心诉求「能干什么」）
- **覆盖要点**：
  - 先给结论句 + 六类用途总览表（用途 | 什么时候跑 | 具体例子），再每类展开 2–3 句；每类都配一个「明天就能用上」的小场景
  - ① CI 测试：push / PR 时自动跑单测、集成测试，结果标红标绿；② 构建与发布产物：打包、存 artifact、发 release、推 Docker 镜像；③ 自动部署：合并后部署到 Pages / 服务器 / 第三方平台；④ 定时任务：cron 每日构建、每月提醒；⑤ 仓库自动化：新 issue 打标签、关闭不活跃 issue、自动评论、定时建 issue；⑥ 代码安全扫描：code scanning 模板
  - 官方点名的三类典型（为 PR 构建和测试、发 release 时部署、新 issue 打标签）；官方模板五类（CI、Deployments、Automation、Code Scanning、Pages）；官方教程与 how-tos 的场景索引；Microsoft Learn 的「代码写完到可用」任务清单作交叉验证
  - artifact（产物）首次出现只用一句白话带过，完整定义留给第三章名词扫盲表
- **素材引用**：S01「Workflows」, S03「Using workflow templates」, S10, S11「About workflows」, S12, S13「Use workflow automation to decrease development time」, S02「on.schedule」（仅说明定时能力）
- **代码示例**：无
- **写作提示**：不贴完整 YAML；定时能力只一句带过 `on.schedule`，语法放第四章；可选地一句话提到工作区已有 `workspace/fuwari-astro-github-deploy` 的 Astro 自动部署笔记作为真实场景，但只作举例、不作来源引用、不写死链接。

### 第三章：七个核心概念如何配合，把一次运行串起来
- **篇幅**：约 1,150 字（适中，重点是关系清楚而不是穷举语法）
- **覆盖要点**：
  - 用「工厂流水线」类比串起七个概念：事件 = 订单来了，workflow = 岗位说明书，job = 工位，step = 工序，runner = 临时腾出来的机器，action = 现成的工具包，secret = 上锁的钥匙柜；比喻后逐一回到官方术语
  - 名词扫盲表（9 行）：workflow、event、job、step、action、runner、secret、matrix、artifact——每行一句白话 + 一句官方原意
  - workflow：YAML 文件、位于 `.github/workflows`、一个仓库可以有多个；event：仓库活动（push、PR、issue 等）+ 定时 + 手动 + API；job：同一 runner 上顺序执行的 step 组，默认并行、用 `needs` 声明依赖后才串行，`matrix` 用变量组合复制 job；step：`run` 跑命令或 `uses` 调 action；action：可复用的扩展（Marketplace / 自己写）；runner：触发后临时起的虚拟机，每个 runner 同一时间只跑一个 job
  - 「一次运行怎么串起来」：事件发生 → GitHub 在对应 commit/ref 的 `.github/workflows` 中找 `on:` 匹配的 workflow → 触发运行（使用该 commit 对应的 workflow 版本）→ 分配 runner → 跑 job → 跑 step → 产出日志
  - 最小基本件：至少 1 个触发事件 + 至少 1 个 job（指定 runner，至少 1 个 step）
  - 可见落点：一张关系图（Mermaid 或纯文本箭头图）+ 一张「谁包含谁」对照表
- **素材引用**：S01「Overview」「Workflows」「Events」「Jobs」「Runners」「Actions」, S11「Workflow basics」「Workflow triggers」, S02「jobs」「jobs.<job_id>.needs」「jobs.<job_id>.strategy.matrix」「jobs.<job_id>.steps」「jobs.<job_id>.runs-on」, S09（runner 概念索引页，只引可核对原文句）
- **代码示例**：无（只用字段名行内标注，不放完整 YAML）
- **写作提示**：secret 在这里只解释「是什么」，用法与安全坑留给第五章；自定义 Action 开发在排除项中，只在概念层说「可以自己写」。

### 第四章：一个最小 workflow 文件，逐段读懂官方示例
- **篇幅**：约 1,150 字（其中完整示例本身约 55 字，其余为逐段解释；概念说明约 600 字）
- **覆盖要点**：
  - 文件放哪：`.github/workflows/` 目录下，文件名任意，扩展名须为 `.yml` 或 `.yaml`；提交到仓库后 GitHub 才能识别
  - 先展示完整示例（S03 官方 quickstart 的 `github-actions-demo.yml` 原文，文件名沿用官方名；可顺带说明文件名可任意取，比如 `ci.yml`），再逐段解释：`name` / `run-name`、`on: [push]`、`jobs.<id>.runs-on: ubuntu-latest`、`steps` 里 `run:`（shell 命令）与 `uses: actions/checkout@v6`（复用官方 action）、为什么第一步要先 checkout、提交后在 Actions 页面看每一步日志
  - 触发方式三兄弟：仓库事件（push、PR 等）、定时 `on.schedule`（POSIX cron，默认 UTC，最短间隔 5 分钟，跑在默认分支最新提交上）、手动 `on.workflow_dispatch`（可定义 inputs）
  - `uses` 写版本的必要性：tag / 分支 / commit SHA，SHA 最稳最安全；不写版本可能因 action 作者更新而弄坏 workflow
  - step 互相独立：各自在独立进程里跑，环境变量修改不跨 step 保留；但同一 job 内的 step 共享 runner 上的工作区和文件
  - YAML 缩进易错点提醒（写作经验，标注为非官方来源）
  - 全节代码标注「新手可跳过」——不抄代码也能读懂每段在干什么
- **素材引用**：S03「Creating your first workflow」「Viewing your workflow results」, S02「jobs.<job_id>.steps」「jobs.<job_id>.steps[*].uses」「on.schedule」「on.workflow_dispatch」, S01「Jobs」, S11「Workflow basics」, S08（触发方式入口页）
- **代码示例**：有（完整最小 workflow 文件 + 逐段注释，沿用 S03 官方示例与 `actions/checkout@v6` 版本号）
- **写作提示**：章首给读者两个入口「只想看懂 → 看逐段解释；想动手 → 照抄提交」；不要把概念段和代码段互相打断，代码集中在本章后半并标可跳过。

### 第五章：免费额度、硬限制与常见误区，什么情况不适合用
- **篇幅**：约 1,000 字（简述，以表格和清单为主）
- **覆盖要点**：
  - 费用结论先行：公开仓库用标准 GitHub-hosted runner 免费；self-hosted runner 免费；私有仓库按账号套餐含每月额度，超出计费
  - 额度与限制表（只留常用项）：计算额度（Free $12、Pro $18、Team $18、Enterprise Cloud $300）、Artifact 存储（Free 500 MB、Pro 1 GB、Team 2 GB、Enterprise Cloud 50 GB）、Cache 每仓库 10 GB、并发上限（Free 20 / Pro 40 / Team 60 / Enterprise 500；macOS Free/Pro/Team 5、Enterprise 50）、硬限制（单 job 6 小时 GitHub-hosted / 5 天 self-hosted；workflow run 最长 35 天；matrix ≤ 256 个 job；workflow 文件 ≤ 500 KB；每个 run 最多重跑 50 次）；注明「以官方当前页面为准，检索日 2026-12-25」
  - 最小安全认知：secret（存敏感信息，只在 workflow 显式引用时才能读到；可设组织 / 仓库 / 环境级）、GITHUB_TOKEN（每个 job 开始时自动生成唯一令牌，权限仅限当前仓库，job 结束即过期）、`permissions` 最小权限（指定任一权限时，未指定的默认设为 none）、GITHUB_TOKEN 触发的事件通常不再产生新的 workflow run（防递归）
  - 常见误区清单（逐条标来源）：① 以为只能做 CI/CD（仓库事件都能触发）；② 以为免费只在公开仓库（私有仓库有含额度）；③ 以为文件放好就会跑（要事件匹配 `on`）；④ `uses` 不写版本可能被上游更新弄坏；⑤ 改了环境变量想传给下一个 step（不保留）；⑥ cron 按 UTC、最短 5 分钟
  - 「什么情况下不适合用」4 条经验判断（明确标注非官方口径）：需要长时间常驻的服务（超过 6 小时上限）、强交互的 GUI 操作、需要固定内网或特殊硬件环境、完全不能联网的敏感环境
- **素材引用**：S04「About billing for GitHub Actions」, S05「Job concurrency limits for GitHub-hosted runners」「Existing system limits」「Workflow file size」「Storage limits for all GitHub-hosted runners」, S06「About secrets」「Organization-level secrets」, S07「About the GITHUB_TOKEN」「When GITHUB_TOKEN triggers workflow runs」, S02「permissions」「on.schedule」, S01「Overview」
- **代码示例**：无（以表格为主；`permissions` 最多给行内字段名，不贴完整 YAML）
- **写作提示**：数字必须带检索日期与「以官方页面为准」；误区和不适合场景要区分「官方来源」与「经验判断」，不冒充官方口径；「单 job 6 小时」和「公开免费 / 私有有额度」必须出现，对应验收要求 4。

## 学习路径说明

### 前置要求
- 会 Git 和 GitHub 的基本操作：clone、commit、push，会开 PR，会在网页上浏览仓库
- 不需要任何 CI/CD 或 YAML 经验：CI/CD、YAML、cron 等词第一次出现时都会用一句白话解释

### 学完能做什么
- 用一两句话向别人解释 GitHub Actions 是什么、解决什么问题（对应验收要求 1）
- 说出至少 5 类典型用途，并各举一个具体场景（对应验收要求 2）
- 看懂一个 `.github/workflows/*.yml` 最小示例，指出触发条件、job、step 分别在哪（对应验收要求 3）
- 判断一个需求适不适合用 GitHub Actions，知道公开 / 私有仓库的免费额度差异（对应验收要求 4）

### 建议学习顺序
- 第一章 → 第二章（约 20 分钟）：先建立「是什么 + 能干什么」的直觉，这是本笔记的主线
- 第三章（约 15 分钟）：用扫盲表和关系图把七个术语的配合关系理顺
- 第四章（约 20 分钟，动手部分可跳过）：对照完整文件逐段读，不抄代码也能完成
- 第五章（约 10 分钟）：先记住「公开仓库免费、私有仓库有额度、单 job 最长 6 小时」3–5 条，其余用时再查
- 全程约 1 小时；读完后合上笔记，试着回答四个验收问题，答不上来再回看对应章节

## 写作约定与已知缺口

- **问题覆盖**：5 个核心问题各对应一章，无遗漏；排除项全部不写（自定义 Action 开发教程、GitHub Enterprise、GitHub API/GraphQL、与其他 CI 工具的逐项对比），动作/action 只在概念层提「可以自己写」
- **深度配比**：第一章、第二章为重点（合计约 2,250 字，约 41%）；第三章、第四章适中（合计约 2,300 字）；第五章简述（约 1,000 字，以表格承载）
- **已知缺口与标注要求**：
  - 「什么情况下不适合用」官方无集中表述，属于经验判断，正文须明确标注，不冒充官方口径
  - 中文官方文档（`docs.github.com/zh/actions/...`）未抓取核对，正文链接一律用英文官方页
  - S09、S11、S12、S14 为概念 / 索引页，只引其中可核对的原文句，不外推到未抓取的子页
  - 触发频率、排队等偏运维的限制未纳入，限制表只保留最常用的 5 条
  - 所有额度数字为检索日 2026-12-25 的官方页面值，正文须写「以官方当前页面为准」
- **篇幅**：章节预算为写作参考，正文合计应落在 4,000–6,000 字；如需微调，优先压缩第五章，不削减第一章和第二章
- **查重**：P0 已记 CREATE 新建；P3 阶段查重由父级用 `knowledge:search --stage outline` 生成 `overlap_outline.md`，本大纲未引用既有成稿为知识来源

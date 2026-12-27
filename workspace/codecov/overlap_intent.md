# 笔记重合检查

Codecov 代码覆盖率 覆盖率报告 PR 状态检查 CI 是什么 有什么用 什么时候用

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/github-actions/output/final_note.md:72 · 2. 它能干什么，六类典型用途与具体例子
匹配词：ci、pr、么时、什么、代码、时候、是什

> | 用途 | 什么时候跑 | 具体例子 |
> | --- | --- | --- |
> | ① CI 测试 | 每次 push、开 PR | 自动跑单元测试，在 Actions 页面查看通过或失败日志 [S01][S10] |
> | ② 构建与发布产物 | push、创建 release（发布版本） | 打包代码，存成 artifact（产物，运行留下的文件），发布 Node.js 包或 Docker 镜像（打包好的运行环境） [S10][S13] |
> | ③ 自动部署 | PR 合并后、创建 release 时 | 把

## /Users/zhqznc/Documents/项目/workspace/cdn-site-basics/output/final_note.md:240 · 第四章：什么时候值得用，什么时候不必用
匹配词：么时、么用、什么、时候、是什、有什

> CDN 不是「一开就快」的开关，更像给网站加一层前置仓：常用货放近处，冷门货仍要从总仓调，而且这层仓要额外维护。要不要上 CDN，先看清代价，再按场景判断。

## /Users/zhqznc/Documents/项目/workspace/cdn-site-basics/output/final_note.md:149 · 2.4 缓存什么时候过期，怎么清
匹配词：么时、么用、什么、时候、是什、有什

> - **TTL（Time To Live，缓存有效期）**：例如 CloudFront 默认在边缘节点保留 24 小时，可设为 0 秒，无最大上限[^c2-s3]。
> - **驱逐（eviction）**：缓存快满时移除部分资源，不必等过期[^c2-s5]。
> - **主动清除（purge / invalidation）**：主动删除某个缓存资源，让它下次重新回源[^c2-s4][^c2-s5]。
> - **分层缓存（tiered caching）**：部分 CDN 在边缘与源站之间有更大的区域级缓存；边缘未命中先去那里

## /Users/zhqznc/Documents/项目/workspace/github-actions/output/final_note.md:85 · ① CI 测试：每次改代码都自动检查
匹配词：ci、pr、什么、代码、是什、检查

> 程为 Go、Java、Node.js、Python 等语言备好了现成写法 [S10]。
> **场景**：改完 bug 提 PR，workflow 自动跑 `npm test`，通过或失败的结果和日志在仓库 Actions 页面查看。

## /Users/zhqznc/Documents/项目/workspace/cdn-site-basics/output/final_note.md:23 · 目录
匹配词：么时、么用、什么、时候、是什、有什

> - [[#第一章：CDN 站点到底是什么]]
>   - [[#1.1 正式定义：一张离用户更近的服务器网络]]
>   - [[#1.2 「CDN 站点」这个词从哪来]]
>   - [[#1.3 它不是虚拟主机]]
> - [[#第二章：一次请求怎么走]]
>   - [[#2.1 接入的第一步：改 DNS]]
>   - [[#2.2 一条请求的五步旅程]]
>   - [[#2.3 命中与未命中：一张对照表]]
>   - [[#2.4 缓存什么时候过期，怎么清]]
>   - [[#2.5 怎么找到「最近」的节点]]
> - [[#第三章：CD

## /Users/zhqznc/Documents/项目/workspace/github-actions/output/final_note.md:51 · 它和 GitHub 平台是什么关系？
匹配词：ci、pr、么时、什么、时候、是什

> - **流程写在哪**：流程文件直接放进仓库，不用另配服务器（路径见第四章）[S11]。
> - **什么时候跑**：仓库里的事就是触发信号，如 push 跑测试、PR 合并后部署；也可定时或手动 [S03][S11]。
> - **在哪跑**：机器由 GitHub 提供（临时开的 Linux/Windows/macOS 虚拟机），也可自建服务器，叫 self-hosted runner（自建执行器）[S01]。

## /Users/zhqznc/Documents/项目/workspace/github-actions/output/final_note.md:81 · 2. 它能干什么，六类典型用途与具体例子
匹配词：ci、pr、什么、代码、是什、覆盖

> 分类来自几处官方口径：定义里点名三个典型——为 PR 构建测试、发 release 时部署、新 issue 打标签 [S01][S11]；workflow（工作流，写在仓库里的自动化流程）模板分 CI、Deployments、Automation、Code Scanning、Pages 五类 [S03]；教程和 how-tos（操作指南）覆盖发布包、Docker 镜像、第三方平台部署、管理 issue [S10][S12]；微软的 Microsoft Learn 教程列出「代码写完到可用」的任务清单 [S13]。

## /Users/zhqznc/Documents/项目/workspace/github-actions/output/final_note.md:57 · 不用它 vs 用它
匹配词：ci、pr、什么、代码、是什

> Actions | 用 GitHub Actions |
> | --- | --- | --- |
> | 改完 bug 提 PR | 自己拉代码、装依赖、跑测试，再告诉同事结果 | 一 push 或开 PR 就自动跑测试，日志在仓库 Actions 页面看 [S01][S03] |


# 笔记重合检查

Matter Thread 智能家居 协议 互联互通 边界路由器 为什么用

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/ai-smart-home-system/output/final_note.md:56 · 第一章 系统架构与部署选型：为什么是 Container 为主 + HAOS 为辅
匹配词：matter、为什、什么、家居、智能、能家

> > [!summary] 本章回答三个问题
> > 1. 这套系统长什么样？（四层架构地图）
> > 2. 为什么不能照搬报告的 Supervised 方案？（官方弃用修正）
> > 3. 为什么最终是「Container 为主 + HAOS 为辅」？

## /Users/zhqznc/Documents/项目/workspace/ai-smart-home-system/output/final_note.md:52 · 第一章 系统架构与部署选型：为什么是 Container 为主 + HAOS 为辅
匹配词：matter、为什、什么、家居、智能、能家

> > 笔记类型：实战构建指南（practice）｜学习深度：精通
> > 素材来源：`02_deep_research.md` §1、§6（时效性修正 #1）
> > 前置关联：[[Home Assistant 三种部署方式对比与选型.md]]

## /Users/zhqznc/Documents/项目/workspace/ai-smart-home-system/output/final_note.md:119 · 为什么「非技术用户一键部署」排除了 Supervised
匹配词：matter、为什、什么、家居、智能、能家

> > [!warning] 别再用 Supervised 做交付渠道
> > Supervised 已弃用（公告 2025-05-22，2025.12 生效）。任何基于它的教程、报告结论都要先做时效性修正——这是本项目与桌面报告最大的决策分歧点。

## /Users/zhqznc/Documents/项目/workspace/ai-smart-home-system/output/final_note.md:185 · 本章小结
匹配词：matter、为什、什么、家居、智能、能家

> 下一章从第一道真实卡点开始：在国内网络环境下，官方镜像 `ghcr.io` 经常拉不动。你会弄明白为什么 `daemon.json` 的 `registry-mirrors` 对 ghcr 无效，以及如何用「镜像名前缀整体替换 + 回退链」把它稳定拉下来。

## /Users/zhqznc/Documents/项目/workspace/ai-smart-home-system/output/final_note.md:115 · 为什么「非技术用户一键部署」排除了 Supervised
匹配词：matter、为什、什么、家居、智能、能家

> [[Home Assistant 三种部署方式对比与选型.md]] 里已经对比过三种方式，这里只看结论：Supervised 的定位是把整台主机交给 HA 来管，天然不适合作为可脚本化、可复制的交付渠道。而 Container 是官方正式路径，HA 作为普通容器被 Docker 托管，天然适合自动化：HA Core 与 Agent 写进同一个 `docker-compose.yml`，由 `install.sh` 一条命令拉起整套系统，正好命中「一键部署」。

## /Users/zhqznc/Documents/项目/workspace/ai-smart-home-system/output/final_note.md:61 · 第一章 系统架构与部署选型：为什么是 Container 为主 + HAOS 为辅
匹配词：matter、为什、什么、家居、智能、能家

> 要交付一套「给非技术用户也能一键部署」的跨品牌 AI 智能家居系统，第一件事不是写代码，而是选对地基：HA 以哪种形态安装、Agent 放在哪一层、设备怎么被统一管起来。选错部署方式，后面所有「一条命令」「5 分钟承诺」都会在第一步就破功。本章先给你一张四层架构地图，再解释为什么官方已经弃用的 Supervised 不可能是答案，最后落到「Container 为主 + HAOS 为辅」这条主线，并说明它如何支撑后面每一章的动手任务。

## /Users/zhqznc/Documents/项目/workspace/ai-smart-home-system/output/final_note.md:148 · 1.3 Container vs HAOS 取舍
匹配词：matter、为什、什么、家居、智能、能家

> > [!note] 为什么不是「Container 或 HAOS」二选一
> > 两者服务的人群不同：Container 服务「已有 Docker 主机、想把 HA 和 Agent 一起编排」的用户，HAOS 服务「愿意专机专用、完全不想碰命令行」的用户。本项目主线是前者，HAOS 作为后者的备用分发渠道，所以是「主 + 辅」而不是二选一。

## /Users/zhqznc/Documents/项目/workspace/docker-ha-tutorial/output/final_note.md:360 · 为什么 registry-mirrors 对 ghcr 无效
匹配词：为什、什么、家居、智能、能家、路由

> 像）。`ghcr.io` 是另一个 registry 主机名，Docker 只会按字面去连 `ghcr.io`，根本不会路由到你的 Hub 镜像站（素材方向 C3）。


## 复用决策

- 匹配性质：仅 `ai-smart-home-system` 成稿在标签与零散句子里出现 `Matter`，正文讲的是 Home Assistant 部署与跨品牌接入，不含 Matter / Thread 协议概念讲解；`docker-ha-tutorial` 为词语误命中（「路由」「为什么」）。
- 选择：**CREATE + LINK** —— 新建独立入门概念笔记，不复制旧篇内容；发布到 Obsidian 时（若用户后续指定位置）可将 [[基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统]] 作为延伸阅读链接，并在谈及 Home Assistant 侧 Matter 支持时引用。
- 理由：零基础概念入门，现有笔记无重叠正文，不需要 UPDATE 或 MERGE。

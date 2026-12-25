---
title: "第五章 综合判断——MVP 与合规清单"
type: chapter
chapter: 5
tags:
  - Home-Assistant
  - MVP
  - 合规
created: 2026-12-25
updated: 2026-12-25
status: 已完成
source_project: home-assistant-commercial-home
---

# 第五章 综合判断——MVP 与合规清单

> 素材来源：`02_deep_research.md` 的 S01、S02、S04、S06、S09、S12、S14、S15

先给结论：**先做"外壳 + 看板"的软件产品，跑通再决定要不要做整机或托管服务。** 这条路线改动最小、成本最低，也最容易在早期验证"用户愿不愿意为更简单的界面付钱"。

## 5.1 两条商业化路线，先想清楚卖什么

| 路线 | 你卖的是什么 | 参照 | 主要成本 | 适合谁 |
| --- | --- | --- | --- | --- |
| A. 软件授权 | 一套更好用、带 3D 的外壳，用户自己已有 HA | HA Bridge 等中文商业面板 [^c5-1] | 月更适配、客服、文档 | 个人 / 小团队启动 |
| B. 整机或托管服务 | 预装好的盒子 + 安装 + 后续支持 | Selora Homes [^c5-2] | 硬件、分发 HA 的许可义务、运维与 SLA | 有服务能力、面向非技术家庭 |

如果走 B，你会**分发 HA 本身**，Apache 2.0 的 §4 义务（许可证副本、NOTICE、修改标注）必须落到镜像或发行包里；如果只走 A，用户自己运行 HA，你的义务主要落在自己的外壳与文档中。

## 5.2 MVP 三步走

**第一步：验证接入（1–2 周）**
在自家 HA 上跑一个最小外壳：填 HA 地址 + 长期访问令牌，拉取 `/api/states`，做出一个"客厅灯 / 空调 / 场景"的简化页面。3D 先选一个 MIT 项目或自建占位模型，只验证"点 3D 里的沙发 → 触发回家模式"这一条链路。

**第二步：打包分发（2–4 周）**
- 形态先选 Docker 或 HAOS Add-on，避免一上来做整机；
- 嵌入 HA 侧栏用内置「网页」仪表盘（HA Bridge 已验证的做法）[^c5-3]；
- 固定自己的发布节奏，但**记录测过哪些 HA 版本**，目前 HA 是每月首周三发稳定版、通常每周出补丁 [^c5-4]；
- 做好令牌安全存储与日志脱敏。

**第三步：收费与承诺（上线前）**
- 授权方式可以试用 + 永久 / 年费，激活与设备绑定放在你自己的服务端；
- 明确写出**支持的 HA 版本范围**与更新策略，不要宣称"所有更新由我方决定"；
- 提供备份/回滚说明，说明停更后用户还能怎样继续用自己的 HA。

## 5.3 商业前合规清单

| 项目 | 必须做 | 依据 |
| --- | --- | --- |
| 分发 HA 代码/镜像 | 附 Apache 2.0 许可证副本；保留版权、专利、商标与署名声明；有 `NOTICE` 就带上；改过的文件标注变更 | Apache 2.0 §4 [^c5-5] |
| 品牌与宣传 | 产品名、域名、海报不使用 Home Assistant 名称/Logo；不称"官方"或"推荐"；可事实性写"兼容 Home Assistant"；不用认证徽章 | 官方品牌页 [^c5-6] |
| 第三方集成 | 每个集成、卡片、主题打开 `LICENSE` 原文核查；不把小米等"仅限非商业"集成打包进收费产品 | 小米许可证 [^c5-7] |
| 3D 项目与素材 | MIT 保留声明；GPL-3.0 先评估开源义务或咨询律师；模型、贴图、字体单独核实；不复制 HA Bridge 模型 | P2 来源 S16–S21、S23 |
| 更新与安全 | 公布支持版本、测试节奏与安全补丁策略；不承诺无法兑现的"更新全由我控制" | HA 发版节奏 [^c5-4] |
| 用户数据与隐私 | 令牌本地/安全存储；告知数据存在哪；尽量本地优先 | 产品设计原则 |
| 法律文件 | 上线前请律师审 EULA、隐私政策与来源清单；保留所有许可证文本和下载记录 | 通用要求 |

> [!warning] 三笔容易被低估的成本
> 1. **月更适配**：HA 每月发版，你的外壳每年至少要过 12 次回归测试 [^c5-4]；社区文章所说的"版本耦合"就是这个成本 [^c5-1]。
> 2. **客户支持**：用户不会区分"HA 的问题"和"你外壳的问题"，但你得先接住。
> 3. **法律审阅**：GPL 边界、品牌许可、EULA 都需要专业人士，不要用"大家都这么做"代替判断。

[^c5-1]: 什么值得买社区文章（HaBridge / AURA Grid / 3D 未来家观察），2026-09-30：https://post.smzdm.com/p/apqvdlp7/
[^c5-2]: Open Core Ventures，《Selora Homes launches to bridge smart home reliability gap》，2025-10-30：https://opencoreventures.com/insights/selora-homes-launches-to-bridge-smart-home-reliability-gap/
[^c5-3]: HA Bridge 文档《嵌入 Home Assistant》：https://wiki.habridge.cn/manual/embed-home-assistant.html
[^c5-4]: Home Assistant，《How releases work》：https://contributors.home-assistant.io/releases/how-it-works/
[^c5-5]: Home Assistant，《The Apache 2.0 License》：https://www.home-assistant.io/developers/license/
[^c5-6]: Home Assistant，《Name and logo》：https://contributors.home-assistant.io/brand/name-and-logo/
[^c5-7]: XiaoMi/ha_xiaomi_home，`LICENSE.md`：https://github.com/XiaoMi/ha_xiaomi_home/blob/main/LICENSE.md

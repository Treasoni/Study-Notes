---
title: "基于 Home Assistant 的商业化智能家居产品可行性评估（许可证、套壳与 3D 可视化）"
tags:
  - Home-Assistant
  - 智能家居
  - 商业化
  - 开源许可证
  - Apache-2.0
  - 商标
  - 3D可视化
  - 合规
created: 2026-12-25
updated: 2026-12-25
status: 已完成
source_project: home-assistant-commercial-home
---

# 基于 Home Assistant 的商业化智能家居产品可行性评估（许可证、套壳与 3D 可视化）

> 这篇笔记回答一个很具体的问题：**依托开源的 Home Assistant 做商业智能家居产品，能不能干、怎么干、3D 可视化怎么选。** 下面先用三句话给结论，再按“许可证 → 套壳 → 3D → 行动清单”逐层展开。

## 目录

1. [[#第一章 先给结论——这个想法可行吗|第一章 先给结论]]
2. [[#第二章 第一问——能不能商用|第二章 第一问]]
3. [[#第三章 第二问——套壳与更新控制|第三章 第二问]]
4. [[#第四章 第三问——3D 可视化怎么选|第四章 第三问]]
5. [[#第五章 综合判断——MVP 与合规清单|第五章 综合判断]]
6. [[#第六章 常见误区与延伸问题|第六章 常见误区与延伸问题]]

---

## 第一章 先给结论——这个想法可行吗

> 笔记类型：概念笔记（可行性评估 / 对比）｜学习深度：上手
> 素材来源：`02_deep_research.md` 的 S01、S02、S05、S11、S12、S14、S15

先给一句话：**这个想法整体可行，但"可行"只成立在三块拼图各自合规的前提下**——代码许可证、品牌与宣传、第三方集成与 3D 资产。少看任何一块，商业产品都可能在某个环节踩线。

### 1.1 三句话回答你的三个问题

| 你的问题 | 简短回答 | 关键约束 |
| --- | --- | --- |
| ① 依托 Home Assistant 做商业项目可以吗？ | **可以**。核心代码采用 Apache 2.0，允许商用、修改、闭源分发 | 必须保留许可与署名声明；不能用 Home Assistant 名称/Logo 当自己的商业招牌；第三方集成和 3D 项目要逐个查许可证 |
| ② 在 HA 外面套壳、简化操作，更新由我决定，行吗？ | **可行**，已有先例。外壳通常是一个独立 Web 应用，靠 HA 的接口拿状态、发控制 | "由你决定"只能覆盖你的外壳和发行包；HA 上游按月更新，你要么跟着适配，要么 fork 自己维护并承担安全补丁责任 |
| ③ 用 3D 模型直观展示设备，可行吗？ | **可行**。GitHub 上多个开源 3D 项目可作基础；你发的视频对应的是商业产品 HA Bridge，不是开源项目 | MIT 项目好商用，GPL-3.0 项目有开源义务；代码许可证通常不覆盖模型、贴图和字体；商业闭源产品已有竞争 |

### 1.2 这想法不是空想：已经有先行者

你发的 B 站视频《把家装进屏幕，回家只需轻轻一点》（BV1zaSWzGE6p）里的产品叫 **HA Bridge**（中文名"家，在眼前"），是一个已经收费的第三方中控面板：它独立部署、用长期访问令牌连接 HA、能在 3D 户型里点一下触发"回家模式"，再通过 HA 自带的"网页"仪表盘嵌进 HA 侧边栏 [^c1-1][^c1-2]。也就是说，"给 HA 套一个更好用的壳 + 3D 可视化 + 收钱"这条路，已经有人在走了。

另一类先例是服务型：2025 年 10 月成立的 **Selora Homes** 基于 Home Assistant 提供专业安装、支持与监控，卖的是服务而不是改过的软件 [^c1-3]。这提示你：商业化不一定只能"卖软件"。

> [!tip] 大白话
> 把整个项目想成一套房子：**代码是租约**（Apache 2.0 给你装修和转租的权利，但有留底和署名要求）、**品牌是门牌**（Home Assistant 这个名字和 Logo 不是租约的一部分）、**第三方集成与 3D 资产是屋里添的家具**（有的家具写着"仅限自用"）。三样东西各有各的规矩，别混成一件事。

### 1.3 本文怎么读

- **第 2 章**回答第一问：Apache 2.0 到底给了你什么、品牌政策限制了什么、小米集成为什么是反例。
- **第 3 章**回答第二问：四种套壳接法怎么选、REST 与 WebSocket 的分工、"更新由我决定"的边界在哪里。
- **第 4 章**回答第三问：视频项目是什么、开源 3D 项目怎么挑、许可证和素材怎么核查。
- **第 5–6 章**给出 MVP 路线、商业前合规清单和常见误区。

> [!warning] 边界说明
> 本文做的是开源许可证与产品风险梳理，**不是正式法律意见**。涉及"是否构成衍生作品""具体授权范围"等判断，签约或上线前请让律师看原文。

---

## 第二章 第一问——能不能商用

> 素材来源：`02_deep_research.md` 的 S01、S02、S03、S04、S05、S20、S22

先给结论：**Home Assistant 的核心代码可以商用**——Apache 2.0 明确允许商业使用、修改和闭源分发。但"能商用"只在 Apache 2.0 覆盖的代码范围内成立：**品牌名字和 Logo 另有一套规则，第三方集成和 3D 项目也各有各的许可证**。

### 2.1 Apache 2.0 给了你什么、要你做什么

Home Assistant 官方许可证页写明源码采用 Apache License 2.0 [^c2-1]；GitHub 上 core、frontend、supervisor、operating-system、iOS、android 六个核心仓库的许可证元数据也一致返回 `Apache-2.0` [^c2-2]。

下面把和商业产品最相关的四条原文摆在一起看：

| 条款 | 官方原文（节选） | 说人话 |
| --- | --- | --- |
| §2 授权 | "perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form." | 你可以复制、改代码、公开显示、再许可、分发源代码或编译后的程序；**不要求你把衍生作品开源**，也不收授权费 |
| §4 再分发义务 | "You must give any other recipients ... a copy of this License"；"modified files ... carry prominent notices stating that You changed the files"；"retain ... all copyright, patent, trademark, and attribution notices"；若有 `NOTICE` 文件还须附带其中的署名声明 | 分发时四件事：附许可证副本、改过的文件标注变更、保留原声明、带上 NOTICE 内容 |
| §6 商标 | "This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor" | 许可证只给代码，**不给牌子**：只有"说明作品来源"和"复制 NOTICE"这类合理使用可以提 Home Assistant |
| §7 担保 | 作品按 "AS IS" BASIS 提供，"WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND" | 官方不担保代码没有缺陷；用坏了、被告了，风险由使用者自己承担 |

> [!tip] 大白话
> Apache 2.0 像一份很宽松的租房合同：你可以装修、转租，甚至把装修后的房子直接卖出去，不用把装修图纸公开；但转租时要把合同复印件给新租客、动过的地方要挂牌说明，而且房东的签名不能撕。

再分发时最容易漏掉的是 §4(b)：**只要有修改，就在改过的文件里写上醒目的变更说明**。如果你只是原样分发、没改源码，重点是把许可证副本、版权声明和 `NOTICE` 带上；如果 fork 后改了代码，就要逐文件标注。

### 2.2 品牌：代码能商用，不等于名字能用

Home Assistant 归 Open Home Foundation（一个非营利组织）所有 [^c2-3]。官方品牌页对名称和 Logo 的规定，和 Apache 2.0 是两套独立规则 [^c2-4]：

- **Logo 是商标**："not available for commercial use without written permission from the Open Home Foundation"；官方把商业使用定义为 "anything designed to market or promote a product, software, or service that is for sale."
- **名称写法固定**：必须写全称 "Home Assistant"，不写 "HA"、"HASS"、"Home-Assistant"，也不翻译成中文名作为产品名。
- **不能误导为官方**：粉丝账号须标明非官方；只有认证伙伴能用 "Works with Home Assistant" 徽章，而且认证伙伴的表述是 "Certified by the Works with Home Assistant program"，不能说成 "a Home Assistant product" 或 "Recommended by Home Assistant"。
- **商业伙伴是另一条路**：Open Home Foundation 的收入来自捐赠与商业伙伴费用；当前的商业伙伴是 Nabu Casa 和 Apollo Automation，合同要求它们把授权产品的大部分利润上缴基金会 [^c2-3]。普通第三方产品不是商业伙伴，不能借用官方身份。

放到你的产品上：**产品名、官网、宣传页不要使用 Home Assistant 名称或 Logo 做卖点**，可以写"兼容 Home Assistant"这类事实性描述；想放 Logo 或做正式认证，应走官方书面许可或认证流程。

### 2.3 第三方集成：小米的许可证就是反例

"HA 核心是 Apache 2.0"不等于"HA 生态里的一切都是 Apache 2.0"。最典型的是小米官方集成 `ha_xiaomi_home`：它使用一份自定义许可证，授予的是 **"personal, limited, non-exclusive, non-transferable, non-sublicensable, royalty-free license"**，且明确 **"only for non-commercial purposes"**；许可还写明未授权你用它在 Home Assistant 之外开发 APP、Web 服务或其他软件 [^c2-5]。

这意味着：

- 把小米集成**打包进收费外壳、预装在整机里售卖，或作为付费服务的一部分**，都超出了它的授权范围；
- 重新分发时即便只保留原样，也必须保留版权、许可与免责声明，并且不能用"小米/米家"做宣传；
- 其他第三方集成同理：HACS 本身是 MIT [^c2-6]，但 HACS 只是安装渠道，**每个被安装的集成、卡片、主题都有自己的 LICENSE**，要逐个查。

> [!warning] 常见坑：GitHub 的许可证标签不能全信
> `ha-house3d` 在 GitHub API 里返回的许可证是 `NOASSERTION`（平台没认出来），但仓库里的 `LICENSE` 文件正文写的是 MIT [^c2-7]。反过来也一样：页面显示 MIT，也要打开 `LICENSE` 确认版本与署名要求。**以仓库里的 LICENSE 原文为准，API 标签只作线索。**

### 2.4 名词扫盲表

| 名词 | 一句话解释 |
| --- | --- |
| Apache 2.0 | 宽松开源许可证：可商用、可改、可闭源分发，但保留声明、标注修改、附许可证副本 |
| MIT | 更短的宽松许可证：同样可商用、可改、可闭源，核心要求是保留版权与许可声明 |
| GPL-3.0 | 强 copyleft：分发衍生作品时，需要按 GPL 提供对应源代码 |
| 商标（Trademark） | 名字、Logo 等识别标志；代码许可证通常不授予商标使用权 |
| NOTICE 文件 | 作品附带的署名与归属说明；再分发衍生作品时要一并带上 |
| 衍生作品（Derivative Work） | 基于原作品修改、翻译、组合而成的新作品；是否构成衍生作品需按具体情形判断 |

本章记住一句：**代码按 Apache 2.0 用，品牌按品牌政策避，第三方按各自的 LICENSE 逐个查。**

---

## 第三章 第二问——套壳与更新控制

> 素材来源：`02_deep_research.md` 的 S06、S07、S08、S09、S10、S12、S14、S15

先给结论：**套壳技术上完全可行，而且有现成先例；但"更新由我决定"只能决定你自己的外壳，决定不了 Home Assistant 上游。** Home Assistant 每月发一个新的稳定版，你的外壳要么跟着适配，要么锁定旧版自己承担风险，要么 fork 一份自己长期维护。

### 3.1 四种套壳接法，先看对比

| 方案 | 做法 | 官方依据 | 优点 | 代价 / 风险 |
| --- | --- | --- | --- | --- |
| 外部前端 + HA API | 独立部署一个 Web 应用，用 HA 地址 + **长期访问令牌**调 REST / WebSocket | 官方 REST 与 WebSocket 文档 [^c3-1][^c3-2] | 外壳完全自主，可闭源、独立发版；Docker / NAS / HAOS Add-on 都能部署 | 要自己管令牌安全；HA API 变动时要适配；嵌进 HA 侧栏靠"网页"仪表盘的 iframe |
| HA 自定义面板 / 卡片 | 作为 custom card 或 panel 加载进 HA 前端，直接拿 `hass` 对象 | 官方 Custom cards 文档 [^c3-3] | 原生侧栏入口，复用 HA 登录态、主题与实体选择 | 受 HA 前端版本影响；官方提示内部元素不是稳定 API |
| Add-on + Ingress | 自己的容器提供网页，HA 代管登录并挂侧栏入口，Supervisor 代理转发 | 官方 Ingress 指南 [^c3-4] | 不用开端口、单点登录、代理支持 WebSocket | 只适用于 Supervisor 体系（HAOS / Add-on）；要用相对 URL，注意 `X-Forwarded-Prefix` 等前缀头 |
| fork HA 源码 | 直接改 core / frontend，深度定制、换界面 | Apache 2.0 与仓库源码 [^c3-5] | 控制力最强 | 每月合并上游；按 §4(b) 标注修改；不能用 HA 商标；安全补丁要自己跟 |

> [!tip] 大白话
> 前三种是"在 HA 旁边盖一间自己的店面"，HA 还是 HA，你只是接上了它的水电网；第四种是"把整栋楼买下来重新装修"，自由度最大，但物业、维修、安全都归你了。

**REST 与 WebSocket 怎么分工**：官方文档说得很直白——REST 适合脚本和外部系统的简单一次性请求；需要持续连接、跟随状态变化时用 WebSocket，HA 自己的前端用的就是它 [^c3-1]。WebSocket 连接在 `/api/websocket`，要先完成认证流程，核心命令包括订阅事件、订阅实体、调用动作、读取状态等 [^c3-2]。

REST 调用的形态长这样（新手可跳过，只看接口长什么样）：

```bash
## 读取所有实体状态；令牌在 HA 的「用户资料 → 安全 → 长期访问令牌」里创建
curl -H "Authorization: Bearer <长期访问令牌>" \
  http://<HA地址>:8123/api/states
```

返回的是一组实体的 JSON；控制设备则是向 `/api/services/<domain>/<service>` 发 POST。**长期访问令牌相当于一把长期有效的钥匙**——它能读写你的 HA，外壳必须把它存在服务端或安全存储里，不能写进前端源码。

### 3.2 现成先例：HA Bridge 是怎么套的

HA Bridge 的做法几乎就是第一行方案的标准答案 [^c3-6]：

1. **独立部署**：Docker、NAS 或 HAOS Add-on 三种方式任选；
2. **连接 HA**：在设置里填 HA 地址和长期访问令牌，它通过 HA 接口读取设备、触发动作；
3. **嵌入 HA 侧栏**：在 HA 的 设置 → 仪表盘 → 添加仪表盘，选择内置的「网页」类型，填入 HA Bridge 的地址并显示在侧边栏；
4. **功能分工**：HA 负责设备接入和自动化，HA Bridge 负责"设备显示在哪、点一下做什么"；3D 交互按授权开放，采用付费授权。

这个组合值得抄：**你不需要改 HA 一行代码，也不用动用户的 YAML**，只靠 HA 公开的接口和内置的"网页"仪表盘，就能做出"HA 里的一个入口"。

### 3.3 "更新由我决定"的真实边界

Home Assistant 的发版节奏是固定的：**每月第一个周三发布稳定版**，前一周是 beta，发版后通常每周发布补丁（多在周五）[^c3-7]。这对套壳产品意味着：

- **上游不会等你的节奏**。社区文章把这种依赖叫"版本耦合"：闭源 UI 架在 HA 的 API 与卡片体系上，HA 一升级，外壳就可能要跟着改（文中举了 `light` 组件改名 `lights` 的例子）[^c3-8]。这是社区作者的观点，但和官方月更节奏对得上。
- **锁定旧版是另一种成本**。不升级就不会遇到兼容问题，但会错过安全修复与功能；你需要明确告诉客户"这个版本不保证安全补丁"，并且自己承担风险。
- **fork 才是真正的"我决定"**。代价是每月把上游合并进你的分支，按 Apache 2.0 §4(b) 在改过的文件里标注变更，并继续承担安全修补；同时记住品牌边界——fork 之后仍然不能拿 Home Assistant 名称与 Logo 做商业招牌 [^c3-5]。
- **服务型路线不碰这个难题**。Selora Homes 那类公司卖安装、配置和支持，HA 升级由它和客户一起跟进，而不是靠一个闭源外壳去适配所有变化 [^c3-9]。

> [!warning] 别把"外壳可控"说成"系统可控"
> 如果你的宣传语是"所有更新由我们决定"，但用户仍可在 HA 里自己点升级，或 HA 上游月更带来行为变化，就会出现口径不一致。更准确的说法是：**"外壳与发行包由我们按测试过的版本发布"**，并对 HA 版本范围给出承诺。

### 3.4 Ingress 的两个版本提醒

如果你走 Add-on + Ingress 路线，官方文档给了两个时间点 [^c3-4]：`X-Forwarded-Prefix` 从 Home Assistant 2026.12 开始可用；旧的 `X-Ingress-Path` 请求头已弃用，将于 2027.12 移除。应用内要用相对 URL，否则挂到 `/api/hassio_ingress/<token>/` 这种前缀下会加载失败。

---

## 第四章 第三问——3D 可视化怎么选

> 素材来源：`02_deep_research.md` 的 S11–S14、S16–S21、S23

先给结论：**你发的视频对应的不是开源项目，而是已经商业化的 HA Bridge**；但 GitHub 上确实有多个可作基础的 3D 开源项目。选型的关键不是"哪个好看"，而是**许可证能不能配合你的闭源商业模式**，以及**模型资产有没有单独授权**。

### 4.1 先核实你看到的视频项目

B 站视频 BV1zaSWzGE6p 的标题是《把家装进屏幕，回家只需轻轻一点》，简介讲的是在 3D 户型里点"回家模式"，话题标签包含 `#HomeAssistant`、`#3D户型`、`#HaBridge` [^c4-1]。对应的是 **HA Bridge（家，在眼前）**：一个独立部署的第三方中控面板，官网称有 340 款 3D 模型、22 款组件，支持上传自定义 GLB 模型 [^c4-2]；其文档要求填写 HA 地址与长期访问令牌，3D 交互按授权开放，采用付费授权 [^c4-3]。

它的代码是否开源？**官方文档没有提供开源许可**，GitHub 上能查到的主要是安装/更新用 Add-on 仓库；社区文章称其"暂不开源" [^c4-4]。因此：

- 它可以作为"这条路能走通"的**可行性证据**，以及产品形态的参考；
- 不能当作开源代码直接拿来改；它的 3D 模型和界面资产属于作者，不能复制进你的产品。

### 4.2 开源 3D 项目对照表

以下信息来自各仓库的 README / LICENSE 与 GitHub API，活跃度为 2026-12-25 的最近推送时间：

| 项目 | 形态 | 许可证 | 活跃度（★ / 最近推送） | 与 HA 的集成方式 |
| --- | --- | --- | --- | --- |
| **neonplan3d** | 3D 户型 + 内置编辑器 | **MIT** [^c4-5] | ★1530 / 2026-12-20 | HA 集成 + 仪表盘卡片 |
| **homescape** | 本地 3D 户型（Add-on） | **GPL-3.0** [^c4-6] | ★354 / 2026-12-25 | HA Add-on |
| **floor3d-card** | 3D 户型卡片（Sweet Home 3D 模型） | **MIT** [^c4-7] | ★633 / 2024-04-06 | 自定义 Lovelace 卡片 |
| **ha-floorplan-3d** | 3D 户型集成，自带侧边栏面板 | **MIT** [^c4-8] | ★2 / 2026-12-01 | 自定义集成 + 侧边栏面板 |
| **scene3d-card** | 中文社区 3D 方案（hass_unity_home） | **MIT** [^c4-9] | ★53 / 2025-10-16 | 自定义组件 + 资源包 |
| **ha-house3d** | 仪表盘内实时 3D | **MIT**（LICENSE 原文；API 显示 `NOASSERTION`）[^c4-10] | ★83 / 2026-12-24 | 仪表盘卡片 |
| **HA-Floorplanner** | 3D 户型，可 AI 生成描述 | **GPL-3.0** [^c4-11] | ★50 / 2026-12-21 | Add-on / Docker / 卡片 |

> [!tip] 大白话
> MIT 像"借你一套乐高，随便搭、随便卖，只要别把说明书上的作者名字撕了"；GPL-3.0 像"借你可以，但你搭出来的东西也要按同样的开放规则给别人"。所以**闭源收费的外壳优先选 MIT 项目，或干脆自研**；GPL-3.0 项目不是不能用，而是要先想清楚你愿不愿意开源相应部分，必要时咨询律师。

### 4.3 许可证之外，还有两个坑

**坑一：代码许可证不自动覆盖模型素材。** 3D 项目通常把代码和模型分开：floor3d-card 的模型来自 Sweet Home 3D 的家具库 [^c4-7]，scene3d-card 需要额外下载资源包 [^c4-9]，HA Bridge 的 340 款模型是它的自有资产。模型、贴图、字体甚至图标都可能有各自的许可，**商用前要逐个追问来源**，不能只看仓库根目录的 LICENSE。

**坑二：维护状态决定你能不能长期跟。** floor3d-card 已有一年多没有推送，功能稳定但遇到新版 HA 可能没人修；neonplan3d、homescape、ha-house3d、HA-Floorplanner 都在 2026 年 12 月仍有更新。选活跃项目可以降低"以后找不到人修"的风险，但也意味着它的接口还在变。

### 4.4 选型建议

- **做闭源商业外壳**：优先看 MIT 的 neonplan3d、ha-house3d、ha-floorplan-3d；新建项目可以评估 ha-floorplan-3d，生态成熟度看 neonplan3d。
- **不想被上游许可证绑住**：自研 3D 前端，只借鉴交互设计。HA 官方文档说明了自定义卡片/面板的扩展方式 [^c4-12]，外壳也可以像 HA Bridge 一样独立部署后用"网页"仪表盘嵌入。
- **准备整合 GPL-3.0 项目**（homescape、HA-Floorplanner）：先让律师确认你的用法是否构成衍生作品、是否有开源义务，再动手。

---

## 第五章 综合判断——MVP 与合规清单

> 素材来源：`02_deep_research.md` 的 S01、S02、S04、S06、S09、S12、S14、S15

先给结论：**先做"外壳 + 看板"的软件产品，跑通再决定要不要做整机或托管服务。** 这条路线改动最小、成本最低，也最容易在早期验证"用户愿不愿意为更简单的界面付钱"。

### 5.1 两条商业化路线，先想清楚卖什么

| 路线 | 你卖的是什么 | 参照 | 主要成本 | 适合谁 |
| --- | --- | --- | --- | --- |
| A. 软件授权 | 一套更好用、带 3D 的外壳，用户自己已有 HA | HA Bridge 等中文商业面板 [^c5-1] | 月更适配、客服、文档 | 个人 / 小团队启动 |
| B. 整机或托管服务 | 预装好的盒子 + 安装 + 后续支持 | Selora Homes [^c5-2] | 硬件、分发 HA 的许可义务、运维与 SLA | 有服务能力、面向非技术家庭 |

如果走 B，你会**分发 HA 本身**，Apache 2.0 的 §4 义务（许可证副本、NOTICE、修改标注）必须落到镜像或发行包里；如果只走 A，用户自己运行 HA，你的义务主要落在自己的外壳与文档中。

### 5.2 MVP 三步走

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

### 5.3 商业前合规清单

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

---

## 第六章 常见误区与延伸问题

> 素材来源：`02_deep_research.md` 的 S02、S04、S05、S14、S15、S16、S20

### 6.1 四个最容易踩的误解

| 误解 | 为什么不对 | 正确做法 |
| --- | --- | --- |
| "开源就能随便卖" | Apache 2.0 允许卖，但要求保留声明、标注修改、附许可证副本；名称与 Logo 不随代码授权 | 代码按 §4 履行义务，品牌另按官方政策处理 |
| "套壳就等于控制更新" | 你只能控制自己的外壳；HA 上游每月发版，接口或前端结构一变就要适配 | 明确支持版本与测试节奏；要么跟上游，要么 fork 自己维护 |
| "3D 模型随便扒" | 代码许可证通常不覆盖模型、贴图、字体；GPL 项目还有开源义务 | 看 LICENSE 原文，追素材来源，GPL 先评估再使用 |
| "小米集成一起打包不算侵权" | 小米官方集成是"仅限非商业"的自定义许可，并限制用于 APP/Web 服务 | 不打包、不预装进收费产品；需要时让用户自行安装 |

> [!tip] 大白话
> 这四条其实是同一句话的四个侧面：**"能写代码"和"能拿去卖"之间，隔着许可证、商标和资产三道门。** 每道门都要自己开一次。

### 6.2 两个值得继续想的问题

**问题一：卖软件，还是卖服务？**
卖软件（路线 A）前期轻，但每月适配和售后会持续消耗时间；卖服务（路线 B，如 Selora Homes 的安装与支持模式）客单价更高，但要建服务团队 [^c6-1]。你也可以先卖软件授权，把服务和整机作为以后的可选项。

**问题二：要不要走官方认证？**
Home Assistant 的商业伙伴与 "Works with Home Assistant" 认证属于 Open Home Foundation 的正式合作体系 [^c6-2]。对个人开发者来说门槛更高，但它能解决品牌与信任问题；在没拿到授权前，不要使用官方名称、Logo 或徽章做宣传。

### 6.3 读完后的自查清单

- [ ] 我能说出 Apache 2.0 的"允许 / 必须 / 不授予"三类边界吗？
- [ ] 我的产品名和宣传页，有没有把 Home Assistant 当作自己的品牌？
- [ ] 我选用的每个集成、卡片、3D 项目，都打开 `LICENSE` 原文看过了吗？
- [ ] 3D 模型的来源与授权能说清吗？
- [ ] 我承诺的更新方式，和 HA 每月发版的事实一致吗？

下一步建议：拿一张纸，按第 5 章的表逐项打勾；任何一项写不出答案，就先停下来查清楚，再开始写代码。

---

## 关联阅读

- 部署与实操基础：[[homeassistant/ai-smart-home-system/基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统|基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统]]（同库既有 HA 实战笔记，可对照部署与集成细节）
- 同类许可风险：[[GitHub项目/小红书抖音运营工具/经营小红书和抖音的开源项目与工具盘点|小红书/抖音采集工具]]（MediaCrawler 自定义"非商业"许可案例，可与小米许可证对照）
- 官方核查入口：[License](https://www.home-assistant.io/developers/license/)｜[Name and logo](https://contributors.home-assistant.io/brand/name-and-logo/)｜[How releases work](https://contributors.home-assistant.io/releases/how-it-works/)

## 脚注与来源

[^c1-1]: B 站视频 BV1zaSWzGE6p 元数据（标题《把家装进屏幕，回家只需轻轻一点》，话题含 `#HomeAssistant`、`#3D户型`、`#HaBridge`），经 B 站公开接口核对：https://api.bilibili.com/x/web-interface/view?bvid=BV1zaSWzGE6p
[^c1-2]: HA Bridge 官网与文档站（产品介绍、快速上手、嵌入 Home Assistant）：https://habridge.cn/ 、https://wiki.habridge.cn/introduction.html 、https://wiki.habridge.cn/manual/embed-home-assistant.html
[^c1-3]: Open Core Ventures，《Selora Homes launches to bridge smart home reliability gap》，2025-10-30：https://opencoreventures.com/insights/selora-homes-launches-to-bridge-smart-home-reliability-gap/
[^c2-1]: Home Assistant，《The Apache 2.0 License》：https://www.home-assistant.io/developers/license/
[^c2-2]: GitHub API 许可证元数据：home-assistant/core、/frontend、/supervisor、/operating-system、/iOS、/android，检索 2026-12-25 均返回 `Apache-2.0`
[^c2-3]: Home Assistant，《How the project is organized》：https://contributors.home-assistant.io/start/organization/
[^c2-4]: Home Assistant，《Name and logo》：https://contributors.home-assistant.io/brand/name-and-logo/
[^c2-5]: XiaoMi/ha_xiaomi_home，`LICENSE.md`：https://github.com/XiaoMi/ha_xiaomi_home/blob/main/LICENSE.md
[^c2-6]: hacs/integration：https://github.com/hacs/integration
[^c2-7]: kichappa/ha-house3d，`LICENSE` 文件为 MIT；GitHub API 显示 `NOASSERTION`：https://github.com/kichappa/ha-house3d
[^c3-1]: Home Assistant，《REST API》：https://contributors.home-assistant.io/core/internals/rest-api/
[^c3-2]: Home Assistant，《WebSocket API》：https://contributors.home-assistant.io/core/internals/websocket-api/
[^c3-3]: Home Assistant，《Custom cards and more》：https://contributors.home-assistant.io/frontend/custom-ui/
[^c3-4]: Home Assistant，《Add a web interface with ingress》：https://contributors.home-assistant.io/apps/guides/ingress/
[^c3-5]: Home Assistant 许可证页与仓库：https://www.home-assistant.io/developers/license/ 、https://github.com/home-assistant/core
[^c3-6]: HA Bridge 文档（介绍、快速上手、嵌入 Home Assistant）：https://wiki.habridge.cn/introduction.html 、https://wiki.habridge.cn/manual/quick-start.html 、https://wiki.habridge.cn/manual/embed-home-assistant.html
[^c3-7]: Home Assistant，《How releases work》：https://contributors.home-assistant.io/releases/how-it-works/
[^c3-8]: 什么值得买社区文章（HaBridge / AURA Grid / 3D 未来家观察），2026-09-30：https://post.smzdm.com/p/apqvdlp7/
[^c3-9]: Open Core Ventures，《Selora Homes launches to bridge smart home reliability gap》，2025-10-30：https://opencoreventures.com/insights/selora-homes-launches-to-bridge-smart-home-reliability-gap/
[^c4-1]: B 站视频 BV1zaSWzGE6p 元数据（经公开接口核对）：https://api.bilibili.com/x/web-interface/view?bvid=BV1zaSWzGE6p
[^c4-2]: HA Bridge 官网：https://habridge.cn/
[^c4-3]: HA Bridge 文档（快速上手、授权说明、嵌入 HA）：https://wiki.habridge.cn/manual/quick-start.html 、https://wiki.habridge.cn/purchase.html 、https://wiki.habridge.cn/manual/embed-home-assistant.html
[^c4-4]: 什么值得买社区文章，2026-09-30：https://post.smzdm.com/p/apqvdlp7/
[^c4-5]: Mastershort/neonplan3d（MIT）：https://github.com/Mastershort/neonplan3d
[^c4-6]: muratozturkdev/homescape（GPL-3.0）：https://github.com/muratozturkdev/homescape
[^c4-7]: adizanni/floor3d-card（MIT）：https://github.com/adizanni/floor3d-card
[^c4-8]: Rafail-Mathiou/ha-floorplan-3d（MIT）：https://github.com/Rafail-Mathiou/ha-floorplan-3d
[^c4-9]: FrostZhang/scene3d-card（MIT）：https://github.com/FrostZhang/scene3d-card
[^c4-10]: kichappa/ha-house3d（LICENSE 为 MIT；GitHub API 显示 NOASSERTION）：https://github.com/kichappa/ha-house3d
[^c4-11]: BuRnEd4AiM/HA-Floorplanner（GPL-3.0）：https://github.com/BuRnEd4AiM/HA-Floorplanner
[^c4-12]: Home Assistant，《Custom cards and more》：https://contributors.home-assistant.io/frontend/custom-ui/
[^c5-1]: 什么值得买社区文章（HaBridge / AURA Grid / 3D 未来家观察），2026-09-30：https://post.smzdm.com/p/apqvdlp7/
[^c5-2]: Open Core Ventures，《Selora Homes launches to bridge smart home reliability gap》，2025-10-30：https://opencoreventures.com/insights/selora-homes-launches-to-bridge-smart-home-reliability-gap/
[^c5-3]: HA Bridge 文档《嵌入 Home Assistant》：https://wiki.habridge.cn/manual/embed-home-assistant.html
[^c5-4]: Home Assistant，《How releases work》：https://contributors.home-assistant.io/releases/how-it-works/
[^c5-5]: Home Assistant，《The Apache 2.0 License》：https://www.home-assistant.io/developers/license/
[^c5-6]: Home Assistant，《Name and logo》：https://contributors.home-assistant.io/brand/name-and-logo/
[^c5-7]: XiaoMi/ha_xiaomi_home，`LICENSE.md`：https://github.com/XiaoMi/ha_xiaomi_home/blob/main/LICENSE.md
[^c6-1]: Open Core Ventures，《Selora Homes launches to bridge smart home reliability gap》，2025-10-30：https://opencoreventures.com/insights/selora-homes-launches-to-bridge-smart-home-reliability-gap/
[^c6-2]: Home Assistant，《How the project is organized》：https://contributors.home-assistant.io/start/organization/ ；《Name and logo》：https://contributors.home-assistant.io/brand/name-and-logo/

# 基于 Home Assistant 的商业化智能家居产品可行性评估 - 深度素材

- **检索日期**: 2026-12-25
- **研究范围**: 三线并行——许可证与品牌合规、套壳架构与更新控制、3D 可视化项目
- **写作模式**: outline（默认，P3 生成大纲）

## 来源清单

| ID | 标题 / 来源 | URL | 发布者 | 日期 | 层级 | 支持的核心主张 |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | The Apache 2.0 License（Home Assistant 官方许可证页） | https://www.home-assistant.io/developers/license/ | Home Assistant | 文档版本 2026.12.3；检索 2026-12-25 | 官方 | HA 源码采用 Apache 2.0；引用 §2/§4/§6/§7 原文 |
| S02 | Name and logo（官方品牌政策） | https://contributors.home-assistant.io/brand/name-and-logo/ | Home Assistant | 现行；检索 2026-12-25 | 官方 | 名称写法、Logo 商标、商业使用需书面许可、Works with Home Assistant 徽章规则 |
| S03 | 官方仓库许可证元数据 | https://github.com/home-assistant/core 、/frontend、/supervisor、/operating-system、/iOS、/android | GitHub API（Home Assistant 组织） | 检索 2026-12-25 | 官方仓库 | 6 个核心仓库均返回 `Apache-2.0` |
| S04 | Xiaomi Home Integration LICENSE.md | https://github.com/XiaoMi/ha_xiaomi_home/blob/main/LICENSE.md | 小米公司 | 版权 2024；检索 2026-12-25 | 一级（许可原文） | 第三方集成可带自定义**非商业**许可；禁止用于 APP/Web 服务；禁止"小米/米家"宣传 |
| S05 | How the project is organized | https://contributors.home-assistant.io/start/organization/ | Home Assistant | 现行；检索 2026-12-25 | 官方 | HA 归 Open Home Foundation；商业伙伴 Nabu Casa、Apollo Automation；商业伙伴须上缴授权产品大部分利润 |
| S06 | How releases work | https://contributors.home-assistant.io/releases/how-it-works/ | Home Assistant | 现行；检索 2026-12-25 | 官方 | 每月第一个周三发版；前一周 beta；补丁通常每周一次 |
| S07 | REST API | https://contributors.home-assistant.io/core/internals/rest-api/ | Home Assistant | 更新 2026-10-16；检索 2026-12-25 | 官方 | 简单一次性请求用 REST；持续连接/跟踪变化用 WebSocket；长期访问令牌放在 Authorization 头 |
| S08 | WebSocket API | https://contributors.home-assistant.io/core/internals/websocket-api/ | Home Assistant | 更新 2026-12-19；检索 2026-12-25 | 官方 | `/api/websocket`；认证流程；核心命令含订阅事件/实体、调用动作、读取状态 |
| S09 | Add a web interface with ingress | https://contributors.home-assistant.io/apps/guides/ingress/ | Home Assistant | 现行（提到 2026.12 新头）；检索 2026-12-25 | 官方 | 应用 Web UI 嵌入 HA、HA 代管登录、无需开端口；代理支持 WebSocket；须用相对 URL |
| S10 | Custom cards and more | https://contributors.home-assistant.io/frontend/custom-ui/ | Home Assistant | 现行；检索 2026-12-25 | 官方 | 通过 custom card / custom panel 扩展 HA 前端；自定义元素机制 |
| S11 | HA Bridge 视频（BV1zaSWzGE6p） | https://www.bilibili.com/video/BV1zaSWzGE6p/ （经 B 站公开接口核对元数据） | UP 主「大野爱折腾」 | 检索 2026-12-25 | 视频线索 | 标题《把家装进屏幕，回家只需轻轻一点》；话题含 `#HomeAssistant` `#3D户型` `#HaBridge` |
| S12 | HA Bridge 文档站 | https://wiki.habridge.cn/ （introduction、purchase、quick-start、embed-home-assistant 等页） | HA Bridge（个人独立开发） | 现行；检索 2026-12-25 | 商业产品官方文档 | 独立部署、填 HA 地址+长期访问令牌、Docker/HAOS Add-on、嵌入 HA 侧边栏（HA 内置「网页」仪表盘）、3D 交互按授权开放、永久授权收费 |
| S13 | HA Bridge 官网 | https://habridge.cn/ | HA Bridge | 现行；检索 2026-12-25 | 商业产品官网 | 主打"为 Home Assistant 打造"；实时 3D 户型、340 款 3D 模型、22 款组件、多端中控 |
| S14 | 《HaBridge 79.9、AURA Grid 闭源、3D 未来家排队内测》 | https://post.smzdm.com/p/apqvdlp7/ | 什么值得买（社区作者） | 2026-09-30 | 二级 / 社区观察 | 中文商业面板生态；闭源付费；HA 月更导致"版本耦合"与适配义务；"暂不开源"带来的停更风险 |
| S15 | Selora Homes launches | https://opencoreventures.com/insights/selora-homes-launches-to-bridge-smart-home-reliability-gap/ | Open Core Ventures | 2025-10-30 | 二级（商业发布） | 基于 HA 的专业安装与支持公司，作为服务型商业化参照 |
| S16 | muratozturkdev/homescape | https://github.com/muratozturkdev/homescape | 开源社区 | 最近推送 2026-12-25；★354 | 开源仓库 | HA 3D 户型，本地运行，**GPL-3.0** |
| S17 | Mastershort/neonplan3d | https://github.com/Mastershort/neonplan3d | 开源社区 | 最近推送 2026-12-20；★1530 | 开源仓库 | HA 3D 户型，内置编辑器，**MIT**，活跃 |
| S18 | adizanni/floor3d-card | https://github.com/adizanni/floor3d-card | 开源社区 | 最近推送 2024-04-06；★633 | 开源仓库 | 老牌 3D 卡片（Sweet Home 3D 模型），**MIT**，维护放缓 |
| S19 | FrostZhang/scene3d-card | https://github.com/FrostZhang/scene3d-card | 开源社区（中文） | 最近推送 2025-10-16；★53 | 开源仓库 | 中文社区 3D 方案（hass_unity_home），**MIT**，需另放资源包 |
| S20 | kichappa/ha-house3d | https://github.com/kichappa/ha-house3d | 开源社区 | 最近推送 2026-12-24；★83 | 开源仓库 | 3D 数字孪生卡片；GitHub API 显示 `NOASSERTION`，但 LICENSE 文件为 **MIT** |
| S21 | Rafail-Mathiou/ha-floorplan-3d | https://github.com/Rafail-Mathiou/ha-floorplan-3d | 开源社区 | 最近推送 2026-12-01；★2 | 开源仓库 | 较新的 3D 户型集成（自带侧边栏面板），**MIT** |
| S22 | hacs/integration | https://github.com/hacs/integration | HACS | 检索 2026-12-25 | 开源仓库 | HACS 本身为 **MIT**；被安装的集成/卡片各有自己的许可证 |
| S23 | BuRnEd4AiM/HA-Floorplanner | https://github.com/BuRnEd4AiM/HA-Floorplanner | 开源社区 | 最近推送 2026-12-21；★50 | 开源仓库 | 3D 户型（含 AI 生成描述），**GPL-3.0** |
| S24 | HA 中文商业面板讨论（视频/评论线索） | 见 S14 | 社区 | 2026-09 | 社区 | "付费买断的是以后每次 HA 升级的适配义务的转移方式"——社区观点，需标注 |

> 说明：以上日期除仓库 `pushed_at` 与页面标注外，均为检索日期；商业产品文档没有公开许可证文件，相关"闭源"判断来自 S14 社区报道与 S12 官方授权页，正文需明确标注来源。

## 结论与来源

### 问题 1：能否商业使用 Home Assistant？

**结论：核心代码可以商用，但"能商用"只在 Apache 2.0 覆盖的范围内成立。品牌名称/Logo 与第三方集成、卡片、模型各有各的规则。**

- **Apache 2.0 授予的权利**（S01 §2、§3）：官方许可证页明确"Home Assistant source code is released under Apache License 2.0"；§2 授予复制、修改（prepare Derivative Works）、公开展示、分发（含源代码与目标代码）的永久、全球、非排他、免费、免版税许可；§3 同时授予专利许可。商业使用、闭源分发、二次开发都在这项授权范围内，且许可**不要求衍生作品开源**。
- **再分发时必须履行的义务**（S01 §4）：
  - (a) 向接收者提供一份许可证副本；
  - (b) 被修改的文件必须带醒目变更说明；
  - (c) 保留源代码中的版权、专利、商标、署名声明；
  - (d) 若作品带 `NOTICE` 文本文件，衍生作品分发时必须包含其中的署名声明。
- **无担保**（S01 §7）：按"AS IS"提供，不提供任何明示/默示担保；使用与分发的风险由使用者承担。
- **商标不在 Apache 授权内**（S01 §6）：许可证不授予使用 Licensor 的商号、商标、服务标记或产品名的权利，仅允许"描述作品来源"和"复制 NOTICE 内容"的合理习惯使用。
- **品牌政策（S02）**：
  - Home Assistant 归 Open Home Foundation（非营利）所有；Logo 是基金会的商标，**用于销售产品/软件/服务的营销推广（即商业使用）必须获得书面许可**，联系邮箱在品牌页给出。
  - 名称写法：必须写全称 "Home Assistant"（大写 H、大写 A、中间空格），不写 "HA"、"HASS"、"Home-Assistant"，不翻译。
  - 粉丝账号/群组/频道须标明非官方；"Works with Home Assistant" 徽章仅限认证伙伴使用，认证伙伴可以说 "Certified by the Works with Home Assistant program"，但不能说 "Recommended by Home Assistant" 或 "a Home Assistant product"。
  - 网站服务条款将 Home Assistant 名称与 Logo 列为商标，使用网站不授予商标使用权。
- **商业伙伴体系**（S05）：基金会由商业伙伴费用和捐赠资助；当前商业伙伴为 Nabu Casa 与 Apollo Automation，均须按合同将授权产品的大部分利润上缴基金会；Nabu Casa 是 Home Assistant 产品与服务的官方提供方（如 Home Assistant Link 订阅）。普通第三方产品不属于商业伙伴，不能借用官方品牌。
- **第三方组件的许可证差异（关键风险点）**：
  - 官方核心仓库一致为 Apache-2.0（S03）。
  - 小米官方集成采用**自定义非商业许可**（S04）：仅授予个人、有限、非排他、不可转让、不可转授权、免费的权利，**仅限非商业目的**使用 Home Assistant 时复制、使用、修改、分发；明确未授权用于开发 APP、Web 服务及其他形式的软件；重新分发须保留版权、免责声明与许可证；未经书面许可不得用"小米/米家"宣传；特定情形下可立即终止授权。→ **把小米集成打包进商业产品/收费外壳，直接超出授权范围。**
  - HACS 本身是 MIT（S22），但 HACS 只是下载渠道，被安装的每个集成与卡片各有自己的 LICENSE，需逐个核查。
  - GitHub 的 `license` 元数据可能识别失败（S20 的 ha-house3d 在 API 中显示 `NOASSERTION`，但 LICENSE 原文是 MIT）→ 必须读仓库里的 LICENSE 文件，不能只看平台标签。

### 问题 2：套壳 + "由我方决定更新"是否可行？

**结论：技术上完全可行，已有成熟先例；但"由我方决定更新"只能覆盖你自己发布的外壳/部署包，对 HA 上游没有控制权，除非你 fork 并长期维护它。**

#### 可行的接入方式（官方文档 + 现成案例）

| 方案 | 做法 | 官方依据 | 优点 | 代价 / 风险 |
| --- | --- | --- | --- | --- |
| 外部前端 + HA API（HA Bridge 采用的模式） | 独立部署一个 Web 应用，用 HA 地址 + **长期访问令牌**调用 REST / WebSocket | S07、S08、S12（quick-start「2. 连接 Home Assistant」） | 外壳完全自主，可闭源、可独立发版；部署在 Docker / HAOS Add-on / NAS | 需管理令牌与安全；要跟随 HA API 变化；嵌入 HA 侧栏需靠 HA 的"网页"仪表盘（iframe） |
| HA 自定义面板 / 卡片 | 作为 custom card / panel 加载进 HA 前端，直接拿 `hass` 对象 | S10 | 原生侧栏入口、复用 HA 登录态与主题 | 受 HA 前端版本影响；官方提醒内部元素不是稳定 API；更新随 HA 走 |
| Add-on + Ingress | 自己的容器提供网页，HA 代登录并挂侧栏入口，Supervisor 代理转发 | S09 | 无需开端口、单点登录、支持 WebSocket、安全评级好 | 只适用于 Supervisor 体系（HAOS/HA Add-on）；相对 URL 和 `X-Forwarded-Prefix` 容易踩坑；`X-Ingress-Path` 将于 2027.12 移除 |
| Fork HA Core / Frontend | 直接改 HA 源码并改品牌、精简功能 | S01、S02、S06 | 控制力最强，可深度定制 | 每月上游更新要合并；按 §4(b) 标注修改；不得用 HA 商标；维护成本最高 |

- **REST vs WebSocket 的官方定位**（S07）：REST 适合脚本和外部系统的简单一次性请求；需要持续连接、跟随状态变化时用 WebSocket API——HA 自己的前端就用 WebSocket，命令也更多。WebSocket 连接在 `/api/websocket`，需先完成认证流程；核心命令包括订阅事件、订阅实体、调用动作/服务、获取状态、渲染模板、ping 等（S08）。
- **HA Bridge 的真实架构**（S12）：
  - 这是一个独立部署的第三方 UI（Docker、NAS、HAOS Add-on 均可部署），HACS 之外的个人产品；它不替代 HA——官方介绍明确"Home Assistant 负责接入设备和运行自动化；HA Bridge 决定设备显示在哪里、点一下做什么"。
  - 连接方式：首次设置里填写 HA 地址和**长期访问令牌**（"让 HA Bridge 连接 HA 的专用钥匙"）。
  - 嵌入方式：在 HA 的 设置 → 仪表盘 → 添加仪表盘 → 选择「网页」，把 HA Bridge 的中控地址填进去并添加到侧边栏；HA 只提供 `网页` 仪表盘 iframe，不安装额外卡片、不改 YAML。
  - 3D 交互、仪表盘、户型均保存在用户自己部署的 HA Bridge 里；账号激活、授权与设备绑定由产品自己的服务端管理，**3D 交互按授权开放，永久授权收费**，产品由个人独立开发和维护。
  - 视频 BV1zaSWzGE6p 的元数据（标题、简介、话题 `#HaBridge`）与官网/文档一致（S11、S13），说明用户看到的 3D 演示就是这个商业产品。
- **中文商业面板生态存在先例**（S14）：HaBridge 2026-08-23 上线，9 月 9 日更新"从 2D 到 3D 数字孪生"，社区评论区出现价格口径"变成 79.9 了"；AURA Grid 主张"HA 负责底层设备、UI 层独立"并明示"暂不开源"；3D 未来家仍在排队内测。这些产品都架在 HA 接口与卡片体系之上。**注意：价格与"暂不开源"来自社区报道，不是官方价格表；正式成稿需标注来源。**
- **更新控制的现实约束**：
  - HA 每月第一个周三发稳定版，前一周 beta，发版后通常每周发布一次补丁（S06）。对依赖 HA API/前端结构的外壳而言，上游月更意味着持续的兼容性测试（S14 把这一成本称为"版本耦合"，并举例 `light` 组件改名 `lights`）。
  - 如果为了减少适配而长期锁定旧版 HA，就会错过安全修复与补丁；你需要自己承担回移补丁或安全风险的说明责任。
  - 如果你 fork 了 HA：除了每月合并上游，还要按 Apache 2.0 §4(b) 在修改过的文件上标注变更、保留声明与 NOTICE（S01），并注意不能用 Home Assistant 名称与 Logo 做商业宣传（S02）。
  - 你的外壳本身可以不跟 HA 版本同步发版（可用自己的更新节奏），但这只是"外壳更新由你决定"；HA 本身仍由上游（或用户自行）更新。想把两者都完全控制，就要以"发行包/整机"的方式交付并承担分发义务。
- **服务型商业化参照**（S15）：Selora Homes 2025-10-30 由 Open Core Ventures 投资发布，基于 Home Assistant 提供专业安装、24/7 监控、SLA 支持等；不靠改 HA 源码收费，而是卖安装、配置和支持。对用户是另一种可选商业路径（尤其面向非技术家庭）。

### 问题 3：3D 可视化项目（含视频项目）现状与许可证

**结论：用户看到的视频项目是闭源商业产品 HA Bridge；GitHub 上有多个可作基础的开源 3D 项目，但许可证从 MIT、GPL-3.0 到需人工核实的都有，且代码许可不等于模型素材许可。**

| 项目 / 产品 | 形态 | 许可证（已核对） | 活跃度（2026-12-25） | 与 HA 的集成方式 | 商用注意 |
| --- | --- | --- | --- | --- | --- |
| **HA Bridge**（视频 BV1zaSWzGE6p） | 商业闭源独立中控（含 3D 交互增量） | 未见开源许可；社区报道称"暂不开源"（S14） | 现行，个人维护 | 独立部署 + HA 长期访问令牌；HA 侧栏用「网页」仪表盘嵌入 | 付费授权；可作竞品/可行性证据，不能直接复制代码；340 款模型版权归其作者 |
| **neonplan3d** | HA 集成 + 仪表盘卡片，内置编辑器 | **MIT**（S17） | ★1530，最近推送 2026-12-20 | HA 集成/仪表盘卡片 | MIT 需保留版权与许可声明；素材是否单独授权需查 README |
| **homescape** | HA Add-on，本地 3D "dollhouse" | **GPL-3.0**（S16） | ★354，最近推送 2026-12-25 | HA Add-on | GPL-3.0 强 copyleft：若分发衍生/结合作品，需履行源码提供义务；闭源套壳要谨慎 |
| **floor3d-card** | HA Lovelace 3D 卡片，Sweet Home 3D 模型 | **MIT**（S18） | ★633，最近推送 2024-04-06（维护放缓） | 自定义卡片 + 模型文件 | MIT 保留声明；模型来自 Sweet Home 3D 素材库，需核实素材许可 |
| **ha-floorplan-3d** | HA 自定义集成，自带侧边栏面板与规划器 | **MIT**（S21） | ★2，最近推送 2026-12-01（新项目） | 自定义集成 + 侧边栏面板 | MIT；项目很新，稳定性和长期维护需评估 |
| **scene3d-card** | 中文社区 3D 方案（hass_unity_home） | **MIT**（S19） | ★53，最近推送 2025-10-16 | 自定义组件 + 资源包 | 需另放 StreamingAssets 资源包，资源包内模型许可需单独核查 |
| **ha-house3d** | HA 仪表盘内实时 3D | **MIT**（LICENSE 原文；GitHub API 显示 `NOASSERTION`）（S20） | ★83，最近推送 2026-12-24 | 仪表盘卡片 | 以 LICENSE 文件为准；API 标签不可靠 |
| **HA-Floorplanner** | 3D 户型（可 AI 生成描述） | **GPL-3.0**（S23） | ★50，最近推送 2026-12-21 | Add-on / Docker / 卡片 | 同 GPL 注意 |

- **视频核实结论**：B 站 BV1zaSWzGE6p 标题为《把家装进屏幕，回家只需轻轻一点》，简介描述"在 3D 户型里点一下回家模式"，话题含 `#HA Bridge`；对应官网 habridge.cn 与文档 wiki.habridge.cn（S11、S12、S13）。它**不是开源项目**，而是已经商业化售卖的第三方面板。
- **开源项目与商业套壳的关系**：
  - MIT 项目（neonplan3d、floor3d-card、ha-floorplan-3d、scene3d-card、ha-house3d）允许商业使用、修改、闭源分发、再许可，条件是保留版权与许可声明；适合作为闭源外壳的 3D 基础或参考实现。
  - GPL-3.0 项目（homescape、HA-Floorplanner）为强 copyleft：如果把它作为衍生作品的一部分分发，通常需要按 GPL 提供相应源码；不能直接改写后闭源打包，具体边界需律师确认。
  - 没有一个项目的代码许可证自动覆盖其 3D 模型/贴图/字体：HA Bridge 的 340 款模型是其自有资产；Sweet Home 3D 家具库、社区上传的 GLB、scene3d-card 的资源包、字体等都可能另有许可，商用前须逐个核对。
  - 自研也可以：HA 官方文档说明自定义卡片/面板是自定义元素（S10）；网页可放到 HA 侧栏（S09/S12），或者像 HA Bridge 一样独立部署再嵌入 "网页" 仪表盘。

### 综合判断（对应"你看我的想法如何"）

1. **方向可行，且已经有先行者**：HA Bridge（闭源付费，中文市场，3D 户型）和 Selora Homes（服务型）都说明"HA + 简化界面 + 服务"有商业空间。
2. **三个问题的直接回答**：
   - ① **可以商用**——HA 核心为 Apache 2.0，允许商业使用、修改、闭源分发；但必须履行 Apache 2.0 的声明/变更标注/NOTICE 义务，且**不能把 Home Assistant 名称、Logo 当作自己的商业品牌**；第三方集成/卡片/模型要逐个查许可证（小米集成明确非商业）。
   - ② **套壳可行**——最常见、风险最低的是"外部外壳 + HA API（长期访问令牌）"，或"Add-on + Ingress"，或"自定义面板/卡片"。更新由你决定只能针对你的外壳/发行包；HA 上游仍然月更，你要么跟随测试适配，要么 fork 并承担合并 + 安全补丁 + 修改标注义务。
   - ③ **3D 可以直接用开源或自研**——MIT 项目适合商业外壳的底子（neonplan3d、floor3d-card、ha-house3d 等）；GPL-3.0 项目（homescape 等）不能随手闭源打包；视频里的 HA Bridge 是闭源商业产品，不是开源项目，说明这条路已经被验证但竞争已存在。
3. **建议的落地顺序（MVP）**：
   - 先做"外壳 + 2D/3D 看板"，用 HA 长期访问令牌连接家用 HA；3D 选 MIT 项目或自研，先用占位/自建模型验证交互；
   - 分发包形态先选 Docker / HAOS Add-on，嵌入 HA 侧栏走"网页"仪表盘（HA Bridge 已验证的做法）；
   - 建立"HA 月更回归测试 + 固定发布节奏 + 回滚/备份"流程，把更新主动权和风险讲清楚；
   - 商业前做一次许可证清点：HA 核心声明、每个集成/卡片/3D 项目/LICENSE、模型与字体资产；不使用 Xiaomi 等非商业集成；产品名与宣传不碰 Home Assistant 商标/Logo；
   - 如果想做整机/预装（分发 HA 本身），额外准备 Apache 2.0 许可副本、NOTICE、修改文件标注与安全更新责任。

## 覆盖与缺口

**已覆盖**
- HA 核心许可证（Apache 2.0）与再分发义务、商标条款原文（S01）。
- 官方品牌政策（名称写法、Logo、商业许可、Works with Home Assistant）（S02）。
- 官方组织与商业伙伴结构（S05）。
- 第三方集成许可的反例：小米非商业许可（S04）；HACS 与插件许可需区分（S22）。
- 套壳接入技术：REST、WebSocket、Ingress、自定义卡片/面板（S07–S10）。
- HA 发布节奏与更新风险（S06、S14）。
- 商业先例：HA Bridge（S11–S13）、中文商业面板生态（S14）、Selora Homes（S15）。
- 3D 项目清单与许可证（S16–S21、S23），并核实用户给出的视频项目归属。

**缺口 / 需保持审慎的点**
- HA Bridge 的"闭源"没有看到官方代码仓库的明确规定；依据是官方文档未提供开源许可、GitHub 仅见 Add-on 安装仓库、以及社区报道（S14）称"暂不开源"。成稿需用"据社区报道/官方文档未提供开源许可"表述。
- HA Bridge 79.9 元定价来自社区文章评论口径（S14），官方授权页只写"具体价格以支持中心实际展示为准"——不要写成官方定价。
- Selora Homes 是否完全开源、开放哪些部分，本次只读到发布稿；如需展开"open-core"细节需补查其官网/仓库。
- 3D 项目的模型/素材许可证多数未逐一读取；成稿中作为**风险提醒**，不替项目下结论。
- 没有覆盖正式法律意见、中国/欧盟本地合规（如 CRA 对商业 add-on 的义务）、税务与商标注册流程；这些超出学习笔记范围，仅作提醒。
- WebSocket API 的具体命令细节、自定义面板的完整代码示例未深入；如正文需要最小示例，P3 再决定是否补一个 REST/WebSocket 调用片段。
- 开源许可与"套壳是否构成衍生作品"的法律判断需律师；笔记只能给出通行理解并提示咨询专业人士。

## 下游写作交接

- 建议笔记类型：概念 + 对比（可行性评估）；目标读者：有 HA 基础、在考虑商业化/产品化的个人开发者。
- 主线：先给结论（可行，但分三层看：代码许可 / 品牌 / 第三方资产），再分别回答三个问题，最后给 MVP 与合规清单。
- 每章必须带上来源编号并在脚注保留 URL；社区报道与官方原文分开标注。
- 入门优先写法：用"租房 vs 自有房产""借书卡 vs 送书""改装车能否贴原厂标"等类比；抽象结论配对照表（许可允许/不允许、方案对比、3D 项目对比）。
- 重点表格：① Apache 2.0 能/不能/必须做；② 套壳四种方案对比；③ 3D 项目许可证与活跃度对比；④ 商业前合规清单。

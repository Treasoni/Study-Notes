# 基于 Home Assistant 的商业化智能家居产品可行性评估 - 探索结果

- **检索日期**: 2026-12-25
- **探测方式**: 网页搜索 + GitHub API + 官方文档原始页面读取
- **探测方向**: 3 条独立线索（许可证合规 / 套壳架构与更新控制 / 3D 可视化项目）

## 候选来源

### 方向 A：许可证与品牌合规

1. **The Apache 2.0 License（官方许可证页）**
   - URL: https://www.home-assistant.io/developers/license/
   - 来源层级: 官方文档
   - 相关性: 直接声明 Home Assistant 源码采用 Apache License 2.0，是核实"能否商用/修改/分发"的原文依据。
   - 日期: 页面显示文档版本 2026.12.3；检索 2026-12-25
   - 评分: 5

2. **Name and logo（官方品牌政策）**
   - URL: https://contributors.home-assistant.io/brand/name-and-logo/
   - 来源层级: 官方文档
   - 相关性: 名称写法规范、Logo 归 Open Home Foundation 所有、商业使用需书面许可；回答"产品名与宣传能否用 Home Assistant"。
   - 日期: 现行页面（提到 2026-10 改名 Home Assistant Link）；检索 2026-12-25
   - 评分: 5

3. **Home Assistant 官方仓库许可证元数据**
   - URL: https://github.com/home-assistant/core（另核查 frontend / supervisor / operating-system / iOS / android）
   - 来源层级: 官方仓库
   - 相关性: GitHub API 返回 6 个核心仓库均为 Apache-2.0；用于确认核心组件许可一致性。
   - 日期: 检索 2026-12-25
   - 评分: 5

4. **Xiaomi 官方集成 LICENSE（ha_xiaomi_home）**
   - URL: https://raw.githubusercontent.com/XiaoMi/ha_xiaomi_home/main/LICENSE.md
   - 来源层级: 一级（项目自有许可原文）
   - 相关性: 第三方集成采用自定义非商业许可，并限制"小米/米家"宣传；说明"HA 核心可商用"不等于"所有集成可商用"。
   - 日期: 检索 2026-12-25
   - 评分: 5

5. **HACS integration 仓库**
   - URL: https://github.com/hacs/integration
   - 来源层级: 官方生态仓库（MIT）
   - 相关性: 常见插件市场与安装渠道，其许可证与被安装插件的许可证需区分。
   - 日期: 检索 2026-12-25
   - 评分: 3

6. **Home Assistant Community 讨论帖 "Tell Me I'm Wrong"**
   - URL: https://community.home-assistant.io/t/tell-me-im-wrong/1029682
   - 来源层级: 社区讨论
   - 相关性: 讨论商业 fork / HACS 被官方吸纳引发的社区担忧，反映品牌与信任风险。
   - 日期: 2026-10（搜索结果显示）
   - 评分: 3

### 方向 B：套壳架构与更新控制

1. **Add a web interface with ingress（官方 Ingress 指南）**
   - URL: https://contributors.home-assistant.io/apps/guides/ingress/
   - 来源层级: 官方文档
   - 相关性: 外部应用如何通过 HA Ingress 提供页面/代理（含 WebSocket），身份由 HA 校验，适合做"嵌在 HA 里的外壳"。
   - 日期: 检索 2026-12-25
   - 评分: 5

2. **WebSocket API（官方开发者文档）**
   - URL: https://contributors.home-assistant.io/core/internals/websocket-api/
   - 来源层级: 官方文档
   - 相关性: 第三方前端/外壳与 HA 通信的核心接口（认证流程、get_states、call_service、subscribe_events 等）。
   - 日期: 检索 2026-12-25
   - 评分: 5

3. **Custom cards and more（官方前端自定义文档）**
   - URL: https://contributors.home-assistant.io/frontend/custom-ui/
   - 来源层级: 官方文档
   - 相关性: 自定义卡片与面板机制；说明外壳可以作为 HA 自定义面板或独立前端接入。
   - 日期: 检索 2026-12-25
   - 评分: 4

4. **《HaBridge 79.9、AURA Grid 闭源、3D 未来家排队内测》（中文社区观察）**
   - URL: https://post.smzdm.com/p/apqvdlp7/
   - 来源层级: 二级 / 社区报道
   - 相关性: 集中比较三个中文商业 HA 面板产品；指出 HA 月更节奏下，商业闭源 UI 承担"升级适配义务"，存在"版本耦合"和"停更即无退路"风险。
   - 日期: 2026-09-30（页面时间）
   - 评分: 4

5. **Selora Homes launches（Open Core Ventures）**
   - URL: https://opencoreventures.com/insights/selora-homes-launches-to-bridge-smart-home-reliability-gap/
   - 来源层级: 二级（商业公司发布）
   - 相关性: 基于 Home Assistant 做专业安装、监控与支持的开源核心（open-core）商业案例，可作为"服务型商业化"的参照。
   - 日期: 2025-10-30
   - 评分: 4

6. **home-assistant-js-websocket（官方 JS 客户端）**
   - URL: https://www.npmjs.com/package/home-assistant-js-websocket
   - 来源层级: 官方库
   - 相关性: 外壳前端接入 HA WebSocket 的现成客户端，含认证、订阅、重连。
   - 日期: 检索 2026-12-25
   - 评分: 3

### 方向 C：3D 可视化项目

1. **B 站视频 BV1zaSWzGE6p 及其对应项目 HA Bridge**
   - URL: https://www.bilibili.com/video/BV1zaSWzGE6p/ ；产品文档 https://wiki.habridge.cn/
   - 来源层级: 用户提供的线索 + 官方产品文档（经 B 站公开接口核实）
   - 相关性: 视频标题《把家装进屏幕，回家只需轻轻一点》，话题含 `#HA Bridge`，作者「大野爱折腾」；HA Bridge 是连接 HA 的第三方中控面板，以 3D 户型、零代码编辑为卖点。
   - 日期: 视频信息检索 2026-12-25；HA Bridge 文档现行
   - 评分: 5

2. **HA Bridge 文档站（产品介绍 / 授权与激活）**
   - URL: https://wiki.habridge.cn/introduction.html ；https://wiki.habridge.cn/purchase.html
   - 来源层级: 商业产品官方文档
   - 相关性: 独立部署、连接 Home Assistant、可嵌入 HA 侧边栏；3D 交互功能按授权开放，永久授权收费，个人独立开发——与用户的"套壳 + 3D + 商业化"思路几乎一一对应，且为闭源售卖模式。
   - 日期: 现行页面；检索 2026-12-25
   - 评分: 5

3. **muratozturkdev/homescape**
   - URL: https://github.com/muratozturkdev/homescape
   - 来源层级: 开源项目
   - 相关性: 面向 HA 的 3D 户型，本地运行、程序化生成模型；**GPL-3.0**，商用集成/分发需评估 copyleft 义务。
   - 日期: 最近推送 2026-12-25；★354
   - 评分: 4

4. **Mastershort/neonplan3d**
   - URL: https://github.com/Mastershort/neonplan3d
   - 来源层级: 开源项目
   - 相关性: 高活跃 HA 3D 户型项目，内置编辑器，**MIT**；常与 homescape 等并列比较。
   - 日期: 最近推送 2026-12-20；★1530
   - 评分: 4

5. **adizanni/floor3d-card（老牌 Floor3D Card）**
   - URL: https://github.com/adizanni/floor3d-card
   - 来源层级: 开源项目
   - 相关性: 早期 HA 3D 户型卡片，基于 Sweet Home 3D 导出模型，**MIT**；但最近推送 2024-04-06，维护放缓。
   - 日期: 最近推送 2024-04-06；★633
   - 评分: 4

6. **FrostZhang/scene3d-card**
   - URL: https://github.com/FrostZhang/scene3d-card
   - 来源层级: 开源项目（中文社区）
   - 相关性: 中文社区 hass_unity_home 风格的 3D 方案，自带编辑器，**MIT**；与 B 站中文教程生态相关。
   - 日期: 最近推送 2025-10-16；★53
   - 评分: 3

7. **Rafail-Mathiou/ha-floorplan-3d / kichappa/ha-house3d / BuRnEd4AiM/HA-Floorplanner**
   - URL: https://github.com/Rafail-Mathiou/ha-floorplan-3d ；https://github.com/kichappa/ha-house3d ；https://github.com/BuRnEd4AiM/HA-Floorplanner
   - 来源层级: 开源项目
   - 相关性: 较新的 3D 户型方案，许可证分别为 MIT / NOASSERTION（需核实）/ GPL-3.0，用于补充许可证差异案例。
   - 日期: 最近推送均在 2026-11 至 2026-12；★2–83
   - 评分: 3

## 方向选择

**自动模式（auto）：选择三线并行，合并为一次深度收集。**

- **选择**: 方向 A（许可证与品牌合规）+ 方向 B（套壳架构与更新控制）+ 方向 C（3D 可视化项目）全部纳入。
- **理由**: P0 的三个核心问题分别对应三条线，且用户最终问"你看我的想法如何"，需要把三者合成一个综合判断；只选其中一条会漏掉用户明确提出的问题。三条线共享同一组证据（HA 核心许可证、HA API/面板机制、3D 项目的实际许可证），P2 一次收集可以避免重复。
- **收敛范围**: P2 核心来源控制在约 8–12 个（每条线 3–4 个），其余候选只在明确缺口时补充。
- **P2 预计规模**: 官方许可与品牌原文 2–3 篇；官方 Ingress/WebSocket/自定义面板文档 2–3 篇；商业案例 2–3 个（HA Bridge、Selora Homes、中文商业面板观察）；3D 开源项目仓库 3–4 个（许可证、维护状态、接入方式）；约 5000–7000 字成稿的素材量。

## 覆盖缺口与下一步

1. **Apache 2.0 具体义务条款**：需要摘录第 4 条（再分发保留声明）与第 6 条（不授予商标权）等原文，并核对修改文件需标注变更的要求。
2. **HA Bridge 是否开源**：二手报道称"暂不开源"，需以官方文档/授权页或仓库 README 原文确认；同时确认其与 HA 的连接方式（API Token / WebSocket / 插件）。
3. **第三方集成许可证差异**：小米集成是明确的反例，建议再补 1–2 个 GPL/AGPL/无许可证的集成或卡片案例，说明"逐个核查 LICENSE"的必要性。
4. **HA 官方商业化边界**：Home Assistant 归 Open Home Foundation，Nabu Casa 是官方商业伙伴；需要确认"Works with Home Assistant"认证、Logo 授权与普通第三方套壳的区别。
5. **3D 项目资产许可**：部分项目许可证只覆盖代码，模型/贴图/字体可能另有许可；ha-house3d 显示 `NOASSERTION`，需在 P2 查 README/LICENSE 原文。
6. **法律边界**：本笔记只做开源许可证与产品风险提示，不提供正式法律意见；中国本地隐私/数据合规仅作提醒，不展开。

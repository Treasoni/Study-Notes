# P2 深度研究素材

检索日期：2026-12-26。范围：围绕 `00_intent.md` 的 6 个核心问题，按 P1 选定主线「新建子用户 → 只给 DNSPod 权限 → 创建子用户 API 密钥 → 填进 1Panel DNS 账户 → 维护」收集。来源编号与 `sources/` 文件名一致（括号内为 `01_explore_result.md` 的 P1 编号）。凡标注「推导」的条目没有原文直接表述，正文写作时必须明说是根据什么推出来的，或按缺口处理。

## 来源清单

| ID | 标题 | URL | 层级 | 发布日期/版本 | 本地快照 | 支撑问题 |
| --- | --- | --- | --- | --- | --- | --- |
| S01（P1 S1） | 新建子用户（访问管理 · 用户指南） | https://cloud.tencent.com/document/product/598/13674 | 一手 | 页面未标注 | `sources/S01_new-sub-user.md` | Q2 |
| S02（P1 S2） | 子账号访问密钥管理 | https://cloud.tencent.com/document/product/598/37140 | 一手 | P1 记录更新 2026-05-09 | `sources/S02_sub-account-access-key.md` | Q1、Q4、Q5 |
| S03（P1 S5） | 授权管理（访问管理） | https://cloud.tencent.com/document/product/598/10602 | 一手 | P1 记录更新 2026-12-02 | `sources/S03_authorization-management.md` | Q3 |
| S04（P1 S7） | 授权策略语法（云解析 DNS） | https://cloud.tencent.com/document/product/302/105718 | 一手 | P1 记录更新 2024-11-28 | `sources/S04_dnspod-policy-syntax.md` | Q3 |
| S05（P1 S8） | 使用 DNSPod CAM 访问管理 | https://cloud.tencent.com/document/product/302/105720 | 一手 | P1 记录更新 2024-11-28 | `sources/S05_dnspod-cam.md` | Q3 |
| S06（P1 S9，更正 URL） | 云解析 DNS 可授权资源类型与 API 粒度 | https://cloud.tencent.com/document/product/598/99243 | 一手 | 页面未标注 | `sources/S06_dnspod-api-granularity.md` | Q3 |
| S07（P1 S10） | 安全实践教程（访问管理） | https://cloud.tencent.com/document/product/598/10592 | 一手 | 页面未标注 | `sources/S07_cam-security-practice.md` | Q1、Q6 |
| S08（P1 S11） | 云 API 密钥安全使用方案 | https://cloud.tencent.com/document/product/664/118203 | 一手 | 页面未标注 | `sources/S08_api-key-security.md` | Q1 |
| S09（P1 S13） | 定期轮转访问密钥（AccessKey）的安全建议 | https://cloud.tencent.com/document/product/598/123925 | 一手 | 页面未标注 | `sources/S09_rotate-access-key.md` | Q1、Q6 |
| S10（P1 S14） | 1Panel DNS 账户文档（v2） | https://1panel-dev.github.io/docs/v2/user_manual/websites/certificate_dns/ | 一手 | 站点 v2 文档 | `sources/S10_1panel-dns-account-doc.md` | Q5 |
| S11（P1 S15） | 1Panel v2.6.1 DNS 账户创建页源码 | https://github.com/1Panel-dev/1Panel/blob/v2.6.1/frontend/src/views/website/ssl/dns-account/create/index.vue | 一手 | v2.6.1 标签 | `sources/S11_1panel-dns-account-create.vue` | Q5 |
| S12（P1 S12） | 清理闲置访问密钥（AccessKey）的安全建议 | https://cloud.tencent.com/document/product/598/142384 | 一手 | 页面未标注 | `sources/S12_idle-access-key.md` | Q6 |
| S13（P1 S4） | API 密钥相关问题（访问管理 FAQ） | https://cloud.tencent.com/document/product/598/56394 | 一手 | 页面未标注 | `sources/S13_api-key-faq.md` | Q4 |
| S14（P1 S3） | 主账号访问密钥管理 | https://cloud.tencent.com/document/product/598/40488 | 一手 | 页面未标注 | `sources/S14_main-account-access-key.md` | Q1、Q4 |
| S15（P2 补充） | 1Panel v2.6.1 → lego v5 腾讯云 DNS provider 调用链 | https://github.com/1Panel-dev/1Panel/blob/v2.6.1/agent/utils/ssl/dns_provider.go ；https://github.com/1Panel-dev/lego/blob/v5.3.1/providers/dns/tencentcloud/tencentcloud.go ；`…/tencentcloud/wrapper.go` | 一手（源码） | 1Panel v2.6.1 / 1Panel-dev/lego v5.3.1 | `sources/S15_1panel-lego-tencentcloud-dns-provider.md` | Q5、Q3 |
| L01（P1 S16） | 本库《HTTPS 与反向代理》5.6「DNS 账号怎么建」 | `网络与部署/域名完全上手/05_https-reverse-proxy.md:188` | 本地 | 2026-12-26 | 正式笔记 | Q5、链接落点 |

未抓取：P1 的 S6（DNSPod 访问管理概述，302/105690）——P2 未用到，不列为依据。

素材质量：官方文档 11 篇（S01–S10、S12–S14，其中 S11、S15 为官方仓库源码 2 处，合计官方一手 15 条）；教程/深度文章 0；本地 1。全部一手来源，满足官方文档优先。

## 结论与来源

### Q1 为什么用子用户 API 密钥，而不是主账号密钥

- 主账号对名下资源有**完全控制权限**，包括账单信息（S07「身份安全 · 2. 勿为根用户创建访问密钥」）；「包括财务、用户权限和数据管理」，泄露后「可能造成全局性、灾难性的安全事件，且权限无法快速收回」（S09「访问密钥信息盘点及处理建议 · 不使用主账号密钥」）。
- 官方措辞：「**强烈建议您不要为根用户创建访问密钥对**」（S07）；「**腾讯云强烈建议您不要创建或使用主账号密钥**」（S09）；主账号 API 密钥「代表您的账号身份和所拥有的权限，**等同于您的登录密码**」（S14「创建主账号 API 密钥 · 说明」）。
- 泄露后果的案例：攻击者用泄露的**主账号 AK** 新增用户、登录控制台并购买服务器挖矿（S08「典型案例」第 3 行）；「攻击可利用单一凭证完成：创建子账号 > 提权 > 接管云资源……甚至登录云平台控制台扩大攻击面」（S08「权限滥用」）。
- 子用户密钥的权限边界：子用户/协作者「可以在**权限范围内**通过 API、SDK 或其他开发工具管理主账号下的资源」（S02「操作场景」/「创建子账号 API 密钥」）；权限由给子用户关联的策略决定（S03「操作场景」：用户默认没有任何权限）。
- 人员账号与程序账号分离：「人员子账号不创建访问密钥（AccessKey），仅允许登录控制台；程序子账号仅使用访问密钥（AccessKey），不允许登录控制台」（S09）；「编程访问：只需要通过 API 访问资源，创建访问密钥即可。控制台访问：只需要通过控制台操作资源，设置登录密码即可」（S07「登录安全 · 3」）；「如果只需要 API，仅申请 API 权限用户即可，不要把控制台和 API 的用户混合」（S08「AK 安全实践教程」）。
- 最小权限原则原文：「仅授予执行任务所需的最小权限，不要授予更多无关权限」（S07「权限安全 · 1」；S08「遵循最小权限原则申请账户」）。
- 密钥数量与显示规则：一个主账号最多 2 个 API 密钥（S14「创建主账号 API 密钥 · 说明」）；一个子用户/协作者最多 2 个（S02「创建子账号 API 密钥 · 说明」）；自 2023-11-30 起对所有主账号、子账号的密钥关闭查询 SecretKey 功能，仅支持在创建时保存（S02/S14 顶部「注意」）。
- 轮转要求：子账号密钥「至少 90 天一轮转」，敏感业务更严（S09）。

### Q2 新建子用户：控制台路径与字段

- 前提：能创建子账号的是「拥有管理员权限（AdministratorAccess）或者拥有访问管理全读写权限（QcloudCamFullAccess）的子账号」（S01「操作场景」），主账号本身可操作；入口为访问管理控制台 `https://console.cloud.tencent.com/cam` 的**用户列表**（S01 控制台步骤）。
- 三种创建方式（S01「说明」表）：
  - 快速创建：创建管理员用户，「可默认拥有 AdministratorAccess 权限，可修改」——不要用于本场景；
  - 自定义创建：普通子用户，「根据需要绑定策略权限」——本场景选这个；
  - 微信/企业微信导入：把微信/企业微信好友作为子用户（要求主账号已绑定微信/企业微信）——不选。
- 自定义创建步骤（S01「通过控制台创建 · 自定义创建」）：
  1. 访问管理控制台 → 左侧「用户」→「用户列表」→ 单击**新建用户**；
  2. 在新建用户页面单击**自定义创建**，进入「选择用户类型」页面；
  3. 选择**可访问资源并接收消息**（不要选「仅用于接收消息」，那个不访问资源）→ 单击**下一步**填写用户信息；
  4. 根据页面提示填写并确认信息 → 单击**完成** → 进入「提示新建子用户成功」页面。
- 配额：未实名认证主账号 24 小时内最多创建 10 个子账号（S01「通过控制台创建」说明）。
- 访问方式（编程访问 / 控制台访问）的勾选项：S01 第 4 步只写「根据页面提示填写并确认信息」，**没有逐字列出勾选框**（缺口）。可用的原则性依据：程序子账号只用访问密钥、不登录控制台（S09）；编程访问只需要访问密钥（S07「登录安全 · 3」）；不要把控制台和 API 用户混用（S08）。→ 写正文时用「以控制台实际显示为准」+ 选「编程访问」、不选控制台访问/登录密码的说法。
- 通过 API 创建时可限制子用户仅编程访问（S01「通过 API 创建」说明）：策略 action `cam:AddUser`，condition `for_any_value:bool_equal` 要求 `cam:console_login` = `["false"]`。仅作了解，不必进主流程。

### Q3 只给 DNSPod 权限：怎么授权、策略怎么写

- 默认无权限：「创建用户/用户组时，默认没有任何权限，您可以通过为其关联策略，使用户/用户组获得对应的操作权限」（S03「操作场景」）→ 建完子用户必须授权。
- 两条授权路径，功能相同（S03）：
  1. 策略页 `https://console.cloud.tencent.com/cam/policy` → 选策略类型（预设策略/自定义策略）→ 搜索策略 → 操作列**关联用户/组/角色** → 勾选用户 → **确定**；
  2. 用户列表 → 目标用户操作列**授权** → 选策略类型 → 勾选策略 → **确定**。（也可用用户组，本笔记不展开。）
- 两个 DNSPod 预设策略（S04「策略示例」）：
  - `QcloudDNSPodFullAccess`：`{"statement": [{"action": ["dnspod:*"],"effect": "allow","resource": "*"}],"version": "2.0"}`——DNSPod 完全管理权限；
  - `QcloudDNSPodReadOnlyAccess`：`{"statement": [{"action": ["dnspod:Describe*"],"effect": "allow","resource": "*"}],"version": "2.0"}`——只读，**不能创建/更新/删除**。
- 预设策略的边界（S05「注意」）：这两个预设策略「包含了该账号下 DNSPod 的相关全部资源，例如域名解析、付费套餐等」；`QcloudDNSPodFullAccess` 可改解析记录、删域名，「但不包含账号设置、费用中心等操作」。只读策略能看记录但不能改（S05 正文）。
- 策略语法字段（S04「CAM 策略语法」）：`version`（必填，目前仅 `"2.0"`）、`statement`（一条策略仅一个）、`action`（API 或 permid）、`resource`（六段式）、`condition`（非必填：操作符、操作键、操作值）、`effect`（`allow` / `deny`）。
- DNSPod 授权粒度（S06「基本信息」）：CAM 产品名「云解析 DNS」，简称 `dnspod`，控制台访问 支持，按标签授权 支持，**授权粒度 资源级**，IP 限制 部分支持。资源级接口的资源六段式写法：`qcs::dnspod::uin/${uin}:domain/{DomainId}`（S06 各接口行）。操作级接口资源为 `*`，如果策略限定了具体资源，CAM 判定该接口无权限（S06「接口授权粒度」）。
- 1Panel 实际调用的 DNSPod 接口（S15，源码核实）：1Panel v2.6.1 的 `TencentCloud` DNS 账户走 1Panel-dev/lego v5.3.1 的 tencentcloud provider：`DescribeDomainList`（找托管域名和 DomainId）→ `CreateRecord`（加 TXT）→ `DescribeRecordList`（找 TXT）→ `DeleteRecord`（删 TXT）。**没有调用 ModifyRecord**。
- 这 4 个接口在 S06 表的授权粒度（均为资源级，六段式 `qcs::dnspod::uin/${uin}:domain/{DomainId}`，IP 限制均为「不支持」）：
  - `CreateRecord` 添加解析记录（S06「写操作」）；
  - `DeleteRecord` 删除解析记录（S06「写操作」）；
  - `DescribeRecordList` 获取解析记录列表（S06「读操作」）；
  - `DescribeDomainList` 获取域名列表（S06「列表操作」）。
  - IP 限制「不支持」的含 `CreateRecord`、`DeleteRecord`、`DeleteDomain`、`DescribeDomain`、`DescribeRecordList`、`DescribeDomainList`（S06 对应行）→ 用 IP 条件限制这份策略会让 1Panel 调不通（推导：不支持 IP 限制的接口在 IP 条件策略下无法匹配；正文若写，须说明依据与需实测）。
- 最小权限自定义策略（**推导**：action 取自 S15 调用链，写法取自 S04/S06；上线前需在控制台用子用户实测）：

```json
{
  "version": "2.0",
  "statement": [
    {
      "effect": "allow",
      "action": [
        "dnspod:DescribeDomainList",
        "dnspod:DescribeRecordList",
        "dnspod:CreateRecord",
        "dnspod:DeleteRecord"
      ],
      "resource": ["*"]
    }
  ]
}
```

  - 说明：`resource: ["*"]` 与两个预设策略的写法一致，范围是账号下全部 DNSPod 资源，但 action 已收敛到 1Panel 用到的 4 个接口（预设 FullAccess 是 `dnspod:*`）。`<主账号UIN>`、`<DomainId>` 不是必填：六段式 `qcs::dnspod::uin/${uin}:domain/{DomainId}` 可把资源进一步限到单个域名，但 S06 把 `DescribeDomainList` 也标成该资源格式，而它按账号列出域名、调用时可能不带域名资源；限定到单域名后是否还能通过，**未实测**（缺口）。
- 从「只给 DNSPod 权限」角度看：预设 `QcloudDNSPodFullAccess` 省事但仍是账号下全部 DNSPod 资源（含付费套餐），自定义策略把 action 缩到 4 个更接近最小权限；只读策略不够用（缺 CreateRecord/DeleteRecord）。

### Q4 子用户 API 密钥：入口、显示时机与限制

- 创建（S02「创建子账号 API 密钥」）：访问管理 → **用户列表** `https://console.cloud.tencent.com/cam` → 单击目标子用户名称 → 用户详情 → 单击 **API 密钥** → 进入「API 密钥」页签 → 单击**新建密钥** → 弹出「**创建 SecretKey**」窗口，展示 SecretId 和 SecretKey。
- 显示时机：自 2023-11-30 起，新建密钥**只在创建时提供 SecretKey**，后续不可再查询（S02 顶部注意 + 创建步骤；S14 顶部注意、S14「创建主账号 API 密钥」说明）。
- 查看：密钥列可直接查看/复制 **SecretId**；SecretKey 关闭查询（S02「查看子账号 API 密钥」）。
- 数量：一个子用户/协作者最多 2 个 API 密钥（S02 说明）；主账号同样最多 2 个（S14）。
- 禁用/启用：禁用后「腾讯云将拒绝当前密钥的所有请求」；单击「启用」可恢复（S02「禁用/启用子账号 API 密钥」）。
- 删除：必须先禁用，再点操作列「删除」；「API 密钥删除后无法恢复」，永久拒绝此密钥所有请求（S02「删除子账号 API 密钥」、S13「删除 API 密钥后能否恢复？」）。
- 访问记录（S02「API 密钥访问记录说明」）：操作列「**更多访问记录**」展示最近三个月内最新 20 条访问记录（含成功和失败），数据量大时可能延迟 2 小时以上；无论调用是否成功/有权限都会被记录；「**最近访问时间**」显示最后使用时间。
- 主账号与子用户的入口差异：主账号在「API 密钥管理」页 `https://console.cloud.tencent.com/cam/capi` 新建/管理（S14）；子用户由管理员在用户详情的「API 密钥」页签管理（S02）；子用户在具备权限时也可登录 `cam/capi` 管理自己的密钥（S12「管理 CAM 子用户访问密钥」）。
- 用途边界：访问密钥用于 API/CLI/SDK 调用，登录密码用于控制台访问（S07「权限安全 · 3」）；API 密钥不能用于登录控制台（推导：由上述分工得出）。

### Q5 填进 1Panel DNS 账户并验证

- 1Panel 入口（S10）：证书列表上方「DNS 账户」按钮 → DNS 账户管理页 → 创建/编辑/删除。「DNS 账户用于调用对应 DNS 服务商 API，自动添加 DNS 解析记录验证域名所有权」。
- 支持的账户类型（S10 列表）同时有「腾讯云」和「DNSPod（即将废弃）」：要用**腾讯云**，别选 DNSPod。
- 表单字段（S11，1Panel v2.6.1 源码，`account.type === 'TencentCloud'` 分支）：只有两个字段，均必填：
  - 标签 **Secret ID**，字段 `authorization.secretID`；
  - 标签 **Secret Key**，字段 `authorization.secretKey`。
- 填什么：填**子用户**的 SecretId 与 SecretKey（S02 创建时保存的那对）；不是主账号的。
- 后端如何用这对密钥（S15）：1Panel agent 把 `SecretID` / `SecretKey` 交给 lego v5 的 tencentcloud provider，直连 `dnspod.tencentcloudapi.com`，做 DNS-01 时调 `DescribeDomainList`、`CreateRecord`、`DescribeRecordList`、`DeleteRecord`；`Present` 建 TXT（`RecordLine "默认"`、TTL 默认 600 秒），`CleanUp` 删 TXT；传播等待 `propagationTimeout = 30 分钟`、`pollingInterval = 10 秒`。
- 验证与排错（**推导**，须在正文标注）：
  - 子用户无权限 → 1Panel 申请证书时会因 `AuthFailure.UnauthorizedOperation` 一类权限错误失败（错误码未实测，缺口）；此时去该子用户「API 密钥 → 更多访问记录」看是否有被拒调用（S02 说明：无论是否成功都会被记录）。
  - 只挂了 `QcloudDNSPodReadOnlyAccess` → 能查（`Describe*`）不能建/删记录（S04/S05）→ 申请失败。
  - 密钥被禁用 → 所有请求被拒（S02）。
  - SecretKey 只显示一次，没保存就只能新建/删除旧密钥（S02）。
  - 密钥填反或前后有空格 → 认证失败（推导）。
  - 子用户「只用于接收消息」→ 不能访问资源（S01）→ 必然失败。
- 与 05 笔记 5.6 的衔接：5.6「DNS 账号怎么建」已有「腾讯云类型填 Secret ID / Secret Key……建议用只授权 DNSPod 权限的子账号」（L01），新笔记承接这句，并可从 5.6 链回。

### Q6 维护：轮换、停用、泄露处置

- 轮转五步（S12「轮转访问密钥」）：① 创建新访问密钥 → ② 把程序/脚本/流水线/第三方里的旧密钥替换为新密钥 → ③ 验证业务调用正常 → ④ **禁用**旧访问密钥 → ⑤ 观察无异常后**删除**旧密钥。S09「密钥轮转操作说明」同：禁用前先用操作审计和 API 密钥「更多访问记录」确认业务已切换。
- 周期：子账号密钥至少 90 天一轮转，敏感业务更严（S09）。
- 闲置密钥（S12）：创建后从未使用、超过 90 天未使用两类；处理：确认无依赖 → 禁用 → 观察 → 删除；无法确认使用方可查操作审计（`https://console.cloud.tencent.com/cloudaudit`）、配置仓库、环境变量、自动化任务、第三方平台（S12 FAQ）；操作日志不含 COS 等数据流类日志（S12 FAQ 注意）。
- 盘点：访问管理 > 概览 `https://console.cloud.tencent.com/cam/overview` → **下载用户凭证报告**，查看主账号下全部密钥清单（S09）。
- 泄露处置（由 S02、S12、S07 组合，属推导步骤）：① 马上**禁用**泄露密钥（禁用即拒绝所有请求，S02）→ ② 新建密钥并替换配置/恢复业务（S12 FAQ「访问密钥被禁用后会有什么影响」）→ ③ 看「更多访问记录」/操作审计（S07「审计安全」）确认异常调用 → ④ 删除旧密钥。主账号已有密钥的处置：「如果业务可以使用 CAM 子用户或临时访问凭证完成，建议停止使用主账号访问密钥」（S12「管理主账号访问密钥」）。
- 条件访问：可用策略 `condition` 限制来源 IP（S07「密钥安全 · 2. 启用条件访问」，指向「限制 IP 访问」598/38037），但本场景 4 个接口 IP 限制为「不支持」（S06），不建议对 1Panel 凭据加 IP 条件（推导）。
- 其它安全建议：勿把 AK 写入代码仓库/镜像/日志/客户端（S12「安全实践教程」、S08「常见 AK 泄露方式」）；为账号开 MFA（S07「权限安全 · 4」）；删除不需要的权限与证书（S07「密钥安全 · 1」）。

## 冲突与差异

1. **P1 候选 S9 的 URL 有误**：P1 记录的 `598/57108` 实际抓到的是「音视频终端 SDK / 腾讯云视立方」页面，不是 DNSPod 粒度表。P2 改用 `https://cloud.tencent.com/document/product/598/99243`（云解析 DNS 可授权资源类型与 API 粒度，表头核实为「云解析 DNS / dnspod / 资源级」）；`www.tencentcloud.com/zh/document/product/598/57108` 是国际站镜像。已用正确页面覆盖 `S06_dnspod-api-granularity.md`。
2. 官方粒度表自身混用 `${domainId}`、`{DomainId}`、`${uin}`、`{uin}` 两种占位写法（如 `CreateRecord` 写 `{DomainId}`，`CreateCNAMEFlatteningConfig` 写 `${domainId}`），含义相同。
3. P1 曾记「S9 摘要：大多数为 `qcs::dnspod::uin/${uin}:domain/{DomainId}`，少数带 region 段」——原文确认极少数行带 `${region}`（如 `DeleteDomainShareByStatus`），与 1Panel 用到的 4 个接口无关。
4. S01 未逐字描述「访问方式」勾选项，与 S07/S08 的原则并用时须标「以控制台实际显示为准」。
5. 1Panel 文档说「关于不同类型 DNS 账户需要的认证信息如何获取，请查阅对应服务商的 API 文档」（S10），没写字段；字段来自 v2.6.1 源码 S11，与上一轮 05 笔记的核实一致。

## 实战要点（给写作阶段）

1. 主线一句话：新建一个只做「申请证书时改解析记录」的子用户 → 只给它 DNSPod 权限 → 在子用户下建 API 密钥 → 把 SecretId/SecretKey 填进 1Panel 的「腾讯云」DNS 账户。
2. 截图/表格都用占位：示例域名 `example.com`、占位密钥 `AKID...` / `...`，绝不出现真实密钥。
3. 每步写清「在哪个页面点什么」：新建用户（`console.cloud.tencent.com/cam` → 用户列表 → 新建用户 → 自定义创建 → 可访问资源并接收消息 → 下一步 → 完成）；授权（策略页搜 `QcloudDNSPodFullAccess` → 关联用户/组/角色，或用户列表 → 授权）；建密钥（用户详情 → API 密钥 → 新建密钥 → 立刻复制 SecretId 和 SecretKey）；1Panel（证书 → DNS 账户 → 创建 → 类型「腾讯云」→ 填 Secret ID / Secret Key）。
4. 「坑」按官方依据写：SecretKey 只显示一次（S02/S14）；子用户默认零权限（S03）；只读策略不能改记录（S04/S05）；密钥删了不能恢复（S02/S13）；子用户密钥最多 2 个（S02）；禁用 = 全拒（S02）；1Panel 类型选「腾讯云」不选「DNSPod（即将废弃）」（S10）；不要用主账号密钥（S07/S09/S14）。

## 覆盖与缺口

| 核心问题 | 证据状态 | 缺口与写作处理 |
| --- | --- | --- |
| Q1 为什么不用主账号密钥 | 充分（S07、S08、S09、S14、S02） | 无实质缺口；官方案例只作引出，不夸大 |
| Q2 新建子用户 | 基本充分（S01） | 控制台「填写用户信息」页的「访问方式」勾选项、按钮文案未逐字核实；写「以控制台实际显示为准」，选「编程访问」，并说明依据 S07/S09/S08 |
| Q3 只授权 DNSPod | 充分（S03、S04、S05、S06、S15） | 最小自定义策略的「4 个 action + resource `*`」是源码推导，未在控制台实测；限定到单个域名/域名 ID 的写法标为进阶且待核实；IP 条件不适用为推导 |
| Q4 子用户 API 密钥 | 充分（S02、S13、S14、S12） | 无实质缺口 |
| Q5 1Panel 填写与排错 | 字段充分（S10、S11、S15） | 权限不足时 1Panel 的具体报错文案、错误码未实测；排错表写成「先查哪几处」而非断言报错原文；用户尚未创建子用户，无可引用的实测记录 |
| Q6 维护与泄露处置 | 充分（S09、S12、S02、S07） | 泄露处置步骤为多来源组合（推导），正文标明「按官方建议组合」 |

其它缺口：
- 未登录腾讯云控制台核对当前界面（同 P1 缺口）。
- 未抓取 S6（302/105690 DNSPod 访问管理概述），其内容与 S05 重叠，不影响结论。
- 未核实：域名 ID（`DomainId`）在 DNSPod 控制台的查看位置；正文若提到按域名限权，写「可以用 API 或控制台查看域名的数字 ID」并标待核，或只给 `resource: ["*"]` 版本。

## 下游交接

- 写作模式：保持 `outline`（默认），不切随性模式。
- 建议大纲（5–6 章，总 2500–4000 字）：
  1. 为什么要用子用户密钥（对照表：主账号密钥 vs 子用户密钥；S07/S09/S14/S02）
  2. 第一步：新建子用户（S01；提醒选自定义创建、别选快速创建；访问方式以控制台为准）
  3. 第二步：只给 DNSPod 权限（两条授权路径 + 两个预设策略 + 最小权限自定义策略 JSON 逐段解释；S03/S04/S05/S06/S15）
  4. 第三步：创建子用户 API 密钥（S02/S14；SecretKey 只显示一次、最多 2 个）
  5. 第四步：填进 1Panel「腾讯云」DNS 账户 + 验证与排错（S10/S11/S15/S02/S05）
  6. 维护：轮换、闲置清理、泄露处置（S09/S12/S02/S07）
- 写作时必须标注为推导/待核的句子：见「覆盖与缺口」表右列。

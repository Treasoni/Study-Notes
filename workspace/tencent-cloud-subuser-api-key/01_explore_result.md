# P1 探测式收集结果

检索日期：2026-12-26。来源层级：一手 = 腾讯云/1Panel 官方文档或源码；二手 = 官方开发者社区文章；本地 = 本库已有笔记。评分 1–5 表示对本次主题的覆盖价值。

## 候选来源

### 视角 1：腾讯云 CAM 子用户创建与子用户 API 密钥

| ID | 标题 | URL | 层级 | 相关性与要点 | 日期 | 评分 |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | 新建子用户（访问管理 · 用户指南） | https://cloud.tencent.com/document/product/598/13674 | 一手 | 三种创建方式（快速创建 / 自定义创建 / 微信·企业微信导入）；用户类型「可访问资源并接收消息 / 仅用于接收消息」；前提为拥有 `QcloudCamFullAccess` 或管理员子账号 | 未读取到更新日期 | 5 |
| S2 | 子账号访问密钥管理 | https://cloud.tencent.com/document/product/598/37140 | 一手 | 子用户详情 →「API 密钥」页签 →「新建密钥」；每个子用户最多 2 个密钥；2023-11-30 起 SecretKey 只在创建时显示；禁用/删除/访问记录 | 更新 2026-05-09 | 5 |
| S3 | 主账号访问密钥管理 | https://cloud.tencent.com/document/product/598/40488 | 一手 | 主账号 API 密钥入口（访问管理 → API 密钥管理），用于对照「主账号 / 子用户密钥入口不同」 | 未读取 | 4 |
| S4 | 密钥相关问题（访问管理 FAQ） | https://cloud.tencent.com/document/product/598/56394 | 一手 | API 密钥只用于 API/CLI/SDK，不能登录控制台；子账号密钥权限跟随子账号；`QcloudCamApiKeyManageAccess` 等细节 | 未读取 | 3 |
| S5 | 授权管理（访问管理） | https://cloud.tencent.com/document/product/598/10602 | 一手 | 给子用户授权两条路径：策略页「关联用户/组/角色」，或用户列表 →「授权」勾选策略 | 更新 2026-12-02 | 5 |

### 视角 2：权限策略（DNSPod 最小权限与密钥安全）

| ID | 标题 | URL | 层级 | 相关性与要点 | 日期 | 评分 |
| --- | --- | --- | --- | --- | --- | --- |
| S6 | 访问管理概述（云解析 DNS） | https://cloud.tencent.com/document/product/302/105690 | 一手 | DNSPod API 与控制台均支持 CAM；子账号默认无任何资源，需主账号授权；凭证可用云 API 密钥或 DNSPod Token | 更新 2024-11-27 | 4 |
| S7 | 授权策略语法（云解析 DNS） | https://cloud.tencent.com/document/product/302/105718 | 一手 | 预设策略 `QcloudDNSPodFullAccess`（`dnspod:*`）与 `QcloudDNSPodReadOnlyAccess`（`dnspod:Describe*`）；策略 JSON 结构 `version`/`statement`/`action`/`effect`/`resource` | 更新 2024-11-28 | 5 |
| S8 | 使用 DNSPod CAM 访问管理 | https://cloud.tencent.com/document/product/302/105720 | 一手 | 按域名给子用户/协作者授权；两个预设策略覆盖账号下全部 DNSPod 资源；FullAccess 不含账号设置与费用中心 | 更新 2024-11-28 | 4 |
| S9 | 云解析 DNS 可授权资源与 API 粒度（CAM） | https://cloud.tencent.com/document/product/598/57108 | 一手 | CAM 简称 `dnspod`，资源级授权，六段式 `qcs::dnspod::uin/${uin}:domain/{DomainId}`；`CreateRecord` 等写接口作用到域名资源 | 未读取 | 4 |
| S10 | 安全实践教程（访问管理） | https://cloud.tencent.com/document/product/598/10592 | 一手 | 「勿为根用户创建访问密钥」、用户组授权、最小权限、MFA、CloudAudit | 未读取 | 4 |
| S11 | 云 API 密钥安全使用方案 | https://cloud.tencent.com/document/product/664/118203 | 一手 | 主账号 AK 泄露可操作名下全部资源；建议避免主账号 AK、最小权限、API 用户与控制台用户分离 | 未读取 | 4 |
| S12 | 清理闲置访问密钥（AccessKey）的安全建议 | https://cloud.tencent.com/document/product/598/142384 | 一手 | 闲置判定（从未使用/超 90 天未用）；轮转流程：新建 → 替换 → 禁用旧 → 删除 | 未读取 | 3 |
| S13 | 定期轮转访问密钥（AccessKey）的安全建议 | https://cloud.tencent.com/document/product/598/123925 | 一手 | 子账号密钥至少 90 天轮转；主/子账号最多 2 个密钥；2025-06-30 起对超 90 天不活跃密钥分批自动禁用（检索摘要，P2 核实原文） | 未读取 | 3 |

### 视角 3：1Panel DNS 账户与本地已有一条

| ID | 标题 | URL | 层级 | 相关性与要点 | 日期 | 评分 |
| --- | --- | --- | --- | --- | --- | --- |
| S14 | 1Panel DNS 账户配置文档 | https://1panel-dev.github.io/docs/v2/user_manual/websites/certificate_dns/ | 一手 | 入口：证书列表上方「DNS 账户」按钮；支持腾讯云等类型，DNSPod 标注「即将废弃」；字段未列，指向服务商 API 文档 | 未读取到更新日期 | 4 |
| S15 | 1Panel v2.6.1 源码 — DNS 账户创建页 | https://github.com/1Panel-dev/1Panel/blob/v2.6.1/frontend/src/views/website/ssl/dns-account/create/index.vue | 一手 | 腾讯云类型要求的字段（Secret ID / Secret Key）与提示文案；与上一轮已核实的面板一致 | v2.6.1 标签 | 5 |
| S16 | 本库《HTTPS 与反向代理》5.6「DNS 账号怎么建」 | 网络与部署/域名完全上手/05_https-reverse-proxy.md:188 | 本地 | 已有一句「腾讯云类型填 Secret ID / Secret Key（…建议用只授权 DNSPod 权限的子账号）」，要接的双链出处 | 2026-12-26 | 5 |

去重：S2 与 .cn 镜像（598/37140 与搜索结果里的 598/32675 链接）为同一页面，保留 `cloud.tencent.com/document/product/598/37140`；S3/TencentCloud 国际站英文同文不重复计入。共 16 条候选，去重后 16 条。

## 方向选择

auto 模式按 P0 意图选定方向：**围绕「新建子用户 → 只给 DNSPod 权限 → 建子用户 API 密钥 → 填进 1Panel DNS 账户」一条主线，不铺开 CAM 角色/SSO/STS 或其它云产品**。

理由：
- 视角 1（S1、S2、S5）给出主流程所需的控制台步骤、字段与限制（密钥最多 2 个、SecretKey 只在创建时显示）。
- 视角 2（S6–S9）给出 DNSPod 的两个预设策略、策略 JSON 结构和资源级粒度，支撑「只授权 DNSPod 权限」的最小权限一节；S10/S11 支撑「为什么不用主账号密钥」开头；S12/S13 支撑结尾的轮换与闲置清理。
- 视角 3（S14、S15、S16）把新笔记和 1Panel 5.6 对起来：1Panel 里选「腾讯云」类型、填 Secret ID/Secret Key（不是 DNSPod 的旧类型），并作为 05 笔记回链落点。

## 覆盖缺口

- 未登录腾讯云控制台核对当前界面：子用户创建表单的「访问方式（编程访问/控制台访问）」具体勾选项、按钮位置只能依据文档描述，P2 若文档没有逐字说明会写「以控制台实际显示为准」。
- S9（API 粒度）与 S13（自动禁用闲置密钥）只拿到检索摘要，P2 需打开原文核实条目/日期。
- 最小权限自定义策略要写哪些 action（例如只允许申请证书要用到的记录读写接口）需要查 S9 原文和 DNSPod 接口清单；社区 acme.sh 示例只作参考、不直接当结论。
- 主账号 vs 子用户密钥在「限额、显示时机、入口」上有官方依据；「子用户密钥不能登录控制台」可结合 S4 核实。

## 后续 P2 预计范围

优先抓取 5–7 个核心来源：S1（新建子用户）、S2（子账号访问密钥管理）、S5（授权管理）、S7（DNSPod 授权策略语法）、S9（API 粒度）、S15（1Panel DNS 账户源码）；补充 S10/S11（为何不用主账号密钥）与 S13/S12（轮换与闲置清理）。其它候选仅在补缺口时使用。

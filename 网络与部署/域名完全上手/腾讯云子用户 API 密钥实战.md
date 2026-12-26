---
title: "腾讯云子用户 API 密钥实战：用子用户密钥代替主账号密钥"
tags:
  - 学习
  - 网络
  - 腾讯云
  - API密钥
created: 2026-12-26
updated: 2026-12-26
status: 已完成
source_project: tencent-cloud-subuser-api-key
---

# 腾讯云子用户 API 密钥实战：用子用户密钥代替主账号密钥

[[网络与部署/域名完全上手/域名完全上手|域名完全上手]] · 展开自 [[网络与部署/域名完全上手/05_https-reverse-proxy|HTTPS 与反向代理]] 的 5.6「DNS 账号怎么建」

## 目录

- [[#第一章 为什么不用主账号密钥]]
- [[#第二章 新建子用户并设置编程访问]]
- [[#第三章 只给子用户 DNSPod 权限]]
- [[#第四章 创建子用户 API 密钥]]
- [[#第五章 填进 1Panel DNS 账户并验证]]
- [[#第六章 轮换、停用与泄露处置]]

## 第一章 为什么不用主账号密钥

这篇解决一件事：**把给 1Panel 用的腾讯云 API 密钥，从「主账号密钥」换成「只懂域名解析的子用户密钥」**。读完你能自己在控制台建好子用户、只给它 DNSPod 权限、创建密钥，再填进 1Panel 的 DNS 账户。

| 名词 | 一句话解释 |
| --- | --- |
| 主账号（根账号） | 你注册腾讯云时的那个账号，名下资源、账单、用户权限它都说了算 |
| 子用户 | 主账号在「访问管理（CAM）」里创建的小号，默认没有任何权限 |
| 策略 | 挂在子用户身上的权限清单，写明它「能做什么、对哪些资源做」 |
| API 密钥 | 调用腾讯云接口的凭证，由 **SecretId**（像用户名）和 **SecretKey**（像密码）组成 |

**主账号的 API 密钥，等于把整个账号的钥匙交出去；子用户的 API 密钥，只是一张按岗位开好权限的门禁卡。** 腾讯云官方文档的原话是「强烈建议您不要为根用户创建访问密钥对」[^c1-1]，另一篇也写着「腾讯云强烈建议您不要创建或使用主账号密钥」[^c1-2]。原因很直接：主账号密钥拥有账户所有资源的完全控制权，包括财务、用户权限和数据管理，一旦泄露可能造成全局性、灾难性的安全事件，而且权限没法快速收回[^c1-2]。官方文档里还有真实案例：攻击者拿到泄露的主账号 AK 后，直接新增子用户、登录控制台买服务器挖矿[^c1-3]。

子用户不一样：它「默认没有任何权限」[^c1-4]，只有被挂上策略后，才会在策略允许的范围内操作资源[^c1-5]。给 1Panel 用的子用户，只需要能读写域名解析记录；就算这组密钥泄露，对方也动不了服务器、账单和其他云资源。

| 对比项 | 主账号 API 密钥 | 子用户 API 密钥 |
| --- | --- | --- |
| 权限范围 | 账号下全部资源，含财务、用户权限 | 只限于给该子用户挂的策略 |
| 在哪里建 | API 密钥管理页 `console.cloud.tencent.com/cam/capi`[^c1-6] | 子用户详情 →「API 密钥」页签[^c1-5] |
| 数量上限 | 最多 2 个[^c1-6] | 最多 2 个[^c1-5] |
| SecretKey 还能再查吗 | 自 2023-11-30 起只在创建时保存[^c1-5][^c1-6] | 同样只在创建时显示[^c1-5] |
| 泄露后果 | 整个账号被接管（可新增用户、下单、登录控制台）[^c1-3] | 只影响策略允许的资源；禁用即失效[^c1-5] |

所以这篇的路线是：**新建一个只负责解析记录的子用户 → 只给它 DNSPod 权限 → 在它名下创建 API 密钥 → 把 SecretId / SecretKey 填进 1Panel 的 DNS 账户**。最后一章再讲轮换和泄露处置；官方建议子账号密钥至少 90 天轮转一次[^c1-2]。

[^c1-1]: 腾讯云 安全实践教程（访问管理）— 身份安全 · 勿为根用户创建访问密钥：https://cloud.tencent.com/document/product/598/10592
[^c1-2]: 腾讯云 定期轮转访问密钥（AccessKey）的安全建议：https://cloud.tencent.com/document/product/598/123925
[^c1-3]: 腾讯云 云 API 密钥安全使用方案 — 典型案例：https://cloud.tencent.com/document/product/664/118203
[^c1-4]: 腾讯云 授权管理 — 操作场景：https://cloud.tencent.com/document/product/598/10602
[^c1-5]: 腾讯云 子账号访问密钥管理：https://cloud.tencent.com/document/product/598/37140
[^c1-6]: 腾讯云 主账号访问密钥管理：https://cloud.tencent.com/document/product/598/40488

## 第二章 新建子用户并设置编程访问

子用户要在腾讯云的**访问管理（CAM）**里建。你用一个已有子用户去建也可以，前提是它自己要有管理员权限（AdministratorAccess）或访问管理全读写权限（QcloudCamFullAccess）；用主账号登录最省事。[^c2-1]

**第一步：进入用户列表。** 打开访问管理控制台 `https://console.cloud.tencent.com/cam`，左侧导航选 **用户** → **用户列表**，点 **新建用户**。[^c2-1]

**第二步：选创建方式。** 页面给出三种方式，用途不同：[^c2-1]

| 创建方式 | 官方说明 | 这次选不选 |
| --- | --- | --- |
| 快速创建 | 创建管理员用户，默认带 AdministratorAccess 权限 | 不选：权限太大 |
| 自定义创建 | 普通子用户，按需绑定策略 | **选它** |
| 微信/企业微信导入 | 把微信或企业微信好友加成子用户 | 不选 |

**第三步：选择用户类型。** 在「选择用户类型」页选 **可访问资源并接收消息**，再点 **下一步**。另一个选项「仅用于接收消息」不能访问资源，别选它。[^c2-1]

**第四步：填写用户信息。** 按页面提示填完并确认，点 **完成**，看到「提示新建子用户成功」页面就建好了。[^c2-1]

> [!warning] 访问方式以控制台实际显示为准
> 文档只写到「根据页面提示填写并确认信息」，没有逐字列出「访问方式」的勾选项。按官方安全建议取舍：这个子用户是给程序用的，**只勾「编程访问」，不勾控制台访问、也不要设登录密码**。依据：程序子账号只用访问密钥、不登录控制台，人员子账号反过来[^c2-3]；「编程访问只需要访问密钥，控制台访问只需要登录密码」，两者不要混在一个账号上[^c2-2]。

建完顺手记三件事：

- 这个子用户叫什么（例如 `1panel-dns`），后面授权、建密钥都靠它找入口；
- 新建出来的子用户**没有任何权限**，下一步必须给它挂 DNSPod 策略，否则后面填进 1Panel 也会调用失败；
- 未实名认证的主账号 24 小时内最多创建 10 个子账号，别反复建了删。[^c2-1]

> [!tip] 这个子用户不用来登录
> 它只给 1Panel 调接口用，不需要登录控制台。所以「重置密码」之类的登录设置能省就省，记住用户名，下一步去授权。

[^c2-1]: 腾讯云 新建子用户（访问管理 · 用户指南）：https://cloud.tencent.com/document/product/598/13674
[^c2-2]: 腾讯云 安全实践教程（访问管理）— 登录安全：https://cloud.tencent.com/document/product/598/10592
[^c2-3]: 腾讯云 定期轮转访问密钥（AccessKey）的安全建议：https://cloud.tencent.com/document/product/598/123925

## 第三章 只给子用户 DNSPod 权限

子用户建好后**默认没有任何权限**，必须给它关联策略才能干活。[^c3-1] 给 1Panel 用的子用户，只需要和「域名解析记录」有关的权限。这里有两档做法：省事挂官方预设策略，或写一份更小的自定义策略。

### 两条授权路径

官方给了两种入口，功能一样，选顺手的：[^c3-1]

1. **从用户出发**：访问管理 → **用户** → **用户列表** → 目标子用户操作列的 **授权** → 选策略类型 → 勾选策略 → **确定**。
2. **从策略出发**：访问管理 → **策略** `https://console.cloud.tencent.com/cam/policy` → 搜索策略 → 操作列 **关联用户/组/角色** → 勾选子用户 → **确定**。

### 做法 A：挂官方预设策略

DNSPod 已经接入 CAM，官方提供两个预设策略：[^c3-2][^c3-3]

| 预设策略 | 里面的 action | 能做什么 | 够不够用 |
| --- | --- | --- | --- |
| `QcloudDNSPodReadOnlyAccess` | `dnspod:Describe*` | 只能看记录，不能改 | 不够：1Panel 要新增、删除 TXT |
| `QcloudDNSPodFullAccess` | `dnspod:*` | 查看并修改、删除域名和解析记录 | 够，但权限偏大 |

这两个预设策略「包含了该账号下 DNSPod 的相关全部资源，例如域名解析、付费套餐等」；全读写策略可以修改解析记录、删除域名，但不包含账号设置和费用中心。[^c3-3] 也就是说：它比主账号密钥安全得多，但仍然是「整个账号的 DNSPod 全权」，不是最小权限。

### 做法 B：只给 1Panel 用到的 4 个接口（推荐）

1Panel 的「腾讯云」DNS 账户，后台用的是 lego 的腾讯云 DNS 插件。源码里它只调 4 个 DNSPod 接口：[^c3-4]

| 接口（action） | 什么时候调用 |
| --- | --- |
| `dnspod:DescribeDomainList` | 列出账号下的域名，找到 `example.com` 对应的域名 ID |
| `dnspod:CreateRecord` | 新增验证用的 TXT 记录 |
| `dnspod:DescribeRecordList` | 查这条 TXT 记录，清理时定位它 |
| `dnspod:DeleteRecord` | 删掉验证用的 TXT 记录 |

所以在「访问管理 → 策略 → 新建自定义策略」里，可以写一份只放这 4 个接口的策略：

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

逐段看（字段说明来自官方策略语法文档[^c3-2]）：

- `version`：固定写 `"2.0"`，必填；
- `statement`：一条策略里放一条权限语句（有且仅有一个）；
- `effect`：`allow` 表示允许，`deny` 是显式拒绝；
- `action`：允许调用的接口清单；`dnspod` 是「云解析 DNS」在 CAM 里的简称[^c3-5]；
- `resource`：`["*"]` 表示账号下所有 DNSPod 资源，写法和两个预设策略一致。想再收紧，可以按六段式 `qcs::dnspod::uin/<主账号UIN>:domain/<域名ID>` 限定到某一个域名；但 `DescribeDomainList` 是按账号列域名，限到单个域名后还能不能调用**需要你实测**，新手先用 `["*"]`。

> [!warning] 别给这份策略加 IP 条件
> 域名解析的这 4 个接口在官方「可授权资源类型与 API 粒度」表的「IP 限制」列都标着「不支持」[^c3-5]，给策略加来源 IP 条件会让 1Panel 调不通。

写完自定义策略，同样回到「做法 A」的任一路径把它授权给子用户即可。

[^c3-1]: 腾讯云 授权管理（访问管理）：https://cloud.tencent.com/document/product/598/10602
[^c3-2]: 腾讯云 授权策略语法（云解析 DNS）：https://cloud.tencent.com/document/product/302/105718
[^c3-3]: 腾讯云 使用 DNSPod CAM 访问管理：https://cloud.tencent.com/document/product/302/105720
[^c3-4]: 1Panel v2.6.1 → lego v5.3.1 腾讯云 DNS provider 源码：https://github.com/1Panel-dev/1Panel/blob/v2.6.1/agent/utils/ssl/dns_provider.go · https://github.com/1Panel-dev/lego/blob/v5.3.1/providers/dns/tencentcloud/tencentcloud.go · https://github.com/1Panel-dev/lego/blob/v5.3.1/providers/dns/tencentcloud/wrapper.go
[^c3-5]: 腾讯云 云解析 DNS 可授权资源类型与 API 粒度：https://cloud.tencent.com/document/product/598/99243

## 第四章 创建子用户 API 密钥

权限挂好后，回到这个子用户，给它建一对自己的 API 密钥。**SecretKey 只显示一次，弹窗出现那一刻就要保存好**。

### 在哪里建

1. 访问管理控制台 → **用户** → **用户列表**，单击目标子用户名称；
2. 进入用户详情页，点 **API 密钥** → 切到「API 密钥」页签；
3. 点 **新建密钥**，弹出「**创建 SecretKey**」窗口，里面就是 SecretId 和 SecretKey。[^c4-1]

### SecretId 和 SecretKey 各是什么

- **SecretId**：标识「谁在调用」，像用户名；建好后仍可在密钥列直接查看、复制。
- **SecretKey**：证明「确实是它」，像密码；自 2023 年 11 月 30 日起，所有主账号、子账号的密钥都关闭了 SecretKey 查询，**只在创建时提供**，之后不能再查。[^c4-1][^c4-2]

> [!warning] 建好密钥马上做的事
> 把 SecretId 和 SecretKey 先贴进 1Panel 的 DNS 账户（下一章），或放进自己的密码管理器；关掉弹窗后，SecretKey 就找不回来了。

### 几个必须知道的限制

- **每个子用户最多 2 个 API 密钥**[^c4-1]；主账号同样最多 2 个[^c4-2]。名额正好够轮换：新的启用，旧的留着过渡。
- **禁用**：禁用后腾讯云会拒绝这个密钥的所有请求；点「启用」可以恢复[^c4-1]。
- **删除**：必须先禁用，再点「删除」；**删除后无法恢复**，腾讯云会永久拒绝此密钥的所有请求[^c4-1][^c4-3]。
- **调用记录**：在「API 密钥」页签点操作列的 **更多访问记录**，能看到最近三个月内最新 20 条调用（成功失败都记，可能有 2 小时以上延迟）；列表里的「**最近访问时间**」显示它最后一次被用是什么时候[^c4-1]。排查 1Panel 到底有没有调通，就看这里。

### 不要顺手建主账号密钥

主账号的密钥在 **API 密钥管理** 页 `https://console.cloud.tencent.com/cam/capi` 新建，看起来入口更近，但它拥有账号全部资源的控制权。[^c4-2] 这一篇从头到尾都不要用它——1Panel 里要填的是刚才这个**子用户**的 SecretId 和 SecretKey。

[^c4-1]: 腾讯云 子账号访问密钥管理：https://cloud.tencent.com/document/product/598/37140
[^c4-2]: 腾讯云 主账号访问密钥管理：https://cloud.tencent.com/document/product/598/40488
[^c4-3]: 腾讯云 API 密钥相关问题（访问管理 FAQ）：https://cloud.tencent.com/document/product/598/56394

## 第五章 填进 1Panel DNS 账户并验证

这一步把前面拿到的 **子用户** SecretId / SecretKey 填进 1Panel，接回 5.6 的 DNS 账号流程：1Panel 用这对密钥自动写 TXT 记录，帮你把证书签下来。

### 在 1Panel 里建 DNS 账户

1. 登录 1Panel → **网站** → **证书** → 页面顶部 **DNS 账户** → **创建**；
2. **类型**选 **腾讯云**；
3. 只填两个必填字段：**Secret ID** 填子用户的 SecretId（形如 `AKID...` 的占位值），**Secret Key** 填弹窗里那份 SecretKey；
4. 保存。

> [!warning] 别选成「DNSPod（即将废弃）」
> 1Panel 的 DNS 账户类型列表里同时有「腾讯云」和「DNSPod（即将废弃）」[^c5-1]。腾讯云域名请选 **腾讯云**：v2.6.1 面板里「DNSPod」类型已标注被 lego v5 移除，不能用于申请或续签（详见 [[网络与部署/域名完全上手/05_https-reverse-proxy|HTTPS 与反向代理]] 的 5.6）。

「腾讯云」类型在 v2.6.1 里的表单字段就是 **Secret ID** 和 **Secret Key** 两个必填项，源码里对应 `authorization.secretID` / `authorization.secretKey`。[^c5-2]

### 1Panel 背后用了这些权限

保存后 1Panel 不会立刻调用；等到你**申请证书**、验证方式选「DNS 账号」并选中这个账户时，后台才会用这对密钥去调 DNSPod 接口：`DescribeDomainList` 找域名 → `CreateRecord` 建 `_acme-challenge` 的 TXT → `DescribeRecordList` 查这条记录 → `DeleteRecord` 删掉它。[^c5-3] 传播等待最长 30 分钟，每 10 秒查一次。[^c5-3] 这就是第三章自定义策略只放这 4 个接口的原因。

### 怎么验证成功了

1. 在 1Panel 的申请证书弹窗里，验证方式选 **DNS 账号** → 选刚才的账户 → 勾 **自动续签** → 申请；
2. 成功的话，证书列表里这张证书会变成已签发；期间到 DNSPod 控制台看 `_acme-challenge.<你的域名>`，能看到一条 TXT 被自动加上又被清理；
3. 想看调用痕迹：回到腾讯云 → 访问管理 → 用户列表 → 目标子用户 → **API 密钥** → **更多访问记录**，能看到 `CreateRecord` 等调用；「最近访问时间」也会更新。[^c5-4]

### 失败时按这个顺序查

| 现象 | 先查哪里 | 依据 |
| --- | --- | --- |
| 申请证书报权限不足或鉴权失败（具体文案以面板为准） | 子用户是否真的挂上了策略；挂的是不是 `QcloudDNSPodReadOnlyAccess`（只读，建不了 TXT） | [^c5-5] |
| 密钥明明填了却验证失败 | 填的是不是子用户的 SecretId / SecretKey；SecretKey 是否粘全；密钥是否被禁用；DNS 账户类型是否选成「腾讯云」 | [^c5-1][^c5-2] |
| 1Panel 里点不动、没反应 | 该子用户是不是「可访问资源并接收消息」类型；是不是漏了「编程访问」 | 第二章 |
| 想看请求到底有没有发出去 | 子用户详情 → API 密钥 → 更多访问记录 | [^c5-4] |

> [!tip] 回看总流程
> 这套 DNS 账号在 1Panel 里的完整位置（证书 → DNS 账户 → 申请证书时选 DNS 账号并勾自动续签）见 [[网络与部署/域名完全上手/05_https-reverse-proxy|HTTPS 与反向代理]] 的 5.6。这里只补它没展开的部分：那对 Secret ID / Secret Key 应该来自一个只授权了 DNSPod 权限的子用户。权限没生效或报错时，先停下手核对上表，再反复点「申请」。

[^c5-1]: 1Panel 文档 — DNS 账户：https://1panel-dev.github.io/docs/v2/user_manual/websites/certificate_dns/
[^c5-2]: 1Panel v2.6.1 源码 — DNS 账户创建表单（TencentCloud 分支字段 Secret ID / Secret Key）：https://github.com/1Panel-dev/1Panel/blob/v2.6.1/frontend/src/views/website/ssl/dns-account/create/index.vue
[^c5-3]: 1Panel v2.6.1 → lego v5.3.1 腾讯云 DNS provider：https://github.com/1Panel-dev/1Panel/blob/v2.6.1/agent/utils/ssl/dns_provider.go · https://github.com/1Panel-dev/lego/blob/v5.3.1/providers/dns/tencentcloud/tencentcloud.go · https://github.com/1Panel-dev/lego/blob/v5.3.1/providers/dns/tencentcloud/wrapper.go
[^c5-4]: 腾讯云 子账号访问密钥管理 — API 密钥访问记录说明：https://cloud.tencent.com/document/product/598/37140
[^c5-5]: 腾讯云 使用 DNSPod CAM 访问管理 / 授权策略语法：https://cloud.tencent.com/document/product/302/105720 · https://cloud.tencent.com/document/product/302/105718

## 第六章 轮换、停用与泄露处置

密钥不是建完就不管：**官方建议子账号密钥至少 90 天轮转一次**，长期不用的密钥也要清理。[^c6-1][^c6-2] 这里记三件事：怎么轮换、什么时候该停用删除、泄露后第一步做什么。

### 轮换：五步换掉旧密钥

1. **新建**一个 API 密钥（在子用户详情 → API 密钥 → 新建密钥；上限 2 个，正好新旧各一个）[^c6-3]；
2. **替换**：到 1Panel 的 DNS 账户里，把 Secret ID / Secret Key 改成新的这一对并保存；
3. **验证**：重新点一次「申请」（或等它自动续签一次），确认能正常写 TXT；
4. **禁用**旧密钥：在子用户详情 → API 密钥 → 禁用（禁用后所有请求会被拒）[^c6-3]；
5. **观察后删除**旧密钥：确认业务无异常再删；删除后无法恢复[^c6-3]。

禁用旧密钥前，可以用 **操作审计** `https://console.cloud.tencent.com/cloudaudit` 和 API 密钥的「更多访问记录」确认它确实没人用了。[^c6-1]

### 什么时候该停用、删除

- **创建后从未用过**的，或**最近 90 天没再用过**的密钥，都在官方建议重点清理之列：先确认无依赖，再禁用，观察一阵后删除。[^c6-2]
- 不确定还在不在用：别直接删，先查操作审计、配置文件、环境变量、自动化任务和第三方平台。[^c6-2]
- 想一次看全账号有哪些密钥：访问管理 → 概览 `https://console.cloud.tencent.com/cam/overview` → **下载用户凭证报告**。[^c6-1]

### 万一泄露了

1. **立刻禁用**泄露的那把密钥——禁用后腾讯云会拒绝它的所有请求[^c6-3]；
2. 新建一把密钥，替换 1Panel 里的配置，确认证书申请恢复[^c6-2]；
3. 查「更多访问记录」和操作审计，看有没有你之外的调用[^c6-1][^c6-3]；
4. 最后删除旧密钥。

如果你之前在主账号下建过 API 密钥，官方建议：业务能用子用户或临时凭证完成的，就停用主账号密钥。[^c6-2] 这套子用户方案跑通后，主账号密钥就可以留空或删掉了。

---

到这里，一次「用子用户密钥代替主账号密钥」的完整闭环就走完了：**建子用户 → 授 DNSPod 权限 → 建子用户密钥 → 填进 1Panel DNS 账户 → 申请证书 → 持续轮换**。想把 1Panel 里建 DNS 账户的完整上下文再对一遍，可回看 [[网络与部署/域名完全上手/05_https-reverse-proxy|HTTPS 与反向代理]] 的 5.6。

[^c6-1]: 腾讯云 定期轮转访问密钥（AccessKey）的安全建议：https://cloud.tencent.com/document/product/598/123925
[^c6-2]: 腾讯云 清理闲置访问密钥（AccessKey）的安全建议：https://cloud.tencent.com/document/product/598/142384
[^c6-3]: 腾讯云 子账号访问密钥管理：https://cloud.tencent.com/document/product/598/37140

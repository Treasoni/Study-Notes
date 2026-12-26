## 填进 1Panel DNS 账户并验证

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

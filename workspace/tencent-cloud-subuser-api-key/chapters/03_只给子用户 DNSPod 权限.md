## 只给子用户 DNSPod 权限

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

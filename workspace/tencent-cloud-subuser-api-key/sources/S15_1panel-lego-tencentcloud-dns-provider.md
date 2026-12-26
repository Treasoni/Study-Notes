--
source_url: https://github.com/1Panel-dev/1Panel/blob/v2.6.1/agent/utils/ssl/dns_provider.go
retrieved_at: 2026-12-26
--

# 1Panel v2.6.1 → lego v5 腾讯云 DNS provider 调用链（源码核对）

来源（2026-12-26 抓取，均为 1Panel v2.6.1 标签 / 1Panel-dev/lego v5.3.1 标签）：

- `https://github.com/1Panel-dev/1Panel/blob/v2.6.1/agent/go.mod`：`replace github.com/go-acme/lego/v5 => github.com/1Panel-dev/lego/v5 v5.3.1`；间接依赖 `github.com/tencentcloud/tencentcloud-sdk-go/tencentcloud/dnspod v1.3.131`。
- `https://github.com/1Panel-dev/1Panel/blob/v2.6.1/agent/utils/ssl/dns_provider.go`：`DnsType` 常量含 `TencentCloud = "TencentCloud"`；`getDNSProviderConfig` 的 `case TencentCloud:` 把 `param.SecretID` / `param.SecretKey` 传给 `tencentcloud.NewDefaultConfig()`，再 `tencentcloud.NewDNSProviderConfig(config)`；`propagationTimeout = 30 * time.Minute`，`pollingInterval = 10 * time.Second`。
- `https://github.com/1Panel-dev/lego/blob/v5.3.1/providers/dns/tencentcloud/tencentcloud.go`：`Present` 调 `CreateRecordWithContext` 建 TXT（`RecordLine = "默认"`，`RecordType = "TXT"`，TTL 默认 600 秒）；`CleanUp` 调 `DeleteRecordWithContext` 删 TXT。
- `https://github.com/1Panel-dev/lego/blob/v5.3.1/providers/dns/tencentcloud/wrapper.go`：`getHostedZone` 循环调 `DescribeDomainListWithContext` 查托管域名与 `DomainId`；`findTxtRecords` 调 `DescribeRecordListWithContext`（按 `DomainId` + `Subdomain` + `RecordType=TXT` + `RecordLine="默认"`）找 TXT 记录；`RESOURCENOTFOUND_NODATAOFRECORD` 视为“没有记录”。

结论（用于最小权限策略）：1Panel 的「腾讯云」DNS 账户做 DNS-01 时会用到且只用到的 DNSPod 接口是
`DescribeDomainList`、`DescribeRecordList`、`CreateRecord`、`DeleteRecord`（未调用 `ModifyRecord`）。

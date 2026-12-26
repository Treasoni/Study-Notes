--
source_url: https://cloud.tencent.com/document/product/598/99243
retrieved_at: 2026-12-26
--

## 基本信息

| CAM中产品名 | CAM中简称 | 控制台访问 | 按标签授权 | 授权粒度 | IP限制 |
|---|---|---|---|---|---|
| 云解析 DNS | dnspod | 支持 | 支持 | 资源级 | 部分支持 |

说明：云产品的授权粒度按照粒度粗细分为服务级、操作级和资源级三个级别。


- 服务级：定义对服务的整体是否拥有访问权限，分为允许对服务拥有全部操作权限或者拒绝对服务拥有全部操作权限。服务级授权粒度的云产品，不支持对具体的接口进行授权。
- 操作级：定义对服务的特定接口（API）是否拥有访问权限，例如：授权某账号对云服务器服务进行只读操作。
- 资源级：定义对特定资源是否有访问权限，这是最细的授权粒度，例如：授权某账号仅读写操作某台云服务器实例。能支持资源级接口授权的产品，则会被认定为资源级授权粒度。

## 接口授权粒度

接口授权粒度分为资源级和操作级两个级别：

- 资源级接口：此类型接口支持对某一个具体特定的资源进行授权。
- 操作级接口：此类型接口不支持对某一个特定的资源进行授权。授权时策略语法若限定了具体的资源，CAM会判断此接口不在授权范围，判断为无权限。

## 写操作

| 接口名 | 接口描述 | 授权粒度 | 资源六段式 | IP限制 |
|---|---|---|---|---|
| CancelFile | 取消文件下载 | 操作级 | * | 支持 |
| CancelOrder | 取消订单 | 操作级 | * | 支持 |
| CreateAndPayDeal | 商品下单并支付 | 操作级 | * | 支持 |
| CreateCNAMEFlatteningConfig | 创建CNAME展平配置 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| CreateCertificate | 申请证书 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| CreateDNSOrder | 生成套餐及增值服务订单 | 操作级 | * | 支持 |
| CreateDNSSec | 确认开启dnssec | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateDNSSecCancel | 取消开启dnssec | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateDNSSecKeys | 开启dnssec | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateDeal | DNSPod商品下单 | 操作级 | * | 支持 |
| CreateDomain | 添加域名 | 操作级 | * | 支持 |
| CreateDomainAlias | 添加域名别名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateDomainBatch | 批量添加域名 | 操作级 | * | 支持 |
| CreateDomainBatchAccquire | 添加批量取回域名的后台任务 | 操作级 | * | 不支持 |
| CreateDomainCustomLine | 创建域名的自定义线路 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateDomainDetectConfig | 创建新的域名拨测的配置 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| CreateDomainGroup | 添加域名分组 | 操作级 | * | 支持 |
| CreateDomainsAnalyticsFile | 批量导出域名解析量 | 操作级 | * | 支持 |
| CreateHostMappingSubDomain | 添加主机记录映射子域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| CreateImportedRecords | 添加导入记录的后台任务 | 操作级 | * | 支持 |
| CreateLineGroup | 创建域名的线路分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| CreateLineGroupCopy | 复制一个线路分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreatePackageOrder | 创建国际站套餐订单 | 操作级 | * | 支持 |
| CreatePackageRequest | 提交尊享版套餐需求 | 操作级 | * | 支持 |
| CreatePtrRecord | 添加PTR反解析记录 | 操作级 | * | 支持 |
| CreateRecord | 添加解析记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| CreateRecordBatch | 批量添加记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateRecordBatchV2 | 批量添加记录（新版） | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateRecordGroup | 添加记录分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateResolveCountFile | 下载域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| CreateSecurityProtectionDetailFile | 下载防护明细列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| CreateShareDomains | 添加域名共享 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateSlaveDNSConfig | 配置辅助 DNS | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| CreateSnapshot | 创建快照 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CreateSpecialPackageOrder | 特惠包商品订单下单 | 操作级 | * | 支持 |
| CreateSubDomainsAnalyticsFile | 批量导出子域名解析量 | 操作级 | * | 支持 |
| CreateSubdomainValidateTXTValue | 创建添加子域名 Zone 域解析时所需要的 TXT 记录值 | 操作级 | * | 支持 |
| CreateTXTRecord | 添加TXT记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| CreateUploadPreSignedURL | 创建上传文件的预签名URL地址 | 操作级 | * | 支持 |
| DeleteCNAMEFlatteningConfig | 删除CNAME展平配置 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| DeleteCooperatorSubdomain | 删除协作子域名 | 操作级 | * | 支持 |
| DeleteDNSSec | 关闭dnssec | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DeleteDNSSecCancel | 取消关闭dnssec | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DeleteDomain | 删除域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DeleteDomainAlias | 删除域名别名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DeleteDomainBatch | 批量删除域名 | 操作级 | * | 支持 |
| DeleteDomainCustomLine | 删除域名的自定义线路 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DeleteDomainDetectConfig | 删除域名拨测的配置 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DeleteDomainGroup | 删除域名分组 | 操作级 | * | 支持 |
| DeleteDomainShareByStatus | 根据状态删除域名共享 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DeleteDomainsTagCache | 刷新域名标签缓存 | 操作级 | * | 支持 |
| DeleteFile | 删除文件下载记录 | 操作级 | * | 支持 |
| DeleteLineGroup | 删除域名的线路分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DeleteOrder | 删除订单 | 操作级 | * | 支持 |
| DeletePackageBindSecurityVAS | 套餐解绑安全防护 | 操作级 | * | 支持 |
| DeletePackageOrder | 关闭国际站套餐订单 | 操作级 | * | 支持 |
| DeletePtrRecord | 删除PTR反解析记录 | 操作级 | * | 支持 |
| DeleteRecord | 删除解析记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DeleteRecordBatch | 批量删除解析记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DeleteRecordGroup | 删除记录分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DeleteShareDomain | 删除共享域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DeleteShareDomains | 删除域名共享 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DeleteSlaveDNSConfig | 删除辅助 DNS | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| DeleteSnapshot | 删除快照 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DownloadSnapshot | 下载快照 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| MarkExpireDomainNotify | 标记到期域名通知 | 操作级 | * | 支持 |
| MigrateXinnetDomain | 转入新网域名 | 操作级 | * | 支持 |
| ModifyAllowTransferIn | 修改用户收否允许域名转入配置信息 | 操作级 | * | 支持 |
| ModifyCNAMEFlatteningConfig | 修改CNAME展平配置 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| ModifyDomainAliasStatus | 刷新域名别名状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainAutoRenewStatus | 设置域名套餐自动续费 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainCNAMESpeedup | 启用CNAME加速 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainCNAMESpeedupStatusBatch | 批量修改域名CNAME加速状态 | 操作级 | * | 支持 |
| ModifyDomainCameSpeedup | 启用CNAME加速 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainCustomLine | 修改域名的自定义线路 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainDNS | 修改域名注册的DNS | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainDNSFixStatus | 刷新域名DNS生效状态 | 操作级 | * | 不支持 |
| ModifyDomainGroup | 修改域名分组 | 操作级 | * | 支持 |
| ModifyDomainLayoutSettings | 修改域名列表展示字段 | 操作级 | * | 支持 |
| ModifyDomainLock | 锁定域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainOwner | 过户域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainOwnerByCodeValidate | 验证取回域名的验证码 | 操作级 | * | 支持 |
| ModifyDomainParkingStatus | 修改域名停靠状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| ModifyDomainPolicy | 修改域名的CAM策略 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainRecursiveStatus | 修改域名递归解析加速状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainRecursiveStatusBatch | 批量修改域名递归解析加速状态 | 操作级 | * | 支持 |
| ModifyDomainRemark | 添加域名备注 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainSearchEnginePushStatus | 设置域名搜索引擎推送状态 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/${domainId} | 支持 |
| ModifyDomainShareByStatus | 根据状态修改域名共享 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainShareStatus | 设置域名共享状态 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainStatus | 修改域名状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainTTL | 修改域名默认ttl | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainToGroup | 修改域名所属分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainUnlock | 解锁域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDomainUnlockWithoutCode | 解锁域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyDynamicDNS | 更新动态DNS记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyHostMappingAllStatus | 开启关闭主机记录映射所有域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| ModifyHostMappingKey | 修改主机记录映射密钥 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| ModifyHostMappingStatus | 开启关闭主机记录映射 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| ModifyHostMappingSubDomain | 修改主机记录映射子域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| ModifyHostMappingSubDomainStatus | 修改主机记录映射子域名状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| ModifyLineGroup | 修改域名的线路分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| ModifyPackageAutoRenew | 设置套餐自动续费 | 操作级 | * | 支持 |
| ModifyPackageDomain | 修改套餐绑定域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyPackageDownGrade | 套餐降级并增加新版本套餐时长 | 操作级 | * | 支持 |
| ModifyPtrRecord | 修改PTR反解析记录 | 操作级 | * | 支持 |
| ModifyRecord | 修改解析记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| ModifyRecordBatch | 批量修改记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyRecordBatchV2 | 批量修改记录（新版） | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyRecordBatchV3 | 批量修改记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| ModifyRecordFields | 修改记录可选字段 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| ModifyRecordGroup | 修改记录分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyRecordRemark | 设置记录备注 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyRecordStatus | 修改解析记录的状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| ModifyRecordToGroup | 修改记录所属的分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyRecordWeightBatch | 批量修改记录权重 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| ModifyShareDomainStatusPause | 暂停域名共享 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyShareDomainStatusResume | 恢复域名共享 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyShareDomains | 修改域名共享 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifySlaveDNSSwitch | 切换辅助 DNS 同步开关 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| ModifySnapshotConfig | 修改快照配置 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifySubdomainStatus | 暂停子域名的解析记录 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| ModifySystemNSRecordByDefault | 重置域名系统默认@NS记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ModifyTXTRecord | 修改TXT记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| ModifyTipConfigStatus | 修改提醒配置状态 | 操作级 | * | 支持 |
| ModifyVasAutoRenewStatus | 设置增值服务自动续费状态 | 操作级 | * | 支持 |
| ModifyXinnetDomainNs | 新网域名ns记录修改 | 操作级 | * | 支持 |
| PayDeal | DNSPod商品支付 | 操作级 | * | 不支持 |
| PayOrderWithBalance | 余额支付订单 | 操作级 | * | 支持 |
| RemoveHostMappingSubDomain | 删除主机记录映射子域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| RollbackRecordSnapshot | 重新回滚指定解析记录快照 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| RollbackSnapshot | 回滚快照 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| SetUseDPConsole | 设置使用 DNSPod 控制台 | 操作级 | * | 支持 |
| SpecialPackageOrderChange | 特惠包订单兑换资源 | 操作级 | * | 支持 |
| SyncSlaveDNSManual | 手动触发辅助 DNS 同步 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| TransferProjectToDomainGroup | 把项目下的域名迁移至域名分组 | 操作级 | * | 支持 |
| TransferProjectToRecordGroup | 把解析记录从项目中迁移至解析记录分组 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| TransferRecordList | 解析记录迁移 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/${domainId} | 支持 |
| UploadDomainRecordsFile | 上传记录导入文件，如果以zone文件格式导入，域名不存在的情况下，会自动添加该域名 | 操作级 | * | 支持 |

## 读操作

| 接口名 | 接口描述 | 授权粒度 | 资源六段式 | IP限制 |
|---|---|---|---|---|
| CheckBatchDomain | 检查批量操作的域名权限 | 操作级 | * | 支持 |
| CheckCreateDNSSec | 检查是否可以开启DNSSec | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| CheckIsVipDomain | 检查是否付费域名 | 操作级 | * | 支持 |
| CheckRecordSnapshotRollback | 回滚前检查单条记录 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| CheckSnapshotRollback | 快照回滚前检查 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeBalance | 获取用户余额 | 操作级 | * | 支持 |
| DescribeBatchList | 获取批量任务列表 | 操作级 | * | 支持 |
| DescribeBatchRecordExportTask | 获取解析记录导出的任务详情 | 操作级 | * | 支持 |
| DescribeBatchResult | 获取批量任务进展 | 操作级 | * | 支持 |
| DescribeBatchTask | 获取批量任务详情 | 操作级 | * | 不支持 |
| DescribeCNAMEFlatteningConfigList | 获取CNAME展平配置列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| DescribeCooperatorSubdomainList | 获取用户协作子域名列表 | 操作级 | * | 支持 |
| DescribeCooperatorSubdomainStatus | 获取用户协作子域名数量状态 | 操作级 | * | 支持 |
| DescribeCooperatorSubdomainUserList | 获取协作子域名用户列表 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDNSGoodsList | 查询DNSPod售卖资源列表 | 操作级 | * | 支持 |
| DescribeDNSGoodsPrice | 获取套餐及增值服务商品价格 | 操作级 | * | 支持 |
| DescribeDNSProductInfo | 获取DNS权威解析产品状态信息 | 操作级 | * | 支持 |
| DescribeDNSSecKeys | 查看dnssec开启信息 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDNSSecStatus | 刷新dnssec状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDealVoucherList | 获取订单可用代金券列表 | 操作级 | * | 支持 |
| DescribeDomain | 查看单个域名信息 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeDomainAcquireTxtValue | 获取回单个域名的TXT记录值 | 操作级 | * | 支持 |
| DescribeDomainAcquireValidateCode | 获取回域名的验证码 | 操作级 | * | 支持 |
| DescribeDomainActualNSList | 获取域名当前设置的NS列表 | 操作级 | * | 不支持 |
| DescribeDomainAliasInfo | 获取域名别名信息 | 操作级 | * | 支持 |
| DescribeDomainAliasList | 获取域名别名列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeDomainAliasListNSStatus | 查询域名别名列表NS状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeDomainAnalytics | 获取主域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainBatchAccquireTXTValue | 获取批量取回域名的TXt记录值 | 操作级 | * | 不支持 |
| DescribeDomainCustomLineList | 获取域名的自定义线路列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeDomainDetectConfig | 查询拨测配置信息 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeDomainDigResult | 获取域名的解析结果 | 操作级 | * | 支持 |
| DescribeDomainExistRecordList | 拉取域名已有解析记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainFreeDNSList | 获取域名免费DNS列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainGradeInfo | 获取域名套餐信息 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainGroupProjectTransferStatus | 查询用户所有域名是否已经从项目转移至分组 | 操作级 | * | 支持 |
| DescribeDomainLastPackageInfo | 获取免费域名上次绑定的套餐信息 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainLayoutFields | 查询域名列表展示字段 | 操作级 | * | 支持 |
| DescribeDomainLoadBalanceStatusList | 查询域名负载均衡状态列表 | 操作级 | * | 支持 |
| DescribeDomainLogFile | 下载域名操作日志 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainLogFilterFile | 获取域名操作日志导出文件下载地址 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainLogFilterList | 获取域名操作日志筛选列表 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainLogList | 查看域名操作日志 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domain} | 不支持 |
| DescribeDomainModifyList | 查询域名修改日志 | 操作级 | * | 支持 |
| DescribeDomainOwner | 获取域名归属信息 | 操作级 | * | 支持 |
| DescribeDomainOwnerInfo | 获取域名归属账号信息 | 操作级 | * | 支持 |
| DescribeDomainPolicyList | 获取域名的CAM策略列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainPreview | 获取域名概览信息 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainPurview | 获取域名权限 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainRegistration | 获取域名注册信息 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainShareInfo | 获取某个域名的共享信息 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainShareUserList | 获取域名共享用户列表 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeDomainSpamInfo | 获取域名封禁相关信息 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| DescribeDomainUnlockMail | 发送域名解锁邮件 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainWhois | 查询域名Whois信息 | 操作级 | * | 不支持 |
| DescribeDomainZoneInfo | 获取域名 Zone 域相关信息 | 操作级 | * | 支持 |
| DescribeExcelDomainsBatch | 批量导出域名 | 操作级 | * | 支持 |
| DescribeExcelRecords | 以Excel文件的格式导出记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeExcelRecordsBatch | 批量导出多个域名的记录 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeExistSubDomainList | 获取常见的子域名 | 操作级 | * | 不支持 |
| DescribeExpireDomainNotifyList | 查询即将过期的域名通知列表 | 操作级 | * | 支持 |
| DescribeExtendApplicationFlowPacketInfo | 获取扩展应用中流量包相关信息 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeFileInfoByJobId | 根据任务ID获取生成的文件信息 | 操作级 | * | 支持 |
| DescribeHostMappingConfig | 查看主机记录映射配置 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeInvoiceAmount | 获取可开发票金额 | 操作级 | * | 支持 |
| DescribeLineGroupList | 获取域名的线路分组列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeModifyDomainDNSStatus | 获取修改域名 DNS 状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeMyDomainRegistrationInfo | 查询我的域名注册信息 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeOrderDetail | 获取订单详情 | 操作级 | * | 支持 |
| DescribeOrderList | 获取订单列表 | 操作级 | * | 支持 |
| DescribePackageActivityList | 获取套餐活动列表 | 操作级 | * | 支持 |
| DescribePackageDetail | 获取各套餐配置详情 | 操作级 | * | 支持 |
| DescribePackageResourceInfo | 获取套餐资源信息 | 操作级 | * | 支持 |
| DescribeProductInfo | 获取产品关态信息 | 操作级 | * | 支持 |
| DescribeProjectDomainCount | 查询用户所有项目对应的域名数量 | 操作级 | * | 支持 |
| DescribeProjectDomainList | 查询用户项目下域名列表 | 操作级 | * | 支持 |
| DescribeProjectIdList | 获取协作项目ID列表 | 操作级 | * | 支持 |
| DescribeProjectSubDomainCount | 查询所有项目对应的子域名数量 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeProjectSubDomainList | 查询项目下的子域名列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribePtrRecordList | 获取PTR反解析记录列表 | 操作级 | * | 支持 |
| DescribePtrRecordStatus | 刷新指定IP的PTR记录状态 | 操作级 | * | 支持 |
| DescribeRecord | 获取单条解析记录的信息 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeRecordExistExceptDefaultNS | 判断是否有除系统默认的@-NS记录之外的记录存在 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeRecordFilterList | 筛选记录列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeRecordGroupList | 获取记录分组列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeRecordGroupProjectTransferStatus | 查询解析记录是否已经从项目转移至分组 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeRecordImpactInfo | 解析记录冲突校验 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeRecordLineCategoryList | 获取域名支持的线路 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeRecordLineGradeCategoryList | 按套餐等级分类返回线路列表 | 操作级 | * | 支持 |
| DescribeRecordLineList | 获取域名支持的线路 | 操作级 | * | 支持 |
| DescribeRecordList | 获取解析记录列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeRecordSnapshotRollbackResult | 查询解析记录重新回滚的结果 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeRecursiveStatus | 获取递归解析加速状态 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeRelateMainDomain | 查询子域名相关的可迁移记录的主域名 | 操作级 | * | 支持 |
| DescribeRenewParams | 查询续费参数 | 操作级 | * | 支持 |
| DescribeResolveCount | 查询域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeResolveCountByArea | 按地域查询域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeResolveCountByCode | 按解析状态查询域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeResolveCountByIp | 按访问IP查询域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeResolveCountByIsp | 按运营商查询域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeResolveCountByLine | 按解析线路查询域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeResolveCountByRecordType | 按解析记录类型查询域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeResolveCountBySource | 按地域和运营商查询域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeShareSubdomainList | 获取共享子域名列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeSlaveDNSConfig | 查看辅助 DNS 配置 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| DescribeSnapshotConfig | 查询解析快照配置 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeSnapshotRollbackResult | 查询快照回滚结果 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeSnapshotRollbackTask | 查询最近一次回滚 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeSpecialPackageChangeOrderList | 获取特惠包兑换订单列表 | 操作级 | * | 支持 |
| DescribeSpecialPackageGoodsList | 获取可售卖特惠包列表 | 操作级 | * | 支持 |
| DescribeSpecialPackageOrderChangeLogs | 获取特惠包订单操作日志 | 操作级 | * | 支持 |
| DescribeSpecialPackageOrderDetail | 获取特惠包订单详情 | 操作级 | * | 支持 |
| DescribeSpecialPackageOrderList | 获取特惠包订单列表 | 操作级 | * | 支持 |
| DescribeSpecialPackageOrderPrice | 特惠包商品订单查询价格 | 操作级 | * | 支持 |
| DescribeSubdomainAnalytics | 获取子域名解析量 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeSubdomainList | 获取域名的子域名列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeSubdomainValidateStatus | 查看添加子域名 Zone 域解析 TXT 记录值验证状态 | 操作级 | * | 支持 |
| DescribeTXTRecords | 以TXT文件的格式导出记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeTipConfigInfo | 获取提醒配置相关信息 | 操作级 | * | 支持 |
| DescribeUserDetail | 获取账号信息 | 操作级 | * | 不支持 |
| DescribeUserLogList | 获取用户日志 | 操作级 | * | 支持 |
| DescribeVASLog | 获取域名的增值服务变更记录 | 操作级 | * | 支持 |
| DescribeVasList | 获取增值服务列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeVasLog | 获取增值服务额度变更日志 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeVasStatistic | 获取域名增值服务用量 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeVoucherCount | 获取用户代金券数量 | 操作级 | * | 支持 |
| DescribeZoneRecords | 以Zone文件的格式导出记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| ValidateDomain | 查看添加的域名是否需要进行验证 | 操作级 | * | 不支持 |

## 列表操作

| 接口名 | 接口描述 | 授权粒度 | 资源六段式 | IP限制 |
|---|---|---|---|---|
| DescribeConfigWarningRecordList | 配置异常的解析记录列表 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainAndRecordList | 查询域名及记录列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeDomainFilterList | 筛选域名 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainList | 获取域名列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeDomainListAndExport | 导出域名列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainListNSStatus | 查询域名列表NS状态 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/${DomainId} | 支持 |
| DescribeDomainListNsStatus | 查询域名列表NS状态 | 资源级 | qcs::dnspod:${region}:uin/${uin}:domain/${DomainId} | 支持 |
| DescribeDomainLoadBalanceList | 查询域名负载均衡记录信息列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeDomainVipList | 获取付费套餐域名列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 不支持 |
| DescribeFileList | 查看文件下载列表 | 操作级 | * | 支持 |
| DescribeHostMappingList | 查询主机记录映射列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribePackageResourceIdList | 获取套餐资源ID列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/${DomainId} | 支持 |
| DescribeSecurityProtectionDetailList | 查询防护明细列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| DescribeSecurityProtectionHistoryList | 查询防护历史记录 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| DescribeShareDomainList | 获取共享给别人的域名列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeSlaveDNSLogList | 查询辅助 DNS 同步日志 | 资源级 | qcs::dnspod::uin/${uin}:domain/${domainId} | 支持 |
| DescribeSnapshotList | 查询快照列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
| DescribeUserLineGroupList | 获取用户的所有线路分组列表 | 资源级 | qcs::dnspod::uin/${uin}:domain/{DomainId} | 支持 |
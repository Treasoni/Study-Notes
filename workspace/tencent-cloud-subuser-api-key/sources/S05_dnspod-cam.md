--
source_url: https://cloud.tencent.com/document/product/302/105720
retrieved_at: 2026-12-26
--

DNSPod 控制台现已全面接入腾讯云 CAM 访问管理，用户可通过 CAM 策略设置，将指定域名授权给子用户或协作者，并分配只读、全读写权限。

## 什么是 CAM 访问管理？


[访问管理（Cloud Access Management，CAM）](https://cloud.tencent.com/document/product/598/10583)可以帮助您安全、便捷地管理对腾讯云服务和资源的访问。您可以使用 CAM 创建子用户、用户组和角色，并通过策略控制其访问范围。CAM 支持用户和角色 SSO 能力，您可以根据具体管理场景针对性设置企业内用户和腾讯云的互通能力。您最初创建的腾讯云主账号，拥有整个账号全部腾讯云服务和资源的完全访问权限，建议您保护好主账号的凭证信息，日常使用子用户或角色进行访问，并开启多因素校验和定时轮换密钥。

## 如何使用 CAM 访问管理？

DNSPod 只读访问权限：QcloudDNSPodReadOnlyAccess

DNSPod 全读写访问权限：QcloudDNSPodFullAccess

**注意：**

上述两个预设策略，包含了该账号下 DNSPod 的相关全部资源，例如域名解析、付费套餐等。

DNSPod 只读访问权限：是指授权用户只能查看资源，但无法编辑修改。例如只能查看某个域名下有什么解析记录，但无法修改记录。

DNSPod 全读写访问权限：是指授权用户可以查看资源，并修改管理资源。例如修改解析记录、删除域名等操作。但不包含账号设置、费用中心等操作。
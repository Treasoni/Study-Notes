---
url: "https://cloud.tencent.com/document/product/228/5734"
title: "接入域名 - 腾讯云 CDN"
publisher: "腾讯云 CDN 官方文档"
tier: "official"
retrieved_at: 2026-12-26
snapshot: "webfetch-summary（页面为动态渲染，research:fetch 正文抓取失败；内容经 WebFetch 提炼，以下为要点记录）"
---

# 腾讯云 CDN「接入域名」配置字段与术语（要点记录）

## 1. 加速域名

- 长度不超过 81 字符；支持 `example.com`、`a.b.example.com` 等形式。
- 单域名接入后，「当前加速配置仅针对该域名生效」，`www.example.com`、`m.example.com` 需要分别接入。
- 支持泛域名 `*.example.com`、`*.a.example.com`；`*.example.com` 只匹配子域名，`example.com` 需要单独接入。
- 嵌套优先级：同一账号下允许多层嵌套，「匹配越精准优先级越高」。
- 备案：中国境内、全球加速需要已完成工信部备案；境外不要求备案；备案同步约 1–2 小时。

## 2. 加速区域

- 中国境内：使用境内节点，需已备案域名。
- 中国境外：使用境外节点（含中国香港、中国澳门、中国台湾等），备案不作要求。
- 全球：使用全球节点，需已备案。
- IPv6 访问：默认关闭，「仅中国境内支持 IPv6 访问」。

## 3. 源站配置

- 源站类型：自有源、COS 源、IGTM 多活源、第三方对象存储。
- 回源协议：HTTP（默认 80）、HTTPS（默认 443）、协议跟随。
- 源站地址可填域名或 IP，最多 50 个，支持自定义端口与多源站权重轮询。
- 源站不能与加速域名相同；禁止 A↔B 互相回源，否则「会造成解析循环导致访问错误」。
- 第三方对象存储：AWS S3、阿里云 OSS、华为 OBS、七牛云 kodo 及兼容 AWS 签名算法的厂商。

## 4. 回源 HOST

- 该页面未给出「回源 HOST」字段，仅在《CDN 新手指引》中说明其决定请求的站点位置。

## 5. CNAME 域名

- 添加域名后需配置 CNAME 才能生效。
- 验证方式：控制台「验证 CNAME 状态」、域名管理列表的解析提示；也可用 `nslookup -qt=cname www.test.com` 或 `dig www.test.com` 核对结果。

## 6. 域名归属权验证

- 首次接入（如 `a.example.com`）需校验；同级、次级域名视为已有权限，上级域名 `example.com` 仍需校验。
- 子域名已在其他账号接入时，需验证归属权后方可取回。
- 同级泛域名接入需校验；`*.a.example.com` 属次级泛域名，可免校验。

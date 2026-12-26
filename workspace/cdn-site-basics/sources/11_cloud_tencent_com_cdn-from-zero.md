---
url: "https://cloud.tencent.com/document/product/228/3149"
title: "从零开始配置 CDN - 腾讯云"
publisher: "腾讯云 CDN 官方文档"
tier: "official"
retrieved_at: 2026-12-26
snapshot: "webfetch-summary（页面为动态渲染，research:fetch 正文抓取失败；内容经 WebFetch 提炼，以下为要点记录）"
---

# 腾讯云「从零开始配置 CDN」关键限制（要点记录）

- 长度上限：「加速域名长度不超过 81 字符」。
- 支持 `example.com`、`a.b.example.com` 等格式；单域名接入仅对该域名生效，`www.example.com`、`m.example.com` 需单独接入。
- 可接入含下划线域名；中文域名需先以中文形式备案，再转 punycode 接入。
- 备案要求：中国境内、全球加速需为「已备案域名」；中国境外加速「对加速域名备案不作要求」。
- 备案同步有延迟，建议备案完成后等待「1 - 2 个小时」再添加域名。
- 泛域名 `*.example.com` 不匹配根域名 `example.com`；子域名或二级泛域名不支持在其他账号接入；同账号允许多层嵌套，匹配越精准优先级越高。
- 违规封禁会连带影响匹配该域名的泛域名。
- 源站地址最多 50 个；源站不能与加速域名相同，也不能形成 A→B、B→A 的回源循环。

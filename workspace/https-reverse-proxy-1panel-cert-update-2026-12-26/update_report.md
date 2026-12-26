# 更新报告

- 之前：5.6 第 3 步只有三条概述（选 ACME 账户和验证方式 → 网站 HTTPS 配置 → 访问确认），提到 HTTP / DNS 账号 / 手动解析三种模式，但没写申请证书弹窗有哪些字段、ACME 账户在哪建和怎么填、手动解析的 TXT 在哪填、DNS 账户怎么建；认证失败排错也没提「80 被云厂商备案拦截」这一常见现象。
- 草稿：保留 5.6 原有结构（三种访问方式表、A 记录/前台类比、第 1/2/4 步、多服务、排错表、备案 warning），只在证书部分补充：
  1. 导语补「字段以 v2.6.1 面板为准」；
  2. 「开始前」的 ACME 账户一句改为具体入口（网站 → 证书 → 顶部 ACME 账户 → 创建）并指向下文；
  3. 第 3 步第 1 条改为按「申请证书」弹窗描述，并新增四块内容——**申请证书表单填什么**（主域名、其他域名、备注、Acme 账户、密钥算法、验证方式、自动续签、禁用 CNAME/跳过 DNS 校验/DNS 服务器、推送目录/脚本）、**三种验证方式选哪个**（DNS 账号 / 手动解析 / HTTP 的 1Panel 动作、前提、能否自动续签）、**ACME 账户怎么建**（邮箱、账户类型、密钥算法、EAB、代理字段 + 大白话「在 CA 那里开的户头」+ ACME 账户与 DNS 账户的区别）、**手动解析怎么走**（点「申请」→ 记下 `_acme-challenge` TXT → 到托管商添加 → 回面板确认；不能自动续签、约 90 天重走）、**DNS 账号怎么建**（建 DNS 账户 → 选服务商填 API 凭据（腾讯云 Secret ID/Key、DNSPod 类型已被 lego v5 移除）→ 申请时选 DNS 账号并勾自动续签、无需 80 端口）；
  4. 排错表「证书申请失败」行补 80 被备案拦截（302 到 `webblock.html`）与 `curl -I` 判断法；
  5. 备案 warning 补腾讯云未备案 302 实测、与 HTTP-01 的关系、DNS 验证能签证书但不会让 443 可访问；
  6. 5.7 的 1Panel 续签段补手动解析到期需重新点「申请」更新 TXT；
  7. 新增脚注 `[^c5-9]`（1Panel DNS 账户文档）、`[^c5-10]`（1Panel v2.6.1 源码链接）、`[^c5-11]`（2026-12-26 腾讯云实测记录）。
- 关键依据（2026-12-26 核实）：
  - 用户自己的 1Panel v2.6.1 面板：证书页按钮（申请证书/上传证书/自签证书/ACME 账户/DNS 账户）、已有 ACME 账户（Let's Encrypt，RSA2048）、0 个 DNS 账户、0 张证书、站点 `blog.mindlab.top`（HTTP 运行中）。
  - 1Panel v2.6.1 源码：`frontend/src/views/website/ssl/create/index.vue`（申请表单字段）、`apply/index.vue`（手动解析弹窗：域名/解析域名/记录值/类型）、`dns-account/create/index.vue`、`acme-account/create/index.vue`、`frontend/src/lang/modules/zh.ts`（提示文案，含 DNSPod 被 lego v5 移除、大陆无法访问 Buypass/Google Cloud）、`backend` 的 `website_acme_account.go`、`manual_client.go`。
  - 1Panel v2 文档：申请证书、ACME 账户、DNS 账户。
  - 实测：`curl -I http://blog.mindlab.top/`（`--resolve` 指向 1.15.96.25）返回 `302`，`Location: https://dnspod.qcloud.com/static/webblock.html?d=blog.mindlab.top`，页面标题「备案温馨提示」；443 握手 `SSL_ERROR_SYSCALL`；DoH（alidns/google）核对 A 记录 = 1.15.96.25、NS = DNSPod。
- 通读与复核：从头到尾读一遍草稿，改动段前后衔接检查；只动 5.6 证书部分、排错表一行、备案 warning、5.7 一句和脚注末尾；5.2 的 HTTP-01/DNS-01 概念与 5.6 新增的验证方式表一致；示例统一用 `app.example.com` / `203.0.113.10`，与原文一致。
- 工作区附件：为让 `note:check` 在草稿目录解析原笔记已有的 `![](assets/创建反向代理网站.png)`，在工作区复制了一份同名附件（SHA-256 与目标笔记处一致 `039db013...3636`）；发布预览识别为目标库已有附件，不复制、不覆盖，仅登记为依赖。
- 静态检查：`note:check` 0 错 6 警告；6 项 warning 均为工作在 workspace 时无法解析的跨目录双链（域名完全上手、06_no-public-ip、DNS 托管、委派与域名安全、03_icp-filing），在正式库路径存在，与上一轮同笔记更新相同；未做真实渲染验证。
- 预览：`note:publish -- .../updated_note.md --to "网络与部署/域名完全上手/05_https-reverse-proxy.md" --baseline .../original.md --vault "/Users/zhqznc/Documents/项目"` 通过；审阅码 `9972dfbdc1c42bd56dbd3014e7b6304522b78e8eb41230e2920df0f4db3c4c4f`，原文码 `ee418cba5ba33b1c5e6a871a9fe046710cf3cf561d27883b74bd9c722eeb879e`（与当前原笔记一致，原始字节副本同目录 `original.md`）。预览提示无附件复制、无引用警告。
- 发布：用户回复「写回」授权后，使用上述审阅码与原文码写回 `网络与部署/域名完全上手/05_https-reverse-proxy.md`；成稿与 `updated_note.md` 一致（SHA-256 `40487f1020b3886b5ae59cf560b5bb4dff086a5844d88c8a8650b5dba047f200`），工具在 `.study-backups/ee418cba5ba33b1c5e6a871a9fe046710cf3cf561d27883b74bd9c722eeb879e.md` 保存了校验过的原件（等于 `original.md`），附件 `assets/创建反向代理网站.png` 未变。未提交、未推送。

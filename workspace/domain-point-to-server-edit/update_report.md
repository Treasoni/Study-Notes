# update_report.md

- **对象**：`网络与部署/域名完全上手/DNS 托管、委派与域名安全.md`
- **模式**：整理笔记（单篇，原位更新）；**范围**：仅重写 4.7 一节。
- **原文副本**：`workspace/domain-point-to-server-edit/original.md`（SHA-256 `e3d40128d861106a280f5e5d52e3faf11641925493e729cf374e99fb6daef190`）
- **草稿**：`workspace/domain-point-to-server-edit/updated_note.md`
- **当前状态**：用户已确认，2026-12-25 已覆盖写回原路径；成稿与草稿一致，原文备份在 `workspace/domain-point-to-server-edit/.study-backups/e3d40128d861106a280f5e5d52e3faf11641925493e729cf374e99fb6daef190.md`（哈希与 original.md 一致）。

## 改动内容与依据

针对用户反馈「没有具体教如何将域名解析到服务器」，把原 4.7「解析在 Cloudflare，怎么把域名绑到公网 IP？」改写成通用的五步实操，并保留原有 Cloudflare 与账号控制权内容：

1. **第 1 步：拿到服务器公网 IP 并确认服务器能响应** — 合并原「动手前先确认公网 IP 本身」，补充云控制台 / `curl -4 ifconfig.me` 取 IP、内网段别填、CGNAT 与动态 IP 判断、Web 服务监听与安全组/防火墙放行、外部用 IP 粗验连通，并衔接 03 备案与 06 无公网 IP。
2. **第 2 步：用 NS 确认去哪家加记录** — 保留原 `dig … NS +short`，补常见 NS 判读表（Cloudflare / DNSPod / 阿里 / 注册商默认 / 异常）。
3. **第 3 步：在控制台加 A 记录（逐格填）** — 新增主机记录 / 类型 / 记录值 / TTL 四格对照表与 `@`、`www` 操作顺序，给出 Cloudflare、阿里云 / 腾讯云 DNSPod 的入口示例；保留灰云/橙云提醒、CNAME 根域限制、`*` 泛解析提示。
4. **第 4 步：分层验证** — 新增 `dig` + `curl -I` 命令与结果判读表（DNS 未生效 / 解析对但连不上 / 链路通 / 证书问题），并保留橙云时代理地址与源站保护提醒。
5. **第 5 步：接 HTTPS** — 明确 A 记录只管「域名 → IP」，证书与反代转到 05；原「确认账号归你管」改题后原样保留（含 warning）。

**保留不变**：4.1–4.6、4.7 中原有 Cloudflare 术语与账号收权路线、本章小结、全部脚注与参考资料；未新增来源编号。

## 检查与预览

- `npm run note:check -- workspace/domain-point-to-server-edit/updated_note.md --report …/note-check.md`：**0 项错误**，16 项 warning 均为草稿位于 workspace 时跨目录双链的静态提示，目标文件在库内均存在；未做 Obsidian 真实渲染验证。
- `note:publish -- … --vault "." --baseline original.md` 预览通过：
  - 审阅码 `14801807ac183fcdb2ee03893e8250889615cabf2c954f5f2ce2805133feaffa`
  - 原文码 `e3d40128d861106a280f5e5d52e3faf11641925493e729cf374e99fb6daef190`

## 未决与边界

- 示例 IP 使用文档保留网段 `203.0.113.10`，未访问任何真实解析商账户或执行解析修改。
- 各家控制台字段名称随页面版本变化，正文已注明「叫法可能不同」；如需针对某一家的完整截图级步骤，可另行补充。
- 待用户确认后再写回原路径；写回同时工具会在草稿旁 `.study-backups/` 保存原文备份。

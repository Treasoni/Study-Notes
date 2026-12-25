# 《域名完全上手》写回记录

用户于 2026-12-25 21:35 授权写回：覆盖 5 篇、改名 3 篇、新增 3 篇、库外备份、改写链。[[workspace/domain-name-learning-restructure/04_import_report.md|04 交付报告]]在确认时冻结，本页记录实际执行结果。

## 实际动作

| 步骤 | 结果 |
| --- | --- |
| 状态机 | P4、P5 已由用户确认并完成，`current_phase: done`，`current_status: complete` |
| 库外备份 | 8 篇原稿原字节写入 `/Users/zhqznc/Documents/Study-Notes-archive-64fdd24517cb0b3d0012/originals/网络与部署/域名完全上手/`，sha256 逐篇核对；回执 `receipt.json` 状态 `complete` |
| 改名 | `obsidian vault="项目" move` 完成 3 次：01→`DNS 查询与排障.md`、04→`DNS 托管、委派与域名安全.md`、07→`域名上线检查清单.md` |
| 覆盖 | 02、03、05、06、`域名完全上手.md` 覆盖为审阅定稿 |
| 新增 | `Cloudflare Tunnel 接入.md`、`frp 与 Caddy 接入.md`、`Tailscale Funnel 接入.md` |
| 清理 | 删除 `publish/网络与部署/`（11 份暂存），保留 `publish/build_publish.py` 可重建 |

## 改名时的自动改链与还原

`alwaysUpdateLinks: true` 下，Obsidian 在改名时重写了 20 个工作区历史文件和 11 份 publish 暂存里的旧名链接（如 `[[01_dns-principles|…]]` 变成相对路径的新名链接），并把这些改动写进 21:36 的自动备份提交。按整合指南，已审材料和历史记录保留原字节：

1. 从改名前的提交 `076fdcaf` 还原 20 个文件的字节；改链差异存于 [[workspace/domain-name-learning-restructure/writeback/obsidian-autolink.diff|obsidian-autolink.diff]]。
2. 11 份 publish 暂存用 `build_publish.py` 重建后用于覆盖，随后删除。
3. 7 个受保护文件的原字节存于 `writeback/history-guard/`（`.orig` 后缀，避免被 Obsidian 索引），清单见同目录 `manifest.json`。

## 验收

- 正式目录 11 篇，旧名 `01_dns-principles.md`、`04_dns-hosting-security.md`、`07_compliance-checklist.md` 不再存在。
- 11 篇 `note:check` 全部 0 项错误；74 处双链（含 TOML 字面量 `[[proxies]]` 与 2 条概念入门链接）全部可解析。
- Obsidian 反链：`域名完全上手` 有 11 篇目录内导航 + 网络与部署 MOC、域名概念入门、OpenList 两处外部入链。
- Obsidian `unresolved` 由写回前 924 条变为 927 条，新增 3 条都指向旧名 `01_dns-principles`、`04_dns-hosting-security`、`07_compliance-checklist`，来源是还原原字节的工作区历史台账（`domain-name-learning-overwrite/*`、`domain-name-learning-study-edit/*`、`domain-name-learning-restructure/consolidation/groups.md`、`domain-name-learning/output/README.md`），不是正式笔记。
- 回执：`/Users/zhqznc/Documents/Study-Notes-archive-64fdd24517cb0b3d0012/receipt.json`（`status: complete`，含 8 篇原稿 sha、11 篇成稿 sha、历史保护清单与校验摘要）。
- 写回后 `workflow:check` 会报「清单原文缺失 01_dns-principles.md」，属预期：旧路径已改名，按整合指南改用回执与验收入口，不重跑 P0–P5。

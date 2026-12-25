# 《域名完全上手》重组交付报告

- **范围**：`网络与部署/域名完全上手/` 的分册首页与 7 章，共 8 篇原稿。5 组 11 篇工作区稿已在 P3 逐组审阅并整批确认。
- **当前状态**：工作区交付完成，正式目录未改动。5 篇同名覆盖、3 篇改名、3 篇新增与 8 篇原稿的库外备份，待用户授权后另行执行。
- **过时内容**：P4 只复核已审稿，没有新增产品或政策断言。地区、价格、供应商条款和配置版本未作统一推断，见 [[workspace/domain-name-learning-restructure/updates/update_report.md|复核结果]]。

## 五组输出（11 篇）

| 组 | 成稿 | 来源 |
| --- | --- | --- |
| 23b54bac58833287 | [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/merge_draft.md\|DNS 查询与排障]] | 01 的解析与 `dig`，加 04、07 的重复排障节 |
| 23b54bac58833287 | [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/DNS 托管、委派与域名安全.md\|DNS 托管、委派与域名安全]] | 04 的整域迁移、子域委派、转移锁与 DNSSEC |
| 23b54bac58833287 | [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/域名上线检查清单.md\|域名上线检查清单]] | 07 的上线步骤改成可勾选验收 |
| 4f8dee842097e84e | [[workspace/domain-name-learning-restructure/consolidation/4f8dee842097e84e/merge_draft.md\|域名选购与注册]] | 02 的选购、续费与注册商 |
| 4f8dee842097e84e | [[workspace/domain-name-learning-restructure/consolidation/4f8dee842097e84e/域名实名与 ICP 备案.md\|域名实名与 ICP 备案]] | 03 与 02、07 重复的合规条件 |
| a6adb3e09a3a5581 | [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/merge_draft.md\|无公网 IP 接入选型]] | 06 的 §6.1、§6.5 |
| a6adb3e09a3a5581 | [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Cloudflare Tunnel 接入.md\|Cloudflare Tunnel 接入]] | 06 的 §6.2 |
| a6adb3e09a3a5581 | [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/frp 与 Caddy 接入.md\|frp 与 Caddy 接入]] | 06 的 §6.3 |
| a6adb3e09a3a5581 | [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Tailscale Funnel 接入.md\|Tailscale Funnel 接入]] | 06 的 §6.4 |
| b8e04e571a269a06 | [[workspace/domain-name-learning-restructure/consolidation/b8e04e571a269a06/merge_draft.md\|HTTPS 与反向代理]] | 05 的 Caddy、Nginx + Certbot 与续期 |
| 399e468ae00e9a5d | [[workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft.md\|域名完全上手]] | 首页导览，改按任务进入 |

逐篇的独有内容去向、版本条件和核对边界在各组 `sources.json`；差异在 `changes.diff` 与各 `*.review.diff`，入口见 [[workspace/domain-name-learning-restructure/03_batch_log.md|批次日志]]。

## 工作区验收

- 11 篇逐篇 `note:check` 0 项错误。用于正式位置的副本另在 `publish/` 下生成，同样 0 项错误。
- 链接：正式版用全路径双链 `网络与部署/域名完全上手/<篇名>`，共 70 条内部导航，其中 8 条在表格单元格内按 `\|` 转义；另有 2 条指向 [[网络与部署/域名概念入门/域名概念入门]]，未改其正文。frp 稿代码块里的 `[[proxies]]` 是 TOML 字面量，不是双链。
- 相对工作区草稿只改导航与标记：旧「第 N 章」引用 12 处改为篇名或篇名链接，去「· 重组稿」10 处，`status` 改 `已完成` 11 处，`updated` 改 `2026-12-25` 11 处，首页说明句 1 处。正文段落沿用已审稿。
- 未验证：未在运行中的 Obsidian 实际渲染，也未执行任何真实 DNS、备案、隧道或证书签发。

## 拟写回正式目录（待授权）

目标目录：`网络与部署/域名完全上手/`。`knowledge:organize` 的整理写回要求每组一个 `main` 加至少一个 `archive`，而本轮每组产出 2–4 篇（拆分与新增），`sources.json` 也没有 `role` 字段，因此不能套用它；写回改为手工执行并用库外备份与独立回执留痕。

### 文件动作

| 现有文件 | 动作 | 正式文件名 |
| --- | --- | --- |
| `01_dns-principles.md` | 改名（Obsidian 移动）后写入 | `DNS 查询与排障.md` |
| `04_dns-hosting-security.md` | 改名（Obsidian 移动）后写入 | `DNS 托管、委派与域名安全.md` |
| `07_compliance-checklist.md` | 改名（Obsidian 移动）后写入 | `域名上线检查清单.md` |
| `02_domain-registration.md`、`03_icp-filing.md`、`05_https-reverse-proxy.md`、`06_no-public-ip.md`、`域名完全上手.md` | 原路径覆盖 | 同名 |
| 无 | 新增 | `Cloudflare Tunnel 接入.md`、`frp 与 Caddy 接入.md`、`Tailscale Funnel 接入.md` |

合计：覆盖 5 篇、改名 3 篇、新增 3 篇，目录由 8 篇变为 11 篇。

### 库外备份（归档）

- 位置：`/Users/zhqznc/Documents/Study-Notes-archive-64fdd24517cb0b3d0012/originals/网络与部署/域名完全上手/`（库根旁的归档根，即 `knowledge:organize` 对 Study-Notes 内运行使用的同一命名规则）。
- 内容：8 篇原稿原字节，附 `receipt.json` 记录路径、sha256 与本次动作。
- 写回前完成备份并校验，写回与验收之后再向用户报告实际篇数与校验值。

### 受影响的链接

- 目录内：11 篇的导航与表格链接已全部指向最终文件名，不依赖 Obsidian 改名回填。
- 外部入链 4 处，均指向保留同名的 `域名完全上手`：[[网络与部署/网络与部署 MOC]]、[[网络与部署/域名概念入门/域名概念入门]]（路径式）、`docker/OpenList网盘挂载/OpenList网盘挂载-00-总目录.md`、`docker/OpenList网盘挂载/OpenList网盘挂载-03-WebDAV服务.md`。写回后仍解析到同一文件，无需改链。
- 改名会影响的工作区历史：`alwaysUpdateLinks: true` 下，Obsidian 改名会把 `[[01_dns-principles|…]]` 等旧名双链在 7 个工作区 md 文件中一并改写（`consolidation/groups.md`、`domain-name-learning-study-edit/updates/{02,03,05,06,index}/diff.md`、`domain-name-learning/output/README.md`）。这些是已审材料与历史记录，写回前保存原字节，改名后逐篇核对并还原，不让改链破坏原记录。

## 写回后验收与清理

1. 目录文件清单为 11 篇；旧名 `01_dns-principles.md`、`04_dns-hosting-security.md`、`07_compliance-checklist.md` 不再存在。
2. 11 篇在库内重跑 `note:check`；用 Obsidian 反链与 links 核对目录内 70 条导航、2 条概念入门链接与 4 处外部入链可达，旧名无残留正式入链。
3. 备份 sha256 与原稿一致，回执写在归档根。
4. 验收后删除 `workspace/domain-name-learning-restructure/publish/` 暂存副本，避免与正式文件同名造成短链接歧义；需要时可用同目录的 `build_publish.py` 重建。

## 未解决与保留边界

- 各地区、各后缀与各平台的条款、期限和参数按原文保留，未统一成一个结论；配置示例未实测。
- 8 篇原稿的 `created` 均为 `2026-09-04`，成稿 frontmatter 为 `2026-12-24`（重做日期）。如需沿用原创建日期，写回前提出即可。
- 域名概念入门与其他目录只作为入口或引用保留，本轮不改其内容。

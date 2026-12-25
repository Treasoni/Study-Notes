# 《域名完全上手》重组稿总入口

本轮共有 **11 篇工作区稿**，分 5 组一次审阅。请先开 [[workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft.md|新版分册首页]]；该页的链接全都指向这轮重组稿（概念入门链接除外），可以沿场景分支阅读。实际正式文件名和链接尚未改变。

## 分组与逐篇去向

### 23b54bac58833287 · DNS 与上线

- [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/merge_draft.md|DNS 查询与排障]]：保留 `dig` 输出读法、记录与 TTL；收拢第 4、7 章重复的 DNS 排查方法。先判委派、权威、递归，不能仅凭一个公共递归器的不同答案断定故障。
- [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/DNS 托管、委派与域名安全.md|DNS 托管、委派与域名安全]]：老第 4 章独有的迁移、子域委派、安全锁与 DNSSEC 各归原主题，不跟着排障段被删掉。
- [[workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/域名上线检查清单.md|域名上线检查清单]]：保留第 7 章的验收价值，手续链接到备案，网络查错链接回对应实操。
- [主稿差异](consolidation/23b54bac58833287/changes.diff) · [托管差异](<consolidation/23b54bac58833287/DNS 托管、委派与域名安全.review.diff>) · [清单差异](<consolidation/23b54bac58833287/域名上线检查清单.review.diff>) · [来源与核对边界](consolidation/23b54bac58833287/sources.json)

### 4f8dee842097e84e · 选购与备案

- [[workspace/domain-name-learning-restructure/consolidation/4f8dee842097e84e/merge_draft.md|域名选购与注册]]：保留预算、续费和注册商分工，购买前核验和实际申请分别组织。
- [[workspace/domain-name-learning-restructure/consolidation/4f8dee842097e84e/域名实名与 ICP 备案.md|域名实名与 ICP 备案]]：作为适用条件及接入核对的唯一说明入口；不恢复旧稿的统一期限和地区绝对断言。
- [主稿差异](consolidation/4f8dee842097e84e/changes.diff) · [备案差异](<consolidation/4f8dee842097e84e/域名实名与 ICP 备案.review.diff>) · [来源与核对边界](consolidation/4f8dee842097e84e/sources.json)

### a6adb3e09a3a5581 · 无公网 IP

- [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/merge_draft.md|无公网 IP 接入选型]]：先分私用和公开，再按自有域名、VPS、临时演示条件选路线。
- 三套配置各自保留为 [[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Cloudflare Tunnel 接入.md|Cloudflare Tunnel]]、[[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/frp 与 Caddy 接入.md|frp 与 Caddy]]、[[workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Tailscale Funnel 接入.md|Tailscale Funnel]]，各注明验证和撤回，不把平台专属条件混用。
- [选型差异](consolidation/a6adb3e09a3a5581/changes.diff) · [Cloudflare 差异](<consolidation/a6adb3e09a3a5581/Cloudflare Tunnel 接入.review.diff>) · [frp 差异](<consolidation/a6adb3e09a3a5581/frp 与 Caddy 接入.review.diff>) · [Funnel 差异](<consolidation/a6adb3e09a3a5581/Tailscale Funnel 接入.review.diff>) · [来源与核对边界](consolidation/a6adb3e09a3a5581/sources.json)

### b8e04e571a269a06 · HTTPS

- [[workspace/domain-name-learning-restructure/consolidation/b8e04e571a269a06/merge_draft.md|HTTPS 与反向代理]]：保留 Caddy、Nginx + Certbot、续期和签发流程；没有公网入口时回到选型而非照搬直连部署。
- [主稿差异](consolidation/b8e04e571a269a06/changes.diff) · [来源与核对边界](consolidation/b8e04e571a269a06/sources.json)

### 399e468ae00e9a5d · 分册首页

- [[workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft.md|域名完全上手]]：保留首页名称，以购买、解析、HTTPS、无公网 IP、验收五个任务作为入口。
- [主稿差异](consolidation/399e468ae00e9a5d/changes.diff) · [来源与核对边界](consolidation/399e468ae00e9a5d/sources.json)

## 检查和待确认边界

- 11 篇逐篇运行 `note:check`，共 0 项错误；55 项跨目录双链静态警告已逐一核对目标路径存在。实际 Obsidian 渲染和线上部署未验证。分组检查额外列出源文本用词与平台参数差异；TOML 的 `[[proxies]]` 不是缺失的笔记。
- 五组的独有内容去向、版本条件和每稿摘要均已写入 `sources.json`；主稿和配套稿均生成差异。等待用户整批审阅，不代为记录批准。
- 原目录未写入，正式改名尚未执行。当前批准的交付方式仍然是仅工作区。

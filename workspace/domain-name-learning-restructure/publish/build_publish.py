#!/usr/bin/env python3
"""Build the final publish-ready copies of the 11 approved drafts.

Only rewires links/navigation/labels for formal placement. Prose stays as approved.
Run from the repository root.
"""
import os, re, shutil

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CONS = os.path.join(ROOT, 'consolidation')
OUT = os.path.join(ROOT, 'publish')
BASE = '网络与部署/域名完全上手'

# draft path (relative to consolidation/) -> final basename in the vault folder
FILES = {
    '399e468ae00e9a5d/merge_draft.md': '域名完全上手.md',
    '23b54bac58833287/merge_draft.md': 'DNS 查询与排障.md',
    '23b54bac58833287/DNS 托管、委派与域名安全.md': 'DNS 托管、委派与域名安全.md',
    '23b54bac58833287/域名上线检查清单.md': '域名上线检查清单.md',
    '4f8dee842097e84e/merge_draft.md': '02_domain-registration.md',
    '4f8dee842097e84e/域名实名与 ICP 备案.md': '03_icp-filing.md',
    'a6adb3e09a3a5581/merge_draft.md': '06_no-public-ip.md',
    'a6adb3e09a3a5581/Cloudflare Tunnel 接入.md': 'Cloudflare Tunnel 接入.md',
    'a6adb3e09a3a5581/frp 与 Caddy 接入.md': 'frp 与 Caddy 接入.md',
    'a6adb3e09a3a5581/Tailscale Funnel 接入.md': 'Tailscale Funnel 接入.md',
    'b8e04e571a269a06/merge_draft.md': '05_https-reverse-proxy.md',
}

# workspace draft path -> final vault wikilink target (without .md)
LINKS = {
    'workspace/domain-name-learning-restructure/consolidation/399e468ae00e9a5d/merge_draft': f'{BASE}/域名完全上手',
    'workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/merge_draft': f'{BASE}/DNS 查询与排障',
    'workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/DNS 托管、委派与域名安全': f'{BASE}/DNS 托管、委派与域名安全',
    'workspace/domain-name-learning-restructure/consolidation/23b54bac58833287/域名上线检查清单': f'{BASE}/域名上线检查清单',
    'workspace/domain-name-learning-restructure/consolidation/4f8dee842097e84e/merge_draft': f'{BASE}/02_domain-registration',
    'workspace/domain-name-learning-restructure/consolidation/4f8dee842097e84e/域名实名与 ICP 备案': f'{BASE}/03_icp-filing',
    'workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/merge_draft': f'{BASE}/06_no-public-ip',
    'workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Cloudflare Tunnel 接入': f'{BASE}/Cloudflare Tunnel 接入',
    'workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/frp 与 Caddy 接入': f'{BASE}/frp 与 Caddy 接入',
    'workspace/domain-name-learning-restructure/consolidation/a6adb3e09a3a5581/Tailscale Funnel 接入': f'{BASE}/Tailscale Funnel 接入',
    'workspace/domain-name-learning-restructure/consolidation/b8e04e571a269a06/merge_draft': f'{BASE}/05_https-reverse-proxy',
}

L = lambda name: f'{BASE}/{name}'

# leftover prose references to old chapter numbers -> note names with links
CHAPTERS = [
    ('等第 5 章配好 HTTPS 再决定是否开橙云',
     f'等配好 HTTPS（见 [[{L("05_https-reverse-proxy")}|HTTPS 与反向代理]]）再决定是否开橙云'),
    # These two sit inside Markdown table cells, so the wikilink pipe must be escaped.
    ('第 4 章有切换检查清单',
     f'[[{L("DNS 托管、委派与域名安全")}\\|DNS 托管、委派与域名安全]]有切换检查清单'),
    ('到第 5 或第 7 章从连接、证书、应用继续查',
     f'到 [[{L("05_https-reverse-proxy")}\\|HTTPS 与反向代理]] 或 [[{L("域名上线检查清单")}\\|域名上线检查清单]] 从连接、证书、应用继续查'),
    ('（第 3 章）', f'（[[{L("03_icp-filing")}|域名实名与 ICP 备案]]）'),
    ('（第 2、4 章）',
     f'（[[{L("02_domain-registration")}|域名选购与注册]]、[[{L("DNS 托管、委派与域名安全")}|DNS 托管、委派与域名安全]]）'),
    ('（第 1、4 章）',
     f'（[[{L("DNS 查询与排障")}|DNS 查询与排障]]、[[{L("DNS 托管、委派与域名安全")}|DNS 托管、委派与域名安全]]）'),
    ('（第 5、6 章）',
     f'（[[{L("05_https-reverse-proxy")}|HTTPS 与反向代理]]、[[{L("06_no-public-ip")}|无公网 IP 接入选型]]）'),
    ('（第 5 章）', f'（[[{L("05_https-reverse-proxy")}|HTTPS 与反向代理]]）'),
    ('第 4 章会专门讲', f'[[{L("DNS 托管、委派与域名安全")}|DNS 托管、委派与域名安全]] 会专门讲'),
    ('（第 4 章用 `dig` 验证过的那步）',
     f'（[[{L("DNS 托管、委派与域名安全")}|DNS 托管、委派与域名安全]] 里用 `dig` 验证过的那步）'),
    ('继续看第 6 章的接入选择', f'继续看 [[{L("06_no-public-ip")}|无公网 IP 接入选型]] 的接入选择'),
]

INDEX_OLD = '本页及所链接笔记是重组工作区稿；原分册未覆盖或改名。配置示例未在你的机器上执行。'
INDEX_NEW = '本页及所链接笔记均已就位。配置示例未在你的机器上执行。'

counts = {}
def bump(k, n=1):
    counts[k] = counts.get(k, 0) + n

if os.path.isdir(os.path.join(OUT, '网络与部署')):
    shutil.rmtree(os.path.join(OUT, '网络与部署'))
dest_dir = os.path.join(OUT, *BASE.split('/'))
os.makedirs(dest_dir, exist_ok=True)

for rel, final in FILES.items():
    src = os.path.join(CONS, rel)
    t = open(src, encoding='utf-8').read()

    for old, new in LINKS.items():
        n = t.count(old)
        if n:
            t = t.replace(old, new)
            bump('链接改写', n)

    n = t.count(' · 重组稿')
    if n:
        t = t.replace(' · 重组稿', '')
        bump('去除重组稿标记', n)

    if rel == '399e468ae00e9a5d/merge_draft.md':
        assert INDEX_OLD in t
        t = t.replace(INDEX_OLD, INDEX_NEW)
        bump('首页说明改写', 1)

    for old, new in CHAPTERS:
        n = t.count(old)
        if n:
            t = t.replace(old, new)
            bump('章节编号引用改为篇名', n)

    # The 第 5、6 章 phrase occurs twice in the checklist (two different bullets).
    assert '第 5、6 章' not in t, rel

    t = t.replace('status: 草稿', 'status: 已完成')
    bump('status 改为已完成', 1)
    t = t.replace('updated: 2026-12-24', 'updated: 2026-12-25')
    bump('updated 改为 2026-12-25', 1)

    out = os.path.join(dest_dir, final)
    open(out, 'w', encoding='utf-8').write(t)

print('本次改动统计：')
for k, v in sorted(counts.items()):
    print(f'  {k}: {v} 处')
print('输出文件：', len(os.listdir(dest_dir)), '篇')
for f in sorted(os.listdir(dest_dir)):
    print('  -', f)

import os,re,stat,posixpath
from pathlib import Path
ROOT=Path('.').resolve()
PROJ=ROOT/'workspace'/'linux-light-organize'
ORIG=PROJ/'original'
UPD=PROJ/'updated'

# ---- vault md index (exclude working dirs, hidden dirs, tool dirs) ----
exclude_top={'workspace','.git','.obsidian','node_modules','tools','src','docs','tests','examples','.smart-env'}
all_md=[]
for d,dirs,files in os.walk(ROOT):
    rel_d=os.path.relpath(d,ROOT)
    parts=[] if rel_d=='.' else rel_d.split(os.sep)
    if parts and (parts[0] in exclude_top or any(x.startswith('.') for x in parts)):
        dirs[:]=[]; continue
    dirs[:]=[x for x in dirs if x not in exclude_top and not x.startswith('.')]
    for f in files:
        if f.endswith('.md'):
            all_md.append(os.path.relpath(os.path.join(d,f),ROOT).replace(os.sep,'/'))
vault_set=set(all_md)
by_base={}
for p in all_md:
    by_base.setdefault(posixpath.basename(p)[:-3],[]).append(p)

SPECIAL={'../00-索引/MOC':'知识库总索引 MOC'}

def resolve_target(src,target):
    target=target.strip()
    if not target or target.startswith('#'): return None
    if target in SPECIAL: target=SPECIAL[target]
    if target.startswith('/'): target=target.lstrip('/')
    suffix=''
    if '#' in target:
        i=target.index('#')
        path,suffix=target[:i],target[i:]
    else:
        path=target
    if path.endswith('.md'): path=path[:-3]
    if not path: return None
    cands=[]
    def ok(x):
        x=posixpath.normpath(x)
        if x.endswith('.md'): x=x[:-3]
        return x if (x+'.md') in vault_set else None
    if path.startswith('./') or path.startswith('../'):
        r=ok(posixpath.join(posixpath.dirname(src),path))
        if r: return r+suffix
        return None
    if '/' in path:
        for base in (posixpath.dirname(src),''):
            r=ok(posixpath.join(base,path))
            if r: return r+suffix
        hits=[p[:-3] for p in all_md if p[:-3].endswith('/'+path) or p[:-3]==path]
        if len(hits)==1: return hits[0]+suffix
        return None
    r=ok(posixpath.join(posixpath.dirname(src),path))
    if r: return r+suffix
    hits=by_base.get(path,[])
    lin=[p[:-3] for p in hits if p.startswith('linux/')]
    if len(lin)==1: return lin[0]+suffix
    if len(hits)==1: return hits[0][:-3]+suffix
    return None

WIKI_RE=re.compile(r'(!?)\[\[([^\[\]]+?)\]\]')
INLINE_CODE_RE=re.compile(r'(`[^`]*`)')

def rewrite_segment(seg,src,line_is_table,changes):
    def repl(m):
        embed,raw=m.group(1),m.group(2)
        if '\\|' in raw:
            i=raw.index('\\|'); target=raw[:i]; alias=raw[i+2:]
        elif '|' in raw:
            i=raw.index('|'); target=raw[:i]; alias=raw[i+1:]
        else:
            target=raw; alias=None
        resolved=resolve_target(src,target)
        if not resolved:
            return m.group(0)
        if alias is None:
            if '#' in resolved:
                alias=target
            else:
                alias=posixpath.basename(resolved)
        sep='\\|' if line_is_table else '|'
        new=f'{embed}[[{resolved}{sep}{alias}]]'
        if new!=m.group(0): changes.append((m.group(0),new))
        return new
    return WIKI_RE.sub(repl,seg)

def normalize_links(text,src):
    lines=text.split('\n')
    out=[]; in_fence=False; in_fm=False
    if lines and lines[0].strip()=='---':
        in_fm=True
    changes=[]; unresolved=[]
    for idx,line in enumerate(lines):
        if in_fm:
            out.append(line)
            if idx>0 and line.strip()=='---': in_fm=False
            continue
        st=line.lstrip()
        if st.startswith('```') or st.startswith('~~~'):
            in_fence=not in_fence
            out.append(line); continue
        if in_fence:
            out.append(line); continue
        table=bool(re.match(r'^\s*(?:>\s*)*\|',line))
        parts=INLINE_CODE_RE.split(line)
        for i in range(0,len(parts),2):
            parts[i]=rewrite_segment(parts[i],src,table,changes)
        out.append(''.join(parts))
    return '\n'.join(out),changes

# ---- frontmatter transforms ----
FM={
'linux/Linux换源.md':('---\ntags: [linux]\nupdated: 2026-07-28\n---','---\ntitle: Linux 软件源配置\ncreated: 2026-02-06\nupdated: 2026-07-28\ntags: [linux]\n---'),
'linux/Ubuntu Server SSH 配置指南.md':('---\ntags: [linux, ssh, ubuntu-server, 运维]\n','---\ntitle: Ubuntu Server SSH 配置指南\ntags: [linux, ssh, ubuntu-server, 运维]\n'),
'linux/Ubuntu curl SSL连接问题排查.md':('---\ntags: [linux, ubuntu, 网络, 旁路由, ssl, 故障排查]\n','---\ntitle: Ubuntu curl SSL 连接问题排查\ntags: [linux, ubuntu, 网络, 旁路由, ssl, 故障排查]\n'),
'linux/WSL-Windows子系统forLinux.md':('---\ntags: [wsl, windows, linux, 开发环境, 虚拟化]\n','---\ntitle: WSL (Windows Subsystem for Linux)\ntags: [wsl, windows, linux, 开发环境, 虚拟化]\n'),
'linux/cpu的线程和内核.md':('---\ntags: [linux]\nupdated: 2026-07-28\n---','---\ntitle: CPU 核心与线程\ncreated: 2026-02-01\nupdated: 2026-07-28\ntags: [linux]\n---'),
'linux/linux的LVM管理.md':('---\ntags: [linux, lvm, storage]\n','---\ntitle: LVM 逻辑卷管理\ntags: [linux, lvm, storage]\n'),
'linux/linux的文件权限.md':('---\ntags: [linux]\n---','---\ntitle: Linux 文件权限管理\ncreated: 2026-02-04\nupdated: 2026-09-14\ntags: [linux]\n---'),
'linux/linux磁盘相关的知识.md':('---\ntags: [linux]\n---','---\ntitle: Linux 磁盘管理\ncreated: 2026-02-02\nupdated: 2026-12-11\ntags: [linux]\n---'),
'linux/linux系统安装教程/Ubuntu Server 安装教程.md':('---\ntags: [linux, ubuntu, 服务器, 系统安装]\n','---\ntitle: Ubuntu Server 安装教程\ntags: [linux, ubuntu, 服务器, 系统安装]\n'),
}

# ---- special fixes ----
def special_fix(rel,text):
    if rel=='linux/linux常用命令/Linux 文件内容查看与搜索.md':
        old='| `-E` | 扩展正则 | `grep -E "err|fail|warn" log` |'
        new='| `-E` | 扩展正则 | `grep -E "err\\|fail\\|warn" log` |'
        assert old in text, 'grep line not found'
        text=text.replace(old,new,1)
    if rel=='linux/Ubuntu curl SSL连接问题排查.md':
        old='[[软路由教程/旁路由原理详解##MASQUERADE 是什么？为什么要加？]]'
        new='[[软路由教程/旁路由原理详解#MASQUERADE 是什么？为什么要加？|旁路由原理详解 · MASQUERADE 是什么？为什么要加？]]'
        assert old in text, 'ssl heading link not found'
        text=text.replace(old,new,1)
    if rel=='linux/linux常用命令/Linux 常用命令速查索引.md':
        # add download note under 进阶 and update study order
        old='- [[linux常用命令/Linux Shell 实用技巧]] — 管道、重定向、别名、环境变量、一行命令\n'
        assert old in text
        new=old+'- [[linux/用命令文件下载（Linux-macOS）|用命令文件下载（Linux/macOS）]] — curl、wget、aria2 命令行下载实战（独立笔记）\n'
        text=text.replace(old,new,1)
        old_order='> 建议学习顺序：文件 → 搜索 → 三剑客 → 进程 → 网络 → 权限 → 磁盘 → 包管理 → Shell'
        new_order='> 建议学习顺序：文件 → 搜索 → 三剑客 → 进程（含定时任务、系统信息、日志）→ 网络（含远程连接）→ 权限（含用户）→ 磁盘 → 包管理 → Shell'
        assert old_order in text
        text=text.replace(old_order,new_order,1)
    return text

# ---- MOC latest table ----
def updated_date(rel):
    s=(ORIG/rel).read_text(encoding='utf-8')
    m=re.search(r'^updated:\s*(\S+)',s,re.M)
    return m.group(1) if m else ''

def title_of(rel,prose):
    m=re.search(r'^title:\s*(.+)$',prose,re.M)
    if m:
        t=m.group(1).strip().strip('"\'')
        return t
    m=re.search(r'^#\s+(.+)$',prose,re.M)
    return m.group(1).strip() if m else posixpath.basename(rel)[:-3]

def build_moc_latest(updated_texts):
    # collect rows from all linux notes excluding self/meta, series chapters
    rows=[]
    for d,dirs,files in os.walk(ROOT/'linux'):
        for f in files:
            if not f.endswith('.md'): continue
            rel=os.path.relpath(os.path.join(d,f),ROOT).replace(os.sep,'/')
            if rel in ('linux/linux MOC.md','linux/sortspec.md','linux/update_plan.md'): continue
            prose=updated_texts.get(rel) or (ORIG/rel).read_text(encoding='utf-8') if (ORIG/rel).exists() else Path(rel).read_text(encoding='utf-8')
            m=re.search(r'^updated:\s*(\S+)',prose,re.M)
            upd=m.group(1) if m else ''
            parts=rel.split('/')
            if ('GitHub 国内网络连接超时解决方案' in parts or 'Ubuntu服务器配置代理与Docker出网' in parts) and f!='README.md': continue
            if 'SMB挂载' in parts and f!='SMB挂载-00-总目录.md': continue
            if 'Linux网络信息获取与概念' in parts and f!='_index.md': continue
            if upd>='2026-07-28':
                rows.append((upd,rel,title_of(rel,prose)))
    rows.sort(key=lambda x:(x[0],x[1]),reverse=True)
    out=['| 文件 | 更新日期 |','|------|----------|']
    for upd,rel,title in rows:
        out.append(f'| [[{rel[:-3]}\\|{title}]] | {upd} |')
    return '\n'.join(out)

# ---- nav ----
CMD=['linux/linux常用命令/'+x for x in ['Linux 文件与目录操作.md','Linux 文件内容查看与搜索.md','Linux 文本处理三剑客.md','Linux 进程管理与系统监控.md','Linux 定时任务与自动化.md','Linux 系统信息与硬件管理.md','Linux 日志管理.md','Linux 网络诊断与排障.md','Linux 远程连接与文件传输.md','Linux 权限管理基础.md','Linux 用户管理.md','Linux 磁盘与存储管理.md','Linux 软件包管理.md','Linux Shell 实用技巧.md']]
CMD_IDX='linux/linux常用命令/Linux 常用命令速查索引'
NET=['linux/Linux网络信息获取与概念/'+x for x in ['01_网络信息查询概览与工具链.md','02_网络接口与链路层信息.md','03_IP地址与子网信息.md','04_路由表信息.md','05_DNS解析与域名信息.md','06_ARP与邻居发现.md','07_Socket连接与传输层信息.md','08_无线网络信息.md','09_网络监控与统计.md','10_抓包与协议分析基础.md','11_网络查询命令速查表.md']]
NET_IDX='linux/Linux网络信息获取与概念/_index'

def nav(prev,nxt,idx,kind):
    parts=[]
    if prev: parts.append(f'[[{prev[:-3]}|← 上一{kind}]]')
    parts.append(f'[[{idx}|🏠 索引]]')
    if nxt: parts.append(f'[[{nxt[:-3]}|下一{kind} →]]')
    return '> '+' · '.join(parts)

def insert_nav(rel,text,seq,idx,kind,after_h1):
    i=seq.index(rel); prev=seq[i-1] if i>0 else None; nxt=seq[i+1] if i+1<len(seq) else None
    bar=nav(prev,nxt,idx,kind)
    if after_h1:
        m=re.search(r'(?m)^#\s+.+$',text)
        assert m, 'no H1 '+rel
        text=text[:m.end()]+'\n\n'+bar+text[m.end():]
    else:
        # after frontmatter close
        m=re.match(r'^---\n.*?\n---\n',text,re.S)
        assert m, 'no frontmatter '+rel
        pos=m.end()
        text=text[:pos]+'\n'+bar+'\n'+text[pos:]
    text=text.rstrip('\n')+'\n\n'+bar+'\n'
    return text

def main():
    files=sorted(set(list(FM.keys())+
        ['linux/linux MOC.md','linux/linux常用命令/Linux 常用命令速查索引.md','linux/Linux网络信息获取与概念/_index.md']+
        CMD+NET+
        ['linux/GitHub 国内网络连接超时解决方案/'+x for x in ['README.md']+[f for f in os.listdir(ROOT/'linux/GitHub 国内网络连接超时解决方案') if f.endswith('.md') and f!='README.md']]+
        ['linux/Ubuntu服务器配置代理与Docker出网/'+x for x in ['README.md']+[f for f in os.listdir(ROOT/'linux/Ubuntu服务器配置代理与Docker出网') if f.endswith('.md') and f!='README.md']]))
    updated_texts={}
    log=[]
    # frontmatter
    for rel,(old,new) in FM.items():
        text=(ORIG/rel).read_text(encoding='utf-8')
        assert old in text, ('fm pattern missing',rel)
        text=text.replace(old,new,1)
        updated_texts[rel]=text
    # other files base
    for rel in files:
        if rel in updated_texts: continue
        updated_texts[rel]=(ORIG/rel).read_text(encoding='utf-8')
    # special fixes
    for rel in list(updated_texts):
        updated_texts[rel]=special_fix(rel,updated_texts[rel])
    # normalize links for ALL files
    for rel in list(updated_texts):
        nt,changes=normalize_links(updated_texts[rel],rel)
        if changes:
            log.append((rel,len(changes)))
        updated_texts[rel]=nt
    # nav
    for rel in CMD:
        updated_texts[rel]=insert_nav(rel,updated_texts[rel],CMD,CMD_IDX,'篇',False)
    for rel in NET:
        updated_texts[rel]=insert_nav(rel,updated_texts[rel],NET,NET_IDX,'章',True)
    # MOC latest table and updated date
    rel='linux/linux MOC.md'
    text=updated_texts[rel]
    table=build_moc_latest(updated_texts)
    pat=re.compile(r'## 📌 最近更新\n\n\| 文件 \| 更新日期 \|\n\|[-|]+\|\n(?:\|.*\n?)+')
    assert pat.search(text), 'latest section not found'
    text=pat.sub('## 📌 最近更新\n\n'+table+'\n',text,count=1)
    text=text.replace('updated: 2026-09-18','updated: 2026-12-27',1)
    updated_texts[rel]=text
    # write drafts
    for rel,text in updated_texts.items():
        dst=UPD/rel
        dst.parent.mkdir(parents=True,exist_ok=True)
        dst.write_text(text,encoding='utf-8')
    print('wrote',len(updated_texts),'drafts')
    print('link changes files:',len(log))
    for r,n in log: print(' ',n,r)
main()

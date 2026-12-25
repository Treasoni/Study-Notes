from pathlib import Path
from hashlib import sha256
from urllib.parse import unquote
import re, subprocess, json, zipfile, os, time
from collections import defaultdict

root=Path('/Users/zhqznc/Documents/项目')
project=root/'workspace/homeassistant-folder-plan'
preview=project/'previews/link-resolution'
journal=project/'in-vault-archive-2026-12-25'
archive='归档/Home Assistant 旧笔记 2026-12-25'
backup=Path('/Users/zhqznc/Documents/Home Assistant 旧笔记备份 2026-12-25.zip')
old_index=json.loads((preview/'Obsidian移动前索引核对.json').read_text())
audit=json.loads((preview/'link-audit.json').read_text())
targets=json.loads((preview/'targets.json').read_text())
hermes='AI学习/Hermes Agent/Hermes × Home Assistant 实战/README.md'
digest=lambda data: sha256(data).hexdigest()

def verify(predicate, message):
    if not predicate: raise RuntimeError(message)

def convert(s):
    return json.dumps(s,ensure_ascii=False)
def as_path(name):
    verify(not Path(name).is_absolute() and '..' not in Path(name).parts,'不安全的路径：'+name)
    p=root/name
    verify(p.resolve()==p,'路径不是普通路径：'+name)
    return p
def cli(*args):
    p=subprocess.run(['/usr/local/bin/obsidian','vault=项目',*args],cwd=root,text=True,capture_output=True,timeout=35)
    if p.returncode: raise RuntimeError(p.stdout+p.stderr)
    return p.stdout
def native_query(archives=False):
    names=list(moves); destinations=list(moves.values()) if archives else []
    code='(()=>{const old='+convert(names)+';const next='+convert(destinations)+';const exclude=new Set([...old,...next]);const has=p=>!!app.vault.getAbstractFileByPath(p);const by=Object.entries(app.metadataCache.resolvedLinks).flatMap(([f,v])=>exclude.has(f)||f.startsWith("workspace/")?[]:Object.keys(v).filter(t=>exclude.has(t)).map(t=>[f,t]));const h='+convert(hermes)+';const n='+convert(next_ai)+';const o='+convert(ops)+';const pic='+convert(image)+';return JSON.stringify({root:app.vault.adapter.basePath,auto:app.vault.getConfig("alwaysUpdateLinks"),old:old.filter(has),new:next.filter(has),formal:by,hermes:!!app.metadataCache.resolvedLinks[h]?.[n],image:!!app.metadataCache.resolvedLinks[o]?.[pic]});})()'
    out=cli('eval','code='+code).strip()
    verify(out.startswith('=> '),'Obsidian 索引回报不可解析')
    d=json.loads(out[3:]);verify(d['root']==str(root),'Obsidian 未连接到当前库')
    return d
def await_index(test,archives=False):
    for j in range(12):
        d=native_query(archives)
        if test(d): return d
        time.sleep(.5)
    raise RuntimeError('索引未确认，停止后续写入：'+str(d))
def write_bytes(file,before,after):
    with file.open('r+b') as f:
        verify(f.read()==before,'写入前笔记有变动：'+str(file))
        f.seek(0);f.write(after);f.truncate();f.flush();os.fsync(f.fileno())
    verify(file.read_bytes()==after,'写入后校验失败：'+str(file))

verify(old_index['root']==str(root) and old_index['auto'] and not old_index['missing'],'移动前索引记录不符')
verify(audit['strict']['ok'] and len(audit['candidates'])==59 and len(targets)==5,'完整预览不符')
verify(len(audit['strict']['links'])==1 and audit['strict']['links'][0]['from']==hermes,'修链范围超出授权')
moves={}
oldcontents={}
with zipfile.ZipFile(backup) as z:
    verify(z.testzip() is None,'库外 ZIP 损坏')
    for row in audit['candidates']:
        name=row['name']
        verify(name.startswith('homeassistant/') and name.endswith('.md'),'归档来源越界')
        moves[name]=archive+'/'+name.removeprefix('homeassistant/')
        data=z.read(name);oldcontents[name]=data
        verify(digest(data)==row['sha256'] and as_path(name).read_bytes()==data,'旧稿已变化：'+name)
verify(len(set(moves.values()))==59 and not as_path(archive).exists(),'归档目标已存在或路径重叠')

origins={row['target'] for row in targets}
verify(len(origins)==5 and all(s.startswith('homeassistant/') and s not in moves for s in origins),'把旧稿误列为主篇')
protected=set(x[0] for x in old_index['incoming'] if x[0].startswith('workspace/'))
verify(all(x[0] in (origins|protected|{hermes}) for x in old_index['incoming']),'发现未审阅的正式笔记入链')
snapshots={name:as_path(name).read_bytes() for name in sorted(protected)}
writes={}
for row in targets:
    name=row['target'];before=as_path(name).read_bytes()
    draft=preview/row['draft'];after=draft.read_bytes()
    verify(digest(before)==row['source_sha256'] and digest(after)==row['draft_sha256'],'成稿或原件已变化：'+name)
    writes[name]=(before,after)
next_ai=next(row['target'] for row in targets if row['draft'].startswith('04 '))
ops=next(row['target'] for row in targets if row['draft'].startswith('02 '))
image='homeassistant/haos-deploy/assets/08_故障排查手册与长期运维/file-20260807000941023.png'
image_hash=digest(as_path(image).read_bytes())

edge=audit['strict']['links'][0];h_before=as_path(hermes).read_bytes()
old_token=('[['+edge['original']+'|').encode()
new_token=('[['+edge['result']+'|').encode()
verify(h_before.count(old_token)==1,'Hermes 预览链接不是唯一命中')
h_after=h_before.replace(old_token,new_token,1)
h_check=next(x for x in audit['strict']['files'] if x['name']==hermes)
verify(digest(h_before)==h_check['before'] and digest(h_after)==h_check['after'],'Hermes 预览差异已变')
writes[hermes]=(h_before,h_after)
def header_set(b):
    return set(re.findall(r'^#{1,6} (.+)$',b.decode(),re.M))
verify('案例：FastAPI + DeepSeek 自建智能体' in header_set(writes[next_ai][1]),'Hermes 目标标题未包含在正式稿')
verify(image.encode() in writes[ops][1],'排障图不在工作稿')
journal_path=journal/'执行记录.jsonl'
verify(not journal_path.exists(),'已存在执行记录，禁止重复应用')

# Recognize link-destination-only changes that Obsidian makes to dated
# workspace snapshots. All prose and non-moving targets must match byte for
# byte after normalizing these known link destinations.
basenames={Path(x).stem for x in moves}
wiki=re.compile(r'\[\[([^\]\n]+)\]\]')
markdown=re.compile(r'\]\(([^()\n]+)\)')
def cleanpath(path):
    return unquote(path.strip().strip('<>')).replace('\\','/')
def matched(link):
    val=cleanpath(link)
    name=Path(val).name
    stem=name[:-3] if name.endswith('.md') else name
    return stem if stem in basenames else None
def normalized(data):
    body=data.decode('utf-8')
    def wk(m):
        lhs,*a=m[1].split('|',1);link,*frag=lhs.split('#',1)
        stem=matched(link)
        if not stem:return m[0]
        alias=a[0] if a else ''
        if alias in (stem,stem+'.md'):alias=''
        return '[['+stem+('#'+frag[0] if frag else '')+('|' + alias if alias else '')+']]'
    def md(m):
        path,*frag=m[1].split('#',1)
        stem=matched(path)
        if not stem:return m[0]
        return ']('+stem+('#'+frag[0] if frag else '')+')'
    return markdown.sub(md,wiki.sub(wk,body))
def already_safe(before,after):
    return before==after or normalized(before)==normalized(after)

initial=native_query()
verify(set(initial['old'])==set(moves) and not initial['new'],'实际 Obsidian 文件与计划不同')
verify(set(tuple(x) for x in initial['formal'])==set(tuple(x) for x in old_index['incoming'] if not x[0].startswith('workspace/')),'正式文件引用较预览变化')
(folder:=journal/'recovery').mkdir(exist_ok=False)
for key,data in {**snapshots,**{k:v[0] for k,v in writes.items()}}.items():
    p=folder/(key+'.snapshot');p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    verify(p.read_bytes()==data,'备份不完整：'+key)
for dest in moves.values(): as_path(dest).parent.mkdir(parents=True,exist_ok=True)
with journal_path.open('x',encoding='utf-8') as log:
    def note(action,**fields):
        log.write(convert({'action':action,**fields})+'\n');log.flush();os.fsync(log.fileno())
    try:
        for name,(before,after) in writes.items():
            write_bytes(as_path(name),before,after)
            note('write',path=name,old=digest(before),new=digest(after))
        await_index(lambda d: not d['formal'] and d['hermes'] and d['image'])
        print('五份成稿和一处 Hermes 引用已写回；正式入链及图片通过 Obsidian 核对。',flush=True)
        for i,(source,dest) in enumerate(moves.items(),1):
            physical=as_path(source)
            verify(physical.is_file() and not as_path(dest).exists(),'移动前路径冲突：'+source)
            verify(already_safe(oldcontents[source],physical.read_bytes()),'检测到旧稿非链接编辑：'+source)
            cli('move','path='+source,'to='+dest)
            verify(not physical.exists() and as_path(dest).is_file(),'无法在预期路径确认移动：'+source)
            note('move',source=source,dest=dest,sha_at_move=digest(as_path(dest).read_bytes()))
            if i%10==0 or i==59:print(f'已用 Obsidian 移动 {i}/59 篇。',flush=True)
    finally:
        # Historical approvals and evidence must remain the same bytes. Do not
        # overwrite any concurrent edit that is not solely link relocation.
        safe_skips=[]
        restored=0
        for name,before in snapshots.items():
            p=as_path(name)
            now=p.read_bytes()
            if now==before: continue
            if not already_safe(before,now):
                safe_skips.append(name);note('history_conflict',path=name);continue
            write_bytes(p,now,before);restored+=1
            note('preserve_history',path=name,sha=digest(before))
        print(f'已保护 {restored} 份受 Obsidian 自动改链影响的历史工作区文件。',flush=True)
    verify(not safe_skips,'下列历史稿检测到非自动链接变化，没有覆盖：'+str(safe_skips))
    final=await_index(lambda d:not d['old'] and set(d['new'])==set(moves.values()) and not d['formal'] and d['hermes'] and d['image'],True)
    active={str(p.relative_to(root)) for p in (root/'homeassistant').rglob('*.md') if p.is_file()}
    verify(active==origins,'整理后正式目录文件数不符')
    verify(digest(as_path(image).read_bytes())==image_hash,'图片变化')
    verify(all(as_path(n).read_bytes()==pair[1] for n,pair in writes.items()),'验收有正式稿字节变化')
    verify(all(as_path(n).read_bytes()==before for n,before in snapshots.items()),'历史工作区原文未保持')
    result={'before_notes':64,'after_notes':len(active),'archived':len(final['new']),'archive':archive,'backup':str(backup),'writes':list(writes),'image':image,'workspace_preserved':len(snapshots),'workspace_restore_count':restored,'archive_bytes_differ_due_to_moves':sum(as_path(moves[n]).read_bytes()!=oldcontents[n] for n in moves)}
    (journal/'验收回执.json').write_text(convert(result)+'\n')
    note('verified',**result)
    print(convert(result),flush=True)

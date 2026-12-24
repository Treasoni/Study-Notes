import test from 'node:test'
import assert from 'node:assert/strict'
import fs from 'node:fs'
import { dirname, join } from 'node:path'
import { tmpdir } from 'node:os'
import { spawnSync } from 'node:child_process'
import { load } from 'js-yaml'
import { openRun, verify } from '../src/migration/run.mjs'
import { digest, identity, stat } from '../src/migration/storage.mjs'

const read = name=>fs.readFileSync(name,'utf8')
const json = name=>JSON.parse(read(name))
function write(name,text) {
  fs.mkdirSync(dirname(name),{recursive:true})
  fs.writeFileSync(name,text)
  return name
}
function sourceLink(target,path) {
  try { fs.symlinkSync(target,path) }
  catch (err) {
    if(process.platform!=='win32'||err.code!=='EPERM') throw err
    fs.symlinkSync(dirname(target),path,'junction')
  }
}
function fixture(t) {
  const root = fs.realpathSync(fs.mkdtempSync(join(tmpdir(),'旧项目 migration ')))
  t.after(()=>fs.rmSync(root,{recursive:true,force:true}))
  const source = join(root,'原件')
  const runs = join(root,'私有记录')
  const put = (path,text)=>write(join(source,path),text)
  function cli(...args) {
    const failure = args[0] instanceof RegExp && args.shift()
    const result = spawnSync(process.execPath,['src/migration/cli.mjs',...args,'--runs-dir',runs],
      {encoding:'utf8',maxBuffer:8*1024*1024})
    if (failure) {
      assert.notEqual(result.status,0,args.join(' '))
      assert.match(result.stderr,failure)
    } else {
      assert.equal(result.status,0,result.stderr)
      return JSON.parse(result.stdout)
    }
  }
  const plan = (...args)=>cli('plan','--source',source,...args)
  const apply = (p,...args)=>cli('apply','--plan',p.plan,'--confirm',p.confirm,...args)
  const undo = p=>{
    const args = ['rollback','--run',p.run]
    const preview = cli(...args)
    return cli(...args,'--confirm',preview.rollbackConfirm)
  }
  return {root,source,runs,put,cli,plan,apply,undo}
}

test('read-only scan, standard layout, attachments, links, YAML, fenced and inline examples, independent undo',t=>{
  const {source,runs,put,cli,plan,apply,undo} = fixture(t)
  const bytes = Buffer.from([0,255,5,9,80,13,10])
  const img = put('图/流程 图.png',bytes)
  const original = [
    '---','tags: [网络] # 保留','status: published','aliases: [协议]','---',
    '# 连接','[心跳](../b.md#ttl "说明") ![](../图/流程%20图.png)',
    '[[b#ttl|跳转]] ![[图/流程 图.png|100]] [[不存在]] [官网](https://example.org/a)',
    '`[[b]]`','```','[[b]]','```',''].join('\n')
  const note = put('a/a.md',original)
  put('b.md','标题下正文 [[协议]]')
  put('abc.md','# 连接\n独立说明')
  put('bad.md','---\na: [1\n---\n正文')
  put('block.md','```js\n不闭合')
  put('.obsidian/plugins/ignore.js','skip')
  put('.env','skip')
  const scan = cli('scan','--source',source)
  assert.equal(fs.existsSync(runs),false)
  assert.equal(scan.type,'vault')
  assert.deepEqual(scan.skipped,['.env','.obsidian'])
  const p = plan()
  assert.deepEqual(p.counts,{note:3,review:2,asset:1,moc:1})
  assert.equal(fs.existsSync(p.target),false)
  const items = json(p.plan).items
  assert.ok(items.find(i=>i.from==='a/a.md').risks.some(r=>r.includes('未定位链接')))
  cli(/审阅码/,'apply','--run',p.run)
  cli(/审阅码/,'apply','--run',p.run,'--confirm','no')
  cli(/只能恢复/,'resume','--run',p.run)
  assert.equal(apply(p,'--batch-size','2').phase,'running')
  assert.equal(cli('status')[0].completed,2)
  cli(/未完成/,'verify','--run',p.run)
  assert.equal(cli('resume','--run',p.run).phase,'verified')
  assert.equal(cli('verify','--run',p.run).verified,7)
  const out = path=>join(p.target,'vault',path)
  const normalized = read(out('01-Knowledge/连接.md'))
  const yaml = load(normalized.split('\n---\n')[0])
  assert.deepEqual(yaml.tags,['网络'])
  assert.equal(yaml.status,'published')
  assert.equal(yaml.source_note_path,'a/a.md')
  assert.ok(yaml.created && yaml.updated && yaml.source_project && yaml.title)
  for (const part of ['# 保留','[[01-Knowledge/b#ttl|跳转]]','[心跳](b.md#ttl "说明")',
    '![[90-Assets/流程 图.png|100]]','![](../90-Assets/'+encodeURIComponent('流程 图.png')+')',
    '[[不存在]]','https://example.org/a','`[[b]]`','```text\n[[b]]\n```']) assert.ok(normalized.includes(part),part)
  assert.match(read(out('01-Knowledge/b.md')),/# b\n\n标题下正文 \[\[01-Knowledge\/连接\]\]/)
  assert.ok(fs.existsSync(out('01-Knowledge/连接 (2).md')))
  assert.ok(read(out('04-MOC/迁移索引.md')).includes('[[01-Knowledge/连接|连接]]'))
  assert.deepEqual(fs.readFileSync(out('90-Assets/流程 图.png')),bytes)
  for (const name of ['bad.md','block.md']) assert.equal(read(join(p.target,'review',name)),read(join(source,name)))
  cli(/回滚码/,'rollback','--run',p.run,'--confirm',p.confirm)
  assert.deepEqual(undo(p).kept,[])
  assert.equal(fs.existsSync(p.target),false)
  assert.equal(cli('rollback','--run',p.run).phase,'rolled-back')
  cli(/只能恢复/,'resume','--run',p.run)
  assert.equal(read(note),original)
  assert.deepEqual(fs.readFileSync(img),bytes)
})

test('legacy output separated from private archive, v1 state and ambiguous todo retained without inventing progress',t=>{
  const {source,put,cli,plan,apply,undo} = fixture(t)
  const state = read('.ai/workflows/learning-note-flow/state-template.md')
    .replace('workflow_version: 2','workflow_version: 1').replaceAll('{project_slug}','mqtt')
    .replaceAll('{run_id}','mqtt').replaceAll('{date}','2025-01-01')
  put('workspace/mqtt/00_intent.md','我的意图')
  put('workspace/mqtt/chapters/01.md','章节')
  put('workspace/mqtt/output/final_note.md','# MQTT 实验\n![](img.png)')
  put('workspace/mqtt/output/learning_review.md','仅验收')
  put('workspace/mqtt/output/img.png',Buffer.from([1,2,3]))
  put('workspace/workflow-runs/mqtt.workflow.md',state)
  put('workspace/other/todo.md','已完成第一步')
  put('workspace/old/todo.md',state.replaceAll('mqtt','old'))
  put('.learnings/LEARNINGS.md','个人经验')
  put('.codex/config.toml','skip')
  put('AGENTS.md','skip')
  put('src/app.js','skip')
  const p = plan()
  assert.equal(p.type,'legacy-project')
  assert.equal(p.counts.note,1)
  const info = json(p.plan)
  assert.ok(info.items.some(i=>i.state?.phase==='P0'))
  assert.ok(info.items.find(i=>i.from==='workspace/other/todo.md').risks.length)
  assert.equal(apply(p).phase,'verified')
  for (const item of info.items.filter(i=>i.kind==='archive'))
    assert.deepEqual(fs.readFileSync(join(p.target,item.to)),fs.readFileSync(join(source,item.from)))
  assert.equal(read(join(p.target,'workspace/workflow-runs/imported-old.workflow.md')),state.replaceAll('mqtt','old'))
  assert.equal(read(join(p.target,'learnings/LEARNINGS.md')),'个人经验')
  assert.match(read(join(p.target,'vault/02-Practice/MQTT 实验.md')),/\.\.\/90-Assets\/img\.png/)
  assert.ok(!fs.existsSync(join(p.target,'.codex')))
  cli('verify','--run',p.run)
  const oldRun = join(p.target,'workspace/workflow-runs/mqtt.workflow.md')
  const resumed = spawnSync(process.execPath,['src/cli.mjs','workflow:state',oldRun,'start','P0'],{encoding:'utf8'})
  assert.equal(resumed.status,0,resumed.stderr)
  assert.match(read(oldRun),/current_status: in_progress/)
  assert.deepEqual(undo(p).kept,['workspace/workflow-runs/mqtt.workflow.md'])
  assert.equal(read(join(source,'workspace/workflow-runs/mqtt.workflow.md')),state)
})

test('preserved tree, approved folder overrides, no nested or existing destination, plan and source drift stop writes',t=>{
  const {root,source,put,cli,plan,apply} = fixture(t)
  const a = put('A/x.md','# 标题\n正文')
  put('B/y.md','[跳转](../A/x.md)')
  sourceLink(a,join(source,'link.md'))
  const mapping = write(join(root,'mapping.json'),JSON.stringify({'A/x.md':'基础/新.md'}))
  const p = plan('--layout','preserve','--map',mapping,'--target',join(root,'待核对'))
  assert.deepEqual(json(p.plan).skipped,['link.md'])
  apply(p)
  assert.ok(read(join(p.target,'vault/B/y.md')).includes(encodeURI('../基础/新.md')))
  cli(/目标必须/,'plan','--source',source,'--target',p.target)
  cli(/嵌套/,'plan','--source',source,'--target',join(source,'out'))
  write(mapping,'{"A/x.md":"../escape.md"}')
  cli(/映射路径/,'plan','--source',source,'--map',mapping)
  const q = plan()
  write(q.plan,read(q.plan).replace('01-Knowledge','../outside'))
  cli(/变更/,'apply','--run',q.run,'--confirm',q.confirm)
  const r = plan()
  write(a,'更新后的原文')
  cli(/来源清单/,'apply','--run',r.run,'--confirm',r.confirm)
  assert.equal(fs.existsSync(r.target),false)
  cli(/来源清单/,'verify','--run',p.run)
  assert.equal(read(a),'更新后的原文')
})

test('interrupted link is reconciled, concurrent run and collision blocked, rollback keeps edited and foreign files',t=>{
  const {root,put,cli,plan,apply,undo} = fixture(t)
  put('a.md','# A\n正文')
  put('b.md','# B\n正文')
  const p = plan()
  const state = join(dirname(p.plan),'state.json')
  const lock = write(join(dirname(p.plan),'lock'),String(process.pid))
  cli(/正在执行/,'apply','--plan',p.plan,'--confirm',p.confirm)
  fs.unlinkSync(lock)
  apply(p,'--batch-size','1')
  const record = json(state)
  const a = join(p.target,'vault/01-Knowledge/A.md')
  const b = join(dirname(a),'B.md')
  const name = 'vault/01-Knowledge/.migrate-pending'
  fs.linkSync(a,join(p.target,name))
  record.pending = {name,id:record.files.pop()}
  write(state,JSON.stringify(record))
  write(b,'人工创建')
  cli(/未覆盖/,'resume','--run',p.run)
  assert.equal(read(b),'人工创建')
  assert.equal(json(state).files.length,1)
  assert.equal(fs.existsSync(join(p.target,name)),false)
  fs.renameSync(b,join(root,'人工备份'))
  cli('resume','--run',p.run)
  const before = cli('rollback','--run',p.run)
  assert.equal(before.remove.length,3)
  write(a,'人工修改')
  cli(/重新预览/,'rollback','--run',p.run,'--confirm',before.rollbackConfirm)
  assert.deepEqual(cli('rollback','--run',p.run).keep,['vault/01-Knowledge/A.md'])
  const foreign = write(join(p.target,'个人笔记.md'),'保留')
  cli(/被修改/,'verify','--run',p.run)
  assert.deepEqual(undo(p).kept,['vault/01-Knowledge/A.md'])
  assert.equal(read(a),'人工修改')
  assert.equal(read(foreign),'保留')
  assert.equal(fs.existsSync(b),false)
})

test('resume and rollback never follow a replaced folder or a source link',t=>{
  const {root,source,put,cli,plan,apply,undo} = fixture(t)
  put('a.md','# A')
  put('b.md','# B')
  const p = plan()
  apply(p,'--batch-size','1')
  const dir = join(p.target,'vault')
  fs.renameSync(dir,join(root,'moved'))
  fs.symlinkSync(source,dir,process.platform==='win32'?'junction':'dir')
  cli(/符号链接/,'resume','--run',p.run)
  assert.equal(undo(p).kept.length,1)
  assert.equal(read(join(source,'a.md')),'# A')
  const q = plan()
  apply(q,'--batch-size','1')
  fs.unlinkSync(join(source,'b.md'))
  sourceLink(join(root,'moved/01-Knowledge/A.md'),join(source,'b.md'))
  cli(/来源清单/,'resume','--run',q.run)
  undo(q)
  assert.equal(fs.existsSync(q.target),false)
})

test('300 source notes resume in controlled batches without duplicating outputs',t=>{
  const {put,plan,cli,apply,undo} = fixture(t)
  for (let n=0;n<300;n++) put(n+'.md','# 模拟笔记 '+n+'\n[[0]]\n')
  const p = plan()
  assert.equal(p.counts.note,300)
  assert.equal(apply(p,'--batch-size','100').completed,100)
  assert.equal(cli('resume','--run',p.run,'--batch-size','100').completed,200)
  const done = cli('resume','--run',p.run)
  assert.equal(done.phase,'verified')
  assert.equal(done.batches,3)
  assert.equal(fs.readdirSync(join(p.target,'vault/01-Knowledge')).length,300)
  assert.deepEqual(undo(p).kept,[])
})

test('pre-named workflow todo becomes recoverable v1, with prior markers but no fabricated approvals',t=>{
  const {put,plan,apply} = fixture(t)
  const legacy = [
    '---','workflow: learning-note-flow','topic: MQTT','project_slug: old',
    'current_phase: P1','current_status: in_progress','mode: outline','---','',
    '> 当前阶段：阶段 1','> [P0] ✅ 已完成','> [P1] 🔲 进行中',
    ...Array.from({length:6},(_,i)=>'> [P'+(i+2)+'] ⬜ 未开始'),''].join('\n')
  const old = put('workspace/old/todo.md',legacy)
  put('workspace/broken/todo.md',legacy.replace('slug: old','slug: broken').replace('phase: P1','phase: P5'))
  const p = plan()
  assert.equal(p.type,'legacy-project')
  assert.equal(p.counts.workflow,1)
  apply(p)
  const named = join(p.target,'workspace/workflow-runs/imported-old.workflow.md')
  const meta = load(read(named).split('\n---\n')[0])
  assert.equal(meta.workflow_id,'learning-note-flow')
  assert.equal(meta.workflow_version,1)
  assert.equal(meta.current_phase,'P1')
  assert.equal(meta.confirmed_phases,'')
  const advance = action=>spawnSync(process.execPath,['src/cli.mjs','workflow:state',named,action,'P1','复核通过'],{encoding:'utf8'})
  assert.notEqual(advance('complete').status,0)
  assert.equal(advance('confirm').status,0)
  assert.equal(advance('complete').status,0)
  assert.match(read(named),/current_phase: P2/)
  assert.equal(read(old),legacy)
  assert.equal(read(join(p.target,'workspace/old/todo.md')),legacy)
  assert.equal(fs.existsSync(join(p.target,'workspace/workflow-runs/imported-broken.workflow.md')),false)
})

test('empty or flow YAML, duplicate attachment names and missing links remain reviewable',t=>{
  const {put,plan,apply,undo} = fixture(t)
  put('a.md','---\n---\n[[图.png]] ![](甲/图.png) ![](乙/图.png) [[遗漏]]')
  put('b.md','---\n{title: 规范, status: done}\n---\n正文')
  put('甲/图.png','first')
  put('乙/图.png','second')
  const p = plan()
  assert.equal(p.counts.note,2)
  assert.equal(apply(p).phase,'verified')
  const items = json(p.plan).items
  const a = items.find(i=>i.from==='a.md')
  assert.ok(a.risks.includes('链接有歧义 图.png'))
  assert.ok(a.risks.includes('未定位链接 遗漏'))
  const text = read(join(p.target,a.to))
  assert.ok(text.includes('[[图.png]]'))
  assert.ok(text.includes(encodeURIComponent('图')+'%20%282%29.png'))
  const b = read(join(p.target,'vault/01-Knowledge/规范.md'))
  assert.equal(load(b.split('\n---\n')[0]).status,'done')
  assert.deepEqual(undo(p).kept,[])
})

test('legacy private material never enters vault, only deliverables and their resolved attachments',t=>{
  const {put,source,cli,plan,apply} = fixture(t)
  put('AGENTS.md','工具')
  put('workspace/mqtt/output/final_note.md',[
    '# 已确认笔记','![](../chapters/图%20片.png)','![[manual.pdf#page=2]]',
    '`![[private.png]]`','注释 <!-- ![[private.png]] --> 文字','<!--','![[private.png]]','-->','```txt','![[secret.jpg]]','```','[[未确认]]'].join('\n'))
  put('workspace/mqtt/chapters/图 片.png','image')
  put('workspace/mqtt/output/manual.pdf','pdf')
  for (const f of ['research/raw.txt','import/inventory.csv','chapters/private.png','chapters/secret.jpg',
    'output/merge-tmp/merge_draft.md','output/未确认.md','output/learning_review.md','output/draft.md'])
    put('workspace/mqtt/'+f,'未确认')
  put('workspace/unrelated/chapters/manual.pdf','other project')
  const scan = cli('scan','--source',source)
  assert.equal(scan.counts.note,1)
  assert.equal(scan.counts.asset,2)
  const p = plan()
  apply(p)
  const items = json(p.plan).items
  assert.deepEqual(items.filter(i=>i.to.startsWith('vault/') && i.from).map(i=>i.from).sort(),
    ['workspace/mqtt/chapters/图 片.png','workspace/mqtt/output/final_note.md','workspace/mqtt/output/manual.pdf'])
  assert.equal(read(join(p.target,'vault/90-Assets/manual.pdf')),'pdf')
  assert.match(read(join(p.target,'vault/01-Knowledge/已确认笔记.md')),/90-Assets\/manual.pdf#page=2/)
  for (const f of scan.files) assert.deepEqual(fs.readFileSync(join(p.target,f.from)),fs.readFileSync(join(source,f.from)))
  const custom = plan('--include-note','workspace/mqtt/output/未确认.md')
  assert.equal(custom.counts.note,2)
})

test('legacy project markers without workspace do not expose tool docs as notes',t=>{
  const {put,source,cli} = fixture(t)
  put('AGENTS.md','主入口')
  put('.agent-sync/sync_agents.py','旧工具')
  put('README.md','文档')
  const scan = cli('scan','--source',source)
  assert.equal(scan.type,'legacy-project')
  assert.deepEqual(scan.files,[])
})

test('legacy projects resolve identical short names independently and keep rejected drafts private',t=>{
  const {put,plan,apply} = fixture(t)
  for (const id of ['甲','乙']) {
    put('workspace/'+id+'/output/final_note.md','# '+id+'\n![[图.png]]')
    put('workspace/'+id+'/images/图.png',id)
  }
  put('workspace/丙/output/final_note.md','# 错误稿\n![[仅草稿.pdf]]\n```js\n未闭合')
  put('workspace/丙/output/仅草稿.pdf','不应进入笔记库')
  const p=plan()
  assert.equal(p.counts.asset,2)
  assert.equal(p.counts.review,1)
  apply(p)
  const items=json(p.plan).items
  for (const id of ['甲','乙']) {
    const media=items.find(i=>i.kind==='asset' && i.from==='workspace/'+id+'/images/图.png')
    assert.ok(read(join(p.target,'vault/01-Knowledge/'+id+'.md')).includes('![['+media.to.slice(6)+']]'))
    assert.equal(read(join(p.target,media.to)),id)
  }
  assert.equal(read(join(p.target,'workspace/丙/output/仅草稿.pdf')),'不应进入笔记库')
})

test('incomplete projects with only intermediate artifacts never default to a vault',t=>{
  const {put,source,cli,plan,apply}=fixture(t)
  put('workspace/未完成/research/网页.md','内部素材')
  put('workspace/未完成/output/审阅草稿.md','等待确认')
  const scan=cli('scan','--source',source)
  assert.equal(scan.type,'legacy-project')
  assert.ok(scan.files.every(f=>f.kind==='archive'))
  const p=plan()
  apply(p)
  assert.equal(fs.existsSync(join(p.target,'vault')),false)
  assert.equal(read(join(p.target,'workspace/未完成/research/网页.md')),'内部素材')
})

test('legacy migration promotes visible reference images only and preserves hidden originals',t=>{
  const {put,plan,apply,cli}=fixture(t)
  const dir='workspace/课/output/'
  put(dir+'final_note.md',['# 图示','![流程图] ![封面][] ![图][图 二]','',
    '[流程图]: public.png','[封面]: <cover.png> "标题"','[图  二]:','  second.png',
    '[未用]: secret.png','','%% ![[secret.png]] %%','%%','![未用]','%%',
    '`![未用]`','<!-- ![](secret.png) -->','![](normal.png)'].join('\r\n'))
  for (const name of ['public','cover','second','secret','normal']) put(dir+name+'.png',name)
  const p=plan()
  assert.equal(p.counts.asset,4)
  assert.equal(apply(p).phase,'verified')
  assert.equal(cli('verify','--run',p.run).verified,p.total)
  const dest=join(p.target,'vault')
  assert.deepEqual(fs.readdirSync(join(dest,'90-Assets')).sort(),['cover.png','normal.png','public.png','second.png'])
  assert.equal(read(join(p.target,dir,'secret.png')),'secret')
  const note=read(join(dest,'01-Knowledge/图示.md'))
  assert.ok(note.includes('[流程图]: ../90-Assets/public.png'))
  assert.ok(note.includes('%% ![[secret.png]] %%'))
})

test('migration stops before writing for conflicting parent spelling on any platform',t=>{
  const {root,runs,put,cli,source}=fixture(t)
  put('one.md','# A')
  put('two.md','# B')
  for (const [a,b] of [['Topics','topics'],['Café','Cafe\u0301']]) {
    const map=write(join(root,'map.json'),JSON.stringify({'one.md':a+'/one/A.md','two.md':b+'/two/B.md'}))
    cli(/父目录/,'plan','--source',source,'--map',map)
    assert.equal(fs.existsSync(runs),false)
  }
})

test('partial project markers and personal data roots never promote work in progress',t=>{
  const {put,source,cli,plan,apply}=fixture(t)
  const scan=()=>cli('scan','--source',source)
  const folder='workspace/mqtt/'
  const partial=put('learnings/ERRORS.md','私人复盘')
  assert.equal(scan().type,'legacy-project')
  cli(/工作区/,'scan','--source',dirname(partial))
  fs.unlinkSync(partial)
  fs.rmdirSync(dirname(partial))
  put(folder+'普通笔记.md','# 课程')
  assert.equal(scan().type,'vault')
  for (const name of ['01_explore_result.md','writing_sample.md','overlap_intent.md',
    '03_batch_update_log.md','batch_plan.json','delivery_plan.json','publication-'+'f'.repeat(64)+'.json']) {
    const path=put(folder+name,'临时审阅资料')
    assert.equal(scan().type,'legacy-project',name)
    fs.unlinkSync(path)
  }
  put('learnings/ERRORS.md','# 个人复盘')
  put('preferences/writing.json','{}')
  assert.equal(scan().type,'legacy-project')
  put(folder+'01_explore_result.md','# 探索结果')
  put(folder+'writing_sample.md','# 待确认')
  put(folder+'output/moc_draft.md','# 目录草稿')
  put(folder+'output/moc-publication.json','{}')
  put(folder+'consolidation/exclusions.json','{}')
  const p=plan()
  assert.equal(p.type,'legacy-project')
  assert.equal(apply(p).phase,'verified')
  assert.equal(fs.existsSync(join(p.target,'vault')),false)
  assert.equal(read(join(p.target,'learnings/ERRORS.md')),'# 个人复盘')
  assert.equal(read(join(p.target,folder,'writing_sample.md')),'# 待确认')
  assert.equal(read(join(source,'preferences/writing.json')),'{}')
  assert.ok(json(p.plan).skipped.includes('preferences'))
  cli(/工作区/,'scan','--source',join(source,'workspace'))
  cli(/工作区/,'scan','--source',join(source,folder))
  assert.equal(cli('scan','--source',source,'--type','vault').type,'vault')
})

test('migration resolves nested and multiline image destinations while keeping code and private originals',t=>{
  const {put,plan,apply,cli,undo}=fixture(t)
  const dir='workspace/课/output/'
  const literal='代码 `示例\r\n![](private.png) ![[private.png]]\r\n`'
  const note=['# 示例','![图片 [示例]](public.png)',literal,'',
    '[![下载](badge.png)](https://example.org)','> ![图](','>   public.png','> )',
    '','例子 | 图','--- | ---','`![](private.png)` | ![[badge.png\\|100]]'].join('\r\n')
  const original=put(dir+'final_note.md',note)
  for (const name of ['public','private','badge']) put(dir+name+'.png',name)
  const p=plan()
  assert.equal(p.counts.asset,2)
  assert.equal(apply(p,'--batch-size','1').phase,'running')
  assert.equal(cli('resume','--run',p.run).phase,'verified')
  assert.equal(cli('verify','--run',p.run).verified,p.total)
  const target=join(p.target,'vault')
  assert.deepEqual(fs.readdirSync(join(target,'90-Assets')).sort(),['badge.png','public.png'])
  const body=read(join(target,'01-Knowledge/示例.md'))
  assert.ok(body.includes('![图片 [示例]](../90-Assets/public.png)'))
  assert.ok(body.includes('[![下载](../90-Assets/badge.png)](https://example.org)'))
  assert.ok(body.includes('>   ../90-Assets/public.png'))
  assert.ok(body.includes('![[90-Assets/badge.png\\|100]]'))
  assert.ok(body.includes(literal))
  assert.equal(read(join(p.target,dir,'private.png')),'private')
  assert.deepEqual(undo(p).kept,[])
  assert.equal(read(original),note)
})

test('verification rejects missing and extra attachments even with matching file checksums',async t=>{
  const {put,plan,apply}=fixture(t)
  const dir='workspace/课/output/'
  put(dir+'final_note.md','# 课堂\n![图 [示例]](public.png)\n\n`示例\n![](secret.png)\n`')
  put(dir+'public.png','公开图')
  put(dir+'secret.png','仅示例')
  const p=plan()
  apply(p)
  // Recreate a stale planner's omissions in memory without changing the
  // approved run, the private originals or their stored hashes.
  const missing=openRun(dirname(p.plan))
  const index=missing.plan.items.findIndex(i=>i.kind==='asset')
  assert.ok(index>=0)
  missing.plan.items.splice(index,1)
  missing.state.files.splice(index,1)
  await assert.rejects(verify(missing),/未交付成稿引用的附件/)
  const extra=openRun(dirname(p.plan))
  const to='vault/90-Assets/secret.png'
  const path=write(join(p.target,to),'仅示例')
  extra.plan.items.push({kind:'asset',from:dir+'secret.png',to,outputHash:digest(path)})
  extra.state.files.push(identity(stat(path)))
  await assert.rejects(verify(extra),/旧项目附件未被成稿实际引用/)
})

import test from 'node:test'
import assert from 'node:assert/strict'
import fs from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname,join } from 'node:path'
import { apply,recover } from '../src/knowledge/archive.mjs'
import { linkPlan } from '../src/knowledge/links.mjs'
import { json,sha } from '../src/migration/storage.mjs'

function sample(t) {
  const root=fs.realpathSync(fs.mkdtempSync(join(tmpdir(),'organize notes ')))
  t.after(()=>fs.rmSync(root,{recursive:true,force:true}))
  const vault=join(root,'vault')
  const write=(name,body)=>{
    const file=join(vault,name)
    fs.mkdirSync(dirname(file),{recursive:true})
    fs.writeFileSync(file,body)
    return file
  }
  const target='组/主笔记.md', old='组/补记.md'
  const drafts=new Map([[target,'# 章节\n\n## 新标题\n\n经验。 ^new']])
  const routes=new Map([[target,{target,section:'',anchors:{原题:'新标题'}}],
    [old,{target,section:'章节',anchors:{'^id':'^new'}}]])
  write(target,'# 原题\n\n步骤')
  write(old,'经验。 ^id')
  const plan=()=>linkPlan(vault,routes,drafts)
  return {root,vault,write,plan,target,old,drafts}
}

test('rewrite only affected destinations including aliases, tables, definitions and blocks',t=>{
  const {write,plan}=sample(t)
  const untouched='~~~md\n[[补记]]\n~~~\n\n%% [[补记]] %%\n\n[[其他]]\n\n[网页](https://example.org/补记.md)'
  write('目录.md','| 项目 |\n| --- |\n| [[补记]] |\n\n[[主笔记#原题|旧入口]] ![[补记#^id]]\n\n'+
    '[示例][1]\n\n[1]: <组/补记.md> "说明"\n\n'+untouched)
  write('无关.md','[[其他]]\n\n[原链接](不在库里.md)')
  const {changes,changedLinks}=plan()
  assert.equal(changedLinks.length,4)
  assert.equal(changes.filter(c=>c.kind==='links').length,1)
  const body=changes.find(c=>c.kind==='links').body
  assert.ok(body.includes('[[组/主笔记#章节\\|补记]]'))
  assert.ok(body.includes('[[组/主笔记#新标题|旧入口]] ![[组/主笔记#^new]]'))
  assert.ok(body.includes('[1]: <'+encodeURIComponent('组')+'/'+encodeURIComponent('主笔记')+'.md#'+encodeURIComponent('章节')+'> "说明"'))
  assert.ok(body.endsWith(untouched))
})

test('unknown, duplicated or code-only anchors and ambiguous basenames stop preview',t=>{
  const {write,plan,drafts,target}=sample(t)
  write('其他.md','[[补记#内容]]')
  assert.throws(plan,/标题或块/)
  drafts.set(target,drafts.get(target)+'\n\n~~~\n## 内容\n~~~')
  assert.throws(plan,/标题或块/)
  drafts.set(target,drafts.get(target)+'\n\n## 内容\n\n## 内容')
  assert.throws(plan,/标题或块/)
  write('其他.md','[[补记]]')
  write('别处/补记.md','同名但无关')
  assert.throws(plan,/多个候选/)
  write('其他.md','[[组/补记]]')
  assert.equal(plan().changedLinks.length,1)
  write('画板.canvas','{"nodes":[{"file":"组/补记.md"}]}')
  assert.throws(plan,/非 Markdown/)
})

test('merged note must keep the original attachment and cannot embed itself',t=>{
  const {write,plan,drafts,old,target}=sample(t)
  write(old,'![[图.png]]')
  write('组/图.png','image')
  assert.throws(plan,/遗漏原件附件/)
  const draft=drafts.get(target)+'\n\n![[图.png]]'
  drafts.set(target,draft)
  assert.equal(plan().dependencies.length,1)
  drafts.set(target,draft+'\n\n![[补记]]')
  assert.throws(plan,/嵌入自身/)
  drafts.set(target,draft+'\n\n![[丢失.png]]')
  assert.throws(plan,/目标缺失/)
})

test('interrupted write can be restored from the pre-write receipt and verified backups',t=>{
  const {vault,root,write,plan,target,old}=sample(t)
  const neighbour=write('目录.md','[[补记]]')
  const {changes,changedLinks,dependencies}=plan()
  const archive=join(root,'archive')
  const ctx={vault,scope:join(vault,'组'),state:'fixture'}
  const run={...ctx,changes:changes.map(({body,...c})=>({...c,mode:0o600})),changedLinks,dependencies}
  const data=new Map(changes.map(c=>[c.name,c.body]))
  assert.throws(()=>apply(archive,run,data,sha(json(run)),()=>{throw Error('中断')}),/restore/)
  assert.equal(fs.readFileSync(join(vault,old),'utf8'),'经验。 ^id')
  assert.throws(()=>recover(archive,ctx,'verify'),/未完成/)
  const preview=recover(archive,ctx,'restore')
  assert.equal(preview.restore.length,2)
  const backup=join(archive,'originals',target)
  const bytes=fs.readFileSync(backup)
  fs.writeFileSync(backup,'损坏的备份')
  assert.throws(()=>recover(archive,ctx,'restore',preview.confirm),/备份校验失败/)
  fs.writeFileSync(backup,bytes)
  assert.equal(recover(archive,ctx,'restore',preview.confirm).status,'restored')
  assert.equal(fs.readFileSync(neighbour,'utf8'),'[[补记]]')
  assert.deepEqual(fs.readFileSync(join(vault,target)),bytes)
})

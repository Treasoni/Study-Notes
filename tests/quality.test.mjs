import test from 'node:test'
import assert from 'node:assert/strict'
import { mkdirSync, readdirSync, mkdtempSync, writeFileSync, readFileSync, rmSync, existsSync } from 'node:fs'
import { spawnSync } from 'node:child_process'
import { join } from 'node:path'
import { tmpdir } from 'node:os'
import { preview as render } from '../src/quality/preview.mjs'
import { validate } from '../src/quality/markdown.mjs'

test('valid Obsidian Markdown respects escaped pipes, inline code and diagrams',async()=>{
  const text = ['---','title: 测试','---','# 标题','> [!note] 提醒','> **内容**','','A | B','---|---','1 | [[笔记\\|标题]]',
    '', '正文 `[[` [^a] 和 $x$','[^a]: 文献','','$$','x+1','$$','```mermaid','graph TD','A-->B','```','```text','[[ [[ $','```'].join('\n')
  assert.deepEqual(await validate(text),[])
  assert.deepEqual(await validate('A | B\n---|---\n1 | [[README\\|说明]]\n\n[列表 [x]](example.md)', '.'),[])
})

test('diagnostics point to malformed constructs and separate warnings from errors',async()=>{
  const text=['---','tags: [','---','# A','### B','[!tip] wrong','[[a','[^abc]','$$','',
    'a|b','---|---','1|2|3','','```mermaid','not a diagram','```','```js','42'].join('\n')
  const issues = await validate(text)
  for (const rule of ['yaml','heading','callout','wikilink','footnote','math','table','mermaid','fence'])
    assert.ok(issues.some(f=>f.rule===rule && f.line && f.fix),rule)
  assert.equal(issues.find(f=>f.rule==='heading').level,'warning')
  assert.equal(issues.find(f=>f.rule==='table').line,13)
  assert.equal((await validate('[[missing]]','/nonexistent'))[0].level,'warning')
})

test('publication is preview-only until confirmed and refuses changed drafts or originals',t=>{
  const root = mkdtempSync(join(tmpdir(),'drafts '))
  t.after(()=>rmSync(root,{recursive:true,force:true}))
  const draft = join(root,'draft.md'), target = join(root,'target.md')
  const run = (...args) => spawnSync('node',['src/publishing/publish.mjs',draft,'--to',target,...args],{encoding:'utf8'})
  writeFileSync(draft,'```js\n')
  assert.notEqual(run().status,0)
  writeFileSync(draft,'# one')
  const report = spawnSync('node',['src/quality/check.mjs',draft,'--json','--preview-vault',join(root,'missing')],{encoding:'utf8'})
  assert.match(JSON.parse(report.stdout).rendering,/未完成真实渲染验证/)
  const token = () => run().stdout.match(/--confirm (\w+)/)[1]
  const approval = token()
  assert.ok(!existsSync(target))
  writeFileSync(draft,'# two')
  assert.notEqual(run('--confirm',approval).status,0)
  assert.equal(run('--confirm',token()).status,0)
  assert.equal(readFileSync(target,'utf8'),'# two')
  writeFileSync(draft,'# three')
  assert.match(run().stdout,/-# two[\s\S]*\+# three/)
  const old = token()
  assert.notEqual(run('--confirm',old).status,0)
  const replace = run().stdout.match(/--replace (\w+)/)[1]
  const baseline=join(root,'original.md')
  writeFileSync(baseline,'# two')
  writeFileSync(target,'private change')
  assert.match(run('--baseline',baseline).stderr,/重新融合/)
  assert.notEqual(run('--confirm',old,'--replace',replace).status,0)
  assert.equal(readFileSync(target,'utf8'),'private change')
  assert.equal(run('--confirm',token(),'--replace',run().stdout.match(/--replace (\w+)/)[1]).status,0)
  assert.equal(readFileSync(target,'utf8'),'# three')
  const backups=join(root,'.study-backups')
  assert.equal(readFileSync(join(backups,readdirSync(backups)[0]),'utf8'),'private change')
})

test('preview with a simulated CLI cleans the scratch file even when opening fails',async t=>{
  const root = mkdtempSync(join(tmpdir(),'test vault '))
  t.after(()=>rmSync(root,{recursive:true,force:true}))
  const vault = join(root,'scratch')
  mkdirSync(join(vault,'.obsidian'),{recursive:true})
  const draft=join(root,'draft.md')
  const shot=join(root,'view.png')
  writeFileSync(draft,'# Demo')
  let fail=true
  const invoke=()=>render('# Demo',vault,shot,(selected,command,param)=>{
    assert.equal(selected,'vault=scratch')
    if(command==='vault') return vault
    if(command==='open' && fail) throw Error('打开失败')
    if(command==='file') return 'path '+readdirSync(vault).find(f=>f.startsWith('study-preview-'))
    if(command==='dev:dom') return '1'
    if(command==='dev:screenshot') writeFileSync(param.slice(5),Buffer.from('89504e470d0a1a0a','hex'))
    return ''
  })
  assert.match(await invoke(),/未完成真实渲染验证/)
  assert.deepEqual(readdirSync(vault),['.obsidian'])
  fail=false
  assert.match(await invoke(),/已打开阅读视图/)
  assert.deepEqual(readdirSync(vault),['.obsidian'])
  assert.ok(existsSync(shot))
})

test('a user edit during simulated preview survives temporary-file cleanup',async t=>{
  const vault=mkdtempSync(join(tmpdir(),'独立测试库 '))
  t.after(()=>rmSync(vault,{recursive:true,force:true}))
  mkdirSync(join(vault,'.obsidian'))
  let note
  const report=await render('# 样本',vault,join(vault,'shot.png'),(_,command,param)=>{
    if(command==='vault') return vault
    if(command==='open'){
      note=join(vault,param.slice(5))
      writeFileSync(note,'手动修改')
      throw Error('中断')
    }
    throw Error('意外的命令')
  })
  assert.match(report,/未完成真实渲染验证/)
  assert.equal(readFileSync(note,'utf8'),'手动修改')
})

test('cross-directory publication plans local files and never silently publishes another note',t=>{
  const root=mkdtempSync(join(tmpdir(),'发布 test '))
  t.after(()=>rmSync(root,{recursive:true,force:true}))
  const src=join(root,'draft'), out=join(root,'vault')
  mkdirSync(src);mkdirSync(out)
  const draft=join(src,'a.md'), target=join(out,'正式.md')
  const pic=join(src,'图 1.png')
  writeFileSync(pic,Buffer.from([0,11,255]))
  writeFileSync(join(src,'手册.pdf'),'pdf')
  writeFileSync(join(src,'other.md'),'私人稿件')
  const content=['# 测试','![图](图%201.png "说明")','![[手册.pdf#page=2|文档]]',
    '[实验](other.md#实验)','[[other#实验|跳转]]','[外链](https://example.org)','`![](不存在.png)`',
    '```md','![[仅示例.png]]','```'].join('\n')
  writeFileSync(draft,content)
  const pub=(...args)=>spawnSync(process.execPath,['src/publishing/publish.mjs',draft,'--to',target,...args],{encoding:'utf8'})
  const code=res=>{assert.equal(res.status,0,res.stderr);return res.stdout.match(/--confirm (\w+)/)[1]}
  assert.notEqual(pub().status,0)
  assert.deepEqual(readdirSync(out),[])
  writeFileSync(join(out,'other.md'),'# 实验\n已发布的内容')
  assert.match(pub().stderr,/同名笔记内容不同/)
  assert.match(pub('--allow-missing').stderr,/同名笔记内容不同/)
  const accepted=(...args)=>pub('--use-target','other','--use-target','other.md',...args)
  const preview=accepted()
  const initial=code(preview)
  writeFileSync(join(src,'other.md'),'其他新内容')
  assert.notEqual(accepted('--confirm',initial).status,0)
  writeFileSync(join(src,'other.md'),'私人稿件')
  assert.ok(preview.stdout.includes('手册.pdf'))
  assert.deepEqual(readdirSync(out),['other.md'])
  writeFileSync(pic,'changed')
  assert.notEqual(accepted('--confirm',initial).status,0)
  assert.deepEqual(readdirSync(out),['other.md'])
  const stable=code(accepted())
  const done=accepted('--confirm',stable)
  assert.equal(done.status,0,done.stderr)
  const note=readFileSync(target,'utf8')
  for (const part of ['assets/'+encodeURIComponent('图 1.png')+' "说明"','![[assets/手册.pdf#page=2|文档]]',
    '[[other#实验|跳转]]','[实验](other.md#实验)','[外链](https://example.org)','`![](不存在.png)`','![[仅示例.png]]'])
    assert.ok(note.includes(part),part)
  assert.equal(readFileSync(join(out,'assets/图 1.png'),'utf8'),'changed')
  assert.equal(readFileSync(join(out,'assets/手册.pdf'),'utf8'),'pdf')
  assert.equal(readFileSync(join(out,'other.md'),'utf8'),'# 实验\n已发布的内容')
  assert.equal(readFileSync(draft,'utf8'),content)
})

test('missing images block checking and publication; collisions and stale previews never overwrite attachments',t=>{
  const root=mkdtempSync(join(tmpdir(),'publish '))
  t.after(()=>rmSync(root,{recursive:true,force:true}))
  const out=join(root,'out'),draft=join(root,'draft.md'),target=join(out,'note.md')
  mkdirSync(join(out,'assets'),{recursive:true})
  const img=join(out,'assets/same.png')
  writeFileSync(img,'private')
  writeFileSync(draft,'# 图\n![](same.png)')
  const pub=(...args)=>spawnSync(process.execPath,['src/publishing/publish.mjs',draft,'--to',target,...args],{encoding:'utf8'})
  assert.notEqual(pub().status,0)
  const check=spawnSync(process.execPath,['src/quality/check.mjs',draft,'--json'],{encoding:'utf8'})
  assert.equal(check.status,1)
  assert.equal(JSON.parse(check.stdout).findings[0].line,2)
  writeFileSync(join(root,'same.png'),'source')
  const preview=pub()
  assert.equal(preview.status,0,preview.stderr)
  const token=preview.stdout.match(/--confirm (\w+)/)[1]
  assert.equal(pub('--confirm',token).status,0)
  assert.equal(readFileSync(img,'utf8'),'private')
  const name=readFileSync(target,'utf8').match(/\((assets\/[^)]+)\)/)[1]
  assert.equal(readFileSync(join(out,name),'utf8'),'source')
})

test('an interrupted publication only cleans up its own newly created attachments',t=>{
  const root=mkdtempSync(join(tmpdir(),'中断发布 '))
  t.after(()=>rmSync(root,{recursive:true,force:true}))
  const src=join(root,'drafts'), vault=join(root,'vault'), out=join(vault,'分类')
  mkdirSync(src)
  mkdirSync(join(out,'assets'),{recursive:true})
  const draft=join(src,'a.md'),target=join(out,'article.md')
  writeFileSync(join(root,'one.png'),'image')
  writeFileSync(join(root,'two.pdf'),'pdf')
  writeFileSync(join(out,'assets/two.pdf'),'pdf')
  writeFileSync(target,'原有内容')
  writeFileSync(draft,'# 测试\n![](../one.png)\n![[../two.pdf]]\n![[../one.png|图]]\n<!-- ![](private.png) -->')
  const args=[draft,'--to',target,'--source-root',root,'--vault',vault]
  const preview=spawnSync(process.execPath,['src/publishing/publish.mjs',...args],{encoding:'utf8'})
  assert.equal(preview.status,0,preview.stderr)
  assert.match(preview.stdout.replaceAll('\\','/'),/分类\/assets\/one\.png/)
  assert.match(preview.stdout,/复用附件/)
  args.push('--confirm',preview.stdout.match(/--confirm (\w+)/)[1],'--replace',preview.stdout.match(/--replace (\w+)/)[1])
  const injection = "import fs from 'node:fs';fs.renameSync=()=>{throw Error('模拟写入失败')}"
  const fail=spawnSync(process.execPath,['--import','data:text/javascript,'+encodeURIComponent(injection),
    'src/publishing/publish.mjs',...args],{encoding:'utf8'})
  assert.equal(fail.status,1)
  assert.match(fail.stderr,/模拟写入失败/)
  assert.equal(readFileSync(target,'utf8'),'原有内容')
  assert.deepEqual(readdirSync(out).sort(),['article.md','assets'])
  assert.deepEqual(readdirSync(join(out,'assets')),['two.pdf'])
  assert.equal(readFileSync(join(out,'assets/two.pdf'),'utf8'),'pdf')
})

test('unresolved links require a separate preview and a new dependency invalidates consent',t=>{
  const root=mkdtempSync(join(tmpdir(),'引用复核 '))
  t.after(()=>rmSync(root,{recursive:true,force:true}))
  const out=join(root,'vault'),draft=join(root,'draft.md'),target=join(out,'正式.md')
  mkdirSync(out)
  writeFileSync(draft,'# 正文\n[[相关笔记|阅读]]')
  const pub=(...args)=>spawnSync(process.execPath,['src/publishing/publish.mjs',draft,'--to',target,...args],{encoding:'utf8'})
  assert.notEqual(pub().status,0)
  const preview=pub('--allow-missing')
  assert.equal(preview.status,0,preview.stderr)
  assert.match(preview.stderr,/L2 未找到本地引用 相关笔记/)
  const code=preview.stdout.match(/--confirm (\w+)/)[1]
  assert.notEqual(pub('--confirm',code).status,0)
  writeFileSync(join(out,'相关笔记.md'),'新增')
  assert.notEqual(pub('--allow-missing','--confirm',code).status,0)
  assert.equal(existsSync(target),false)
  const fresh=pub().stdout.match(/--confirm (\w+)/)[1]
  assert.equal(pub('--confirm',fresh).status,0)
})

test('shortcut references are checked and published without hidden or unused dependencies',t=>{
  const root=mkdtempSync(join(tmpdir(),'reference '))
  t.after(()=>rmSync(root,{recursive:true,force:true}))
  const draft=join(root,'a.md'), out=join(root,'out'), target=join(out,'n.md')
  mkdirSync(out)
  writeFileSync(draft,['# 文档','![流程图]','','[流程图]: visible.png','[流程图]: hidden.png',
    '[隐藏]: hidden.png','','%% ![[hidden.png]] %%','%%','![隐藏] [^hidden]','%%','![](visible.png)',
    '段落内的示例','[另一张]: hidden.png','','[另一张]: visible.png','','![另一张]'].join('\n'))
  writeFileSync(join(root,'hidden.png'),'private')
  const check=()=>spawnSync(process.execPath,['src/quality/check.mjs',draft,'--json'],{encoding:'utf8'})
  const report=JSON.parse(check().stdout)
  assert.equal(report.errors,3)
  assert.deepEqual(report.findings.filter(i=>i.level==='error').map(i=>i.line),[4,12,16])
  const pub=(...args)=>spawnSync(process.execPath,['src/publishing/publish.mjs',draft,'--to',target,...args],{encoding:'utf8'})
  assert.match(pub().stderr,/visible.png/)
  writeFileSync(join(root,'visible.png'),'image')
  assert.equal(check().status,0)
  const preview=pub()
  assert.equal(preview.status,0,preview.stderr)
  assert.equal(pub('--confirm',preview.stdout.match(/--confirm (\w+)/)[1]).status,0)
  assert.deepEqual(readdirSync(join(out,'assets')),['visible.png'])
  assert.ok(readFileSync(target,'utf8').includes('[流程图]: assets/visible.png\n[流程图]: hidden.png'))
})

test('image labels with brackets, linked badges and multiline code use rendered dependencies only',t=>{
  const root=mkdtempSync(join(tmpdir(),'inline syntax '))
  t.after(()=>rmSync(root,{recursive:true,force:true}))
  const draft=join(root,'draft.md'), vault=join(root,'vault'), target=join(vault,'article.md')
  mkdirSync(vault)
  const literal='代码 ``示例\n%% ![](private.png) ![[private.png]]\n``'
  const body=['# 主题','![图 [序列]](public.png)','[![下载](badge.png)](https://example.org)',
    '![图\\]](badge.png)',literal,'','[![状态][图]][链接]','','[图]: badge.png','[链接]: https://example.org'].join('\n')
  writeFileSync(draft,body)
  writeFileSync(join(root,'private.png'),'private')
  writeFileSync(join(root,'badge.png'),'badge')
  const check=()=>spawnSync(process.execPath,['src/quality/check.mjs',draft,'--json'],{encoding:'utf8'})
  const publish=(...args)=>spawnSync(process.execPath,['src/publishing/publish.mjs',draft,'--to',target,...args],{encoding:'utf8'})
  const report=JSON.parse(check().stdout)
  assert.equal(report.errors,1)
  assert.ok(report.findings.some(f=>f.line===2 && f.reason.includes('public.png')))
  assert.match(publish().stderr,/public.png/)
  writeFileSync(join(root,'public.png'),'public')
  assert.equal(check().status,0)
  const result=publish()
  assert.equal(result.status,0,result.stderr)
  assert.equal(publish('--confirm',result.stdout.match(/--confirm (\w+)/)[1]).status,0)
  assert.deepEqual(readdirSync(join(vault,'assets')).sort(),['badge.png','public.png'])
  const output=readFileSync(target,'utf8')
  assert.ok(output.includes('![图 [序列]](assets/public.png)'))
  assert.ok(output.includes('[![下载](assets/badge.png)](https://example.org)'))
  assert.ok(output.includes('[图]: assets/badge.png'))
  assert.ok(output.includes(literal))
  assert.equal(readFileSync(draft,'utf8'),body)
})

test('worked update puts the new explanation between the example and review, retaining the personal note and log',async()=>{
  const folder='examples/learning/editing'
  const read=name=>readFileSync(join(folder,name+'.md'),'utf8')
  const before=read('original'), after=read('updated_note')
  for (const text of [before,after,read('update_report')]) assert.deepEqual(await validate(text,folder),[])
  assert.equal(after.split('## 更新记录').length,2)
  assert.equal(after.split('## 更新记录')[1],before.split('## 更新记录')[1])
  const example=before.split('## 骑车练习')[1].split('## 复习')[0].trim()
  assert.ok(after.includes(example))
  assert.ok(after.indexOf(example)<after.indexOf('14.4') && after.indexOf('14.4')<after.indexOf('## 复习'))
  assert.match(after,/## 复习[\s\S]*各骑 30 分钟/)
})

test('update replaces stale instructions, reorganize moves only the prerequisite, both publish one note',t=>{
  const root=mkdtempSync(join(tmpdir(),'single-note edits '))
  t.after(()=>rmSync(root,{recursive:true,force:true}))
  const example=readFileSync('examples/learning/editing/refresh.md','utf8')
  const [original,updated,reordered,report]=example.split(/^## .+$/m).slice(1).map(s=>s.trim())
  const prerequisite='开始前要把练习数据放进项目目录。'
  assert.equal(reordered,prerequisite+'\n\n'+original.slice(0,-prerequisite.length))
  assert.match(report,/另行提醒/)
  assert.doesNotMatch(updated,/lesson check|记住先检查|更新记录/)
  assert.match(updated,/lesson start[\s\S]+第一次打开项目[\s\S]+lesson start/)
  const vault=join(root,'vault')
  mkdirSync(vault)
  const target=join(vault,'练习.md'),draft=join(root,'updated_note.md'),baseline=join(root,'original.md')
  writeFileSync(baseline,original)
  for (const body of [updated,reordered]) {
    writeFileSync(target,original)
    writeFileSync(draft,body)
    const publish=(...args)=>spawnSync(process.execPath,['src/publishing/publish.mjs',draft,'--baseline',baseline,
      '--to',target,...args],{encoding:'utf8'})
    const preview=publish()
    assert.equal(preview.status,0,preview.stderr)
    assert.equal(readFileSync(target,'utf8'),original)
    const result=publish('--confirm',preview.stdout.match(/--confirm (\w+)/)[1],
      '--replace',preview.stdout.match(/--replace (\w+)/)[1])
    assert.equal(result.status,0,result.stderr)
    assert.deepEqual(readdirSync(vault),['练习.md'])
    assert.equal(readFileSync(target,'utf8'),body)
  }
})

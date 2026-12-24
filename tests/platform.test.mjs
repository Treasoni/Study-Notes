import test from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import fs from 'node:fs'
import { tmpdir } from 'node:os'
import { join, win32, resolve } from 'node:path'
import { portableName, requireLinks, within, key } from '../src/migration/storage.mjs'
import { vaultCLI } from '../src/quality/obsidian-cli.mjs'

function scratch(t){
  const dir=fs.realpathSync(fs.mkdtempSync(join(tmpdir(),'三平台 test ')))
  t.after(()=>fs.rmSync(dir,{recursive:true,force:true}))
  return dir
}
const run=(args,env={})=>spawnSync(process.execPath,args,{encoding:'utf8',env:{...process.env,...env}})
test('doctor reports missing interpreters without installing or writing configuration',t=>{
  const root=scratch(t)
  const args=['src/cli.mjs','study:doctor','--json','--data-dir',root]
  const bad=run(args,{STUDY_PYTHON:join(root,'missing')})
  assert.equal(bad.status,1)
  assert.equal(JSON.parse(bad.stdout).checks.Python.status,'FAIL')
  const good=run(args)
  assert.equal(good.status,0,good.stdout+good.stderr)
  const report=JSON.parse(good.stdout)
  assert.ok(report.ready)
  for (const key of ['File Lock','Hard Link','SQLite FTS5','Python']) assert.equal(report.checks[key].status,'PASS')
  assert.deepEqual(fs.readdirSync(root),[])
})

test('portable paths, case normalization, CRLF recovery and reserved filenames',t=>{
  const workspace=scratch(t)
  for(const bad of ['aux','PRN.md','a:b','LPT1.txt','com7.md','尾巴.','a ','CON','a\\b']) assert.equal(portableName(bad),false,bad)
  assert.ok(portableName('图片 1.png'))
  assert.equal(key('CAFÉ'),key('cafe\u0301'))
  assert.ok(!within(workspace,resolve(workspace,'../another')))
  if(process.platform==='win32'){
    assert.ok(!within('C:\\主题','C:\\主题2'))
    assert.ok(!within('C:\\主题',win32.resolve('D:\\主题')))
  }
  const env={WORKSPACE_PATH:workspace}
  const create=['src/workflow/create.mjs','learning-note-flow','中文 主题']
  assert.notEqual(run([...create,'con'],env).status,0)
  const result=run([...create,'demo'],env)
  assert.equal(result.status,0,result.stderr)
  const state=result.stdout.trim()
  fs.writeFileSync(state,fs.readFileSync(state,'utf8').replace(/\r?\n/g,'\r\n'))
  const act=(...argv)=>run(['src/cli.mjs','workflow:state',state,...argv],env)
  assert.equal(act('start','P0').status,0)
  assert.equal(act('block','P0','缺少文件').status,0)
  assert.equal(act('resume','P0','已核对').status,0)
  assert.match(fs.readFileSync(state,'utf8'),/current_status: in_progress/)
})

test('failed hard-link preflight leaves notes, journal and destination alone',t=>{
  const folder=scratch(t)
  fs.writeFileSync(join(folder,'原文.md'),'保留')
  const original=fs.linkSync
  try {
    fs.linkSync=()=>{ throw Object.assign(Error('unsupported'),{code:'ENOTSUP'}) }
    assert.throws(()=>requireLinks(folder),/硬链接/)
  } finally { fs.linkSync=original }
  assert.deepEqual(fs.readdirSync(folder),['原文.md'])
  assert.equal(fs.readFileSync(join(folder,'原文.md'),'utf8'),'保留')
})

test('synthetic vault refuses foreign data and preserves modified samples',t=>{
  const dir=scratch(t),root=join(dir,'test-vault')
  const start=action=>run(['src/quality/obsidian.mjs',action,'--data-dir',dir])
  fs.mkdirSync(root)
  const privateNote=join(root,'已有.md')
  fs.writeFileSync(privateNote,'不应读取或更改')
  assert.notEqual(start('setup').status,0)
  assert.deepEqual(fs.readdirSync(root),['已有.md'])
  fs.unlinkSync(privateNote)
  assert.equal(start('setup').status,0)
  assert.equal(start('setup').status,0)
  const sample=join(root,'Markdown基础.md')
  fs.appendFileSync(sample,'手改')
  assert.notEqual(start('test').status,0)
  assert.notEqual(start('setup').status,0)
  assert.match(fs.readFileSync(sample,'utf8'),/手改$/)
})

test('a different registered vault cannot receive a test note or a screenshot',async t=>{
  const dir=scratch(t),test=join(dir,'test')
  fs.mkdirSync(test)
  const calls=[]
  const client=vaultCLI(test,(_,action)=>{calls.push(action);return dir})
  await assert.rejects(client.open('测试.md'),/不匹配/)
  assert.deepEqual(calls,['vault'])
})

test('simulated reading view checks all six samples and rejects a broken image',async t=>{
  const {renderSamples}=await import('../src/quality/obsidian.mjs')
  const root=scratch(t)
  for(const loaded of [false,true]){
    const result={samples:[]},out=fs.mkdtempSync(join(root,'shots-'))
    let current,verified=0
    const client={
      verify(){verified++},
      async open(file){current=file},
      active(file){return file===current},
      count(){return 1},
      cli(command,param){
        if(command==='eval') return '=> '+loaded
        assert.equal(command,'dev:screenshot')
        fs.writeFileSync(param.slice(5),Buffer.from('89504e470d0a1a0a','hex'),{flag:'wx'})
      }
    }
    await renderSamples(client,result,out,()=>{},async()=>{})
    assert.equal(result.samples.length,6)
    assert.equal(verified,6)
    assert.equal(result.samples[5].dom.imageLoaded,loaded)
    assert.equal(fs.readdirSync(out).length,6)
    assert.match(result.status,loaded ? /通过/ : /失败/)
    for(const key of ['mjx-container','.mermaid svg .node','table tbody td','.footnotes li','a.internal-link:not(.is-unresolved)'])
      assert.ok(result.samples.some(s=>s.dom[key]))
  }
})

import fs from 'node:fs'
import { homedir } from 'node:os'
import { join, relative } from 'node:path'
import { execFileSync } from 'node:child_process'
import { parseArgs } from 'node:util'
import { setTimeout as wait } from 'node:timers/promises'
import { python } from '../runtime.mjs'
import { absolute, child, digest, ensure, json, sha, stat, within } from '../migration/storage.mjs'
import { validate } from './markdown.mjs'
import { vaultCLI } from './obsidian-cli.mjs'

const samples=[
  ['Markdown基础.md','# 基础\n\n**加粗示例**\n\n- 一项\n- 二项\n\n```js\nconst demo = 42\n```\n',['strong','ul','pre code']],
  ['表格与Callout.md','# 表格\n\n项目 | 次数\n--- | ---\n练习 | 2\n\n> [!note] 提醒\n> 这是合成样本。\n',['table tbody td','.callout[data-callout="note"]']],
  ['Mermaid流程图.md','# 流程\n\n```mermaid\nflowchart LR\n  A[提问] --> B[验证]\n```\n',['.mermaid svg .node']],
  ['数学公式.md','# 公式\n\n$$\na^2+b^2=c^2\n$$\n',['mjx-container']],
  ['双链与脚注.md','# 链接\n\n[[Markdown基础|基础示例]] 和脚注[^1]。\n\n[^1]: 本地合成资料。\n',['a.internal-link:not(.is-unresolved)','.footnotes li']],
  ['分类/跨目录引用.md','# 跨目录\n\n![图形](../assets/sample.svg)\n\n[[Markdown基础]]\n',['img','a.internal-link:not(.is-unresolved)']]
]
const fixture = new Map([...samples.map(([file,body])=>[file,body]),
  ['assets/sample.svg','<svg xmlns="http://www.w3.org/2000/svg" width="180" height="80"><rect width="180" height="80" fill="#286763"/><circle cx="90" cy="40" r="24" fill="white"/></svg>']])
const manifest = json({type:'study-render-fixture-v1',files:Object.fromEntries([...fixture].map(([name,text])=>[name,sha(text)]))})
function registered(root) {
  const base=process.platform==='win32'?process.env.APPDATA:process.platform==='darwin'?
    join(homedir(),'Library/Application Support'):process.env.XDG_CONFIG_HOME||join(homedir(),'.config')
  if (!base) return false
  const registry=join(base,'obsidian','obsidian.json')
  if(!stat(registry)?.isFile()) return false
  const {vaults}=JSON.parse(fs.readFileSync(registry,'utf8'))
  return Object.entries(vaults||{}).find(([,v])=>v.path && !relative(root,v.path))?.[0]
}

function verify(root,marker) {
  ensure(stat(marker)?.isFile() && fs.readFileSync(marker,'utf8')===manifest,'测试库标记缺失或已修改，拒绝操作')
  for(const [file,text] of fixture)
    ensure(digest(child(root,file))===sha(text),'样本已修改，保留原文件并停止 '+file)
  function check(dir,prefix=''){
    for(const entry of fs.readdirSync(dir,{withFileTypes:true})){
      const name=prefix+entry.name
      ensure(!entry.isSymbolicLink(),'测试库内存在链接')
      if(name==='.obsidian' || entry.name==='.DS_Store') continue
      if(entry.isDirectory()) check(join(dir,entry.name),name+'/')
      else ensure(fixture.has(name)||name==='.study-fixture.json','测试库含非样例文件，拒绝打开')
    }
  }
  check(root)
}

export async function renderSamples(cli,result,out,verifyFixture,pause=wait) {
  for (const [i,[name,,selectors]] of samples.entries()){
    verifyFixture()
    await cli.open(name)
    const row=result.samples[i] ??= {name}
    for(let attempt=0;attempt<8;attempt++){
      row.dom=Object.fromEntries(selectors.map(sel=>[sel,cli.count(' '+sel)>0]))
      if (selectors.includes('img')) {
        const code='Array.from(document.querySelectorAll(".workspace-leaf.mod-active .markdown-reading-view img")).some(i=>i.complete && i.naturalWidth>0)'
        row.dom.imageLoaded=/\btrue$/.test(cli.cli('eval','code='+code))
      }
      if(Object.values(row.dom).every(Boolean)) break
      await pause(350)
    }
    verifyFixture()
    cli.verify()
    ensure(cli.active(name),'当前标签已改变，停止截图')
    const shot=join(out,(i+1)+'.png')
    cli.cli('dev:screenshot','path='+shot)
    ensure(fs.readFileSync(shot).subarray(0,8).toString('hex')==='89504e470d0a1a0a','截图无效')
    row.screenshot=(i+1)+'.png'
  }
  result.status=result.samples.every(x=>Object.values(x.dom).every(Boolean))?'客户端检查通过，待人工看图':'客户端检查失败'
}

async function main() {
  const {positionals:[action],values}=parseArgs({allowPositionals:true,options:{'data-dir':{type:'string'}}})
  ensure(['setup','test'].includes(action),'请指定 setup 或 test')
  const config=JSON.parse(execFileSync(python(),['-B','src/study_paths.py'],{encoding:'utf8'}))
  const data=absolute(values['data-dir']||config.dataDir||'../study-data')
  const root=child(data,'test-vault')
  ensure(!config.vault || (!within(config.vault,data) && !within(root,config.vault) && !within(config.vault,root)),
    '测试目录与正式库重叠')
  const marker=child(root,'.study-fixture.json')
  if(action==='setup' && !stat(marker)){
    ensure(!stat(root) || (stat(root).isDirectory() && !fs.readdirSync(root).length),'仅允许在空白测试目录创建样本')
    fs.mkdirSync(root,{recursive:true,mode:0o700})
    for(const [name,text] of fixture){
      const file=child(root,name)
      fs.mkdirSync(join(file,'..'),{recursive:true})
      fs.writeFileSync(file,text,{flag:'wx'})
    }
    fs.writeFileSync(marker,manifest,{flag:'wx'})
  }
  verify(root,marker)
  const instruction='请在 Obsidian 中将此目录作为独立库打开一次，然后运行 npm run obsidian:test。请勿开启第三方插件。'
  if(action==='setup'){
    console.log('合成测试库 '+root+'\n'+instruction)
    return
  }
  const reports=child(data,'render-reports')
  fs.mkdirSync(reports,{recursive:true,mode:0o700})
  const out=fs.mkdtempSync(join(reports,'run-'))
  const result={status:'未完成真实渲染验证',samples:[],manual:['截图布局、可读性、公式和图表内容','点击双链、脚注并核对跳转位置']}
  try {
    for (const [name,text] of samples) {
      const errors=(await validate(text)).filter(f=>f.level==='error')
      result.samples.push({name,static:errors.length?'失败':'通过',errors})
    }
    ensure(result.samples.every(x=>!x.errors.length),'静态检查未通过')
    const vault=registered(root)
    ensure(vault,instruction+' '+root)
    const cli=vaultCLI(root,undefined,vault)
    cli.verify()
    await renderSamples(cli,result,out,()=>verify(root,marker))
    if(result.status.includes('失败')) process.exitCode=1
  } catch(error) {
    result.reason=error.message.split('\n')[0]
    process.exitCode=2
  } finally {
    fs.writeFileSync(join(out,'report.json'),json(result),{flag:'wx'})
    console.log(result.status,result.reason||'',out)
  }
}
if (import.meta.main) main().catch(error=>{console.error('未完成真实渲染验证：'+error.message);process.exitCode=2})

import fs from 'node:fs'
import path from 'node:path'
import { pathToFileURL } from 'node:url'
const vault='/Users/zhqznc/Documents/项目'
const w=path.join(vault,'workspace/homeassistant-folder-plan')
const {linkPlan}=await import(pathToFileURL(path.join(vault,'src/knowledge/links.mjs')).href)
const rd=p=>JSON.parse(fs.readFileSync(p,'utf8'))
const group=rd(path.join(w,'consolidation/groups.json')).groups
const variant=process.argv[2]??'final'
if (!['final','link-resolution'].includes(variant)) throw Error('未知预览版本')
const out=path.join(w,'previews',variant)
const rows=rd(path.join(out,'targets.json'))
const [dep,ops,dev,ai,moc]=rows.map(x=>x.target)
const mainDrafts=new Map(rows.map(x=>[x.target,fs.readFileSync(path.join(out,x.draft),'utf8')]))
const excluded=new Set(['workspace','tools','src','tests','examples','docs','agents.md','claude.md','readme.md','changelog.md','third_party.md','context.md'])
const route=new Map(rows.map(x=>[x.target,{target:x.target,section:'',anchors:{}}]))
const where=[
  [dep,'先选安装方式：你愿意自己管多少东西？'],
  [dep,'路线 A：安装 HAOS，首次能登录就算过关'],
  [dep,'路线 B：Linux Container，用一份 Compose 管配置'],
  [dep,'迁移和国内网络：先保留一条能退回去的路'],
  [ops,'先确认平台，再选命令'],
  [ops,'升级前先准备恢复，别把换回旧镜像当回滚'],
  [ops,'按症状找故障边界'],
  [ops,'HACS 不等于 Apps，安装也不等于授权成功'],
  [ops,'MQTT、Node-RED 这类伴生服务应该放哪？'],
  [ops,''],
  [dev,'从一个传感器开始：骨架和配置表单'],
  [dev,'共享刷新、测试与分发'],
  [ai,'跨品牌系统先交付一条可靠的链路'],
  [ai,'先配品牌、再做自动化；别押注私有 onboarding 接口'],
  [ai,'AI 只提议动作，执行权限留在服务端'],
  [moc,''],
]
const options=rd(path.join(w,'consolidation',group[0].id,'sources.json')).sources
const first=new Map(options.map(x=>[x.path,x]))
const history=[], audit=[]
for (const [i,g] of group.entries()) for(const x of g.sources) {
  const name=path.relative(vault,x.path); if(route.has(name)) continue
  const [defaultTarget,defaultSection]=where[i]
  let target=defaultTarget, section=defaultSection
  const base=path.basename(name);const o=first.get(x.path)
  let anchors={}
  if(o){section=o.section;anchors=o.anchors}
  else if(/^update_(plan|report)\.md$/.test(base)){
    // A revision record has no equivalent reader destination. It can only be
    // archived if no surviving references remain.
    history.push(name)
  } else if (i===3 && /^0[456]_/.test(base) && !base.includes('Supervised')) {
    section='镜像慢时，先辨认出错的是哪一层'
  } else if(base==='Docker 部署 Home Assistant 完全指南.md'){
    target=dep;section=where[2][1]
  } else if(base==='09_HACS安装与国内源.md'){
    section=where[7][1]
  } else if(base==='06_AI智能体FastAPI与DeepSeek.md'){
    section='案例：FastAPI + DeepSeek 自建智能体'
  }
  route.set(name,{target,section,anchors})
  audit.push({name,target,section,archiveOnly:history.includes(name),sha256:x.sha256})
}
if(audit.length!==59) throw Error('候选覆盖错误')
const diagnostic={candidates:audit,history}
try {
  const result=linkPlan(vault,route,mainDrafts,excluded)
  if(result.changedLinks.some(l=>history.some(name=>path.basename(name).toLowerCase()===path.basename(l.original).toLowerCase())))
    throw Error('有修订记录仍被引用，须人工核对后才能移动')
  diagnostic.strict={ok:true,files:result.changes.map(({body,...meta})=>meta),links:result.changedLinks}
}catch(e){diagnostic.strict={ok:false,error:e.message}}
if(!diagnostic.strict.ok){
  // Secondary diagnostic only. Does not clear a strict failure or authorize a write.
  const omit=new Map(mainDrafts);omit.delete(moc)
  const side=new Map(route);side.delete(moc)
  try {
    const result=linkPlan(vault,side,omit,excluded)
    diagnostic.crossReferenceDiagnostic={ok:true,files:result.changes.map(({body,...meta})=>meta),links:result.changedLinks}
  }catch(e){diagnostic.crossReferenceDiagnostic={ok:false,error:e.message}}
}
fs.writeFileSync(path.join(out,'link-audit.json'),JSON.stringify(diagnostic,null,2)+'\n')
const s=diagnostic.strict, d=diagnostic.crossReferenceDiagnostic
console.log(JSON.stringify({candidates:audit.length, strict:s.ok?{ok:true,files:s.files.length,links:s.links.length}:s,
 diagnostic:d?.ok?{ok:true,files:d.files.length,links:d.links.length}:d},null,2))

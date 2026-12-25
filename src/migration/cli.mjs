import { python } from '../runtime.mjs'
import fs from 'node:fs'
import { basename, dirname, join } from 'node:path'
import { parseArgs } from 'node:util'
import { randomUUID } from 'node:crypto'
import { execFileSync } from 'node:child_process'
import { absolute, child, ensure, json, locked, read, save, stat } from './storage.mjs'
import { buildPlan, inventory } from './plan.mjs'
import { apply, checkRoots, openRun, planHash, reviewCode, rollback, previewRollback, verify } from './run.mjs'
import { approvedRun, finishWorkflow, inventoryReport, planReport, withProject } from './workflow.mjs'

const usage = `npm run study:migrate -- <命令> [参数]
  scan --source <目录> [--type auto|vault|legacy-project] [--state <运行文件>]
       [--include-note <旧项目内的成稿相对路径，可重复>]
  plan --source <目录> [--type ...] [--layout standard|preserve] [--map <JSON>]
       [--include-note <额外成稿>] [--target <新目录>] [--state <运行文件>]
  apply --run <编号> --confirm <计划审阅码> [--batch-size <数量>]
  status [--run <编号>]
  resume --run <编号> [--batch-size <数量>]
  verify --run <编号>
  rollback --run <编号> [--confirm <回滚码>]

--plan <migration-plan.json> 可代替 --run。默认仅写独立副本。
--runs-dir <目录> 指定私有迁移记录位置。详见 .ai/guides/migration.md。`
const commands = {
  scan:['source','type','include-note','state'],plan:['source','type','include-note','state','target','layout','map'],
  apply:['run','plan','batch-size','confirm'],resume:['run','plan','batch-size'],
  status:['run','plan'],verify:['run','plan'],rollback:['run','plan','confirm']
}
const counts = items => {
  const summary = {}
  for (const i of items) summary[i.kind]=(summary[i.kind]??0)+1
  return summary
}
function summary({dir,plan,state}) {
  return {run:plan.id,phase:state.phase,plan:join(dir,'migration-plan.json'),target:plan.target,
    type:plan.type,layout:plan.layout,counts:counts(plan.items),skipped:plan.skipped.length,
    risks:plan.items.filter(i=>i.risks.length).length,completed:state.files.length,total:plan.items.length,
    batches:state.batches.length,
    next:['planned','running'].includes(state.phase) ? plan.items[state.files.length]?.to : undefined,
    kept:state.kept,confirm:state.phase==='planned' ? reviewCode(plan) : undefined}
}
const idPattern = /^[a-f0-9]{32}$/
async function main() {
  const [command,...args] = process.argv.slice(2)
  if (!command || ['help','--help','-h'].includes(command)) return usage
  ensure(Object.hasOwn(commands,command),usage)
  const options = Object.fromEntries([...commands[command],'runs-dir'].map(name=>[name,{type:'string'}]))
  if (options['include-note']) options['include-note'].multiple=true
  const {values:v} = parseArgs({args,options})
  if (v['include-note']) v['include-note']=v['include-note'].map(s=>s.replaceAll('\\','/'))
  ensure(Object.values(v).every(s=>[s].flat().every(x=>x.trim())),'参数不能为空')
  if (command==='scan') {
    const scan = inventory(v.source,v.type,v['include-note'])
    if (v.state) await withProject(v.state,'P1',()=>inventoryReport(scan,absolute(v.state)))
    return {...scan,counts:counts(scan.files)}
  }
  const roots = v['runs-dir'] ? [v['runs-dir']] : JSON.parse(execFileSync(python(),
    ['-B',join(import.meta.dirname,'../study_paths.py'),'migrationRoots'],{encoding:'utf8'}))
  const runs = absolute(roots[0])
  if (command==='plan') return withProject(v.state,'P2',async()=>{
    const id = randomUUID().replaceAll('-','')
    const dir = join(runs,id)
    const target = v.target ? absolute(v.target) : join(dir,'output')
    const scan = inventory(v.source,v.type,v['include-note'])
    checkRoots({source:scan.source,target},dir)
    ensure(!stat(target) && (!v.target || stat(dirname(target))?.isDirectory()),'目标必须是新目录，父目录须已存在')
    const plan = await buildPlan(scan,{id,target,workflow:v.state ? absolute(v.state) : null,
      layout:v.layout??'standard',mapping:v.map ? read(v.map) : {}})
    const state = {phase:'planned',planHash:planHash(plan),files:[],folders:{},batches:[]}
    fs.mkdirSync(runs,{recursive:true,mode:0o700})
    fs.mkdirSync(dir,{mode:0o700})
    save(join(dir,'migration-plan.json'),plan)
    save(join(dir,'state.json'),state)
    const run = {dir,plan,state}
    if (plan.workflow) planReport(run)
    return summary(run)
  })
  const journals = v.plan ? [] : [...new Set(roots.map(root=>{
    const path = absolute(root)
    ensure(v['runs-dir'] || path===root,'迁移记录根目录已改变 '+root)
    return path
  }))]
  if (command==='status' && !v.run && !v.plan) {
    return journals.flatMap(root=>!stat(root) ? [] : fs.readdirSync(root).filter(id=>idPattern.test(id)).map(id=>{
      try { return summary(openRun(child(root,id))) }
      catch (e) { return {run:id,root,error:e.message} }
    }))
  }
  ensure(Boolean(v.run)!==Boolean(v.plan),'请指定 --run 或 --plan')
  ensure(!v.run || idPattern.test(v.run),'无效运行编号')
  const matches = journals.map(root=>child(root,v.run)).filter(dir=>stat(dir))
  ensure(matches.length<=1,'多个记录目录含同一编号，请指定 --runs-dir 或 --plan')
  const dir = v.plan ? dirname(absolute(v.plan)) : matches[0]
  ensure(dir,'未找到迁移记录，请核对 --run 或使用 --plan')
  ensure(idPattern.test(basename(dir)) && (!v.plan || absolute(v.plan)===join(dir,'migration-plan.json')),
    '无效运行编号或计划文件')
  if (command==='status') return summary(openRun(dir))
  return locked(dir,async()=>{
    const run = openRun(dir)
    const {plan,state} = run
    if (command==='rollback') {
      if (state.phase==='rolled-back') return summary(run)
      ensure(state.root,'尚未写入副本，无需回滚')
      const preview = previewRollback(run)
      if (!v.confirm) return {...summary(run),...preview,
        preview:'仅移除本次创建且未改变的副本，保留原件、人工改动及迁移记录'}
      ensure(v.confirm===preview.rollbackConfirm,'回滚码不匹配或副本已变化，请重新预览')
      rollback(run)
    } else if (command==='verify') {
      const report = await verify(run)
      save(child(dir,'verify.json'),report)
      return {...summary(run),report:join(dir,'verify.json'),verified:report.verified}
    } else {
      const batch = Number(v['batch-size']??plan.items.length)
      ensure(Number.isSafeInteger(batch) && batch>0,'批次数量须为正整数')
      if (command==='apply') {
        ensure(state.phase==='planned','已启动的迁移请用 resume')
        ensure(v.confirm===reviewCode(plan),'请审阅计划并使用 --confirm 传入计划审阅码')
      } else ensure(state.phase==='running' || state.phase==='verified','只能恢复已确认、未回滚的迁移')
      await withProject(plan.workflow,'P3',async()=>{
        if (plan.workflow) approvedRun(run)
        if (state.phase==='verified') await verify(run)
        else await apply(run,batch)
        if (plan.workflow && state.phase==='verified') finishWorkflow(run)
      })
    }
    return summary(run)
  })
}

try {
  const result = await main()
  console.log(typeof result==='string' ? result : json(result).trimEnd())
} catch (err) {
  console.error('study:migrate:',err.message)
  process.exitCode = 1
}

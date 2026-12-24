import fs from 'node:fs'
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import { python } from '../runtime.mjs'
import { dirname, join } from 'node:path'
import { load } from 'js-yaml'
import { absolute, child, ensure, json, locked, sha, stat, within } from './storage.mjs'
import { openRun, planHash, reviewCode, verify, checkResume } from './run.mjs'

function context(state,phase) {
  const text = fs.readFileSync(state,'utf8')
  const meta = load(text.split(/\r?\n---\r?\n/,1)[0])
  ensure(meta.workflow_id==='legacy-note-import-flow' && meta.mode==='migrate' &&
    meta.workflow_version===2 && /^[\p{L}\p{N}_-]+$/u.test(meta.project_slug??'') &&
    meta.current_phase===phase && meta.current_status==='in_progress' &&
    text.includes('> ['+phase+'] 🔲 进行中'),'请先启动迁移模式 '+phase)
  const root = child(dirname(dirname(state)),meta.project_slug)
  ensure(stat(root)?.isDirectory(),'工作区项目目录不存在')
  return {root,meta}
}

// Share the same project lock as todo-state.sh during workflow writes.
export async function withProject(state,phase,operation,validate=context) {
  if (!state) return operation()
  const path = absolute(state)
  validate(path,phase)
  // A pipe keeps the portable Python lock alive until this operation exits,
  // also releasing it if the parent disappears without running finally.
  const guard = spawn(python(),['-B',join(import.meta.dirname,'../workflow/guard.py'),'acquire',path],
    {stdio:['pipe','pipe','pipe'],windowsHide:true})
  let error=''
  guard.stderr.setEncoding('utf8').on('data',data=>{error+=data})
  const closed = once(guard,'close')
  try {
    const ready = await Promise.race([once(guard.stdout,'data'),closed.then(()=>null)])
    ensure(ready && ready[0].toString().trim()==='locked',error.trim() || '无法取得项目锁')
    validate(path,phase)
    return await operation()
  } finally {
    guard.stdin.end()
    await closed
  }
}

// Replays are safe, even when interrupted between two workflow artifacts.
function publish(root,name,text) {
  const path = child(root,name)
  if (stat(path)) ensure(fs.readFileSync(path,'utf8')===text,'已有工作流产物，未覆盖 '+name)
  else fs.writeFileSync(path,text,{flag:'wx',mode:0o600})
}
const csv = values => values.map(v=>'"'+String(v).replace(/^[=+\-@]/,"'$&").replaceAll('"','""')+'"').join(',')
export function inventoryReport(scan,state) {
  const {root} = context(state,'P1')
  ensure(!within(scan.source,root),'工作流项目不得写入来源目录')
  const lines = ['# 迁移盘点','',scan.type+' · '+scan.source,'',sha(JSON.stringify(scan)),'']
  const table = ['relative_path,kind,title,headings,frontmatter,tags,wikilinks,callouts,size_bytes,modified,risks']
  for (const f of scan.files) {
    lines.push('- '+f.kind+' · '+f.from+' '+f.risks.join('，'))
    table.push(csv([f.from,f.kind,f.title??'',f.headings??'',f.frontmatter??'',f.hasTags??'',f.hasWikiLinks??'',f.hasCallouts??'',f.bytes,f.modified,f.risks.join('，')]))
  }
  for (const path of scan.skipped) lines.push('- 排除 '+path)
  publish(root,'01_inventory.md',lines.join('\n')+'\n')
  publish(root,'inventory.csv',table.join('\n')+'\n')
}

export function planReport(run) {
  const {plan,dir} = run
  const {root} = context(plan.workflow,'P2')
  ensure(!within(plan.source,root) && !within(plan.target,root),'工作流目录与迁移范围冲突')
  ensure(fs.readFileSync(child(root,'01_inventory.md'),'utf8').includes(plan.inventoryHash),
    '来源与已盘点清单不一致')
  const lines = ['# 迁移计划','',plan.id+' · '+reviewCode(plan),'',plan.source+' → '+plan.target,'']
  for (const item of plan.items)
    lines.push('- '+item.kind+' · '+(item.from??'生成')+' → '+item.to+' '+item.risks.join('，'))
  publish(root,'02_migration_plan.md',lines.join('\n')+'\n')
  publish(root,'migration.json',json({dir,hash:planHash(plan)}))
}

export function approval(read) {
  return sha(JSON.stringify(['00_import_intent.md','01_inventory.md','inventory.csv','02_migration_plan.md','migration.json'].map(read)))
}
export function approvedRun(run) {
  const {plan,dir} = run
  const {root,meta} = context(plan.workflow,'P3')
  const read = name => fs.readFileSync(child(root,name),'utf8')
  const ref = JSON.parse(read('migration.json'))
  ensure(ref.dir===dir && ref.hash===planHash(plan) && meta.approved_plan===approval(read) &&
    meta.confirmed_phases.split(',').includes('P2'),'未批准此迁移计划或计划已改变')
  return root
}
function log({plan,state}) {
  return ['# 迁移批次记录','',plan.id+' · '+planHash(plan),'',
    ...state.batches.map((b,i)=>'第 '+(i+1)+' 批 · '+b.time+' · 第 '+(b.start+1)+' 至 '+
      (state.batches[i+1]?.start??plan.items.length)+' 项'),'',
    ...plan.items.map(i=>'- '+i.kind+' · '+(i.from??'生成')+' → '+i.to+' · '+i.outputHash),''].join('\n')
}
export function finishWorkflow(run) {
  publish(approvedRun(run),'03_batch_log.md',log(run))
}

// Called on confirm, complete and later gates. A prior successful report alone
// cannot advance a changed, interrupted or rolled-back migration.
export async function gate(state,read,final,resumingBatch=false) {
  const ref = JSON.parse(read('migration.json'))
  const run = openRun(ref.dir)
  const {plan} = run
  ensure(plan.workflow===absolute(state) && ref.hash===planHash(plan) &&
    read('01_inventory.md').includes(plan.inventoryHash) &&
    read('02_migration_plan.md').includes(reviewCode(plan)),'工作流与计划不匹配')
  if (resumingBatch) await locked(run.dir,()=>checkResume(openRun(ref.dir)))
  else if (final) {
    ensure(run.state.phase==='verified' && read('03_batch_log.md')===log(run),'迁移尚未验证或已回滚')
    await verify(run)
  }
  return approval(read)
}

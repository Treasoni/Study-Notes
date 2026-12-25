import fs from 'node:fs'
import { basename, dirname, join, posix } from 'node:path'
import { randomUUID } from 'node:crypto'
import { absolute, child, digest, ensure, identity, read, requireLinks, save, sha, stat, within } from './storage.mjs'
import { checkDestinations, contentFor, inventory, sourceCandidates } from './plan.mjs'
import { renderedReferences } from '../markdown/references.mjs'
import { indexLinks } from './notes.mjs'
import { validate } from '../quality/markdown.mjs'

export const planHash = plan => sha(JSON.stringify(plan))
export const reviewCode = plan => planHash(plan).slice(0,16)
export function checkRoots(plan,dir) {
  const {source,target} = plan
  ensure(!within(source,dir) && !within(source,target) && !within(target,source),
    '来源、目标与运行目录不能嵌套在来源中或互相覆盖')
  ensure(target===join(dir,'output') || (!within(dirname(dir),target) && !within(target,dirname(dir))),
    '自选目标和迁移记录目录必须分离')
  ensure(absolute(target)===target,'目标路径已改变')
}

export function openRun(dir) {
  ensure(absolute(dir)===dir,'运行目录已改变')
  const plan = read(child(dir,'migration-plan.json'))
  const state = read(child(dir,'state.json'))
  ensure(plan.version===1 && plan.id===basename(dir) && state.planHash===planHash(plan),
    '计划已变更或版本不兼容，请重新生成计划')
  checkRoots(plan,dir)
  ensure(state.files.length<=plan.items.length,'迁移进度异常')
  return {plan,state,dir}
}

function commit({dir,state}) {
  save(child(dir,'state.json'),state)
}
function currentSources(plan) {
  const scan = inventory(plan.source,plan.type,plan.includeNotes)
  ensure(sha(JSON.stringify(scan))===plan.inventoryHash,'来源清单或内容已变化，请保留现有结果并重新规划')
}
function checkRoot({plan,state}) {
  const info = stat(plan.target)
  ensure(info?.isDirectory() && identity(info)===state.root,'目标目录已被移除或替换')
}
function owned(file,id,hash) {
  const info = stat(file)
  return info?.isFile() && identity(info)===id && digest(file)===hash
}
function checkCreated({state,plan}) {
  for (const [index,id] of state.files.entries()) {
    const item = plan.items[index]
    ensure(owned(child(plan.target,item.to),id,item.outputHash),'已生成的文件被修改或替换 '+item.to)
  }
}

function makeParent(run,to) {
  const {plan,state} = run
  const parts = to.split('/').slice(0,-1)
  for (let i=1;i<=parts.length;i++) {
    const name = parts.slice(0,i).join('/')
    const path = child(plan.target,name)
    const info = stat(path)
    const id = state.folders[name]
    if (id) ensure(info?.isDirectory() && identity(info)===id,'目标子目录已改变 '+name)
    else {
      ensure(!info,'目标目录冲突 '+name)
      fs.mkdirSync(path,{mode:0o700})
      state.folders[name] = identity(stat(path))
      commit(run)
    }
  }
}

// Store the private staging inode before linking the completed file into place.
// A crash between link and journal update can be distinguished from a collision.
function settle(run,undo=false) {
  const {state,plan} = run
  if (!state.pending) return
  const {name,id} = state.pending
  const item = plan.items[state.files.length]
  ensure(item && posix.dirname(name)===posix.dirname(item.to) && /^\.migrate-[\w-]+$/.test(name.split('/').at(-1)),
    '临时文件记录异常，已停止')
  const tmp = child(plan.target,name)
  const dest = child(plan.target,item.to)
  if (stat(tmp)) {
    ensure(stat(tmp).isFile() && identity(stat(tmp))===id,'临时文件已被替换')
    fs.unlinkSync(tmp)
  }
  if (stat(dest) && identity(stat(dest))===id) {
    if (!undo) ensure(owned(dest,id,item.outputHash),'中断后文件有变动 '+item.to)
    state.files.push(id)
  }
  delete state.pending
  commit(run)
}

function createOutput(run,item,lookup) {
  const {plan,state} = run
  makeParent(run,item.to)
  const dest = child(plan.target,item.to)
  ensure(!stat(dest),'目标同名文件已存在，未覆盖 '+item.to)
  const name = posix.dirname(item.to)+'/.migrate-'+randomUUID()
  const tmp = child(plan.target,name)
  const fd = fs.openSync(tmp,'wx',0o600)
  fs.closeSync(fd)
  state.pending = {name,id:identity(stat(tmp))}
  commit(run)
  if (['note','moc','workflow'].includes(item.kind)) {
    const {content} = contentFor(item,plan,lookup)
    fs.writeFileSync(tmp,content,{flush:true})
  } else {
    const source = child(plan.source,item.from)
    fs.copyFileSync(source,tmp)
    fs.chmodSync(tmp,0o600)
  }
  ensure(owned(tmp,state.pending.id,item.outputHash),'写入与计划不匹配 '+item.to)
  fs.linkSync(tmp,dest)
  settle(run)
}

export async function verify(run) {
  const {plan,state} = run
  ensure(['running','verified'].includes(state.phase) && state.files.length===plan.items.length &&
    !state.pending,'迁移未完成或已回滚')
  checkRoot(run)
  currentSources(plan)
  checkCreated(run)
  const findings = []
  // Compare resolved references, not just the bytes of the planned files.
  // Existing broken links remain visible in the risk report.
  const delivered = plan.items.filter(i=>['note','asset'].includes(i.kind))
    .map(i=>({...i,from:i.to.slice('vault/'.length)}))
  const expected = [], actual = []
  const usedAssets = new Set()
  const before = indexLinks(sourceCandidates(plan),plan.type,(_,dest)=>{
    ensure(dest.to.startsWith('vault/'),'未交付成稿引用的附件 '+dest.from)
    expected[expected.length-1] = dest.to
    if (dest.kind==='asset') usedAssets.add(dest.to)
  })
  const after = indexLinks(delivered,'vault',(_,dest)=>{ actual[actual.length-1]=dest.to })
  for (const item of plan.items) {
    if (!['note','moc'].includes(item.kind)) continue
    const body = fs.readFileSync(child(plan.target,item.to),'utf8')
    const issues = await validate(body)
    if (item.kind==='note') {
      expected.length = actual.length = 0
      const source = fs.readFileSync(child(plan.source,item.from),'utf8')
      const dest = {from:item.to.slice('vault/'.length)}
      const known = new Set(), missing = new Set()
      for (const {url,wiki} of renderedReferences(source)) {
        expected.push(null)
        before(item,url,wiki,known)
      }
      for (const {url,wiki} of renderedReferences(body)) {
        actual.push(null)
        after(dest,url,wiki,missing)
      }
      ensure(expected.length===actual.length && expected.every((to,i)=>!to || actual[i]===to) &&
        [...missing].every(r=>known.has(r)),
        '迁移后引用缺失或目标改变 '+item.to)
    }
    for (const issue of issues) findings.push({file:item.to,...issue})
  }
  if (plan.type==='legacy-project') {
    for (const item of delivered) if (item.kind==='asset')
      ensure(usedAssets.has(item.to),'旧项目附件未被成稿实际引用 '+item.to)
  }
  ensure(!findings.some(f=>f.level==='error'),'规范化结果有阻断错误，请核对计划')
  return {planHash:state.planHash,verified:state.files.length,findings,
    review:plan.items.filter(i=>i.risks.length).map(i=>({file:i.to,risks:i.risks}))}
}

export function checkResume(run) {
  const {state,plan} = run
  ensure(['planned','running','verified'].includes(state.phase),'迁移已回滚或正在回滚')
  checkDestinations(plan.items)
  currentSources(plan)
  if (state.phase==='planned') {
    ensure(!stat(plan.target),'目标目录已被占用')
    return
  }
  checkRoot(run)
  checkCreated(run)
  const next = plan.items[state.files.length]
  if (next) {
    const file = child(plan.target,next.to)
    if (stat(file)) ensure(state.pending && owned(file,state.pending.id,next.outputHash),'下一文件冲突 '+next.to)
  }
}

export async function apply(run,batch) {
  const {plan,state,dir} = run
  ensure(['planned','running'].includes(state.phase),'该运行已结束或正在回滚')
  ensure(!plan.items.some(i=>i.blocked),'计划包含阻断错误，请重新规划')
  checkDestinations(plan.items)
  currentSources(plan)
  if (state.root) checkRoot(run)
  requireLinks(state.root ? plan.target : dirname(plan.target))
  if (!state.root) {
    ensure(!stat(plan.target),'目标必须是新目录')
    fs.mkdirSync(plan.target,{mode:0o700})
    state.root = identity(stat(plan.target))
    state.phase = 'running'
    commit(run)
  }
  checkRoot(run)
  settle(run)
  checkCreated(run)
  const lookup = indexLinks(plan.items,plan.type)
  if (state.files.length<plan.items.length) {
    const last = state.batches.at(-1)
    if (!last || last.start!==state.files.length) {
      state.batches.push({start:state.files.length,time:new Date().toISOString()})
      commit(run)
    }
  }
  const end = Math.min(plan.items.length,state.files.length+batch)
  while (state.files.length<end) createOutput(run,plan.items[state.files.length],lookup)
  if (state.files.length===plan.items.length) {
    const report = await verify(run)
    save(child(dir,'verify.json'),report)
    state.phase = 'verified'
    commit(run)
  }
}

// Bind confirmation to this exact batch and show what will be retained.
// Recheck ownership during deletion as files can change after the preview.
export function previewRollback(run) {
  const {plan,state} = run
  checkRoot(run)
  const remove = [], keep = []
  const ids = state.files.slice()
  if (state.pending) ids.push(state.pending.id)
  for (const [index,id] of ids.entries()) {
    const item = plan.items[index]
    try {
      const file = child(plan.target,item.to)
      if (stat(file)) (owned(file,id,item.outputHash) ? remove : keep).push(item.to)
    } catch { keep.push(item.to) }
  }
  const token = sha(JSON.stringify(['rollback',state.planHash,ids,remove,keep])).slice(0,16)
  return {rollbackConfirm:token,remove,keep}
}

export function rollback(run) {
  const {plan,state} = run
  if (state.phase==='rolled-back') return
  ensure(state.root,'尚未写入迁移副本')
  checkRoot(run)
  state.phase = 'rolling-back'
  commit(run)
  settle(run,true)
  const kept = []
  for (const [index,id] of state.files.entries()) {
    const item = plan.items[index]
    try {
      const file = child(plan.target,item.to)
      if (!stat(file)) continue
      if (owned(file,id,item.outputHash)) fs.unlinkSync(file)
      else kept.push(item.to)
    } catch { kept.push(item.to) }
  }
  for (const [name,id] of Object.entries(state.folders).reverse()) {
    try {
      const path = child(plan.target,name)
      if (stat(path)?.isDirectory() && identity(stat(path))===id) fs.rmdirSync(path)
    } catch { /* Foreign entries and their parent directories must survive. */ }
  }
  state.kept = kept
  state.phase = 'rolled-back'
  commit(run)
  try { checkRoot(run); fs.rmdirSync(plan.target) } catch { /* Never remove recursively. */ }
}

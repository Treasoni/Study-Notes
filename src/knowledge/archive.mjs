import fs from 'node:fs'
import { dirname,join } from 'node:path'
import { randomUUID } from 'node:crypto'
import { absolute,child,digest,ensure,json,read,save,sha,stat } from '../migration/storage.mjs'

const hashAt = file => stat(file) ? digest(file) : null
const backup = (root,name) => child(root,'originals/'+name)
const signature = plan => sha(json(plan))

// Write next to the destination, then check the old bytes again immediately
// before replacing them. Restoration of an absent file must not clobber it.
function install(file,data,expected,mode) {
  const tmp = join(dirname(file),'.study-'+randomUUID()+'.tmp')
  fs.writeFileSync(tmp,data,{flag:'wx',flush:true,mode})
  try {
    ensure(absolute(file)===file && hashAt(file)===expected,'写入前目标发生变化 '+file)
    if (expected===null) fs.linkSync(tmp,file)
    else fs.renameSync(tmp,file)
  } finally {
    if (stat(tmp)) fs.unlinkSync(tmp)
  }
}

function verifyBackups(root,plan) {
  for (const {name,before} of plan.changes)
    ensure(digest(backup(root,name))===before,'库外备份校验失败 '+name)
}

function verifyFiles(plan,original) {
  for (const {name,before,after} of plan.changes) {
    ensure(hashAt(child(plan.vault,name))===(original?before:after),'文件与回执不符 '+name)
  }
  if (!original) for (const [name,hash] of plan.dependencies)
    ensure(digest(child(plan.vault,name))===hash,'引用或附件有变化 '+name)
}

export function apply(root,plan,bodies,confirm,checkLinks) {
  ensure(confirm===signature(plan),'缺少确认或预览已过期，请重新预览')
  ensure(!stat(root),'本运行已有归档，请用 verify 或 restore 检查')
  const stage = fs.mkdtempSync(join(dirname(root),'.archive-'))
  const receipt = {plan,review:confirm,status:'prepared'}
  // Publish the complete recovery set before touching a single vault file.
  for (const {name,before} of plan.changes) {
    const file = backup(stage,name)
    fs.mkdirSync(dirname(file),{recursive:true,mode:0o700})
    const data = fs.readFileSync(child(plan.vault,name))
    ensure(sha(data)===before,'备份前原文已变化 '+name)
    fs.writeFileSync(file,data,{flag:'wx',flush:true,mode:0o600})
  }
  verifyBackups(stage,plan)
  save(join(stage,'receipt.json'),receipt)
  fs.renameSync(stage,root)

  try {
    verifyFiles(plan,true)
    for (const {name,before,after,mode} of plan.changes) {
      if (!after || after===before) continue
      const data = bodies.get(name)
      ensure(sha(data)===after,'写入内容与预览不符 '+name)
      install(child(plan.vault,name),data,before,mode)
    }
    // Source notes still exist while checking the new main notes and links.
    for (const {name,before,after} of plan.changes)
      ensure(digest(child(plan.vault,name))===(after??before),'写回后文件有变化 '+name)
    for (const [name,hash] of plan.dependencies)
      ensure(digest(child(plan.vault,name))===hash,'引用或附件有变化 '+name)
    checkLinks()
    verifyBackups(root,plan)
    for (const {name,before,kind} of plan.changes) {
      if (kind!=='archive') continue
      const file = child(plan.vault,name)
      ensure(digest(file)===before,'归档前原文发生变化 '+name)
      fs.unlinkSync(file)
    }
    verifyFiles(plan,false)
    receipt.status='complete'
    save(child(root,'receipt.json'),receipt)
  } catch (err) {
    throw Error(err.message+'。已保存库外原件，请预览 restore 恢复 '+root)
  }
}

export function recover(root,context,action,confirm) {
  const file = child(root,'receipt.json')
  const record = read(file)
  const {plan,review,status} = record
  ensure(review===signature(plan) && ['prepared','complete','restored'].includes(status) &&
    plan.vault===context.vault && plan.scope===context.scope && plan.state===context.state,
    '归档清单或范围与运行不符')
  verifyBackups(root,plan)
  if (action==='verify') {
    ensure(status!=='prepared','上次写入未完成，请用 restore 预览恢复')
    verifyFiles(plan,status==='restored')
    return {status,archive:root,verified:plan.changes.length}
  }
  ensure(status!=='restored','本次归档已恢复')
  // Include both sides of a possible interrupted write. Reject any third
  // version across the entire set before restoring even the first file.
  const pending = []
  for (const change of plan.changes) {
    const current = hashAt(child(plan.vault,change.name))
    if (current===change.before) continue
    ensure(current===change.after,'保留后续改动，不能自动恢复 '+change.name)
    pending.push(change)
  }
  pending.sort((a,b)=>Number(a.after!==null)-Number(b.after!==null))
  const paths = pending.map(c=>c.name)
  const code = signature({action,review,status,paths})
  if (!confirm) return {status,archive:root,restore:paths,confirm:code}
  ensure(confirm===code,'恢复预览已过期')
  record.status='prepared'
  save(file,record)
  for (const {name,before,after,mode} of pending) {
    const data = fs.readFileSync(backup(root,name))
    ensure(sha(data)===before,'备份已改变 '+name)
    install(child(plan.vault,name),data,after,mode)
  }
  verifyFiles(plan,true)
  record.status='restored'
  save(file,record)
  return {status:record.status,restored:paths}
}

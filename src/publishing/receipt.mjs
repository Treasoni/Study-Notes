import fs from 'node:fs'
import { dirname } from 'node:path'
import { load } from 'js-yaml'
import { absolute, child, digest, ensure, read, save, sha, stat, within } from '../migration/storage.mjs'
import { deliveryFor } from './delivery.mjs'

const receipt = root => child(root,'output/publication.json')
export const mocReceipt = 'output/moc-publication.json'

export function publicationContext(state,draft,target,moc=false) {
  const text = fs.readFileSync(absolute(state),'utf8')
  const meta = load(text.split(/\r?\n---\r?\n/,1)[0])
  const learning = meta.workflow_id==='learning-note-flow'
  const phase = learning ? (moc?'P7':'P6') : 'P5'
  ensure(meta.review_contract===1 && meta.current_phase===phase && meta.current_status==='in_progress' &&
    text.split(/\r?\n/).includes('> ['+phase+'] 🔲 进行中'),'请先启动新版工作流 '+phase)
  const root = child(dirname(dirname(absolute(state))),meta.project_slug)
  let file, note
  if (phase==='P6') {
    ensure(child(root,'output/final_note.md')===draft,'只能发布当前运行的工作区成稿')
    file = receipt(root)
  } else {
    ensure(meta.delivery_contract===1,'需要新版交付协议')
    if (learning) {
      ensure(child(root,'output/moc_draft.md')===draft,'只能发布当前运行的 MOC 草稿')
      note = verifyPublication(root,meta,fs.readFileSync(child(root,'output/final_note.md'),'utf8'))
      ensure(note && note.target!==target && within(note.vault,target),'MOC 必须与已发布笔记同库且路径不同')
      file = child(root,mocReceipt)
    } else {
      ensure(!moc && ['legacy-note-import-flow','batch-note-update-flow'].includes(meta.workflow_id)
        && meta.mode!=='migrate','该运行不支持批量发布')
      file = deliveryFor(root,draft,target,read(child(root,'delivery_plan.json')))
    }
  }
  if (stat(file)) {
    ensure(stat(file).isFile(),'发布回执路径已占用')
    const previous = read(file)
    ensure(previous.kind==='publication-v1' && previous.plan?.run===meta.run_id &&
      previous.plan?.draft===draft && phase!=='P7','发布回执路径已占用')
  }
  return {file,run:meta.run_id,phase,approval:meta.approved_publication,note}
}

// Bind the review code to the complete plan without duplicating note text.
export function reviewPlan(run,draft,text,target,original,{body,...refs}) {
  return {run,draft,draftHash:sha(text),target,original,outputHash:sha(body),...refs}
}
export const reviewCode = plan => sha(JSON.stringify(plan))

function verifyFiles(plan,changes=new Map()) {
  const check = (file,hash) => ensure(absolute(file)===file && digest(file)===hash,'发布文件已变化 '+file)
  check(plan.draft,plan.draftHash)
  check(plan.target,plan.outputHash)
  for (const asset of plan.assets) check(asset.to,asset.hash)
  for (const [file,hash] of plan.dependencies) {
    // Only a separately reviewed write from this run can supersede a dependency.
    const change = changes.get(file)
    check(file,change?.original===hash ? change.outputHash : hash)
  }
}

export function recordPublication(context,plan) {
  verifyFiles(plan)
  save(context.file,{kind:'publication-v1',publishedAt:new Date().toISOString(),review:reviewCode(plan),plan})
}

function reviewedReceipt(record,meta,draft) {
  const {kind,plan,review} = JSON.parse(record)
  ensure(kind==='publication-v1' && plan?.run===meta.run_id && plan.draft===draft &&
    reviewCode(plan)===review,'发布回执与运行、审阅码或草稿不一致 '+draft)
  return plan
}

export function verifyDeliveries(root,meta,items,readArtifact) {
  const changes = new Map()
  for (const {draft,target,name} of items) {
    ensure(stat(child(root,name))?.isFile(),'缺少发布回执，请用 note:publish --state 发布 '+draft+' → '+target)
    const plan = reviewedReceipt(readArtifact(name),meta,draft)
    ensure(plan.target===target,'发布回执与交付目标不一致 '+target)
    changes.set(target,plan)
  }
  for (const plan of changes.values()) verifyFiles(plan,changes)
}

export function checkMoc(note,plan) {
  ensure(note && plan.vault===note.vault && within(note.vault,plan.target) &&
    plan.target!==note.target && plan.mocLinks?.includes(note.target) &&
    plan.dependencies.some(([file,hash])=>file===note.target && hash===note.outputHash),
    'MOC 需使用相同的库根目录，并实际链接本次交付的笔记')
}

export function verifyPublication(root,meta,content,mocRecord) {
  const approval = meta.approved_publication
  const localReview = approval==='workspace-only' && meta.review_mode==='auto' &&
    meta.delivery_contract===1 && meta.auto_reviewed_phases?.split(',').includes('P6')
  ensure((meta.confirmed_phases?.split(',').includes('P6') || localReview) && approval,
    'P6 尚未确认。发布前仅检查草稿请用 workflow:check -- <状态文件> P6 --draft')
  ensure(meta.published_draft===sha(content),'P6 成稿已变化，请复核并重新确认')
  if (approval==='workspace-only') {
    ensure(!mocRecord,'仅工作区交付请跳过 P7')
    return
  }
  const file = receipt(root)
  ensure(stat(file)?.isFile(),'缺少发布回执，请用 note:publish --state 成功发布后再完成 P6')
  const {kind,plan} = read(file)
  ensure(kind==='publication-v1' && plan?.run===meta.run_id && plan.draft===child(root,'output/final_note.md') &&
    reviewCode(plan)===approval,'发布回执与用户确认的运行、草稿或目标不一致')
  const changes = new Map()
  if (mocRecord) {
    const moc = reviewedReceipt(mocRecord,meta,child(root,'output/moc_draft.md'))
    checkMoc(plan,moc)
    verifyFiles(moc)
    changes.set(moc.target,moc)
  }
  verifyFiles(plan,changes)
  return plan
}

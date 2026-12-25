import { dirname, isAbsolute, join } from 'node:path'
import { absolute, child, ensure, key, sha, within } from '../migration/storage.mjs'

// One decision per distinct output (merge -> one, split -> many).
export function deliveries(root,plan,drafts) {
  if (plan.mode==='workspace-only') {
    ensure(Object.keys(plan).length===1,'仅工作区交付不可同时指定外部目标')
    return []
  }
  ensure(plan.mode===undefined && Array.isArray(plan.items),'delivery_plan.json 需指定 workspace-only 或 items')
  const targets = new Set()
  const expected = new Set(drafts ?? plan.items.map(i=>i.draft))
  const external = []
  for (const {draft,target} of plan.items) {
    ensure(expected.delete(draft),'交付草稿重复或不在计划中 '+draft)
    if (target==='workspace-only') continue
    ensure(typeof target==='string' && isAbsolute(target) && target.endsWith('.md'),'请指定绝对交付路径 '+draft)
    const to = absolute(target)
    ensure(!within(root,to) && !within(join(dirname(root),'workflow-runs'),to) &&
      !targets.has(key(to)),'交付目标重复或与运行目录冲突 '+to)
    targets.add(key(to))
    external.push({draft:child(root,draft), target:to, name:'publication-'+sha(draft)+'.json'})
  }
  ensure(!expected.size,'交付计划遗漏草稿 '+[...expected].join(', '))
  return external
}

export function deliveryFor(root,draft,target,plan) {
  const item = deliveries(root,plan)
    .find(i=>i.draft===draft && i.target===target)
  ensure(item,'草稿和目标与 P2 交付计划不符')
  return child(root,item.name)
}

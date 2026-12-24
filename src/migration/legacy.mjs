import { load } from 'js-yaml'

const flows = {
  'learning-note-flow':{count:8,skip:'P7',modes:['outline','freeform']},
  'legacy-note-import-flow':{count:6,skip:'P4',modes:['standard','normalize','consolidate','migrate']},
  'batch-note-update-flow':{count:6,skip:'P3',modes:['standard']}
}
const header = /^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/
export function stateInfo(text) {
  try {
    const meta = load(text.match(header)?.[1]??'')
    const workflow = meta.workflow_id ?? meta.workflow
    const spec = flows[workflow]
    const old = !meta.workflow_id
    const markers = [...text.matchAll(/^> \[P(\d+)\] (⬜ 未开始|🔲 进行中|✅ 已完成|⏭️ 跳过)/gm)]
    const current = markers.findIndex(m=>/^(⬜|🔲)/.test(m[2]))
    const active = current<0 ? 'done' : 'P'+current
    const status = current<0 ? ['complete'] : markers[current][2].startsWith('🔲') ?
      ['in_progress','blocked'] : ['not_started','ready']
    if (spec?.count!==markers.length || ![1,2].includes(meta.workflow_version??1) ||
        (old && meta.workflow_version>1) || !spec.modes.includes(meta.mode) ||
        !/^[\p{L}\p{N}_-]+$/u.test(meta.project_slug??'') || meta.project_slug==='workflow-runs' ||
        active!==meta.current_phase || !status.includes(meta.current_status) ||
        markers.some((m,i)=>Number(m[1])!==i || (current>=0 && i>current && !m[2].startsWith('⬜'))))
      return null
    return {workflow,phase:active,slug:meta.project_slug,old}
  } catch { return null }
}

// The pre-named todo format used "workflow", lacked audit tables and did
// not require confirmation. Keep its markers and leave all approvals empty.
export function upgradeTodo(text,info) {
  const {workflow,slug} = info
  const learning = workflow==='learning-note-flow'
  const prefix = [
    'workflow_id: '+workflow, 'workflow_version: 1','state_file_type: workflow-run',
    'run_id: "imported-'+slug+'"','created_from: "todo.md"','confirmed_phases: ""',
    'skippable_phases: "'+flows[workflow].skip+'"',
    'mode_dependent_skips: "'+(learning?'P3,P4':'')+'"',
    'allowed_modes: "'+(learning?'outline,freeform':'')+'"',
    'mode_change_phase: "'+(learning?'P2':'')+'"'
  ]
  let result = text.replaceAll('\r\n','\n').replace(header,(_,original)=>{
    const existing = load(original)
    const extra = prefix.filter(line=>!Object.hasOwn(existing,line.split(':')[0]))
    return '---\n'+extra.join('\n')+'\n'+original+'\n---\n'
  })
  for (const [title,cols] of [['用户确认记录','阶段 | 确认内容 | 时间'],['跳过记录','阶段 | 确认内容 | 原因 | 时间'],
    ['异常记录','时间 | 阶段 | 问题描述 | 处理方式']]) {
    if (!result.includes('\n## '+title+'\n'))
      result+='\n\n## '+title+'\n\n| '+cols+' |\n|'+' --- |'.repeat(cols.split('|').length)+'\n'
  }
  const restored = stateInfo(result)
  if (!restored || restored.phase!==info.phase || restored.old) throw Error('旧工作流状态转换失败 '+slug)
  return result
}

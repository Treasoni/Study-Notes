import { python } from '../runtime.mjs'
import { spawnSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { readFileSync, readdirSync, realpathSync, lstatSync } from 'node:fs'
import { dirname, join, resolve } from 'node:path'
import { load } from 'js-yaml'
import { gate as migrationGate } from '../migration/workflow.mjs'
import { checkDraft } from '../quality/markdown.mjs'
import { sha } from '../migration/storage.mjs'
import { deliveries } from '../publishing/delivery.mjs'
import { mocReceipt, verifyDeliveries, verifyPublication } from '../publishing/receipt.mjs'
import { batchPlan, checkCoverage, checkLog, consolidationScope, inventoryRows } from './batch.mjs'

const files = {
  'learning-note-flow': [
    ['00_intent.md'], ['01_explore_result.md'], ['02_deep_research.md'],
    ['03_outline.md'], ['chapters/confirmed.md'], ['output/final_note.md'],
    ['output/final_note.md'], ['output/moc-report.md']
  ],
  'legacy-note-import-flow': [
    ['00_import_intent.md'], ['01_inventory.md', 'inventory.csv'], ['02_migration_plan.md'],
    ['03_batch_log.md'], ['updates/update_report.md'], ['04_import_report.md']
  ],
  'batch-note-update-flow': [
    ['00_batch_update_intent.md'], ['01_update_inventory.md', 'update_inventory.csv'],
    ['02_batch_update_plan.md'], ['shared_research/source_bank.md'],
    ['03_batch_update_log.md'], ['04_batch_update_report.md']
  ]
}

function requireValue(ok, message) {
  if (!ok) throw new Error(message)
}

function requireSections(text, names, file) {
  const sections = text.split(/^##[ \t]+(.+?)[ \t]*\r?$/gm)
  for (const name of names) {
    const i = sections.findIndex((value, index) => index % 2 === 1 && value === name)
    requireValue(i > 0 && /[\p{L}\p{N}]/u.test(sections[i + 1]?.replace(/\{[^}]*\}/g, '') ?? ''),
      file + ' 缺少有效内容：## ' + name)
  }
}

function chapterTitles(outline) {
  const count = Number(outline.match(/^>\s*章节数[：:]\s*(\d+)\s*$/m)?.[1])
  const titles = [...outline.matchAll(/^### 第[一二三四五六七八九十百零〇\d]+章[：:]\s*(.+)$/gm)]
    .map(m => m[1].trim())
  requireValue(count > 0 && count === titles.length && new Set(titles).size === count,
    '03_outline.md 章节数与不重复的章节标题不符')
  return titles
}

async function check(state, phase, action, choice) {
  const text = readFileSync(state, 'utf8')
  const header = text.match(/^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/)
  requireValue(header, '缺少状态文件 YAML')
  const meta = load(header[1])
  if (meta.workflow_version == null || Number(meta.workflow_version) === 1) return 'legacy'
  requireValue(Number(meta.workflow_version) === 2, '未知工作流版本')
  const strict = meta.review_contract===1
  requireValue(strict || meta.review_contract==null,'未知审阅协议')
  const modern = strict && meta.delivery_contract===1
  requireValue(modern || meta.delivery_contract==null,'未知交付协议')
  requireValue([undefined,'manual','auto'].includes(meta.review_mode),'未知审阅模式')
  const auto = modern && meta.review_mode==='auto' && meta.mode!=='migrate'
  const reviewed = p => auto && meta.auto_reviewed_phases?.split(',').includes(p)
  if (action==='review') {
    requireValue(auto && (phase!=='P6' || choice==='workspace-only'),'不允许自动审阅或外部发布')
    // Use the same evidence checks and artifact hashes for both review paths.
    action='confirm'
  }
  const flow = meta.workflow_id
  const spec = files[flow]
  requireValue(Array.isArray(spec), '未知工作流 ' + flow)
  const current = phase || (meta.current_phase === 'done' ? 'P' + (spec.length - 1) : meta.current_phase)
  const end = Number(current?.slice(1))
  requireValue(/^P\d+$/.test(current) && spec[end], '阶段参数无效')
  const organizing = action==='--organize'
  if (organizing) {
    requireValue(modern && flow==='legacy-note-import-flow' && meta.mode==='consolidate' &&
      current==='P5' && meta.current_phase==='done' && meta.current_status==='complete' &&
      (reviewed('P5') || meta.confirmed_phases?.split(',').includes('P5')),
      '文件夹整理需要已完成的新版整合运行')
  } else if (action) requireValue(current === meta.current_phase, '当前阶段不匹配')
  const slug = meta.project_slug
  requireValue(typeof slug === 'string' && /^[\p{L}\p{N}_-]+$/u.test(slug), '请先渲染有效的 project_slug')
  const workspace = realpathSync(dirname(dirname(resolve(state))))
  const root = join(workspace, slug)
  requireValue(realpathSync(root) === root, '项目目录不得指向工作区外部')
  const snapshot = createHash('sha256')
  snapshot.update(JSON.stringify([flow, slug, current, meta.mode]))
  if (meta.review_mode) snapshot.update(meta.review_mode)
  const read = file => {
    const path = join(root, file)
    requireValue(realpathSync(path) === path && lstatSync(path).isFile(), '需要普通文件 ' + file)
    const body = readFileSync(path, 'utf8')
    requireValue(body.trim(), '空文件 ' + file)
    snapshot.update(JSON.stringify([file, body]))
    return body
  }
  async function quality(file, content) {
    const issues = (await checkDraft(content, dirname(join(root,file)))).filter(f=>f.level==='error')
    requireValue(!issues.length, file+' '+issues.map(f=>'L'+f.line+' '+f.reason).join(', '))
  }
  const consolidating = flow==='legacy-note-import-flow' && meta.mode==='consolidate'
  const migrating = flow==='legacy-note-import-flow' && meta.mode==='migrate'
  if (flow==='legacy-note-import-flow') requireValue(['standard','normalize','consolidate','migrate'].includes(meta.mode), '无效的导入模式')
  const learning = flow === 'learning-note-flow'
  const free = learning && meta.mode === 'freeform'
  if (action==='--draft') requireValue(strict && learning && end===6 && meta.current_status==='in_progress',
    '--draft 只检查新版学习工作流进行中的 P6 草稿')
  if (learning) requireValue(free || meta.mode === 'outline', '无效的写作模式')
  const statuses = [...text.replace(/\r\n/g,'\n').matchAll(/^> \[(P\d+)\] (.+)$/gm)]
  requireValue(statuses.length === spec.length && statuses.every((m, i) => m[1] === 'P' + i),
    '阶段标记缺失、重复或顺序错误')
  if (organizing) requireValue(statuses[5][2].startsWith('✅'),'尚未完成 P5')
  const batch = flow==='batch-note-update-flow'
  const planned = strict && !learning && !consolidating && !migrating
  let titles, approvalHash, ids, entries, scope, outputs
  const planDelivery = drafts => {
    const raw = read('delivery_plan.json')
    outputs = deliveries(root,JSON.parse(raw),drafts)
    // Bind resolved targets too, in case a parent path changes after P2.
    return [raw,outputs]
  }
  const reconfirm = action==='reconfirm'
  if (reconfirm) requireValue(strict && learning && !free && [5,6].includes(end),
    '只能在新版大纲模式 P5 或 P6 复核章节')
  const resuming = action==='resume'
  if (resuming) requireValue(meta.current_status==='blocked' && statuses[end][2].startsWith('🔲'), '只能恢复当前阻塞阶段')
  // Incomplete current artifacts are expected on resume. Recheck every prerequisite.
  const preparing = action==='prepublish' && modern && (learning ? end===7 : end===5 && !migrating)
  const prerequisites = resuming || action==='skip' || reconfirm || preparing
  for (let i = 0; i <= (prerequisites ? end-1 : end); i++) {
    const status = statuses[i][2]
    const skipped = status.startsWith('⏭')
    if (skipped) {
      requireValue((free && [3, 4].includes(i)) || (learning && i === 7) ||
        (flow === 'legacy-note-import-flow' && i === 4) ||
        (flow === 'batch-note-update-flow' && i === 3), '禁止跳过 P' + i)
      continue
    }
    if (i < end) requireValue(status.startsWith('✅') && (meta.confirmed_phases.split(',').includes('P' + i) || reviewed('P'+i)),
      '未完成或未确认的前置阶段 P' + i)
    requireValue(!(free && [3, 4].includes(i)), '随性模式请显式 skip P' + i)
    const paths = auto && learning && i===4 ? ['chapters/reviewed.md'] : spec[i]
    const [file] = paths
    const [content,csv] = paths.map(read)
    if (strict && learning && i===6) {
      if (i===end && action==='confirm') {
        requireValue(choice==='workspace-only' || /^[a-f0-9]{64}$/.test(choice??''),
          '请在确认说明后指定发布审阅码或 workspace-only')
        approvalHash = choice+':'+sha(content)
      } else if (i<end || !['prepublish','--draft'].includes(action)) {
        let moc
        if (modern && end===7 && !statuses[7][2].startsWith('⏭')) {
          const hasReceipt = lstatSync(join(root,mocReceipt),{throwIfNoEntry:false})
          if (action==='skip') requireValue(!hasReceipt,'已执行 MOC 发布，不能跳过 P7')
          if (!prerequisites || (resuming && hasReceipt)) {
            requireValue(hasReceipt,'缺少 MOC 发布回执，请使用 note:publish --state 指定运行并加 --moc，或按用户决定跳过 P7')
            moc = read(mocReceipt)
          }
        }
        verifyPublication(root,meta,content,moc)
      }
      snapshot.update(JSON.stringify(['publication',approvalHash?.split(':')[0]??meta.approved_publication]))
    }
    if (learning && i === 5) {
      await quality(file, content)
      if (meta.learning_review === true) {
        const report = 'output/learning_review.md'
        requireSections(read(report), ['核心问题回顾','知识缺口'], report)
      }
    }
    if (!learning) {
      if ((planned || (modern && consolidating)) && i===1) {
        const rows = inventoryRows(csv)
        ids = new Set(rows.map(row=>row.id))
        if (consolidating) scope = consolidationScope(rows)
        else requireValue(new Set(rows.map(row=>row.path)).size===rows.length,'清单路径重复')
        const hash = scope ? sha(JSON.stringify([csv,[...scope]])) : sha(csv)
        if (i<end) requireValue(hash===meta.approved_inventory,'已确认的清单已改变')
        if (i===end && action==='confirm') approvalHash=hash
      }
      if (planned && i===2) {
        const manifest = read('batch_plan.json')
        entries = batchPlan(manifest,ids,batch)
        const parts = [meta.approved_inventory,content,manifest]
        if (modern) parts.push(planDelivery(entries.flatMap(item=>item.drafts)))
        const hash = sha(JSON.stringify(parts))
        if (i<end) requireValue(meta.approved_plan===hash,'批量计划已改变，请重新规划')
        if (i===end && action==='confirm') approvalHash=hash
        if (!batch && entries.some(e=>e.action==='update')) {
          requireValue(!(end===4 && action==='skip') && !statuses[4][2].startsWith('⏭'),
            '已计划 update，不能跳过 P4')
        }
      }
      if (migrating && i===2) {
        const hash = await migrationGate(state, read, end>=3, resuming && end===3)
        if (end>2) requireValue(meta.approved_plan===hash, '迁移计划已改变，请重新规划')
        if (end===2 && action==='confirm') approvalHash = hash
      }
      if (migrating && i===3) continue
      if (consolidating && i===2) {
        const manifest = read('consolidation/groups.json')
        const evidence = read('consolidation/groups.md')
        const proposal = JSON.parse(manifest)
        const groups = proposal.groups
        requireValue(Array.isArray(groups) && groups.length && groups.every(g=>
          /^[a-f0-9]{16}$/.test(g.id) && evidence.includes(g.id) && content.includes(g.id)),
          '迁移计划或证据未覆盖所有分组编号')
        const parts = [content,manifest,evidence]
        if (modern) {
          const file = 'consolidation/exclusions.json'
          const exclusions = lstatSync(join(root,file),{throwIfNoEntry:false}) ? read(file) : null
          checkCoverage(scope,proposal,exclusions)
          const delivery = planDelivery(groups.map(g=>'consolidation/'+g.id+'/merge_draft.md'))
          requireValue(outputs.every(item=>!scope.has(item.target)),'整合须保留原文，请使用独立目标')
          parts.push(meta.approved_inventory,exclusions,delivery)
        }
        const planHash = sha(JSON.stringify(parts))
        if (i<end) requireValue(meta.approved_plan===planHash, '整合计划已改变，请重新规划')
        if (i===end && action==='confirm') approvalHash = planHash
      }
      if (consolidating && i===3) {
        const result = spawnSync(python(),['-B', join(import.meta.dirname,'../knowledge/consolidate.py'),
          'check','--workspace',workspace,'--project',slug,'--final',...(auto?['--state',resolve(state)]:[])],
          { encoding:'utf8',maxBuffer:16*1024*1024 })
        requireValue(result.status===0, result.stderr || result.stdout || '知识整合检查失败')
        for (const group of JSON.parse(result.stdout).groups) {
          const prefix = 'consolidation/'+group.id+'/'
          requireValue(content.includes(group.id), '批次日志遗漏 '+group.id)
          for (const name of ['sources.json','changes.diff','approval.json']) read(prefix+name)
          const draft = prefix+'merge_draft.md'
          await quality(draft,read(draft))
        }
        continue
      }
      if (modern && i===5 && !migrating) verifyDeliveries(root,meta,outputs,read)
      const updates = planned && !batch && i===4 && entries.some(e=>e.action==='update')
      if ((!batch && i === 3) || (batch && i === 4) || updates) {
        const drafts = [...content.matchAll(/^- 草稿[：:] *(.+\.md)\s*$/gm)].map(m => m[1].trim())
        if (planned) checkLog(entries.filter(e=>batch || (e.action==='update')===updates),content,drafts)
        requireValue(drafts.length || content.includes('无待处理笔记'), file+' 需列出草稿路径或说明无待处理笔记')
        const results = []
        for (const path of drafts) {
          requireValue(!path.includes('\\') && !path.split('/').includes('..') && ((batch || updates) ? /^updates\/[^/]+\/updated_note\.md$/ : /^normalized\/.+\.md$/).test(path), '草稿目录不匹配')
          const body = read(path)
          await quality(path,body)
          results.push([path,sha(body),(batch || updates) ? sha(read(dirname(path)+'/update_report.md')) : null])
        }
        if (planned) {
          const hash = sha(JSON.stringify([content,results]))
          if (i<end) requireValue(hash===meta['approved_results_p'+i],'已确认的批次产物已改变 P'+i)
          if (i===end && action==='confirm') approvalHash=hash
        }
      }
      continue
    }
    if (i === 0) requireSections(content, ['核心问题','已有基础','重点深度','排除内容','期望篇幅','验收要求'], file)
    if (i === 0) read('overlap_intent.md')
    if (i === 1) requireSections(content, ['候选来源','方向选择'], file)
    if (i === 2) requireSections(content, ['来源清单','结论与来源','覆盖与缺口'], file)
    if (i === (free ? 2 : 3)) {
      read('overlap_outline.md')
      const sample = read('writing_sample.md')
      const size = [...sample.replace(/\s/gu, '')].length
      requireValue(size >= 300 && size <= 500, 'writing_sample.md 需 300–500 个非空白字符，当前 ' + size)
      const sampleHash = createHash('sha256').update(sample).digest('hex')
      if (i < end) requireValue(meta.approved_sample === sampleHash, '已确认样稿被修改，请恢复样稿或重新规划运行')
      if (modern && !free && i < end) requireValue(meta.approved_outline===sha(content),'已确认大纲被修改，请恢复大纲或重新规划运行')
      if (i === end && action === 'confirm') approvalHash = modern && !free ? sampleHash+':'+sha(content) : sampleHash
    }
    if (i === 3) titles = chapterTitles(content)
    if (i === 4) {
      const approved = [...content.matchAll(/^- \[[xX]\] (.+\.md)\s*$/gm)].map(m => m[1])
      const chapters = readdirSync(join(root,'chapters')).filter(f => /^\d+_.*\.md$/.test(f))
      requireValue(approved.length === titles.length && chapters.length === titles.length, '章节文件、清单与大纲数量不一致')
      const hashes = {}
      titles.forEach((title, index) => {
        const name = approved[index]
        requireValue(chapters.includes(name) && Number(name.split('_')[0]) === index + 1 &&
          name.slice(name.indexOf('_') + 1, -3) === title, '缺失或未确认的章节 ' + title)
        hashes[name]=sha(read('chapters/' + name))
      })
      if (strict && i===end && action==='confirm') approvalHash=JSON.stringify(hashes)
      if (strict && i<end) {
        const original = JSON.parse(meta.approved_chapters??'{}')
        requireValue(JSON.stringify(Object.keys(original))===JSON.stringify(approved),'已确认章节清单已改变')
        const changed = approved.filter(name=>hashes[name]!==original[name])
        if (reconfirm) {
          requireValue(changed.includes(choice),'请选择实际变化的已确认章节 '+changed.join(', '))
          original[choice] = hashes[choice]
          approvalHash = JSON.stringify(original)
        } else requireValue(!changed.length,'已确认章节已变化，请逐章复核后 '+(auto?'recheck ':'reconfirm ')+changed.join(', '))
      }
    }
  }
  const digest = snapshot.digest('hex')
  if (organizing || action === 'complete' || (action==='prepublish' && !preparing)) {
    const expected = reviewed(current) ? meta.reviewed_snapshot : meta.confirmed_snapshot
    requireValue(expected === digest, '产物或模式在审阅后有变动，请重新展示并 confirm 或重新自动审阅')
  }
  return approvalHash ? approvalHash + ' ' + digest : digest
}

const [state, phase, action, choice] = process.argv.slice(2)
try {
  requireValue(state, '用法：npm run workflow:check -- <state.workflow.md> [P0…P7]')
  const result = await check(state, phase, action, choice)
  if (action==='--draft') console.log('仅草稿检查通过，尚未核验发布结果')
  else if (action) console.log(result)
  else console.log(result === 'legacy' ? '旧运行沿用原状态机校验' : '阶段产物校验通过')
} catch (err) {
  console.error('workflow:check:', err.message)
  process.exitCode = 1
}

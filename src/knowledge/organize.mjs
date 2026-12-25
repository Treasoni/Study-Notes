// Apply a finished workspace-only consolidation without relaxing its P0–P5
// gates. The archived originals and receipt take over after the first write.
import fs from 'node:fs'
import { spawnSync } from 'node:child_process'
import { basename,dirname,join,relative,sep } from 'node:path'
import { parseArgs } from 'node:util'
import { load } from 'js-yaml'
import { absolute,child,ensure,json,key,read,sha,stat,within } from '../migration/storage.mjs'
import { withProject } from '../migration/workflow.mjs'
import { validate } from '../quality/markdown.mjs'
import { apply,recover } from './archive.mjs'
import { linkPlan } from './links.mjs'

function context({state,vault,scope,inspect}) {
  const text = fs.readFileSync(state,'utf8')
  const meta = load(text.split(/\r?\n---\r?\n/,1)[0])
  ensure(meta.workflow_id==='legacy-note-import-flow' && meta.mode==='consolidate' &&
    (inspect ? meta.current_phase==='P3' && meta.current_status==='in_progress' :
      meta.current_phase==='done' && meta.current_status==='complete') &&
    basename(dirname(state))==='workflow-runs' && basename(state)===meta.run_id+'.workflow.md' &&
    /^[\p{L}\p{N}_-]+$/u.test(meta.project_slug),inspect?'需要进行中的整合 P3':'需要已完成的整合运行')
  const workspace = dirname(dirname(state))
  const project = child(workspace,meta.project_slug)
  ensure(stat(vault)?.isDirectory() && stat(scope)?.isDirectory() &&
    (vault===scope || (within(vault,scope) && child(vault,relative(vault,scope).split(sep).join('/'))===scope)),
    '整理范围必须位于指定笔记库内')
  const folder = child(project,'consolidation')
  const integrated = stat(join(vault,'tools/study-system.commit'))?.isFile()
  const excluded = integrated ? new Set(['workspace','tools','src','tests','examples','docs',
    'agents.md','claude.md','readme.md','changelog.md','third_party.md','context.md']) : new Set()
  let archive = child(folder,'archive')
  if (integrated && workspace===join(vault,'workspace')) {
    // The vault also owns the workflow. Keep recoverable originals outside both.
    archive = child(dirname(vault),'Study-Notes-archive-'+sha(state).slice(0,20))
    ensure(!within(vault,archive),'请使用可在库外归档的笔记库')
  } else {
    ensure(!within(vault,project) && !within(project,vault) && !within(vault,state),
      '项目、归档目录和状态必须在库外')
  }
  ensure(!excluded.has(key(relative(vault,scope).split(sep)[0])),'整理范围不能指向工作区或工具目录')
  return {state,vault,scope,project,folder,inspect,archive,excluded}
}

function review({state,project,inspect}) {
  ensure(read(child(project,'delivery_plan.json')).mode==='workspace-only','仅允许工作区交付的整合运行')
  const phase = inspect ? ['P3'] : ['P5','--organize']
  const result = spawnSync(process.execPath,[join(import.meta.dirname,'../workflow/check.mjs'),state,...phase],
    {encoding:'utf8'})
  ensure(result.status===0 && (inspect || /^[a-f0-9]{64}$/.test(result.stdout.trim())),result.stderr||'整合复核未通过')
  return result.stdout.trim()
}

function inputs({folder,vault,scope}) {
  const drafts = new Map(),routes = new Map(),sources = new Map()
  const {groups} = read(child(folder,'groups.json'))
  for (const group of groups) {
    for (const source of group.sources) sources.set(source.path,source.sha256)
    const dir = child(folder,group.id)
    const mapping = read(child(dir,'sources.json'))
    const rows = mapping.sources
    if (rows.every(row=>!row.role || row.role==='keep')) continue
    ensure(rows.every(r=>['main','archive','keep'].includes(r.role)) &&
      rows.filter(r=>r.role==='main').length===1 && rows.some(r=>r.role==='archive'),
      '整理组需一个 main、至少一个 archive，并标明其余 keep '+group.id)
    function name(row) {
      const rel = relative(vault,row.path).split(sep).join('/')
      const local = relative(scope,row.path).split(sep).join('/')
      ensure(within(scope,row.path) && child(scope,local)===row.path && child(vault,rel)===row.path &&
        !rel.split('/').some(part=>part.startsWith('.')) && /\.md$/i.test(rel),
        '原件超出整理范围 '+row.path)
      return rel
    }
    const main = rows.find(r=>r.role==='main')
    const target = name(main)
    drafts.set(target,fs.readFileSync(child(dir,'merge_draft.md'),'utf8'))
    for (const row of rows) {
      const src = name(row)
      if (row.role==='keep') {
        ensure(['keep','link'].includes(row.action),'保留的来源需标注 keep 或 link '+src)
        continue
      }
      ensure(row.action==='merge' || (row.role==='archive' && row.action==='supplement'),
        '独立保留或仅关联的来源不能覆盖或归档 '+src)
      const section = row.role==='main' ? '' : row.section
      const renamed = row.anchors??{}
      ensure(typeof section==='string' && section===section.trim() && !Array.isArray(renamed) && typeof renamed==='object' &&
        Object.values(renamed).every(v=>typeof v==='string' && v.trim()),
        '归档来源需填写 section，anchors 应为标题或块的映射 '+src)
      routes.set(src,{target,section,anchors:renamed})
    }
  }
  ensure(drafts.size,'没有已审阅的整理组，请在分组审阅前明确标记 main 和 archive')
  return {drafts,routes,sources}
}

function showDiff(vault,change) {
  if (change.after===null || change.before===change.after) return
  const diff = spawnSync('git',['diff','--no-index','--no-ext-diff','--no-textconv','--no-color','--',
    child(vault,change.name),'-'],{input:change.body,stdio:['pipe','inherit','inherit']})
  ensure(!diff.error && [0,1].includes(diff.status),'无法显示差异 '+change.name)
}

async function execute(ctx,action,confirm) {
  const {state,vault,scope,archive} = ctx
  if (action==='verify' || action==='restore') return recover(archive,ctx,action,confirm)
  ensure(!stat(archive),'该运行已有归档，请用 verify 检查或用 restore 恢复')
  const snapshot = review(ctx)
  const {drafts,routes,sources} = inputs(ctx)
  const {changes,changedLinks,dependencies} = linkPlan(vault,routes,drafts,ctx.excluded)
  const bodies = new Map()
  for (const c of changes) {
    const file = child(vault,c.name)
    if (routes.has(c.name)) ensure(c.before===sources.get(file),'分组后原文已变化 '+c.name)
    if (c.kind==='main') {
      const errors = (await validate(c.body)).filter(f=>f.level==='error')
      ensure(!errors.length,c.name+' '+errors.map(f=>f.reason).join('，'))
    }
    c.mode = stat(file).mode & 0o777
    bodies.set(c.name,c.body)
  }
  const entries = changes.map(({body,...info})=>({...info,target:routes.get(info.name)?.target,
    section:routes.get(info.name)?.section}))
  const plan = {state,vault,scope,snapshot,changes:entries,changedLinks,dependencies}
  if (ctx.excluded.size) plan.archive = archive
  if (action==='preview' || action==='inspect') {
    for (const c of changes) showDiff(vault,c)
    return {vault,scope,archive,files:entries.map(({name,kind,target,section})=>({name,kind,target,section})),
      changedLinks,confirm:ctx.inspect ? undefined : sha(json(plan))}
  }
  ensure(snapshot===review(ctx),'整合产物已变化')
  // Re-read the vault after writing, before removing any source. A new
  // reference, even in a previously unmodified note, must not be stranded.
  apply(archive,plan,bodies,confirm,()=>{
    const written = new Map([...drafts.keys()].map(name=>[name,bodies.get(name)]))
    const result = linkPlan(vault,routes,written,ctx.excluded)
    ensure(!result.changedLinks.length,'出现新的待修复链接或重复重定向')
  })
  return {status:'complete',archive,archived:changes.filter(c=>c.kind==='archive').length,
    affectedLinks:changedLinks.length}
}

try {
  const {positionals,values} = parseArgs({allowPositionals:true,options:{
    state:{type:'string'},vault:{type:'string'},scope:{type:'string'},confirm:{type:'string'}
  }})
  const [action] = positionals
  ensure(positionals.length===1 && ['inspect','preview','apply','verify','restore'].includes(action) &&
    values.state && values.scope && values.vault && (!values.confirm || ['apply','restore'].includes(action)),
    '用法：npm run knowledge:organize -- inspect|preview|apply|verify|restore --state <状态> --vault <库根> --scope <目录> [--confirm <审阅码>]')
  const opts = {state:absolute(values.state),vault:absolute(values.vault),scope:absolute(values.scope),inspect:action==='inspect'}
  const result = await withProject(opts.state,opts.inspect?'P3':'done',
    ()=>execute(context(opts),action,values.confirm),()=>context(opts))
  console.log(json(result))
} catch (err) {
  console.error('文件夹整理失败：'+err.message)
  process.exitCode=1
}

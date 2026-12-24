import { withProject } from '../migration/workflow.mjs'
import { checkMoc, publicationContext, recordPublication, reviewCode, reviewPlan } from './receipt.mjs'
import { spawnSync } from 'node:child_process'
import fs from 'node:fs'
import { basename, dirname, join } from 'node:path'
import { parseArgs } from 'node:util'
import { validate } from '../quality/markdown.mjs'
import { absolute, child, digest, ensure, sha, identity, portableName, requireLinks, stat } from '../migration/storage.mjs'
import { planReferences } from './references.mjs'

function previewDiff(file,body) {
  const diff = spawnSync('git',['diff','--no-index','--no-ext-diff','--no-textconv','--no-color','--',file,'-'],
    {stdio:['pipe','inherit','inherit'],input:body})
  ensure(!diff.error && [0,1].includes(diff.status),'无法展示差异，请检查 Git 和文件路径')
}

function verifyInputs(plan,draft,text,target,original) {
  ensure(fs.readFileSync(draft,'utf8')===text,'审阅期间草稿变化，请重新预览')
  ensure(original ? digest(target)===original : !stat(target),'原文已变化，请重新预览')
  for (const [file,hash] of plan.dependencies)
    ensure(absolute(file)===file && digest(file)===hash,'引用已变化 '+file)
}

function backupOriginal(draft,target,original) {
  const folder=child(dirname(draft),'.study-backups')
  fs.mkdirSync(folder,{recursive:true,mode:0o700})
  const file=child(folder,original+'.md')
  if (!stat(file)) {
    const body=fs.readFileSync(target)
    ensure(sha(body)===original,'备份前原文发生变化')
    fs.writeFileSync(file,body,{flag:'wx',mode:0o600,flush:true})
  }
  ensure(digest(file)===original,'备份校验失败，未覆盖原文')
  console.log('原文备份 '+file)
}

function publish(plan,draft,text,target,original) {
  const folder=dirname(target)
  if (!original || plan.assets.some(a=>a.copy)) requireLinks(folder)
  const temp=fs.mkdtempSync(join(folder,'.study-publish-'))
  const created=[]
  let newDir
  try {
    const note = join(temp,'note')
    fs.writeFileSync(note,plan.body,{mode:stat(target)?.mode??0o600,flag:'wx',flush:true})
    for (const [i,asset] of plan.assets.entries()) {
      if (!asset.copy) continue
      const stage=join(temp,String(i))
      fs.copyFileSync(asset.from,stage,fs.constants.COPYFILE_EXCL)
      fs.chmodSync(stage,0o600)
      ensure(digest(stage)===asset.hash,'附件内容已变化 '+asset.from)
      const dir=child(folder,'assets')
      if (!stat(dir)) {
        fs.mkdirSync(dir,{mode:0o700})
        newDir=identity(stat(dir))
      }
      fs.linkSync(stage,asset.to)
      created.push({...asset,id:identity(stat(stage))})
    }
    if (original) backupOriginal(draft,target,original)
    verifyInputs(plan,draft,text,target,original)
    for (const asset of plan.assets)
      ensure(absolute(asset.to)===asset.to && digest(asset.to)===asset.hash,'目标附件不一致 '+asset.to)
    // Commit the note last, once every reference has a verified destination.
    if (original) fs.renameSync(note,target)
    else fs.linkSync(note,target)
  } catch (err) {
    for (const {to,id,hash} of created) {
      try {
        if (absolute(to)===to && identity(stat(to))===id && digest(to)===hash) fs.unlinkSync(to)
      } catch { console.error('请检查保留的附件 '+to) }
    }
    if (newDir) {
      try {
        const dir=child(folder,'assets')
        if (identity(stat(dir))===newDir) fs.rmdirSync(dir)
      } catch { /* Do not remove another writer's files. */ }
    }
    throw err
  } finally { fs.rmSync(temp,{recursive:true,force:true}) }
}

try {
  const {values,positionals} = parseArgs({allowPositionals:true,options:{
    state:{type:'string'},moc:{type:'boolean'},'use-target':{type:'string',multiple:true},
    to:{type:'string'}, confirm:{type:'string'}, replace:{type:'string'}, baseline:{type:'string'},
    vault:{type:'string'},'source-root':{type:'string'},'allow-missing':{type:'boolean'}
  }})
  ensure(positionals.length===1 && values.to?.endsWith('.md'),
    '用法：npm run note:publish -- <草稿.md> --to <目标.md> [--baseline 编辑前副本] [--source-root <来源目录>] [--vault <库根目录>] [--state 运行文件 [--moc]] [--use-target 关联笔记] [--confirm 审阅码] [--replace 原文码]')
  const draft=absolute(positionals[0]), target=absolute(values.to)
  ensure(draft!==target && stat(draft)?.isFile() && stat(dirname(target))?.isDirectory(),'草稿与目标须不同，目标父目录须存在')
  ensure(portableName(basename(target)),'目标文件名不兼容，请调整名称')
  ensure(!values.moc || values.state,'--moc 需要指定 --state')
  const getContext = path => publicationContext(path,draft,target,values.moc)
  const context = values.state ? getContext(values.state) : null
  const original = stat(target) ? digest(target) : undefined
  if (values.baseline!==undefined) {
    const baseline = absolute(values.baseline)
    ensure(baseline!==target && digest(baseline)===original,'原文自编辑开始后已变化，请重新融合最新版本')
  }
  const text=fs.readFileSync(draft,'utf8')
  const plan=planReferences(text,draft,target,values)
  const issues=await validate(plan.body)
  for (const issue of issues) console.error(issue.level,issue.line,issue.reason,issue.fix)
  ensure(!issues.some(issue=>issue.level==='error'),'草稿检查失败，禁止发布')
  for (const warning of plan.warnings) console.error('引用警告 '+warning)
  const reviewed=reviewPlan(context?.run,draft,text,target,original,plan)
  if (context?.note) checkMoc(context.note,reviewed)
  const review=reviewCode(reviewed)
  if (!values.confirm) {
    for (const {from,to,copy,hash} of plan.assets)
      console.log((copy?'复制附件 ':'复用附件 ')+from+' → '+to+' ('+hash.slice(0,12)+')')
    if (original || text!==plan.body) previewDiff(original ? target : draft,plan.body)
    verifyInputs(plan,draft,text,target,original)
    console.log('仅预览，尚未发布。确认草稿与目标后使用 --confirm '+review)
    if (original) console.log('另行确认覆盖原文后追加 --replace '+original)
  } else {
    ensure(values.confirm===review && values.replace===original,'缺少覆盖确认，或草稿、附件、目标有变化，请重新审阅')
    await withProject(values.state,context?.phase,()=>{
      if (context) {
        const current=getContext(values.state)
        ensure(current.run===context.run && current.file===context.file,'运行已变化，请重新预览')
        if (current.phase==='P6') ensure(current.approval===review,'请先用本次审阅码 confirm P6')
        if (current.note) checkMoc(current.note,reviewed)
        const gate=spawnSync(process.execPath,[join(import.meta.dirname,'../workflow/check.mjs'),
          values.state,current.phase,'prepublish'],{encoding:'utf8'})
        ensure(gate.status===0,gate.stderr || '工作流尚未确认')
      }
      publish(plan,draft,text,target,original)
      if (context) recordPublication(context,reviewed)
    },getContext)
    console.log('已发布 '+target)
  }
} catch (e) { console.error(e.message);process.exitCode=1 }

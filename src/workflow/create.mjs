import { portableName, requireLinks } from '../migration/storage.mjs'
import { python } from '../runtime.mjs'
import { existsSync, lstatSync, mkdirSync, readFileSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { execFileSync } from 'node:child_process'
import { load } from 'js-yaml'

// Creation is exclusive. The parent resumes an existing run only after inspecting its state.
try {
  const [flow, topic, slug, id = slug] = process.argv.slice(2)
  if (!/^[a-z0-9-]+$/.test(flow ?? '') || !topic?.trim() || /[\r\n]/.test(topic) ||
      ![slug,id].every(value => portableName(value) && /^[\p{L}\p{N}_-]+$/u.test(value ?? '')) || slug.toLowerCase() === 'workflow-runs')
    throw Error('用法：node src/workflow/create.mjs <workflow_id> <单行主题> <project_slug> [run_id]')
  const template = readFileSync(join('.ai/workflows',flow,'state-template.md'),'utf8')
  const workspace = resolve(process.env.WORKSPACE_PATH || execFileSync(python(),['-B','src/study_paths.py','workspace'],{encoding:'utf8'}).trimEnd())
  const runs = join(workspace,'workflow-runs')
  const project = join(workspace,slug)
  const state = join(runs,id+'.workflow.md')
  if ([runs,project].some(path => lstatSync(path,{throwIfNoEntry:false})?.isSymbolicLink()))
    throw Error('运行和项目目录不能是链接')
  if (existsSync(state)) throw Error('已有运行，请核对状态后恢复：'+state)

  const date = new Date().toLocaleDateString('sv-SE')
  const params = {topic, project_slug:slug, run_id:id, date}
  // Quoted YAML placeholders need escaping. Use the original topic in the visible text.
  const text = template.replace(/"\{(topic|project_slug|run_id|date)\}"|\{(topic|project_slug|run_id|date)\}/g,
    (_,quoted,plain) => quoted ? JSON.stringify(params[quoted]) : params[plain])
  const meta = load(text.split(/\r?\n---\r?\n/,1)[0])
  if (meta.workflow_id!==flow || meta.workflow_version!==2 || meta.topic!==topic ||
      meta.project_slug!==slug || meta.run_id!==id) throw Error('工作流模板与输入不一致')
  mkdirSync(runs,{recursive:true})
  requireLinks(runs)
  execFileSync(python(),['-B',join(import.meta.dirname,'guard.py'),'create',state],
    {input:text,stdio:['pipe','inherit','inherit']})
  console.log(state)
} catch (e) {
  console.error(e.message)
  process.exitCode = 1
}

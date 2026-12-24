import { existsSync, readFileSync, readdirSync } from 'node:fs'
import { join } from 'node:path'
import { python, run, windows } from './runtime.mjs'

const [command,...args]=process.argv.slice(2)
const node=(...argv)=>run(process.execPath,argv)
const py=(...argv)=>run(python(),['-B',...argv])
const scripts={
  'study:init':['src/study.py','init'],'study:update':['src/study.py','update'],
  'study:paths':['src/study_paths.py'],'study:release':['src/study.py','release'],
  'study:export':['src/export.py'],'study:doctor':['src/doctor.py'],
  'knowledge:group':['src/knowledge/consolidate.py','group'],
  'knowledge:check':['src/knowledge/consolidate.py','check'],
  'knowledge:index':['src/knowledge/index.py','index'],'knowledge:search':['src/knowledge/index.py','search'],
  'knowledge:merge':['src/knowledge/merge.py'],'workflow:state':['src/workflow/guard.py','transition'],
  'workflow:routing':['.ai/scripts/routing.py'],'research:fetch':['src/research/fetch.py']
}

function sync(action) {
  if (!['sync','preview','check'].includes(action)) throw Error('未知同步操作')
  const pkg = name => JSON.parse(readFileSync(name,'utf8'))
  const root = 'node_modules/rulesync'
  const expected = pkg('package.json').devDependencies.rulesync
  if (!existsSync(join(root,'package.json'))) throw Error('缺少本地 Rulesync，请运行 npm run ai:setup')
  const {bin,version} = pkg(join(root,'package.json'))
  if (version!==expected) throw Error('Rulesync 版本与项目锁定值不一致，请运行 npm run ai:setup')
  const entry = typeof bin==='string' ? bin : bin?.rulesync
  if (!entry || !existsSync(join(root,entry))) throw Error('Rulesync 缺少 CLI 入口，请检查安装和版本')
  const cli = join(root,entry)
  py('.ai/scripts/validate_portability.py','--root','.')
  py('.ai/scripts/sync-skill-registry.py',...({sync:[],preview:['--dry-run'],check:['--check']}[action]))
  if(action!=='check') py('.ai/scripts/routing.py',...action==='preview'?['--preview']:[])
  node(cli,'generate','--strict',...({sync:[],preview:['--dry-run'],check:['--check']}[action]))
  if(action==='check'){
    node(cli,'doctor','--strict')
    py('.ai/scripts/routing.py','--check','--health')
    py('.ai/platform/manifest-registry.py','--root','.','validate')
    py('.ai/scripts/check-memory.py')
  }
}

try {
  if (Object.hasOwn(scripts,command)) {
    if (command==='study:init') py('src/doctor.py','--init',...args)
    const [file,...options]=scripts[command]
    py(join(import.meta.dirname,'..',file),...options,...args)
  } else if (command==='python') py(...args)
  else if (command==='ai:setup'){
    if (!process.env.npm_execpath) throw Error('请通过 npm run ai:setup 安装')
    node(process.env.npm_execpath,'ci','--ignore-scripts','--no-audit','--no-fund')
    sync('sync')
    sync('check')
  } else if(command?.startsWith('ai:')) sync(command.slice(3))
  else if(['research:setup','research:test','research:crawl'].includes(command)) {
    run(python(true),['-B','src/research/environment.py',command.slice(9),...args])
  } else if(command==='test') {
    delete process.env.WORKSPACE_PATH
    sync('check')
    py('-m','unittest','discover','-s','tests','-p','test_*.py')
    const tests=readdirSync('tests').filter(f=>f.endsWith('.test.mjs') &&
      !(windows && f==='templates.test.mjs')).map(f=>join('tests',f))
    node('--test',...tests)
    if (!windows) run('bash',['tests/run.sh','--maintenance'])
    else console.log('模板安装器、Shell 兼容入口及维护者审计由 Unix 任务验证。')
    console.log('All Study System validations passed.')
  } else throw Error('未知命令 '+command)
} catch (err) {
  if(command==='study:doctor' && args.includes('--json'))
    console.log(JSON.stringify({ready:false,platform:process.platform,checks:{Python:{status:'FAIL',detail:err.message}}}))
  else console.error(err.message)
  process.exitCode=1
}

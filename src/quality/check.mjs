import { parseArgs } from 'node:util'
import { dirname, resolve } from 'node:path'
import { existsSync, lstatSync, readFileSync, writeFileSync } from 'node:fs'
import { checkDraft } from './markdown.mjs'
import { preview } from './preview.mjs'

try {
  const {values,positionals} = parseArgs({allowPositionals:true, options:{
    report:{type:'string'},'preview-vault':{type:'string'}, screenshot:{type:'string'}, json:{type:'boolean'}
  }})
  if (positionals.length!==1) throw Error('用法：npm run note:check -- <草稿.md> [--report 报告.md] [--preview-vault 测试库 --screenshot 截图.png]')
  const file = positionals[0]
  const text = readFileSync(file,'utf8')
  const findings = await checkDraft(text,dirname(file))
  const errors = findings.filter(f=>f.level==='error').length
  const rendering = values['preview-vault'] && !errors ?
    await preview(text,values['preview-vault'],resolve(values.screenshot || 'preview.png')) :
    '未完成真实渲染验证（仅静态检查）'
  const report = ['# 笔记质量报告', '', file, '', ...findings.map(f =>
    '- '+f.level+' '+file+':'+f.line+' ['+f.rule+'] '+f.reason+'。建议'+f.fix+'。'),
    '', errors+' 项错误，'+(findings.length-errors)+' 项警告', rendering, ''].join('\n')
  console.log(values.json ? JSON.stringify({file,findings,errors,rendering}) : report)
  if (values.report) {
    if (lstatSync(values.report, {throwIfNoEntry:false})?.isSymbolicLink()) throw Error('报告路径不能是符号链接')
    if (existsSync(values.report) && !readFileSync(values.report,'utf8').startsWith('# 笔记质量报告\n\n'+file+'\n'))
      throw Error('报告路径已占用')
    if (resolve(values.report)===resolve(file)) throw Error('报告路径与草稿冲突')
    writeFileSync(values.report, report)
  }
  if (errors) process.exitCode = 1
} catch (e) {
  console.error(e.message)
  process.exitCode = 2
}

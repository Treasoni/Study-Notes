import { maskComments } from '../markdown/references.mjs'
import { localFindings } from '../publishing/references.mjs'
import MarkdownIt from 'markdown-it'
import { load } from 'js-yaml'
import { existsSync } from 'node:fs'
import { join } from 'node:path'

const parser = new MarkdownIt()
let engine
async function parseMermaid(code) {
  if (!engine) {
    const { JSDOM } = await import('jsdom')
    globalThis.window = new JSDOM('').window
    globalThis.document = window.document
    engine = (await import('mermaid')).default
    engine.initialize({ startOnLoad:false, securityLevel:'strict' })
  }
  return engine.parse(code, { suppressErrors:true })
}

export async function checkDraft(text, directory) {
  const findings = await validate(text, directory)
  findings.push(...localFindings(text,directory))
  return findings.sort((a,b)=>a.line-b.line)
}

export async function validate(text, directory) {
  const lines = text.replace(/^\uFEFF/, '').split(/\r?\n/)
  const findings = []
  const flag = (i, rule, reason, fix, level = 'error') =>
    findings.push({line:i+1, rule, reason, fix, level})
  let start = 0
  if (lines[0] === '---') {
    const end = lines.indexOf('---',1)
    if (end < 0) flag(0,'yaml','属性区未闭合','补全独立的 --- 行')
    else {
      start = end + 1
      try {
        const properties = load(lines.slice(1,end).join('\n'))
        if (!properties || typeof properties !== 'object' || Array.isArray(properties))
          flag(0,'yaml','属性区不是键值表','使用 title: 标题 等属性')
      } catch (error) {
        flag(1+(error.mark?.line ?? 0),'yaml',error.reason ?? 'YAML 无效','检查缩进、重复属性与引号')
      }
    }
  }
  const body = lines.slice(start).join('\n')
  if (!body.trim()) flag(start,'body','缺少正文','补充笔记正文')
  const ignore = new Set()
  const definitions = new Set()
  const references = []
  const headings = new Set()
  let previous = 0
  for (const token of parser.parse(body,{})) {
    if (!token.map) continue
    const [a,b] = token.map.map(i=>i+start)
    if (token.type === 'heading_open') {
      const level = Number(token.tag[1])
      if (previous && level > previous + 1) flag(a,'heading','标题层级跳跃','检查章节结构','warning')
      previous = level
      headings.add(lines[a].replace(/^#+\s*/, '').trim())
    }
    if (token.type === 'fence' || token.type === 'code_block') {
      for (let j=a;j<b;j++) ignore.add(j)
      if (token.type !== 'fence') continue
      const close = lines[b-1].replace(/^(?:\s*>\s*)*/, '').trim()
      if (b-a < 2 || !close.startsWith(token.markup) || [...close].some(c=>c!==token.markup[0]))
        flag(a,'fence','代码块未闭合','使用相同标记和足够长度的结束围栏')
      if (!token.info.trim()) flag(a,'language','代码块未指定语言','补充语言或 text','warning')
      if (token.info.trim().toLowerCase() === 'mermaid') {
        let valid = false
        try { valid = await parseMermaid(token.content) }
        catch (e) { flag(a,'mermaid',e.message.split('\n')[0],'检查 Mermaid 依赖和图表语法');continue }
        if (!valid) flag(a,'mermaid','图表无法解析','检查图类型、连接符和节点引号')
      }
    }
    if (token.type === 'table_open') {
      const cells = row => row.trim().replace(/^\|/,'').replace(/(?<!\\)\|$/,'').split(/(?<!\\)\|/).length
      const count = cells(lines[a])
      for (let j=a+1;j<b;j++) if (cells(lines[j]) !== count)
        flag(j,'table','表格列数不一致','检查分隔符，表格内双链的竖线需要转义')
    }
  }
  const visible = maskComments(lines,ignore,start)
  let display = null
  for (let i=start;i<lines.length;i++) {
    if (ignore.has(i)) continue
    const line = visible[i].replace(/(`+).*?\1/g,'').replace(/\\([$\[\]])/g,' ')
    if (/^(\s*>\s*)*\s*\[!(?!\[)/.test(line) && !/^(?:\s*>\s*)+\[![\w-]+\][+-]?(?:\s|$)/.test(line))
      flag(i,'callout','Callout 头部格式异常','使用 > [!note] 标题')
    if (/\|/.test(line) && /^(?:\s*\|)?\s*:?-+:?\s*\|[\s|:-]+$/.test(line) && i > start) {
      if (line.split('|').some(c => c.trim() && !/^:?-{2,}:?$/.test(c.trim())))
        flag(i,'table','表格分隔行无效','每列至少两个连字符')
      const count = row => row.replace(/\\\|/g,'').trim().replace(/^\||\|$/g,'').split('|').length
      if (count(line) !== count(lines[i-1])) flag(i,'table','表头列数不匹配','使表头和分隔行列数相同')
    }
    for (const m of line.matchAll(/\[\^([^\]]+)\]/g)) {
      const id = m[1]
      if (!line.slice(0,m.index).trim() && line[m.index+m[0].length] === ':') {
        if (definitions.has(id)) flag(i,'footnote','脚注标识重复','给每章脚注增加独立前缀')
        definitions.add(id)
      } else references.push([i,id])
    }
    const rest = line.replace(/\[\[([^\[\]]*)\]\]/g,(_,target) => {
      const link = target.split(/\\?\|/)[0].trim()
      if (!link || link==='#') flag(i,'wikilink','双链目标为空','填写笔记或标题')
      else if (link.startsWith('#') && !headings.has(link.slice(1)))
        flag(i,'wikilink','未找到本页标题','检查标题文字','warning')
      else if (directory && !link.startsWith('#')) {
        const name = link.split('#')[0]
        if (!existsSync(join(directory,name)) && !existsSync(join(directory,name+'.md')))
          flag(i,'wikilink','当前目录未找到目标','在 vault 中核对别名或跨目录链接','warning')
      }
      return ''
    })
    // Inline and reference-style Markdown labels can both end in two brackets.
    if (/\[\[|\]\](?![(\[])/.test(rest)) flag(i,'wikilink','双链括号不配对','使用 [[笔记名]]')
    if (/\[[^\]]+\]\([^)]*$/.test(rest)) flag(i,'link','Markdown 链接疑似未闭合','检查链接括号','warning')
    let singles = 0
    for (const m of line.matchAll(/\$\$|\$/g)) {
      if (m[0]==='$$') display = display === null ? i : null
      else if (display===null) singles++
    }
    if (singles%2 && !/\$\d/.test(line)) flag(i,'math','行内公式分隔符可能不配对','核对 $，普通美元符号请转义','warning')
  }
  if (display!==null) flag(display,'math','块公式未闭合','补全配对的 $$')
  for (const [i,id] of references) if (!definitions.has(id))
    flag(i,'footnote','脚注缺少定义 '+id,'补充对应脚注或移除引用')
  return findings.sort((a,b)=>a.line-b.line)
}

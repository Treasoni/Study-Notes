import { dump, load } from 'js-yaml'
import MarkdownIt from 'markdown-it'
import { rewriteReferences } from '../markdown/references.mjs'
import { posix as path } from 'node:path'
import { key } from './storage.mjs'

const parser = new MarkdownIt()
const project = file => file.match(/^workspace\/([^/]+)\//i)?.[1]
const withoutExt = name => name.replace(/\.md$/i,'')
const cleanLabel = value => String(value).replace(/[\r\n\[\]\\|]/g,' ').trim()
export function properties(text, file) {
  const original = text.replace(/^\uFEFF/,'')
  const header = original.match(/^---\r?\n([\s\S]*?)^---(?:\r?\n|$)/m)
  const has = /^---\r?\n/.test(original)
  if (has && (!header || header.index!==0)) throw Error('属性区未闭合')
  const yaml = has ? header[1] : ''
  const fields = yaml.trim() ? load(yaml) : {}
  if (!fields || typeof fields!=='object' || Array.isArray(fields)) throw Error('属性区不是键值表')
  const body = has ? original.slice(header[0].length) : original
  const tokens = parser.parse(body,{})
  const headings = tokens.filter(t=>t.type==='heading_open')
  const h1 = headings.find(t=>t.tag==='h1')
  const title = cleanLabel((typeof fields.title==='string' && fields.title.trim()) ||
    (h1 && tokens[tokens.indexOf(h1)+1].content) || withoutExt(path.basename(file)))
  return {body,yaml,fields,tokens,has,h1,title:title || '未命名',headingCount:headings.length}
}

export function indexLinks(items,type='vault',onMatch) {
  const full = new Map(), aliases = new Map()
  const add = (index,name,item) => {
    if (!name) return
    const k = key(name)
    if (!index.has(k)) index.set(k,new Set())
    index.get(k).add(item)
  }
  for (const item of items) {
    if (!['note','asset'].includes(item.kind)) continue
    add(full,item.from,item)
    if (item.kind==='note') add(full,withoutExt(item.from),item)
    for (const alias of [path.basename(item.from),path.basename(withoutExt(item.from)),item.title,...(item.aliases??[])])
      add(aliases,alias,item)
  }
  return (item,raw,wiki,issues) => {
    const target = raw.trim()
    if (!target || /^(?:#|[a-z][\w+.-]*:|\/\/)/i.test(target)) return raw
    const [base] = target.split(/[#?]/)
    const suffix = target.slice(base.length)
    let name
    try { name = decodeURIComponent(base) } catch { name = base }
    const root = path.normalize(name.replace(/^\//,''))
    const local = name.startsWith('/') ? root : path.join(path.dirname(item.from),name)
    // A legacy project can contain multiple independent vault roots.
    const scope = type==='legacy-project' && item.from.match(/^(?:vault|notes|(?:workspace\/(?:[^/]+\/)?)?output)\//i)?.[0]
    const candidates = (index,name) => {
      const hits = index.get(key(name))
      if (!hits || type!=='legacy-project') return hits
      const selected = [...hits].filter(f=>!project(f.from) || project(f.from)===project(item.from))
      if (selected.length) return new Set(selected)
    }
    const fromRoot = () => (scope && candidates(full,scope+root)) || candidates(full,root)
    let matches = name.startsWith('/') ? fromRoot() : candidates(full,local)
    if (wiki) {
      if (name.includes('/') && !name.startsWith('.')) matches = fromRoot() ?? matches
      if (!name.includes('/')) matches ??= candidates(aliases,name)
    }
    if (matches?.size!==1) {
      issues.add((matches ? '链接有歧义 ' : '未定位链接 ')+target)
      return raw
    }
    const [match] = matches
    if (onMatch) {
      onMatch(item,match)
      return raw
    }
    const dest = match.to
    if (wiki) return withoutExt(dest.slice('vault/'.length))+suffix
    const url = path.relative(path.dirname(item.to),dest)
      .split('/').map(part=>encodeURIComponent(part).replaceAll('(','%28').replaceAll(')','%29')).join('/')
    return url+suffix
  }
}

export function normalize(text, item, project, lookup) {
  const {body,yaml,fields,tokens,h1,title} = properties(text,item.from)
  const issues = new Set()
  const rewritten = rewriteReferences(body,(url,{wiki})=>lookup(item,url,wiki,issues),{tokens,addLanguage:true})
  const date = item.modified.slice(0,10)
  const add = {title,tags:['旧笔记'],created:date,updated:date,status:'draft',
    source_project:project,source_note_path:item.from}
  for (const name of Object.keys(add)) if (Object.hasOwn(fields,name)) delete add[name]
  // Append missing properties only, keeping comments, dates and custom YAML intact.
  const extra = Object.keys(add).length ? dump(add,{lineWidth:-1}) : ''
  const heading = h1 ? '' : '# '+title+'\n\n'
  const metadata = /^\s*\{/.test(yaml) ? dump({...fields,...add},{lineWidth:-1}) : yaml+extra
  const content = '---\n'+metadata+'---\n'+heading+rewritten
  return {content,issues:[...issues]}
}

export function moc(items) {
  return '# 迁移索引\n\n'+items.filter(i=>i.kind==='note')
    .map(i=>'- [['+withoutExt(i.to.slice('vault/'.length))+'|'+cleanLabel(i.title)+']]').join('\n')+'\n'
}

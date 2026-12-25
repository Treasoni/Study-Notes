// A read-only view of a vault before and after a proposed consolidation.
// Paths in both views are vault-relative, with forward slashes on every OS.
import fs from 'node:fs'
import { posix as path } from 'node:path'
import MarkdownIt from 'markdown-it'
import { maskComments, rewriteReferences } from '../markdown/references.mjs'
import { child, digest, ensure, key, sha } from '../migration/storage.mjs'

const parser = new MarkdownIt()
const frontmatter = /^\uFEFF?---\r?\n[\s\S]*?\r?\n---(?:\r?\n|$)/
const note = name => /\.(md|markdown)$/i.test(name)
const stem = name => name.replace(/\.md$/i,'')
const decode = text => { try { return decodeURIComponent(text) } catch { return text } }
const encode = text => encodeURIComponent(text).replaceAll('(','%28').replaceAll(')','%29')

function anchors(body) {
  const lines = body.replace(frontmatter,'').split(/\r?\n/)
  const skip = new Set()
  for (const token of parser.parse(lines.join('\n'),{})) {
    if (token.type==='fence' || token.type==='code_block')
      for (let i=token.map[0];i<token.map[1];i++) skip.add(i)
  }
  const visible = maskComments(lines,skip)
  const counts = new Map()
  function add(name) {
    const k = key(name.trim())
    counts.set(k,(counts.get(k)??0)+1)
  }
  const tokens = parser.parse(visible.join('\n'),{})
  for (const [i,token] of tokens.entries()) {
    if (token.type==='heading_open') add(tokens[i+1].content)
  }
  visible.forEach((line,i)=>{
    const id = line.match(/(?:^|\s)(\^[\w-]+)\s*$/)
    if (id && !skip.has(i)) add(id[1])
  })
  return counts
}

function inventory(vault,excluded) {
  const paths = new Map(), names = new Map()
  function walk(dir,prefix) {
    for (const f of fs.readdirSync(dir,{withFileTypes:true})) {
      if (f.name.startsWith('.') || f.name==='node_modules' || (!prefix && excluded.has(key(f.name)))) continue
      const name = prefix+f.name
      ensure(!f.isSymbolicLink(),'库内链接目录或文件需要单独核对 '+name)
      if (f.isDirectory()) walk(child(vault,name),name+'/')
      if (!f.isFile()) continue
      ensure(!paths.has(key(name)),'库内文件名大小写或规范化冲突 '+name)
      paths.set(key(name),name)
      const k = key(f.name)
      if (!names.has(k)) names.set(k,[])
      names.get(k).push(name)
    }
  }
  walk(vault,'')
  function candidates(from,raw,wiki) {
    if (!raw) return [from]
    const name = raw.replace(/^\/+/,'')
    const options = note(name) ? [name] : [name,name+'.md']
    const relative = raw.startsWith('.') || (!wiki && !raw.startsWith('/'))
    if (relative) {
      const hits = options.map(p=>paths.get(key(path.join(path.dirname(from),p)))).filter(Boolean)
      if (hits.length || raw.startsWith('.')) return hits
    }
    if (raw.startsWith('/') || name.includes('/')) {
      const exact = options.map(p=>paths.get(key(p))).filter(Boolean)
      if (exact.length || raw.startsWith('/')) return exact
    }
    return options.flatMap(p=>(names.get(key(path.basename(p)))??[])
      .filter(hit=>!p.includes('/') || key(hit).endsWith('/'+key(p))))
  }
  return {files:[...paths.values()].sort(),candidates}
}

function destination(from,to,fragment,query,wiki) {
  if (wiki) {
    ensure(!/[#?[\]|^\\]/.test(to) && !/[[\]|\\]/.test(fragment),'无法安全生成双链 '+to)
    return stem(to)+query+(fragment ? '#'+fragment : '')
  }
  const rel = path.relative(path.dirname(from),to)
  return rel.split('/').map(encode).join('/')+query+(fragment ? '#'+encode(fragment).replace(/^%5E/,'^') : '')
}

// routes maps only main/archived notes. An ordinary neighbour is never
// a merge candidate, even if it has a reference to one of these notes.
export function linkPlan(vault,routes,drafts,excluded=new Set()) {
  const {files,candidates} = inventory(vault,excluded)
  const dependencies = new Map(), changes = [], headingCache = new Map()
  const changedLinks = [], requiredAssets = new Map(), usedAssets = new Map()
  const watched = new Set([...routes.keys()].map(p=>key(stem(path.basename(p)))))
  const load = name => {
    const bytes = fs.readFileSync(child(vault,name))
    const text = bytes.toString('utf8')
    ensure(bytes.equals(Buffer.from(text)),'请先核对文件编码 '+name)
    return text
  }
  function checkAnchor(target,fragment,where) {
    if (!fragment || !note(target)) return
    if (!headingCache.has(target)) {
      const body = drafts.get(target)??load(target)
      headingCache.set(target,anchors(body))
      if (!drafts.has(target)) dependencies.set(target,sha(body))
    }
    ensure(headingCache.get(target).get(key(fragment))===1,
      where+' 缺少或无法唯一定位标题或块 '+target+'#'+fragment)
  }

  // Moving the text of a note can accidentally drop its image, or select
  // a different file with the same name in the main note's directory.
  function collectAssets(from,body,target) {
    if (!requiredAssets.has(target)) requiredAssets.set(target,new Set())
    rewriteReferences(body,(url,{wiki,line})=>{
      if (/^(?:#|\/\/|[a-z][\w+.-]*:)/i.test(url)) return url
      const hits = candidates(from,decode(url.split(/[?#]/)[0]),wiki)
      if (hits.some(p=>!note(p))) {
        ensure(hits.length===1,from+' L'+line+' 附件有多个候选 '+url)
        requiredAssets.get(target).add(hits[0])
      }
      return url
    })
  }

  function rewrite(from,body) {
    const main = drafts.has(from)
    if (main) usedAssets.set(from,new Set())
    function visit(raw,{wiki,line,embed}) {
      const url = raw.trim()
      if (!url || /^(?:\/\/|[a-z][\w+.-]*:)/i.test(url)) return raw
      const [,name,query='',hash=''] = /^([^?#]*)(\?[^#]*)?(?:#(.*))?$/.exec(url)
      const old = decode(hash)
      const hits = candidates(from,decode(name),wiki)
      const where = from+' L'+line
      if (!main && !hits.some(p=>routes.has(p))) return raw
      ensure(hits.length===1,where+' 引用目标缺失或有多个候选 '+raw)
      const [source] = hits
      const route = routes.get(source)
      if (!route) {
        if (!note(source)) usedAssets.get(from).add(source)
        if (!dependencies.has(source)) dependencies.set(source,digest(child(vault,source)))
        checkAnchor(source,old,where)
        return raw
      }
      const {target,section,anchors:renamed} = route
      ensure(!embed || from!==target,where+' 合并后会嵌入自身 '+raw)
      // A draft's own #local references already refer to the new text.
      const fragment = old ? (main && !name ? old : Object.hasOwn(renamed,old) ? renamed[old] : old)
        : section
      checkAnchor(target,fragment,where)
      if (target===source && fragment===old) return raw
      const result = destination(from,target,fragment,query,wiki)
      const resolved = candidates(from,decode(result.split(/[?#]/)[0]),wiki)
      ensure(resolved.length===1 && resolved[0]===target,where+' 新链接目标不唯一 '+result)
      changedLinks.push({from,line,original:raw,result})
      return result
    }

    // Markdown parsing deliberately skips YAML. Handle quoted wiki properties
    // separately without changing their quoting, key or other properties.
    const prefix = body.match(frontmatter)?.[0]??''
    const props = prefix.replace(/\[\[([^[\]|\n]+)(\|[^[\]\n]*)?\]\]/g,(all,url,alias,index)=>{
      const line = prefix.slice(0,index).split('\n')
      if (/^\s*#/.test(line.at(-1))) return all
      const result = visit(url,{wiki:true,line:line.length})
      if (result===url) return all
      const quote = prefix[index-1]
      ensure((quote==='"' || quote==="'") && prefix[index+all.length]===quote && !result.includes(quote),
        from+' 属性引用需人工核对 '+all)
      return '[['+result+(alias??'|'+path.basename(url))+']]'
    })
    const updated = rewriteReferences(body,visit,{preserveWikiLabels:true})
    return props+updated.slice(prefix.length)
  }

  for (const name of files) {
    if (/\.(?:canvas|base)$/i.test(name)) {
      const text = key(decode(load(name)))
      for (const title of watched) ensure(!text.includes(title+'.md') && !text.includes('[['+title) &&
        !text.includes('/'+title+']]'),'请先核对非 Markdown 引用 '+name)
    }
    if (!note(name)) continue
    const route = routes.get(name)
    const original = load(name)
    if (route) {
      collectAssets(name,original,route.target)
      checkAnchor(route.target,route.section,name)
      for (const fragment of Object.values(route.anchors)) checkAnchor(route.target,fragment,name)
    }
    const archived = route && route.target!==name
    const after = archived ? null : rewrite(name,drafts.get(name)??original)
    if (route || original!==after) {
      const kind = archived ? 'archive' : route ? 'main' : 'links'
      changes.push({name,kind,before:sha(original),after:after===null?null:sha(after),body:after})
    }
  }
  ensure(changes.filter(c=>c.kind!=='links').length===routes.size,'未能定位全部待合并原件')
  for (const [target,assets] of requiredAssets) {
    for (const name of assets)
      ensure(usedAssets.get(target).has(name),target+' 遗漏原件附件或指向同名异文 '+name)
  }
  // A linked case or MOC can itself need a backlink edit. Its pre/post
  // hashes are already tracked as a change, not an immutable dependency.
  for (const {name} of changes) dependencies.delete(name)
  return {changes,changedLinks,dependencies:[...dependencies].sort()}
}

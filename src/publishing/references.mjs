import fs from 'node:fs'
import { basename, dirname, extname, isAbsolute, join, relative, resolve, sep } from 'node:path'
import { rewriteReferences } from '../markdown/references.mjs'
import { absolute, child, digest, ensure, key, portableName, stat } from '../migration/storage.mjs'

const attachment = /\.(?:png|jpe?g|webp|gif|svg|pdf|avif|bmp|mp[34]|m4a|webm|mov|wav|zip|docx?|xlsx?|pptx?|ogg|flac|heic|tiff?|csv|txt)$/i
function inside(root,file) {
  const rel = relative(root,file)
  return !isAbsolute(rel) && rel!=='..' && !rel.startsWith('..'+sep)
}

function local(raw) {
  const url = raw.trim()
  if (!url || /^(?:#|\/\/|[a-z][\w+.-]*:)/i.test(url)) return
  const name = url.split(/[?#]/)[0]
  if (!name) return
  let path
  try { path=decodeURIComponent(name) } catch { path=name }
  ensure(!/[\x00-\x1f\\]/.test(path),'本地引用路径无效 '+raw)
  return {path,suffix:url.slice(name.length)}
}

export function localFindings(text,directory) {
  const findings = []
  rewriteReferences(text,(raw,meta)=>{
    let ref
    try { ref=local(raw) } catch { ref={path:''} }
    if (!ref || meta.wiki || ref.path.startsWith('/')) return raw
    const path = resolve(directory,ref.path)
    if (!stat(path)?.isFile()) {
      const required = meta.embed || attachment.test(path)
      findings.push({line:meta.line,level:required?'error':'warning',rule:'local-reference',
        reason:'当前目录未找到本地引用 '+raw,fix:'核对相对路径，跨目录双链请在发布预览中指定库根目录'})
    }
    return raw
  })
  return findings
}

function checked(root,path) {
  if (!inside(root,path) || root===path) return
  const rel = relative(root,path)
  ensure(!rel.split(sep).some(p=>p.startsWith('.')),'不发布隐藏目录中的文件 '+rel)
  return child(root,rel.split(sep).join('/'))
}

// Short wiki names may be resolved across an explicitly selected vault only.
// Do not search the enclosing filesystem or silently pick an ambiguous match.
function resolver(root,folder,search) {
  let index
  const names = new Map()
  function visit(dir) {
    for (const f of fs.readdirSync(dir,{withFileTypes:true})) {
      if (f.name.startsWith('.') || f.name==='node_modules' || f.isSymbolicLink()) continue
      const full = join(dir,f.name)
      if (f.isDirectory()) visit(full)
      else if (f.isFile()) {
        const k=key(f.name)
        if (!names.has(k)) names.set(k,[])
        names.get(k).push(full)
      }
    }
  }
  return (name,wiki)=>{
    const variants = wiki && !/\.md$/i.test(name) ? [name,name+'.md'] : [name]
    for (const variant of variants) {
      const paths = [resolve(folder,variant)]
      if (name.startsWith('/') || (wiki && name.includes('/') && !name.startsWith('.')))
        paths.unshift(resolve(root,variant.replace(/^\/+/,'')))
      if (wiki && !name.includes('/')) paths.push(join(folder,'assets',variant))
      for (const candidate of paths) {
        const path = checked(root,candidate)
        if (path && stat(path)?.isFile()) return path
      }
    }
    if (wiki && search && !name.includes('/')) {
      if (!index) { visit(root);index=true }
      const hits = variants.flatMap(v=>names.get(key(v))??[])
      ensure(hits.length<=1,'双链有多个候选，请指定相对路径 '+name)
      return hits[0]
    }
  }
}

function urlFor(path,folder,vault,wiki) {
  if (wiki) {
    const value = relative(vault,path).split(sep).join('/').replace(/\.md$/i,'')
    ensure(!/[#?[\]|^]/.test(value),'双链目标含特殊字符，请调整文件名 '+value)
    return value
  }
  return relative(folder,path).split(sep).map(s=>
    encodeURIComponent(s).replaceAll('(','%28').replaceAll(')','%29')).join('/')
}

export function planReferences(text,draft,target,options) {
  const source = absolute(options['source-root'] || dirname(draft))
  const vault = absolute(options.vault || dirname(target))
  const folder = dirname(target)
  ensure(inside(source,draft) && inside(vault,target),'草稿或目标在指定目录之外')
  const findSource = resolver(source,dirname(draft),Boolean(options['source-root']))
  const findTarget = resolver(vault,folder,Boolean(options.vault))
  const assets = new Map(), dependencies = new Map(), warnings = [], mocLinks = new Set()
  const missing = (raw,line,reason)=>{
    const detail = 'L'+line+' '+reason+' '+raw
    ensure(options['allow-missing'],detail+'。请修复引用或明确接受风险后用 --allow-missing 重新预览')
    warnings.push(detail)
    return raw
  }
  function reserve(from,hash) {
    const name = basename(from), ext = extname(name)
    ensure(portableName(name),'附件名称不兼容，请调整 '+name)
    const candidates = [name,name.slice(0,-ext.length)+'-'+hash.slice(0,12)+ext]
    for (const file of candidates) {
      const to = child(folder,'assets/'+file)
      const existing = assets.get(key(to))
      if (existing) {
        if (existing.hash===hash) return existing.to
        continue
      }
      const info = stat(to)
      if (info && (!info.isFile() || digest(to)!==hash)) continue
      assets.set(key(to),{from,to,hash,copy:!info})
      return to
    }
    throw Error('附件目标同名冲突 '+name)
  }
  const body = rewriteReferences(text,(raw,{wiki,line,embed})=>{
    const ref = local(raw)
    if (!ref) return raw
    const {path,suffix} = ref
    const from = findSource(path,wiki)
    const dest = findTarget(path,wiki)
    if (from && dest && from!==dest && from!==draft && /\.md$/i.test(from)) {
      const hash = digest(from)
      if (hash!==digest(dest)) {
        const detail = 'L'+line+' 同名笔记内容不同 '+from+' → '+dest
        ensure(options['use-target']?.includes(path),detail+'。请修改链接或明确选择 --use-target "'+path+'"')
        dependencies.set(from,hash)
        warnings.push(detail+'（已选择目标库）')
      }
    }
    let final
    if (from===draft || dest===target) final = target
    else if (attachment.test(path)) {
      if (from) {
        const hash = digest(from)
        dependencies.set(from,hash)
        if (dest && digest(dest)===hash) final=dest
        else final=reserve(from,hash)
      } else final=dest
    } else {
      // A linked note requires its own approval. Reuse an existing vault
      // document or stop, never copy a neighbour's Markdown as an attachment.
      final = dest || (from && inside(vault,from) ? from : undefined)
    }
    if (!final) return missing(raw,line,from?'关联笔记需单独发布或指定目标库':'未找到本地引用')
    if (final!==target && stat(final)) dependencies.set(final,digest(final))
    if (options.moc && !embed && /\.md$/i.test(final)) mocLinks.add(final)
    if (final===dest) return raw
    return urlFor(final,folder,vault,wiki)+suffix
  })
  return {body,assets:[...assets.values()],dependencies:[...dependencies],warnings,vault,source,
    ...(options.moc ? {mocLinks:[...mocLinks]} : {})}
}

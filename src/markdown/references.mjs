import MarkdownIt from 'markdown-it'

const parser = new MarkdownIt().disable('strip_references')

export function maskComments(lines,skip,first=0) {
  // Mask comments without changing offsets. Keep code intact while parsing
  // references so that a definition inside a fenced example stays inert.
  // A comment opener inside a code span has no effect, even if that
  // span crosses lines. Never pair backticks across separate paragraphs.
  const blank = text=>text.replace(/[^\n]/g,' ')
  const visible = lines.slice()
  let closing
  for (let i=first;i<lines.length;) {
    if (skip.has(i) || !lines[i].trim()) { i++; continue }
    let j = i+1
    while (j<lines.length && !skip.has(j) && lines[j].trim()) j++
    const text = lines.slice(i,j).join('\n')
    let result = '', start = 0
    const part = /<!--|(?<!\\)%%|(?<![\\`])(`+)(?!`)[\s\S]*?(?<!`)\1(?!`)/g
    while (start<text.length) {
      if (closing) {
        const end = text.indexOf(closing,start)
        if (end<0) { result+=blank(text.slice(start)); break }
        result += blank(text.slice(start,end+closing.length))
        start = end+closing.length
        closing = undefined
      } else {
        part.lastIndex = start
        const hit = part.exec(text)
        if (!hit) { result+=text.slice(start); break }
        result += text.slice(start,hit.index)+(hit[1] ? hit[0] : blank(hit[0]))
        if (!hit[1]) closing = hit[0]==='<!--' ? '-->' : '%%'
        start = part.lastIndex
      }
    }
    for (const line of result.split('\n')) visible[i++]=line
  }
  return visible
}

// Inline rules run on parsed paragraph content, so nested labels, literal
// examples, escaped brackets and multi-line code follow the Markdown parser.
parser.inline.ruler.before('link','obsidian-link',(state,silent)=>{
  const start = state.pos
  if (!state.src.startsWith('[[',start)) return false
  const match = /^\[\[([^\[\]\n]+)\]\]/.exec(state.src.slice(start,state.posMax))
  if (!match) return false
  if (!silent) {
    const name = match[1].split(/\\?\|/)[0]
    state.push('wiki','',0).meta = {start:start+2,value:name,wiki:true,embed:state.src[start-1]==='!'}
  }
  state.pos += match[0].length
  return true
})

// Remember destination spans only. Let markdown-it itself parse the token,
// including image alt text (which has its own, non-rendered token array).
parser.inline.ruler.before('link','destination-span',(state,silent)=>{
  const {src,pos,posMax,md,env} = state
  if (silent || !env.spans) return false
  const embed = src[pos]==='!'
  const begin = pos+Number(embed)
  if (src[begin]!=='[') return false
  const end = md.helpers.parseLinkLabel(state,begin,!embed)
  if (end<0 || src[end+1]!=='(') return false
  md.inline.skipToken(state)
  const limit = state.pos
  state.pos = pos
  if (limit<=end+2) return false
  let start = end+2
  while (start<limit && /[ \t\n]/.test(src[start])) start++
  const dest = md.helpers.parseLinkDestination(src,start,limit)
  if (dest.ok) {
    const spans = env.spans.get(state.tokens)??[]
    spans.push({start,value:src.slice(start,dest.pos),embed,wiki:false})
    env.spans.set(state.tokens,spans)
  }
  return false
})

function document(body,tokens,addLanguage) {
  const front = !tokens && body.match(/^\uFEFF?---\r?\n[\s\S]*?^---(?:\r?\n|$)/m)
  const prefix = front && front.index===0 ? front[0] : ''
  body = body.slice(prefix.length)
  tokens ??= parser.parse(body,{})
  const lines = body.split('\n')
  const skip = new Set()
  for (const token of tokens) {
    if (!['code_block','fence'].includes(token.type)) continue
    const [start,end] = token.map
    for (let i=start;i<end;i++) skip.add(i)
    if (addLanguage && token.type==='fence' && !token.info.trim())
      lines[start] = lines[start].replace(token.markup,token.markup+'text')
  }
  return {prefix,lines,visible:maskComments(lines,skip)}
}

// Verification deliberately reads resolved image/link tokens, not the source
// spans used for rewrites. Each usage of a reference definition counts here.
export function renderedReferences(text) {
  const {visible} = document(text)
  return destinations(parser.parse(visible.join('\n'),{}))
}

function destinations(blocks) {
  const refs = []
  for (const block of blocks) {
    for (const token of block.children??[]) {
      if (token.type==='wiki') refs.push({url:token.meta.value,wiki:true})
      else if ((token.type==='image' || token.type==='link_open') &&
          !token.markup && !token.meta?.label?.startsWith('^')) {
        const url = token.attrGet(token.type==='image' ? 'src' : 'href')
        if (url) refs.push({url,wiki:false})
      }
    }
  }
  return refs
}

// Change local destinations only. Keep labels, anchors, titles and example code.
export function rewriteReferences(body, rewrite, {tokens,addLanguage=false,preserveWikiLabels=false}={}) {
  const {prefix,lines,visible} = document(body,tokens,addLanguage)
  const offset = prefix.split('\n').length
  const spans = new WeakMap()
  const blocks = parser.parse(visible.join('\n'),{spans})
  const labels = new Map(), edits = []
  let tableRow, cursor
  for (const block of blocks) {
    if (block.type==='tr_open') {
      tableRow = block.map[0]
      cursor = 0
    }
    if (block.type!=='inline') continue
    const ranges = spans.get(block.children)??[]
    for (const token of block.children) {
      if (token.type==='wiki') ranges.push(token.meta)
      else if (token.meta?.label) {
        const label = token.meta.label
        labels.set(label,token.type==='image' || labels.get(label)===true)
      }
    }
    // Block quotes and lists strip prefixes. Table cells share one source
    // line and markdown-it has already removed the escape before each pipe.
    const cell = !block.map
    const raw = value => cell ? value.replaceAll('|','\\|') : value
    const first = cell ? tableRow : block.map[0]
    const parts = block.content.split('\n')
    let line = 0, pos = 0
    for (const {start,value,embed,wiki} of ranges.sort((a,b)=>a.start-b.start)) {
      while (pos+parts[line].length<start) pos += parts[line++].length+1
      const row = first+line
      const at = visible[row].indexOf(raw(parts[line]),cell ? cursor : 0)
      if (at<0) throw Error('无法定位引用，请复核 L'+(row+offset))
      edits.push({row,start:at+raw(parts[line].slice(0,start-pos)).length,value:raw(value),embed,wiki,cell})
    }
    if (cell) {
      const content = raw(block.content)
      const at = visible[first].indexOf(content,cursor)
      if (at>=0) cursor=at+content.length
    }
  }
  // Only the first definition for each visible reference can take effect.
  for (const block of blocks) {
    if (block.type!=='reference_definition') continue
    const label = block.meta.label
    if (!labels.has(label) || label.startsWith('^')) continue
    const [first,end] = block.map
    let row = first
    while (row<end && !visible[row].includes(']:')) row++
    if (row===end) continue
    let start = visible[row].indexOf(']:')+2
    if (!visible[row].slice(start).trim() && row+1<end) {
      row++
      start = visible[row].match(/^(?:[ \t]*>)*[ \t]*/)[0].length
    }
    const value = visible[row].slice(start).trimStart()
    start = visible[row].length-value.length
    const dest = parser.helpers.parseLinkDestination(value,0,value.length)
    if (dest.ok) {
      edits.push({row,start,value:value.slice(0,dest.pos),embed:labels.get(label),wiki:false})
      labels.delete(label)
    }
  }
  // Check the set of source ranges against what will actually render. An
  // unmatched code example or omitted nested link must stop preview too.
  const key = ({url,wiki})=>(wiki?'wiki:':'url:')+url
  const rendered = destinations(blocks).map(key)
  const changed = new Map()
  let row = -1, delta = 0
  for (const edit of edits.sort((a,b)=>a.row-b.row || a.start-b.start)) {
    if (row!==edit.row) { row=edit.row; delta=0 }
    const {value,wiki,embed} = edit
    const angle = !wiki && value.startsWith('<') ? 1 : 0
    const start = edit.start+delta+angle
    const end = start+value.length-angle*2
    const original = lines[row].slice(start,end)
    const url = wiki ? original : parser.utils.unescapeAll(original)
    if (!url) continue
    const result = rewrite(url,{wiki,embed,line:row+offset})
    const canonical = path=>key({url:wiki ? path : parser.normalizeLink(path),wiki})
    changed.set(canonical(url),canonical(result))
    if (url===result) continue
    let replacement = result
    if (preserveWikiLabels && wiki && !embed && lines[row].startsWith(']]',end)) {
      const label = original.split('/').pop().replace(/\.md(?=#|$)/i,'').replace(/^#/,'')
      if (label) replacement += (edit.cell ? '\\|' : '|')+label
    }
    lines[row] = lines[row].slice(0,start)+replacement+lines[row].slice(end)
    delta += replacement.length-original.length
  }
  if (new Set(rendered).size!==changed.size || rendered.some(ref=>!changed.has(ref)))
    throw Error('Markdown 引用与实际渲染目标不符，请复核附件')
  const result = prefix+lines.join('\n')
  if (rendered.some(ref=>changed.get(ref)!==ref)) {
    const after = renderedReferences(result).map(key)
    if (after.length!==rendered.length || rendered.some((ref,i)=>after[i]!==changed.get(ref)))
      throw Error('改写后 Markdown 引用目标不符，请复核附件')
  }
  return result
}

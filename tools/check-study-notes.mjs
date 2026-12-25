// Regression checks for the integrated vault. Never run content from workspace/.
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { execFileSync } from 'node:child_process'
import { readFileSync, readdirSync, statSync, realpathSync } from 'node:fs'
import { posix, resolve, relative, sep } from 'node:path'
import { rewriteReferences } from '../src/markdown/references.mjs'
import { stateInfo } from '../src/migration/legacy.mjs'
import { validate } from '../src/quality/markdown.mjs'

const root = realpathSync('.')
const read = name => readFileSync(name, 'utf8')
const paths = JSON.parse(execFileSync(process.execPath, ['src/cli.mjs', 'study:paths'], {encoding:'utf8'}))
assert.equal(realpathSync(paths.workspace), resolve('workspace'))
assert.equal(realpathSync(paths.learnings), resolve('.learnings'))
const project = 'workspace/import-study-notes'
const output = project + '/output/修复稿'
const history = project + '/历史运行'
const {documents, links, groups, runs} = JSON.parse(read(project + '/核对清单.json'))

function file(name) {
  const absolute = realpathSync(name)
  assert(!relative(root, absolute).startsWith('..' + sep) && statSync(absolute).isFile(), name)
  return name
}
const drafts = new Set(documents.map(d => d.name))
assert.equal(drafts.size, 81)
const references = []
for (const {name, source} of documents) {
  if (source) file(source)
  const text = read(file(output + '/' + name))
  assert.deepEqual(await validate(text), [], name)
  rewriteReferences(text, (url, {wiki, line, embed}) => {
    if (/^[a-z][a-z0-9+.-]*:/i.test(url)) {
      assert(!/^obsidian:\/\/open/i.test(url), name)
      return url
    }
    let [path, ...parts] = url.split('#')
    if (!path && !parts.length) return url
    if (!wiki) path = decodeURIComponent(path)
    const anchor = wiki ? parts.join('#') : decodeURIComponent(parts.join('#'))
    const target = file(posix.join(output, !path ? name : wiki ? path + '.md' : path))
    references.push({file:name, line, target, anchor, embed})
    return url
  })
}
assert.equal(groups.length, 66)
assert.equal(groups.reduce((sum, g) => sum + g.lines.length, 0), 168)
assert.equal(links.length, 169)
const same = (a, b) => a.file === b.file && a.target === b.target && a.anchor === b.anchor
function verify(rows) {
  const available = references.slice()
  for (const row of rows) {
    const idx = available.findIndex(r => same(r, row) && r.line === row.line)
    assert(idx >= 0, row.file + ' #' + row.line + ' → ' + row.target)
    available.splice(idx, 1)
    if (row.anchor) {
      const headings = read(row.target).split(/\r?\n/).filter(s => /^#{1,6} /.test(s))
      assert(headings.some(s => s.replace(/^#+ /, '').trim() === row.anchor), row.anchor)
    }
  }
}
verify(groups.flatMap(g => g.lines.map(line => ({...g, line}))))
verify(links)
const embeds = references.filter(r => r.embed)
assert.equal(new Set(embeds.filter(r => r.target.endsWith('.png')).map(r => r.target)).size, 6)
assert.equal(new Set(embeds.filter(r => r.target.endsWith('.md')).map(r => r.target)).size, 3)

const markers = text => text.match(/^> \[P\d+\] [^\r\n]+/gm)
assert.equal(runs.length, 5)
for (const {source,archive,sha256} of runs) {
  const compat = read(file(history + '/' + archive))
  assert.equal(stateInfo(compat)?.phase, 'done', archive)
  assert.deepEqual(markers(read(source)), markers(compat))
  const confirmations = text => text.match(/^confirmed_phases:[ \t]*([^\r\n]*)/m)?.[1] ?? '""'
  assert.equal(confirmations(compat), confirmations(read(source)), archive)
  const bytes = execFileSync('git', ['show', ':' + source])
  assert.equal(createHash('sha256').update(bytes).digest('hex'), sha256, source)
}
const originals = readdirSync('workspace/workflow-runs').filter(name => name.endsWith('.workflow.md'))
assert(originals.length >= 98)
for (const name of originals) {
  const source = 'workspace/workflow-runs/' + name
  assert(stateInfo(read(source)) || runs.some(r => r.source === source), name)
}
assert.equal(stateInfo(read(history + '/imported-claude-code-tutorial.workflow.md'))?.phase, 'P4')
console.log('Study-Notes verified: 81 documents, 66 link groups, 169 relative links, 9 embeds, ' +
  originals.length + ' named runs and 5 compatibility copies.')

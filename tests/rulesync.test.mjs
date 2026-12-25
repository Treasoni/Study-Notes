import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import {
  appendFileSync, cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync,
  readdirSync, readlinkSync, rmSync, statSync, symlinkSync, writeFileSync
} from 'node:fs'
import { tmpdir } from 'node:os'
import { join, resolve } from 'node:path'
import test from 'node:test'
import { load } from 'js-yaml'
import { parse } from 'smol-toml'

const read = file => readFileSync(file, 'utf8').replace(/\r\n/g,'\n')
const json = file => JSON.parse(read(file))
function markdown(file) {
  const [, header, body] = read(file).match(/^---\n([\s\S]+?)\n---\n([\s\S]*)$/)
  return { header: load(header), body: body.trim() }
}

// Exercise the real CLI against a new checkout, including paths containing spaces.
function checkout(t) {
  const root = mkdtempSync(join(tmpdir(), 'study system '))
  t.after(() => rmSync(root, { recursive: true, force: true }))
  const path = file => join(root, file)
  for (const file of ['.ai', 'src/cli.mjs', 'src/runtime.mjs', 'package.json', 'tools/agent-templates', 'docs/ai', 'docs/study-notes.md', 'docs/distribution.md', 'examples/learning', 'README.md', 'CHANGELOG.md', 'rulesync.jsonc']) {
    cpSync(file, path(file), { recursive: true })
  }
  symlinkSync(resolve('node_modules'), path('node_modules'), process.platform==='win32'?'junction':'dir')
  function run(action, success = true) {
    const result = spawnSync(process.execPath, ['src/cli.mjs', 'ai:'+action], { cwd: root, encoding: 'utf8' })
    const output = result.stdout + result.stderr
    if (success) assert.equal(result.status, 0, output)
    else assert.ok(result.status > 0, output)
    return output
  }
  return { path, run }
}

test('both clients receive the same skills, three native roles and scoped hooks', () => {
  const skills = readdirSync('.ai/skills').filter(name => existsSync('.ai/skills/' + name + '/SKILL.md'))
  const expected = [
    'ask-matt',
    'batch-note-updater',
    'claude-handoff',
    'code-review',
    'codebase-design',
    'diagnosing-bugs',
    'digest',
    'domain-modeling',
    'git-guardrails-claude-code',
    'grill-me',
    'grill-with-docs',
    'grilling',
    'handoff',
    'implement',
    'improve-codebase-architecture',
    'legacy-note-importer',
    'loop-me',
    'maintain-learnings',
    'manifest-platform',
    'migrate-to-shoehorn',
    'moc-organizer',
    'note-beautifier',
    'note-starter',
    'note-updater',
    'prompt-cache-optimizer',
    'prototype',
    'research',
    'research-collector',
    'research-planner',
    'resolving-merge-conflicts',
    'scaffold-exercises',
    'security-secret-audit',
    'setup-matt-pocock-skills',
    'setup-pre-commit',
    'setup-ts-deep-modules',
    'skill-creator',
    'sync-skill-registry',
    'tdd',
    'teach',
    'to-questionnaire',
    'to-spec',
    'to-tickets',
    'tool-discovery',
    'triage',
    'wait-what',
    'wayfinder',
    'wizard',
    'workflow-orchestrator',
    'workflow-todo-state',
    'writing-beats',
    'writing-for-agents',
    'writing-fragments',
    'writing-shape'
]
  assert.deepEqual(skills.sort(), expected)
  const index = read('.ai/guides/common/skill-invocation.md')
  assert.deepEqual(JSON.parse(index.match(/skill-registry:managed (\[.*\])/)[1]), skills)
  for (const name of skills) {
    const src = '.ai/skills/' + name
    const { header, body } = markdown(src + '/SKILL.md')
    for (const client of ['.agents', '.claude']) {
      const dest = client + '/skills/' + name
      const output = markdown(dest + '/SKILL.md')
      assert.equal(output.header.name, name)
      assert.equal(output.body, body)
      if (name === 'digest') {
        for (const file of ['/scripts/audit_learnings.py', '/references/maintenance.md']) {
          assert.equal(read(dest + file), read(src + file))
        }
      }
      assert.equal(read(dest + '/manifest.yaml'), read(src + '/manifest.yaml'))
      const metadata = dest + '/agents/openai.yaml'
      if (client === '.agents' && header.codexcli?.interface) {
        assert.deepEqual(load(read(metadata)).interface, header.codexcli.interface)
      } else {
        assert.ok(!existsSync(metadata), metadata)
      }
    }
  }
  for (const name of ['outline-generator', 'chapter-writer', 'note-assembler']) {
    const src = markdown('.ai/subagents/' + name + '.md')
    const codex = parse(read('.codex/agents/' + name + '.toml'))
    const claude = markdown('.claude/agents/' + name + '.md')
    assert.equal(codex.name, name)
    assert.equal(claude.header.name, name)
    assert.equal(codex.developer_instructions.trim(), src.body)
    assert.equal(claude.body, src.body)
    assert.equal(codex.model, undefined)
    assert.equal(claude.header.model, src.header.claudecode.model)
    assert.deepEqual(claude.header.tools, src.header.claudecode.tools)
  }
  for (const file of ['.codex/hooks.json', '.claude/settings.json']) {
    const hooks = json(file).hooks
    const count = (event, script) => (hooks[event] ?? []).flatMap(group => group.hooks)
      .filter(handler => handler.command?.includes('.ai/hooks/' + script)).length
    assert.equal(count('SessionStart', 'read_learnings.py'), 1)
    assert.equal(count('SessionEnd', 'collect_usage.py'), file.startsWith('.claude') ? 1 : 0)
    assert.equal(count('Stop', 'post_conversation.py'), file.startsWith('.codex') ? 1 : 0)
  }
  for (const file of ['AGENTS.md', 'CLAUDE.md']) {
    assert.equal(read(file).trim(), markdown('.ai/rules/00-project.md').body)
    assert.ok(statSync(file).size < 32768)
  }
})

test('start and maintenance triggers reach the merged skills and keep their capabilities', () => {
  const guide = read('.ai/guides/workflow-routing.md')
  const route = load(read('.ai/workflows/learning-note-flow/routing.yaml'))
  const planner = markdown('.ai/skills/research-planner/SKILL.md')
  for (const trigger of ['开始写笔记', '启动写笔记', '创建学习笔记']) {
    assert.ok(route.triggers.includes(trigger) && guide.includes(trigger))
    assert.ok(planner.header.description.includes(trigger))
  }
  for (const name of ['legacy-note-importer', 'batch-note-updater', 'note-updater', 'workflow-orchestrator']) {
    assert.ok(planner.body.includes(name))
  }
  const manifest = name => load(read('.ai/skills/' + name + '/manifest.yaml')).spec
  assert.ok(manifest('research-planner').capabilities.includes('notes.start'))
  const digest = markdown('.ai/skills/digest/SKILL.md')
  for (const trigger of ['复盘', '清理经验库', '错误反复犯']) {
    assert.ok(digest.header.description.includes(trigger))
  }
  for (const action of ['audit', 'diagnose', 'fix-source']) {
    assert.ok(manifest('digest').capabilities.includes('learnings.' + action))
  }
  assert.equal(manifest('digest').permissions.subprocess, 'allow')
})

test('clean generation, read-only preview, drift detection and recovery', t => {
  const { path, run } = checkout(t)
  run('preview')
  assert.ok(!existsSync(path('AGENTS.md')))
  run('sync')
  run('check')
  assert.ok(!existsSync(path('.codebuddy')))
  assert.ok(!existsSync(path('CODEBUDDY.md')))
  for (const root of ['.agents/skills', '.claude/skills']) {
    assert.deepEqual(readdirSync(path(root)).sort(), readdirSync(path('.ai/skills')).sort())
  }
  const file = path('.claude/skills/research-planner/SKILL.md')
  const original = read(file)
  appendFileSync(file, '\nManual drift\n')
  run('check', false)
  run('preview')
  assert.match(read(file), /Manual drift/)
  run('sync')
  assert.equal(read(file), original)
  appendFileSync(path('.ai/skills/research-planner/SKILL.md'), '\nShared revision.\n')
  run('check', false)
  run('sync')
  for (const client of ['.agents', '.claude']) {
    assert.match(read(path(client + '/skills/research-planner/SKILL.md')), /Shared revision/)
  }
  run('check')
})

test('registry retires managed entries and preserves manual additions', t => {
  const { path, run } = checkout(t)
  const index = path('.ai/guides/common/skill-invocation.md')
  const original = read(index)
  const changed = original.replace('skill-registry:managed [', 'skill-registry:managed ["retired-fixture",')
    .replace('| `research-planner` |', '| `retired-fixture` | old | old |\n| `personal` | manual | local |\n| `research-planner` |')
  writeFileSync(index, changed)
  run('preview')
  assert.equal(read(index), changed)
  run('sync')
  assert.doesNotMatch(read(index), /retired-fixture/)
  assert.match(read(index), /personal/)
  run('check')
})

test('stale indexes are reported and source caches cannot reach clients', t => {
  const { path, run } = checkout(t)
  run('sync')
  const routing = path('.ai/workflows/batch-note-update-flow/routing.yaml')
  writeFileSync(routing, read(routing).replace('when_to_use: "', 'when_to_use: "Fixture '))
  const guide = path('.ai/guides/workflow-routing.md')
  assert.match(run('preview'), /Fixture/)
  assert.doesNotMatch(read(guide), /Fixture/)
  assert.match(run('check', false), /stale routing table/)
  run('sync')
  assert.match(read(guide), /Fixture/)
  const index = path('.ai/guides/common/skill-invocation.md')
  writeFileSync(index, read(index).replace('| `research-planner` |', '| `research-planner` | outdated'))
  assert.match(run('check', false), /索引过期/)
  run('sync')
  run('check')
  writeFileSync(path('.ai/skills/digest/local.pyc'), 'test')
  assert.match(run('sync', false), /Python cache/)
  assert.ok(!existsSync(path('.agents/skills/digest/local.pyc')))
})

test('MCP conversion, independent settings, existing hooks and external skills survive two runs', t => {
  const { path, run } = checkout(t)
  mkdirSync(path('.claude/skills'), { recursive: true })
  mkdirSync(path('.codex'))
  mkdirSync(path('personal'))
  writeFileSync(path('personal/SKILL.md'), 'local only')
  symlinkSync(process.platform==='win32'?path('personal'):'../../personal', path('.claude/skills/personal'), process.platform==='win32'?'junction':'dir')
  writeFileSync(path('.claude/settings.local.json'), '{"env":{"LANG":"C"}}')
  writeFileSync(path('.claude/settings.json'), JSON.stringify({
    permissions: { allow: ['Read'] },
    hooks: { SessionStart: [{ hooks: [{ type: 'command', command: 'echo local' }] }] }
  }))
  writeFileSync(path('.codex/config.toml'), 'model = "local"\n[mcp_servers.private]\ncommand = "private"\n')
  writeFileSync(path('.ai/mcp.jsonc'), JSON.stringify({ mcpServers: {
    example: { command: 'example', args: ['--stdio'] },
    documentation: { type: 'http', url: 'https://example.invalid/mcp' }
  }}))
  run('sync')
  run('sync')
  run('check')
  const config = parse(read(path('.codex/config.toml')))
  assert.equal(config.model, 'local')
  assert.equal(config.mcp_servers.private.command, 'private')
  assert.deepEqual(config.mcp_servers.example.args, ['--stdio'])
  assert.equal(config.mcp_servers.documentation.url, 'https://example.invalid/mcp')
  assert.equal(json(path('.mcp.json')).mcpServers.example.command, 'example')
  const claude = json(path('.claude/settings.json'))
  assert.deepEqual(claude.permissions.allow, ['Read'])
  assert.deepEqual(claude.hooks.SessionStart.flatMap(g => g.hooks.map(h => h.command)).sort(),
    ['echo local', 'node src/cli.mjs python .ai/hooks/read_learnings.py'])
  assert.equal(read(path('.claude/settings.local.json')), '{"env":{"LANG":"C"}}')
  assert.equal(resolve(path('.claude/skills'),readlinkSync(path('.claude/skills/personal'))),path('personal'))
  assert.equal(read(path('personal/SKILL.md')), 'local only')
})

test('both entry points lead to the same handoff and invalid memory is rejected', t => {
  const { path, run } = checkout(t)
  run('sync')
  for (const [author, reader] of [['CLAUDE.md', 'AGENTS.md'], ['AGENTS.md', 'CLAUDE.md']]) {
    const progress = entry => path(read(path(entry)).match(/docs\/ai\/progress\.md/)[0])
    appendFileSync(progress(author), '\nHandoff from ' + author + '\n')
    assert.ok(read(progress(reader)).includes('Handoff from ' + author))
  }
  run('check')
  const tasks = path('docs/ai/tasks.md')
  writeFileSync(tasks, read(tasks).replace(/\| (待处理|进行中|阻塞|已完成) \|/, '| 无效状态 |'))
  appendFileSync(path('docs/ai/progress.md'), '\n[missing](missing.md)\n')
  rmSync(path('docs/ai/issues.md'))
  const failure = run('check', false)
  assert.match(failure, /invalid or duplicated task/)
  assert.match(failure, /broken link missing.md/)
  assert.match(failure, /missing docs\/ai\/issues.md/)
})

test('a different Rulesync version cannot silently regenerate client settings',t=>{
  const {path,run}=checkout(t)
  const pkg=json(path('package.json'))
  pkg.devDependencies.rulesync='0.0.0'
  writeFileSync(path('package.json'),JSON.stringify(pkg))
  assert.match(run('sync',false),/Rulesync 版本/)
  assert.ok(!existsSync(path('.codex/hooks.json')))
})

test('daily chat entries agree across README, routing and skill descriptions',()=>{
  const entries = {
    写笔记:'research-planner',整理笔记:'note-updater',更新笔记:'note-updater',
    批量更新笔记:'batch-note-updater',整合笔记:'legacy-note-importer',导入笔记:'legacy-note-importer',
    美化笔记:'note-beautifier',整理目录:'moc-organizer',继续笔记:'workflow-orchestrator'
  }
  const readme=read('README.md')
  for (const [prefix,skill] of Object.entries(entries)) {
    for (const text of [readme,read('.ai/guides/workflow-routing.md')]) {
      const rows=text.split('\n').filter(line=>line.startsWith('|') && line.split('|')[1].trim()==='`'+prefix+'`')
      assert.equal(rows.length,1,prefix)
      assert.equal(rows[0].split('|')[3].trim(),'`'+skill+'`')
    }
    assert.ok(readme.includes('\n'+prefix+'｜'))
    assert.ok(markdown('.ai/skills/'+skill+'/SKILL.md').header.description.includes(prefix))
  }
  const updater=markdown('.ai/skills/note-updater/SKILL.md').body
  for(const keyword of ['reorganize','integrate','通读复核','--baseline','update_report.md',
    '全面检查，局部更新','最新权威资料','独立报告中提醒','patch-in-place','文件夹整理'])
    assert.ok(updater.includes(keyword))
  const guide=read('.ai/guides/consolidation.md')
  for (const action of ['inspect','preview','apply','verify','restore'])
    assert.ok(guide.includes('npm run knowledge:organize -- '+action))
  assert.match(read('.ai/guides/workflow-routing.md'),/整理笔记.+去重.+legacy-note-import-flow/)
  assert.ok(readme.includes('整理笔记｜Docker/'))
})

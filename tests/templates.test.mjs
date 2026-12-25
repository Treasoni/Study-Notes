import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import {
  existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync
} from 'node:fs'
import { tmpdir } from 'node:os'
import { join, resolve } from 'node:path'
import test from 'node:test'
import { load } from 'js-yaml'

const templates = resolve('tools/agent-templates')
const profiles = join(templates, 'profiles')
const workflow = join(templates, 'workflow-state/scripts/install.sh')
const prompt = join(templates, 'prompt-cache/scripts/prompt-cache-bootstrap.sh')
const registry = resolve('.ai/scripts/sync-skill-registry.py')
const manifest = join(templates, 'manifest-platform/scripts/install.sh')
const read = path => readFileSync(path, 'utf8')
const layouts = readdirSync(profiles).filter(name => name.endsWith('.yaml')).sort()

function project(t) {
  const root = mkdtempSync(join(tmpdir(), 'external project '))
  t.after(() => rmSync(root, { recursive: true, force: true }))
  return root
}

function run(root, file, ...args) {
  const env = { ...process.env }
  for (const key of ['WORKFLOW_PROFILE_ROOT', 'PROMPT_CACHE_PROFILE_ROOT', 'PROMPT_CACHE_ASSET_DIR']) {
    delete env[key]
  }
  const result = spawnSync(file.endsWith('.py') ? 'python3' : 'bash', [file, ...args],
    { cwd: root, env, encoding: 'utf8' })
  assert.equal(result.status, 0, [file, ...args, result.stdout, result.stderr].join('\n'))
  return result.stdout
}

test('all three installers use the same 12 layouts, including external CodeBuddy projects', t => {
  assert.equal(layouts.length, 12)
  assert.ok(layouts.includes('codebuddy.yaml'))
  for (const dir of [resolve('.ai/skills'), templates]) {
    for (const name of readdirSync(dir)) assert.ok(!existsSync(join(dir, name, 'profiles')))
  }
  const root = project(t)
  run(root, prompt, '--apply', '--platform', 'all', '--target', root)
  for (const file of layouts) {
    const layout = load(read(join(profiles, file)))
    assert.equal(file, layout.name + '.yaml')
    assert.ok(existsSync(join(root, layout.prompt_cache_rule)), layout.name)
    assert.ok(existsSync(join(root, layout.entry_file)), layout.name)
    run(root, workflow, root, '--profile', layout.name)
    assert.ok(existsSync(join(root, layout.scripts_dir, 'todo-state.sh')), layout.name)
    run(root, registry, '--profile', layout.name, '--create')
    assert.ok(existsSync(join(root, layout.skill_registry)), layout.name)
  }
})

test('a portable export can be installed twice and re-exported without nesting profiles', t => {
  const first = project(t)
  const second = project(t)
  const commands = [workflow, prompt, registry, manifest]
  const standalone = [
    'workflow-todo-state/scripts/install.sh',
    'prompt-cache-optimizer/scripts/prompt-cache-bootstrap.sh',
    'sync-skill-registry/scripts/sync_skill_registry.py',
    'manifest-platform/scripts/install.sh'
  ]
  function install(root, [state, cache, index, platform], profile, agentDir, skills) {
    run(root, state, root, '--profile', profile, '--with-skill', '--init-layout', '--update-agents')
    run(root, cache, '--apply', '--target', root, '--platform', profile, '--with-skill', '--with-observability')
    run(root, platform, '--target', root, '--agent-dir', agentDir, '--with-skill')
    run(root, index, '--profile', profile, '--create', '--with-skill')
    run(root, index, '--profile', profile, '--check')
    run(root, join(root, agentDir, 'platform/manifest-registry.py'), '--root', root, 'validate')
    assert.ok(existsSync(join(root, '.llm/prompt-cache/regression-cases.json')))
    for (const name of ['workflow-todo-state', 'prompt-cache-optimizer', 'sync-skill-registry']) {
      const snapshot = join(skills, name, 'profiles')
      assert.deepEqual(readdirSync(snapshot).sort(), readdirSync(profiles).sort())
      for (const file of layouts) assert.equal(read(join(snapshot, file)), read(join(profiles, file)))
    }
  }
  const codex = join(first, '.agents/skills')
  run(first, registry, '--profile', 'codex', '--create', '--with-skill', '--dry-run')
  assert.deepEqual(readdirSync(first), [])
  for (let i = 0; i < 2; i++) install(first, commands, 'codex', '.codex', codex)
  run(first, join(codex, 'sync-skill-registry/scripts/sync_skill_registry.py'), '--check')
  install(second, standalone.map(file => join(codex, file)), 'codebuddy', '.codebuddy', join(second, '.codebuddy/skills'))
  assert.ok(!existsSync(join(second, '.codex')))
})

test('digest audits active and archived errors against shared sources without modifying them', t => {
  const root = project(t)
  const audit = resolve('.ai/skills/digest/scripts/audit_learnings.py')
  const folder = join(root, '.learnings')
  const skill = join(root, '.ai/skills/research-planner')
  mkdirSync(skill, { recursive: true })
  mkdirSync(join(folder, 'archive'), { recursive: true })
  writeFileSync(join(skill, 'SKILL.md'), 'fixture')
  const entry = '### research-planner hook error\n' + 'missing markdown checklist '.repeat(4) + '\n'
  writeFileSync(join(folder, 'ERRORS.md'), entry)
  writeFileSync(join(folder, 'archive/history.md'), entry.repeat(2))
  const { clusters } = JSON.parse(run(root, audit, '--json'))
  const find = key => clusters.find(row => row.cluster === key)
  assert.equal(find('research-planner').severity, 'high')
  assert.equal(find('research-planner').total_records, 3)
  assert.deepEqual(find('research-planner').sources_to_inspect, ['.ai/skills/research-planner/SKILL.md'])
  assert.deepEqual(find('hook').sources_to_inspect, ['.ai/hooks'])
  assert.deepEqual(find('markdown').sources_to_inspect, ['.ai/rules/00-project.md'])
  assert.equal(JSON.parse(run(root, audit, '--json', '--active-only')).clusters[0].total_records, 1)
  assert.equal(read(join(folder, 'ERRORS.md')), entry)
  assert.equal(read(join(folder, 'archive/history.md')), entry.repeat(2))
})

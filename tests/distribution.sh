#!/usr/bin/env bash
# Run against a committed checkout. No remote publication, original refs or private vaults.
set -euo pipefail
cd "$(dirname "$0")/.."
scratch="$(mktemp -d "${TMPDIR:-/tmp}/study-delivery.XXXXXXXX")"
trap 'rm -rf "$scratch"' EXIT
scratch="$(cd "$scratch" && pwd -P)"
unset WORKSPACE_PATH
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
export GIT_AUTHOR_NAME=Fixture GIT_COMMITTER_NAME=Fixture
export GIT_AUTHOR_EMAIL=test@example.invalid GIT_COMMITTER_EMAIL=test@example.invalid
origin="$scratch/origin"
install="$scratch/install"
mkdir "$origin"
npm run --silent study:export -- --output "$origin" > "$scratch/export.json"
cd "$origin"
git init -q -b main
git add --all
git commit -qm "Local installation fixture"
export STUDY_RELEASE_DIR="$scratch/mirror"
python3 -B tests/release_fixture.py "$STUDY_RELEASE_DIR"
git clone -q "$origin" "$install"
cd "$install"
npm run study:init
npm run study:init
workspace="$(python3 -B src/study_paths.py workspace)"
test "$workspace" = "$scratch/study-data/workspace"
test "$(python3 -B src/study_paths.py migrations)" = "$scratch/study-data/migrations"
mkdir "$scratch/notes"
printf '# 保留待恢复的迁移\n![](picture.png)\n' > "$scratch/notes/a.md"
printf 'binary\0attachment' > "$scratch/notes/picture.png"
npm run --silent study:migrate -- plan --source "$scratch/notes" > "$scratch/plan.json"
migration="$(node -p "require(process.argv[1]).run" "$scratch/plan.json")"
code="$(node -p "require(process.argv[1]).confirm" "$scratch/plan.json")"
npm run --silent study:migrate -- apply --run "$migration" --confirm "$code" --batch-size 1
state="$(node src/workflow/create.mjs learning-note-flow '保留未完成运行' old-run old-run)"
cp "$state" "$scratch/before.md"
echo '用户数据' > "$scratch/study-data/learnings/LEARNINGS.md"
mkdir -p .agents/skills/local-only
echo '个人扩展' > .agents/skills/local-only/SKILL.md
cd "$origin"
python3 - <<'PY'
from pathlib import Path
import json
p = Path("package.json")
pkg = json.loads(p.read_text())
version = pkg["version"].split(".")
version[2] = str(int(version[2])+1)
new = ".".join(version)
for file in [p,Path("package-lock.json")]:
    file.write_text(file.read_text().replace('"version": "'+pkg["version"]+'"','"version": "'+new+'"',2 if file!=p else 1))
Path("CHANGELOG.md").write_text("# Releases\n\n## v"+new+"\n\nLocal smoke test\n")
PY
git add package.json package-lock.json CHANGELOG.md
git commit -qm "Candidate"
git tag -a "v$(node -p 'require("./package.json").version')" -m "Fixture only"
python3 -B tests/release_fixture.py "$STUDY_RELEASE_DIR"
cd "$install"
npm run --silent study:update -- --preview --json > "$scratch/update.json"
npm run study:update -- --apply "$(node -p 'require(process.argv[1]).preview' "$scratch/update.json")"
test "$(git rev-parse HEAD)" = "$(git -C "$origin" rev-parse HEAD)"
cmp "$state" "$scratch/before.md"
npm run --silent study:migrate -- resume --run "$migration"
npm run --silent study:migrate -- verify --run "$migration"
cmp "$scratch/notes/picture.png" "$scratch/study-data/migrations/$migration/output/vault/90-Assets/picture.png"
bash .ai/scripts/todo-state.sh "$state" start P0
grep -q 'current_status: in_progress' "$state"
grep -qx '用户数据' "$scratch/study-data/learnings/LEARNINGS.md"
grep -qx '个人扩展' .agents/skills/local-only/SKILL.md
test -z "$(git status --porcelain)"
npm run ai:check
echo 'Clean install and local stable upgrade passed.'

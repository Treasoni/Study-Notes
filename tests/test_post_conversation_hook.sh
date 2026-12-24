#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
project="$(mktemp -d "${TMPDIR:-/tmp}/study-system-hook-test.XXXXXX")"
trap 'rm -rf "$project"' EXIT

mkdir -p "$project/.ai/hooks" "$project/.codex/hooks"
cp "$root/.ai/hooks/post_conversation.py" "$project/.ai/hooks/"
cp "$root/.codex/hooks/post_conversation.py" "$project/.codex/hooks/"
cd "$project"
git init -q
printf 'staged\n' > first.md
git add first.md
printf 'unstaged\n' >> first.md
printf 'another agent\n' > second.md
before="$(git status --short)"
index="$(git write-tree)"
# Even a legacy opt-in must have no effect on the index or branch.
report="$(CODEX_AUTO_GIT=1 python3 .ai/hooks/post_conversation.py)"
[[ "$report" == *"$before"* ]]
legacy_report="$(CODEX_AUTO_GIT=1 python3 '.codex/hooks/post_conversation.py')"
[[ "$legacy_report" == "$report" ]]
[[ "$(git status --short)" == "$before" ]]
[[ "$(git write-tree)" == "$index" ]]
if git rev-parse --verify HEAD >/dev/null 2>&1; then
  echo "Stop hook created a commit" >&2
  exit 1
fi
echo "Read-only Stop hook test passed."

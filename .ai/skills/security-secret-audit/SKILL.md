---
name: security-secret-audit
description: Audit a Git repository for exposed API keys, tokens, passwords, private keys, project-owned source/configuration risks, and sensitive-file policy gaps without printing secret values. Use when asked to check project security, scan for API leaks, review files before committing or pushing, investigate a credential leak, or assess high-confidence project risks.
codexcli:
  interface:
    display_name: "Security Secret Audit"
    short_description: "Scan repositories for exposed secrets before commits"
    default_prompt: "Use $security-secret-audit to scan this repository for exposed credentials before I commit."
---

# Security Secret Audit

Run the bundled scanner before a commit, whenever a credential leak is suspected, and when assessing project security. Treat every finding as sensitive: do not paste matched values into messages, issues, commits, or logs.

## Workflow

1. Read the repository instructions, `.gitignore`, and `git status --short`.
2. Set `AUDITOR=.ai/scripts/audit-secrets.sh` at the project root. The Git hook calls this same scanner.

3. Scan the relevant scope:

```bash
# Current tracked and non-ignored files; default credential mode.
"$AUDITOR"

# Only the staged content; use immediately before committing.
"$AUDITOR" --staged

# Every unique file version reachable from Git history; use after a suspected past leak.
"$AUDITOR" --history

# Project security: credential scan plus project-owned source/configuration risks.
"$AUDITOR" --project

# CI gate: project-risk findings are blocking in strict mode.
"$AUDITOR" --project --strict

# Low-risk repair only: preview then append a credential ignore block to .gitignore.
"$AUDITOR" --project --fix
```

4. Report findings by file, line, rule name, and scope only. Never reveal credential values.
5. For a current-file finding, remove the secret from tracked content, move it to an ignored local configuration file, and add a sanitized example when configuration documentation is needed.
6. For a history finding, revoke or rotate the credential first. Then explain that deleting the current file is insufficient and rewrite history only with explicit user authorization.
7. `--strict` and `--fix` require `--project`. CI uses `--project --strict` and never uses `--fix`.
8. `--fix` may only add or replace the marked, idempotent local-credential ignore block in `.gitignore`. It keeps `.env.example`, `.env.sample`, `.env.template`, and their named variants trackable. It never deletes secrets, rotates or revokes credentials, rewrites Git history, stages files, commits, or pushes. If a credential finding exists, it skips the fix because ignoring the file is insufficient.
9. In `--project` mode, `.obsidian/plugins/**` is third-party vendor code: it remains in the credential scan but is excluded from heuristic source-risk rules. Re-run the same scan after remediation. A clean credential scan is required before staging or committing.

## Scanner Contract

- Exit `0` means no unresolved credential findings. In non-strict mode, project risks are warnings.
- Exit `2` means an unresolved credential finding, or a project risk under `--strict`. Stop the commit or push.
- Exit `1` means the scan failed. Investigate before proceeding.
- Reports use `scope:path:line:rule` and omit matched content. Every scope includes credentials in archived research. Complete OpenSSH algorithm identifiers, unquoted C++ member references and HTML tag boundaries are distinguished from credential values.
- `.ai/scripts/AuditReview.pm` records reviewed examples and archived third-party source risks. Each review requires an exact path, SHA-256 of the complete input, line and rule. The scanner still reports these under `reviewed-example-*` or `reviewed-reference-*`. A changed file requires fresh review.
- `reviewed-expired-history` applies only to the exact historical snapshots of expired image URLs reviewed offline. The same URLs in staged or working files still block. Expiration alone never exempts a new finding. Never add active or unverified credentials to the review list.

## Limitations

The bundled patterns cannot prove a repository is secret-free. They do not perform dependency or CVE analysis. Check the surrounding code before acting on heuristic findings. Keep project and history checks separate and report outstanding findings even when the working tree passes.

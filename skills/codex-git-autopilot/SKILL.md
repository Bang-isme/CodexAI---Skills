---
name: codex-git-autopilot
description: Use when the user asked to commit or push completed work, with a gate check before any commit.
load_priority: on-demand
---

## TL;DR
Commit only the files the user named, after the pre-commit gate passes. Push only when they asked to push. Never force-push. Never change Git config.

# Git Autopilot

## When
The user asked to commit or push. `$auto-commit` or `$codex-git-autopilot` counts. Do not commit because a task finished.

## Command
Run `--help` first.

`python "<SKILLS_ROOT>/codex-git-autopilot/scripts/auto_commit.py" --project-root <path> --files <path...> --no-push`

- `--files` accepts individual existing files, not directories or globs. Start with an empty index. For deletions or an already staged diff, inspect that diff and use the project's normal Git workflow without unstaging user work.
- Drop `.env`, credential files, and private keys. If the user named one, stop and warn. Do not commit it.
- Commit only by default (`--no-push` still accepted). Use `--push` only for an authorized push to the current branch on origin.
- `--skip-tests` only when the user asked to skip tests. The default gate is `auto_gate.py --mode quick`, which includes the security scan.
- `--message` when the user supplied the subject. Otherwise let the script build a conventional subject from the staged paths and show it.
- `--dry-run` previews selected paths, branch, message and push intent without staging, signing, running checks or publishing. It is not evidence that tests passed.
- Do not pass `--setup-gpg`. Do not run `git config` or generate a key. If signing is not configured, the script commits unsigned. Say that in the result.

## Gate
`status: blocked` means the commit did not happen. Check `git status` before any retry. Report the blocker and preserve unrelated changes.

## Reply
`status`, branch, subject, file list, gate result, and whether push ran or was skipped. On success, include the commit hash from the JSON. Do not paste keys or hook output beyond the blocking lines.

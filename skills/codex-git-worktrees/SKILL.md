---
name: codex-git-worktrees
description: Use when implementation must run in an isolated git worktree instead of the current workspace.
load_priority: on-demand
---

## TL;DR
Put the worktree in an ignored directory, create the branch the task needs, and run the project's test command before editing. Merge, push, and delete belong to `codex-branch-finisher` after the user chooses.

# Git Worktrees

## When
`$worktree`, `$isolate`, or the user asked for an isolated checkout. Do not create a worktree for a one-file edit in the current tree.

## Directory
1. Use `.worktrees/` if it exists, else `worktrees/`. If both exist, use `.worktrees/`.
2. If a genome already in context names a worktree directory, use that. Do not open the genome just to look.
3. If neither directory exists, ask once: `.worktrees/` (hidden) or `worktrees/`.

## Ignore check
Before `git worktree add`, the chosen directory must be ignored.

`git check-ignore -q -- .worktrees`

Exit 0 confirms the directory is ignored. Otherwise prefer an agreed directory outside the checkout or ask before changing `.gitignore`. Never change ignore rules as an incidental side effect.

## Create
`git worktree add "<dir>/<branch>" -b "<branch>"`

Use the branch name the user gave. If they did not, use a short slug from the task and include it in the reply. Do not create the branch when that name already exists; stop and report `git worktree list`.

## Setup and baseline
Do not install dependencies unless the user asked or the test command cannot start without them. Prefer the repo lockfile and an existing virtualenv. Do not run `pip install -e .` into an unnamed environment.

Start with the closest existing test command (`package.json` `test`, `python -m unittest`, `cargo test`, `go test ./...`). Include other stacks when crossing their boundaries. If no test is available, record the gap.

- Failures: paste the failure summary and stop. Do not start the feature on a red baseline.
- Pass: report the command, the result line, the worktree path, and the branch.

## Stop here
Do not merge, push, delete the branch, or remove the worktree in this skill. When the user says the work is finished, hand off to `codex-branch-finisher`.

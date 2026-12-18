---
name: codex-branch-finisher
description: Use when finished, tested implementation needs a user choice among merge, pull request, keep, or discard.
load_priority: on-demand
---

## TL;DR
Show the test result. If the user already chose a destination, honor just that choice. Otherwise offer the four options. Cleanup is separate and needs permission.

# Branch Finisher

## When
`$finish` or `$finish-branch`, after the user says implementation is complete. Do not merge, push, or delete because a gate or a plan reached its last checkbox.

## 1. Tests
Re-run the relevant project checks, including each affected stack. If none is available, report what you could not verify.

Failures: quote the summary and stop. Do not offer merge or a PR.

## 2. Base branch
`git merge-base HEAD main`, then `master` if that fails. If both exist or neither does, ask which base. Do not `git pull`. If the base is behind its remote, say so and wait.

## 3. Options
One evidence line (command, result, branch, base), then exactly these four lines. Stop.

```
Implementation complete. What would you like to do?

1. Merge back to <base> locally
2. Push and create a pull request
3. Keep the branch as-is
4. Discard this work
```

## 4. After the user chooses

1. **Merge.** Use the clean base checkout, `git merge <feature>`. On conflicts, stop. Re-run the same tests. Keep the branch and worktree unless cleanup was authorized.
2. **Pull request.** `git push -u origin <feature>`, then `gh pr create`. Title and body come from `git log <base>..HEAD` and the test command result. Keep the branch and the worktree.
3. **Keep.** Report the branch and the worktree path. Do not delete either.
4. **Discard.** List the branch, the commits, and the worktree path. Continue only after the user replies with the exact word `discard`. Remove the clean linked worktree before deleting its branch.

Never force-push. Never `git branch -D` for options 1–3. If `git worktree remove` fails because the shell is inside the worktree, say so and give the path. Do not switch to a harder delete.

## Cleanup

Check `git worktree list --porcelain` and `git status --porcelain -uall` in the target. Never remove the main checkout or a dirty worktree. From outside the linked worktree, remove only the confirmed path without force. Stop on any error; only then may an authorized branch deletion proceed.

| Option | Push | Delete branch | Remove worktree |
| --- | --- | --- | --- |
| 1. Merge | no | `git branch -d` after tests and permitted cleanup | only if authorized |
| 2. Pull request | yes | no | no |
| 3. Keep | no | no | no |
| 4. Discard | no | `git branch -D` after `discard` | yes |

Helper scripts from other skills: `--help` first, then the contract. Read their source only to fix them.

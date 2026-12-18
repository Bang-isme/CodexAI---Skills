# Session Summary Spec

The generator writes a Git snapshot and bracketed prompts. You fill the prompts from this session. Sample projects are not part of this contract. Do not invent auth modules, routes, or test counts.

## When To Generate

- The user asked for an end-of-session summary.
- They are pausing multi-step work and asked for a checkpoint before compaction or handoff.
- Do not generate one at the end of every small edit.

## What the script writes

Stdout JSON includes `status` and the summary path. The Markdown records checkpoint time, Git root, branch, HEAD, history range, recent commit subjects, and staged, unstaged, and untracked paths. It does not record dirty-file contents, task meaning, or command results.

## What you fill

Replace every `[Fill from the user request]` prompt before calling the file resumable.

| Section | Source |
| --- | --- |
| Goal, status | The user request. `in_progress` for a pause. `None` for an empty section |
| Completed, in progress, blocked | Work you can point at in the diff or the conversation |
| Decisions | The matching `.codex/decisions/` record, or the conversation. Include the reason. Do not invent a reason from a title |
| Commands verified | Commands you ran and the result line you saw |
| Next step | Verb, object, and a file or `TICKET-###` |
| AC / SILC | Active `SPEC.md` path, completed vs pending `AC-###` and `SILC-###`, seam status. `None` when no spec is active |

## How AI Uses It

1. When resuming a named task, locate its latest `in_progress` summary by matching the Goal, branch, and repository; `last-session` selects a Git-history boundary, not a task narrative. Confirm the recorded HEAD is still in the current branch history and reconcile the commit range and working-tree snapshot. For a first checkpoint spanning days, use the task's start time as `--since`; follow-up checkpoints can use `last-session` after the previous summary is complete.
2. Before handing it off, replace every bracketed prompt with the goal, status, completed work, exact resume point, blockers, verified commands, next steps, and open questions from the current session. Use `in_progress` for a resumable pause.
3. Expand each generated decision title with its reason and any relevant rejected alternative, using the matching `.codex/decisions/` record or current conversation; never infer rationale from a title.
4. Record only commands actually run and their observed results; do not infer task status from commits alone.
5. The worktree section records paths, not status codes or file contents. Inspect `git diff --cached` and `git diff` separately for staged/unstaged changes, and inspect untracked files before resuming.
6. Each generator run creates a new file and reserves its filename exclusively so concurrent runs cannot replace each other's checkpoint. When refreshing a checkpoint, carry forward the task narrative and verified commands, then fill all prompts in the new file. The `Checkpoint created` timestamp is fixed at generation to whole-second precision; edits to the summary do not move it. For a committed recorded HEAD, commit history is the exact `checkpoint HEAD..current HEAD` range, including descendants whose committer dates predate the checkpoint. If the prior checkpoint says `HEAD: unborn`, all commits reachable from current HEAD are included. `last-session` only considers checkpoints for the current Git branch and repository whose recorded HEAD is an ancestor of current HEAD, and rejects the newest matching summary while its generated prompts remain. When no prior checkpoint exists, the generator falls back to the explicit date/time cutoff; legacy summaries without a timestamp use midnight on the date in their filename for that fallback. Legacy summaries must still contain matching branch identity, a valid HEAD (or `unborn`), and complete task-state fields. Rootless legacy summaries are trusted only when their summary directory is inside the current repository.
7. If the recipient uses another checkout, transfer the matching branch/commit or an authorized patch separately.
8. Continue from the listed resume point after confirming the relevant files and decisions still match.
9. Avoid re-asking questions already answered in `decisions`.

## Quality Rules

- Every session summary must have at least: goal, status, files modified, next steps, and (when a spec or multi-domain flow is active) the active `SPEC.md` / plan path, completed vs pending `AC-###` / `SILC-###` IDs, and integration seam state.
- A checkpoint must describe staged, unstaged, and untracked files as captured at generation time; refresh it if the worktree changes afterward.
- Decisions must include the reason, not just the choice.
- Commands must include actual output, not "should pass."
- Next steps should be actionable (verb + object + exact file or ticket ID).
- Before presenting a summary as a handoff, replace all bracketed prompts; use `None` when a section has no entries.
- A path-only worktree snapshot is not a portable copy of uncommitted changes.
- Confirm the recorded branch, HEAD, and `--since` window cover the task before relying on the checkpoint.

## Retention Guideline

- Keep the latest five summaries regardless of age; archive older summaries only when they are more than 90 days old, matching `context-compactor-spec.md`.
- The compactor preserves compact change history, not a resumable task checkpoint. Move milestone knowledge that must persist into human-owned project docs before old summaries are archived.

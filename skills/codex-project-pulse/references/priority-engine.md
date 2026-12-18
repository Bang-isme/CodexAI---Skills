# Priority Engine

Build the queue from `sprint-state.json`, `blockers.json`, and `milestones.json`. If a field is missing, skip that modifier. Do not invent a story, a test failure, or a person to contact.

`final_score = base_score + urgency_bonus + deadline_bonus + blocker_penalty`

| Priority | Base |
| --- | --- |
| `critical` | 100 |
| `high` | 70 |
| `medium` | 40 |
| `low` | 10 |

| Modifier | When | Change |
| --- | --- | --- |
| Dependency | Another story in the file lists this id as a dependency | +30 |
| Deadline | Linked milestone inside 3 / 7 / 14 days | +40 / +20 / +10 |
| Stale WIP | `in_progress` and `started_at` is more than 3 days ago | +20 |
| Blocked | Story status is `blocked` | -50 |
| Review waiting | Status is `in_review` | +15 |

A blocked story stays off the "start work" list. Add one `unblock` item for that story. Its score is `critical` base 100, plus the dependency bonus and the deadline bonus when those fields exist. The unblock action is the `description` already on the blocker. If the blocker has no next step, ask the user.

Add a `fix` item only when a command in this session failed. Use the command's summary as the action. Do not scan the repo for a quality score during queue generation.

Then add `continue` for `in_progress`, `review` for `in_review`, and `start` for `todo`. Sort by score descending.

## WIP

If `in_progress` stories already exceed the limit, do not recommend `start`.

| Who is working | Limit |
| --- | --- |
| One person | 2 |
| Two or three | 3 |
| The user did not say | 2 |

## Reorder

`$priority reorder` writes the ids the user sent, in that order, with their reason and the previous order. Do not show a sample order.

## Refresh

Rebuild the queue on `$today` when the user asked for priorities, and after `$done`, `$block`, `$unblock`, or a milestone edit. A status question can read the existing queue without rewriting it.

## No sprint file

Say there is no sprint. Do not switch to a kanban scan of TODOs or tests. Ask before `$sprint-init`.

## Forecast

When `velocity_history` has three `delivered` numbers, recommended commitment is their average times 0.85. Otherwise say there is not enough history.

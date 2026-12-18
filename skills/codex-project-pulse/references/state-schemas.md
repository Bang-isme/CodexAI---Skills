# State Schemas

Field names for `.codex/pulse/`. Write only values the user gave or a command printed. Empty arrays stay empty. Recompute `metrics` from `stories` when you save. Do not type a metric that disagrees with the stories.

## sprint-state.json

- `sprint`: `name`, `number`, `goal`, `start_date`, `end_date`, `status` (`active` or `closed`)
- `stories[]`: `id`, `title`, `status`, `priority`, `points`, `owner`, `started_at`, `completed_at`, `verification`, `pr`, `blocked_by`, `blocked_since`, `notes`
- `metrics`: `total_points`, `completed_points`, `stories_total`, `stories_done`, `stories_in_progress`, `stories_blocked`, `stories_todo`
- `velocity_history[]`: `sprint`, `planned`, `delivered` from sprints the user closed

`done` requires `verification` set to a command and result. `owner` stays empty when the user did not name one.

### Story status

| Status | From | To |
| --- | --- | --- |
| `todo` | — | `in_progress` |
| `in_progress` | `todo`, `blocked` | `in_review`, `blocked`, `done` |
| `in_review` | `in_progress` | `in_progress`, `done` |
| `blocked` | `in_progress`, `todo` | `in_progress` after the user confirms |
| `done` | `in_review`, `in_progress` | — |
| `carried_over` | any, at sprint close | — |

### Priority

| Priority | Score | Use |
| --- | --- | --- |
| `critical` | 100 | Production broken, data loss, or an open security incident |
| `high` | 70 | Sprint-goal dependency or a dated commitment |
| `medium` | 40 | Committed sprint work |
| `low` | 10 | Cleanup the user ranked last |

## priority-queue.json

- `generated_at`
- `queue[]`: `rank`, `id`, `title`, `type`, `score`, `reason`, `action`
- `override` when the user reordered: `timestamp`, `previous_order`, `new_order`, `reason`

| Type | Meaning |
| --- | --- |
| `unblock` | Remove a blocker before other work on that story |
| `fix` | A failure a command in this session reported |
| `continue` | Resume `in_progress` |
| `start` | Begin `todo` |
| `review` | `in_review` |
| `quality` | Debt the user asked to schedule |

`reason` cites a field on the story, blocker, or milestone. `action` uses the text already stored, or asks the user.

## blockers.json

- `active_blockers[]`: `id`, `story_id`, `description`, `created_at`, `age_days`, `owner`, `escalation_contact`, `category`, `attempted_resolution[]`, `stale`, `impact`
- `resolved_blockers[]`: the same identity plus `resolved_at` and `resolution` after the user confirms

| Category | Stale after |
| --- | --- |
| `external`, `dependency` | 2 days |
| `technical`, `knowledge` | 1 day |
| `infrastructure` | 4 hours |

`age_days` is computed from `created_at`. A stale blocker is flagged in the brief. It is not assigned to a person the file does not name.

## risk-register.json

- `active_risks[]` and `resolved_risks[]`: `id`, `description`, `severity` (`high`, `medium`, `low`), `probability` (`high`, `medium`, `low`), `impact`, `mitigation`, `owner`, `created_at`, `last_reviewed`, `related_stories`, `status`

| Status | Meaning |
| --- | --- |
| `identified` | Logged, not yet reviewed |
| `monitoring` | Mitigation is written down |
| `escalated` | The user asked to raise it |
| `resolved` | The user closed it |
| `accepted` | The user accepted it and the reason is in `mitigation` |

High severity with high probability is the item to mention first. Do not raise severity because a date is close. Closeness belongs on the milestone.

## milestones.json

- `milestones[]`: `id`, `name`, `date`, `description`, `status` (`upcoming`, `completed`, `missed`), `days_remaining`, `dependencies`, `readiness`, `readiness_reason`

| Readiness | When |
| --- | --- |
| `on_track` | Dependencies are not blocked and the date is more than 7 days away |
| `at_risk` | A dependency is blocked or story progress is behind time |
| `critical` | A dependency is blocked and the date is inside 3 days |
| `completed` | The user said it shipped |
| `missed` | The date is past and status is not `completed` |

| Days left | In the brief |
| --- | --- |
| More than 14 | Omit |
| 7–14 | Mention |
| 3–7 | Flag |
| 0–3 | Urgent |
| Negative | Overdue |

## Lifecycle

- `$sprint-init` creates the five files. Missing lists are `[]`.
- `$today` reads files. It does not create them.
- `$done`, `$wip`, `$block`, and `$unblock` update `sprint-state.json`, and the queue or blockers when that command changes them.
- `$sprint-close` writes velocity, archives to `.codex/pulse/archive/sprint-N/`, and starts the next sprint only with the stories the user confirmed.

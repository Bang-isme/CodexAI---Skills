# Daily Brief Template

Render this from files under `.codex/pulse/` and from commands you ran. Delete any section whose source is missing. Write `unknown` for a number you did not calculate. Do not copy stories, owners, or percentages from memory.

## Collect

1. `sprint-state.json` for goal, dates, and story status.
2. `blockers.json` for active blockers.
3. `milestones.json` for dates inside 14 days.
4. `risk-register.json` for active risks.
5. `priority-queue.json` only if it was built from those files.
6. Latest `.codex/sessions/` summary, if one exists.
7. `git log --oneline --since=yesterday` when the directory is a Git repo.

Do not start tests, lint, or a security scan to fill the brief.

## Calculate

- Story progress: count stories whose status is `done`, divided by stories in the sprint file.
- Time elapsed: `(today - start_date) / (end_date - start_date)` when both dates parse.
- If either input is missing, omit the percent.
- Velocity status needs both percents. Behind means story progress is more than 15 points below time elapsed. Otherwise say on track only when no sprint-goal story is blocked.
- Blocker age over 2 days is stale. Age over 1 day is aging.
- Milestone: 3 days or fewer is urgent. 7 days or fewer is approaching.

## Shape

```markdown
# Daily brief — YYYY-MM-DD

## Sprint: <goal from sprint-state.json>
Progress: <done>/<total> stories. Time: day <d>/<t> (<percent>%).
Status: <on track | behind | blocked>.

## Blockers
- <story id> — <description> — <age> days — <recorded next action or "no action recorded">

## Risks
- <id> — <severity> — <mitigation from the file>

## Deadlines
- <name> — <date> — <days left> — <readiness>

## Today
1. <story id> — <action from the queue or the blocker> — <reason citing a field>
2. ...
3. ...

## Yesterday
- <commit subject or completed line from the session summary>
```

Rules:

- Cap "Today" at three items.
- A blocked sprint-goal story cannot be described as on track.
- Omit Quality. Add it only when a gate command in this turn printed counts, and quote those counts.
- Omit velocity unless `velocity_history` has at least three delivered numbers. The forecast is the average of those three, times 0.85.
- No sprint file: say no active sprint, list up to five commit subjects from `git log --oneline -5`, and ask before `$sprint-init`. Do not invent project health.
- Last two days of a sprint: recommend finishing `in_progress` stories. Do not recommend a new story.
- Reply in the user's language with these same fields.

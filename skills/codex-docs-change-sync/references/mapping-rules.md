# Mapping Rules (MVP)

## Default Mapping Conventions

- `src/<module>/` -> `docs/<module>.md` or `docs/<module>/`
- `lib/<module>/` -> `docs/api/<module>.md`
- `src/index.*` or `src/main.*` -> `README.md`
- Public API related changes -> include `README.md`
- Schema/model changes -> include `docs/database.md` and/or `docs/schema.md` if present

## Reference Search Patterns

1. Search markdown files under `docs/` and root `README.md` for:
   - changed file paths
   - module names from changed paths
   - changed file stem tokens
2. Add matching docs as medium-confidence candidates.

## Include only when the doc can be stale

1. Include `README.md` when a public API, install step, or user-facing command changed.
2. Include `CHANGELOG.md` when the user asked for a release note, or when you are already documenting a user-visible behavior change. A test-only or comment-only diff is not a changelog candidate.
3. Skip a doc that does not mention the changed behavior.

## Skip

- `tests/**`, `*.test.*`, or `*.spec.*` with no production change → `no-doc-update`
- Formatter, lockfile, or comment-only diffs → `no-doc-update`
- Example: `src/billing/refunds.ts` changes the window from 14 days to 30. `docs/billing.md` is high if it still says "14-day refund". `README.md` is skip when it never states the window. Do not edit either file until the user asks.

## Notes

- This MVP is report-only: it suggests docs candidates and reasons, but does not edit docs.
- Default diff scope should be `auto`:
  - staged -> unstaged -> last-commit
  - report which scope was used
- Confidence levels:
  - `high`: convention match or exact rule hit
  - `medium`: reference search hit
  - `low`: heuristic fallback

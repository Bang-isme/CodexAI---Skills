# Monitoring Loops

Attach a loop only when the change repeats, ships, or can drift after you leave. A one-time bugfix does not get a loop. Its regression test is the signal.

## Contract

| Field | Question | Example |
| --- | --- | --- |
| `signal` | What do you observe? | Failures of `tests/test_checkout.py` on main |
| `healthy` | What is good? | 0 failures for 20 runs |
| `drift` | What is bad? | The same test fails twice in a day |
| `action` | What do you do when it is red? | Stop the ship and open `$root-cause` |

Name the check frequency and the owner. A loop with no owner is a slogan.

## When

| Situation | Loop |
| --- | --- |
| One bugfix | No. Add the regression test |
| New or changed CI | Yes. Duration and pass rate |
| Performance change | Yes. The same percentile you optimized |
| Dependency upgrade | Yes. Install warnings and the smoke test |
| API or schema contract | Yes. The seam's error rate or contract test |
| Docs | Only if setup steps already rot. Prefer a check that runs the README command |

## Prefer a machine

| Memory | Replacement |
| --- | --- |
| "Remember to run tests" | The project's existing test command in CI |
| "Keep coverage high" | A threshold that already exists, or do not invent one in the same change |
| "Update docs when the API changes" | `codex-docs-change-sync` when that skill is in use |
| "Watch vulnerabilities" | `security_scan.py` or `npm audit` on the release path |

Do not add a new dashboard, a new coverage gate, and a new scheduled job as part of an unrelated fix.

## Shape

```markdown
### Monitoring
| Signal | Healthy | Drift | Action |
| --- | --- | --- | --- |
| <observable> | <good> | <bad> | <next command or owner> |
```

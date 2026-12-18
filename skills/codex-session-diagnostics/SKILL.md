---
name: codex-session-diagnostics
description: Use when auditing a completed agent session for missed skills, plan drift, repeated work, request conflicts, or verification gaps with redacted path:line evidence.
load_priority: on-demand
version: "19.0.0"
---

## TL;DR
Audit a completed session across 7 evidence dimensions using read-only inspection, context-safe transcript slicing, `path:line` pointers (never guesses), and mandatory secret/PII redaction before writing any report.

# Session Diagnostics (`$diagnose`)

## Activation
- Explicit `$diagnose`, `$session-audit`, or "audit why this session drifted / missed skills / repeated work".
- Post-mortem review after a complex or troubled multi-step build.

## 7 Evidence Dimensions
Inspect each dimension against transcript/session artifacts and git history (full checklist in `references/dimensions-and-safety.md`):
1. **Skill Timeline & Misses:** Which skills should have triggered under the 1% Rule vs. which were actually loaded and followed.
2. **Stumbles & Loops:** Repeated failing commands, unverified retries, or thrashing on the same file.
3. **Plan Adherence & Drift:** Scope added without authorization, skipped checkboxes, or broken `SILC-###` / `AC-###` seams.
4. **Repeated Work:** Re-reading the same large files, re-running identical checks without code changes, or redoing completed edits.
5. **Request Conflicts:** Unresolved tension between user instructions, repo rules, or active specs.
6. **Quality & Verification Evidence:** Claims made without fresh command output, missing regression tests, or unverified config edits.
7. **Cost & Time Hotspots:** Disproportionate tool loops, oversized skill/context loads, or unnecessary subagent fan-out.

## Context-Safe & Redaction Rules
- Never dump whole multi-megabyte transcripts into context; slice by targeted search and line ranges.
- Every finding MUST cite concrete `path:line` (or `commit:<sha>`) evidence, concrete symptom, root cause, and smallest corrective skill/workflow edit.
- **Mandatory Redaction:** Scrub API keys, tokens, emails, hostnames, private URLs, and credentials before outputting or saving any diagnostic report.

## Reference Files
- `references/dimensions-and-safety.md`

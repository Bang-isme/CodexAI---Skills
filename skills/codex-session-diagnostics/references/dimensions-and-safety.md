# Session Diagnostics — 7 Dimensions & Redaction Policy

## Evidence Rules
- Cite exact `path:line` or `git:<sha>` for every finding; drop claims that lack direct evidence.
- Classify findings as `Must-Fix` (broke correctness, safety, or user ask), `Should-Fix` (wasted cycles or drifted from plan), or `Nice-to-Have` (minor polish).
- Recommend the **smallest concrete fix** (e.g., tighten a skill trigger description, add a guard clause, or add a regression test).

## Context-Safe Reading
1. Locate session logs, `.codex/sessions/`, or git diffs first (`list_dir` / `git log --stat`).
2. Search with targeted patterns (`grep -n`) before reading bounded line windows (`150–250` lines).
3. Summarize each dimension in 3–5 bullet points; never paste raw log dumps into reports.

## Redaction Checklist (Mandatory Before Output)
Scrub every occurrence of:
- Bearer tokens, `sk-*`, `ghp_*`, `AIza*`, AWS/GCP keys, private PEM blocks.
- Passwords, connection strings (`postgres://`, `mongodb+srv://`), cookies, session IDs.
- Personal emails, internal hostnames, and private customer payloads.
Replace scrubbed values with `[REDACTED:<type>]`.

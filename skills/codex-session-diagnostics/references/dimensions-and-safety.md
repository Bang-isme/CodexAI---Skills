# Session Diagnostics — 7 Dimensions & Redaction Policy

## Evidence Rules
- Cite exact `path:line` or `commit:<sha>` for every finding. Drop claims that lack direct evidence.
- Classify findings as `Must-Fix` (broke correctness, safety, or the user ask), `Should-Fix` (wasted cycles or drifted from the plan), or `Nice-to-Have` (minor polish).
- Recommend the smallest concrete fix: one skill trigger, one guard, or one regression test.
- A clean dimension is the word `clear`. Do not write a paragraph for it.
- Cost and time are counts of tool calls you saw. Unknown stays unknown. Do not estimate tokens or money.

## Context-Safe Reading
1. Locate session logs, `.codex/sessions/`, or `git log --stat` first.
2. Search with a targeted pattern before reading a window of about 150–250 lines.
3. Do not paste raw logs into the report or into a later tool call.

## Redaction Checklist (Mandatory Before Output)
Scrub every occurrence of:
- Bearer tokens, `sk-*`, `ghp_*`, `AIza*`, AWS/GCP keys, private PEM blocks.
- Passwords, connection strings (`postgres://`, `mongodb+srv://`), cookies, session IDs.
- Personal emails, internal hostnames, and private customer payloads.

Replace scrubbed values with `[REDACTED:<type>]`. Do not write the report to a file unless the user asked.

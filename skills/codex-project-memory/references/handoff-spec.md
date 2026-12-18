# Handoff Spec

`generate_handoff.py` writes `.codex/handoff.md`. You correct it from the repo. Do not copy a sample stack, vendor, or route into the file.

## When To Generate

The user asked for a portable handoff for another person or tool. Do not generate one as a side effect of a normal edit.

## Required contents

Fill only from files, Git, and decisions you opened.

| Section | Source |
| --- | --- |
| Project name, languages, frameworks | Manifests and README, not a guess |
| Architecture | Directories that exist |
| Branch, HEAD | `git status` and `git rev-parse` |
| Done / in progress | The diff or the active spec's `AC-###` |
| SILC | Completed vs pending `SILC-###` seams, or `None` |
| Decisions | `.codex/decisions/` with the recorded reason |
| Key files | Paths you would open first, each with a purpose you verified |
| Setup | Commands that exist in the repo |
| Next step | The next file or ticket |
| Known issues | Issues you reproduced or the user named |

The Git section lists dirty paths. It does not contain their contents. Another checkout needs the branch, the commit, or a patch the user authorized.

## How To Use

1. Run `generate_handoff.py`.
2. Open the generated `handoff.md`.
3. Replace any claim the generator could not have seen with a verified fact, or delete the claim.
4. The reader should be able to find the stack and the next file without asking again.

## Quality Rules

- Handoff must be self-contained for stack and starting point.
- Include setup commands that exist on a fresh clone.
- List key files with purpose, not just paths.
- Include active `SPEC.md` / plan links, completed vs pending `AC-###` and `SILC-###` integration seams, and the exact next ticket when multi-step work is in flight.
- Include recent decisions with reasons.
- Flag known issues you can point at.
- Treat the uncommitted-changes list as a path snapshot, not a code transfer.

## Update frequency

Regenerate when the user asks after an architecture change, a dependency migration, a large refactor, or a release branch. Do not regenerate on every commit.

## Privacy

Read the file before sharing. Remove API keys, passwords, and internal URLs. The memory scripts redact some patterns; you still check.

---
name: codex-design-md
description: Use for DESIGN.md visual identity contracts; author, scaffold, lint, diff, and export design contracts with the native CodexAI engine.
load_priority: on-demand
---

## TL;DR

Write `DESIGN.md` when the visual identity must survive the next session. A contrast fix or a single component tweak does not get a contract. Lint before you trust or export the file.

## When to skip

Do not scaffold `DESIGN.md` for a one-off. The checkout total is `#9CA3AF` on white: change the component color in code. Do not add a phi grid, an 8% hairline input border, or a new contract file.

Create a contract when later sessions, other authors, or a Tailwind or DTCG export must share the same values.

## Flow

1. Run `python skills/codex-design-md/scripts/design_contract.py --help` once in the session. Skip `doctor` when `scaffold` or `lint` already runs.
2. If the file is missing and a contract is warranted, run `scaffold` once. The script refuses to overwrite an existing file unless `--force` is passed. Do not pass `--force` over a contract you have not read.
3. Open `references/spec-essentials.md` while editing tokens. Use exact values. `primary: "#1F6B4A"` is a token. "Calm forest green" is not. Include `primary` whenever `colors` exists.
4. Run `lint` and fix broken references and section order before UI work claims to follow the contract.
5. Run `diff` only when reviewing a token change. Run `export` to Tailwind or DTCG only after lint is clean and someone needs the file. Flags are in `references/cli-commands.md`. Open `references/integration-playbook.md` only when this contract is paired with a new visual language from `codex-frontend-design`.

## Rules

- One contract per product surface. Do not dump every screen into one file.
- Reuse the product's tokens. Do not replace an existing type system with the starter Fraunces or phi scale.
- An input border recorded in the contract must be visible, about 3:1 against the adjacent surface. An 8% hairline may be a divider token, not the only control border.
- Do not load `codex-frontend-design` just to lint an existing file.

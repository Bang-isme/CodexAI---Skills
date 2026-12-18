#!/usr/bin/env python3
"""Antigravity SessionStart: inject the routing rule. Fail open."""
from __future__ import annotations

import json
import sys


MESSAGE = (
    "CodexAI 1% Rule: if a skill might apply, read its SKILL.md before exploring or editing. "
    "Do not wait for a slash command. Process skills first, implementation second, verification last. "
    "Skip skills for definitions, conversions, one-line commands, greetings, and questions that do not change the project. "
    "UI work uses the matching craft pillar. Bugs get root-cause debugging before a fix. "
    "Do not claim done without fresh command output."
)


def main() -> int:
    print(
        json.dumps(
            {"injectSteps": [{"systemMessage": {"systemMessage": MESSAGE}}]},
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception:
        print(json.dumps({"injectSteps": []}))
        raise SystemExit(0)

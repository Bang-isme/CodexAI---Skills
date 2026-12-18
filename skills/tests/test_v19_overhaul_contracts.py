#!/usr/bin/env python3
"""Contracts for the 19.0.0 routing and frontend-craft overhaul."""
from __future__ import annotations

import json
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS_ROOT = REPO_ROOT / "skills"


class TestV19OverhaulContracts(unittest.TestCase):
    def test_version_alignment(self) -> None:
        version = (SKILLS_ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        targets = [
            SKILLS_ROOT / ".system" / "manifest.json",
            REPO_ROOT / ".codex-plugin" / "plugin.json",
            REPO_ROOT / ".claude-plugin" / "plugin.json",
            REPO_ROOT / ".cursor-plugin" / "plugin.json",
            REPO_ROOT / "antigravity" / "plugin.json",
        ]
        for path in targets:
            payload = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(payload.get("version"), version, str(path))
        market = json.loads((REPO_ROOT / ".cursor-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(market["plugins"][0]["version"], version)
        for path in SKILLS_ROOT.glob("codex-*/SKILL.md"):
            for field in path.read_text(encoding="utf-8").split("---", 2)[1].splitlines():
                if field.startswith("version:"):
                    self.assertEqual(field.split(":", 1)[1].strip(' "\''), version, str(path))

    def test_master_is_compact_and_names_the_one_percent_rule(self) -> None:
        master = (SKILLS_ROOT / "codex-master-instructions" / "SKILL.md").read_text(encoding="utf-8")
        self.assertLess(len(master.split()), 550)
        for required in (
            "<SUBAGENT-STOP>",
            "1%",
            "Red flags",
            "skill-tiers.md",
            "claude-code-tools.md",
            "codex-tools.md",
            "antigravity-tools.md",
            "4-Tier",
            "7-Stage SDLC + SILC",
        ):
            self.assertIn(required, master)
        description = master.split("description:", 1)[1].split("\n", 1)[0].strip()
        self.assertTrue(description.startswith("Use "))
        self.assertLessEqual(len(description), 220)
        self.assertNotIn("any conversation", description.lower())

    def test_antigravity_rule_hook_and_workflow_descriptions(self) -> None:
        plugin = json.loads((REPO_ROOT / "antigravity" / "plugin.json").read_text(encoding="utf-8"))
        self.assertLessEqual(len(plugin.get("description", "")), 160)
        self.assertGreaterEqual(len(plugin.get("suggestedPrompts", [])), 3)

        agents = (REPO_ROOT / "antigravity" / "rules" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("1% Rule", agents)
        self.assertNotIn("trigger:", agents.split("<!--", 1)[0])

        named = (REPO_ROOT / "antigravity" / "rules" / "codexai-core.md").read_text(encoding="utf-8")
        self.assertTrue(named.startswith("---\n"))
        self.assertIn("trigger: always_on", named)

        hooks = json.loads((REPO_ROOT / "antigravity" / "hooks.json").read_text(encoding="utf-8"))
        self.assertNotIn("hooks", hooks)
        session = hooks["codexai-session"]["SessionStart"]
        pre = hooks["codexai-ui-write"]["PreToolUse"][0]
        self.assertTrue(session)
        self.assertIsInstance(pre["hooks"][0]["command"], str)

        claude = json.loads((REPO_ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))
        self.assertEqual(claude["hooks"]["SessionStart"][0]["matcher"], "startup|resume|clear|compact")
        self.assertIn("SubagentStart", claude["hooks"])

        for path in (SKILLS_ROOT / ".workflows").glob("*.md"):
            text = path.read_text(encoding="utf-8")
            self.assertIn("\ndescription: Use ", text, path.name)
            desc = text.split("description:", 1)[1].split("\n", 1)[0].strip()
            self.assertGreater(len(desc), len(path.stem) + 8, path.name)

    def test_session_diagnostics_is_registered(self) -> None:
        skill = SKILLS_ROOT / "codex-session-diagnostics"
        self.assertTrue((skill / "SKILL.md").is_file())
        self.assertTrue((skill / "references" / "dimensions-and-safety.md").is_file())
        manifest = json.loads((SKILLS_ROOT / ".system" / "manifest.json").read_text(encoding="utf-8"))
        self.assertIn("codex-session-diagnostics", manifest["skills"])
        self.assertIn("codex-session-diagnostics", manifest["load_order"]["on-demand"])
        aliases = json.loads((SKILLS_ROOT / ".system" / "references" / "aliases.json").read_text(encoding="utf-8"))
        names = {row["alias"] for row in aliases["short"]}
        self.assertIn("$diagnose", names)
        self.assertIn("$session-audit", names)

    def test_four_frontend_craft_pillars_and_starter_tokens(self) -> None:
        refs = SKILLS_ROOT / "codex-frontend-design" / "references"
        pillar_1 = (refs / "golden-ratio-grids.md").read_text(encoding="utf-8")
        for token in ("1.618", "Phi Grid", "8pt", "Fibonacci", "104"):
            self.assertIn(token, pillar_1)
        pillar_2 = (refs / "typography-harmonic-scales.md").read_text(encoding="utf-8").lower()
        for token in ("clamp(", "1.250", "1.333", "1.414", "1.500", "1.618", "cap-height"):
            self.assertIn(token, pillar_2)
        pillar_3 = (refs / "anti-slop-borders-motion.md").read_text(encoding="utf-8").lower()
        for token in ("hairline", "border-top", "cubic-bezier(0.16, 1, 0.3, 1)", "micro-nudge"):
            self.assertIn(token, pillar_3)
        pillar_4 = (refs / "rounding-visual-balance.md").read_text(encoding="utf-8").lower()
        for token in ("concentric", "optical", "squircle", "proximity"):
            self.assertIn(token, pillar_4)

        css = (SKILLS_ROOT / "codex-frontend-implementation" / "starters" / "design-system.css").read_text(encoding="utf-8")
        for token in ("--space-26: 6.5rem", "104px", "calc(var(--inner-r) + var(--panel-pad))", "cubic-bezier(0.16, 1, 0.3, 1)"):
            self.assertIn(token, css)

        for skill_name in ("codex-frontend-design", "codex-frontend-implementation", "codex-visual-quality-gate"):
            text = (SKILLS_ROOT / skill_name / "SKILL.md").read_text(encoding="utf-8")
            for pillar in (
                "golden-ratio-grids.md",
                "typography-harmonic-scales.md",
                "anti-slop-borders-motion.md",
                "rounding-visual-balance.md",
            ):
                self.assertIn(pillar, text, skill_name)

    def test_native_symptom_descriptions_stay_within_the_host_limit(self) -> None:
        expected = {
            "codex-systematic-debugging": "flaky",
            "codex-frontend-design": "faint text",
            "codex-visual-quality-gate": "keyboard focus",
            "codex-frontend-implementation": "checkout",
        }
        for skill, needle in expected.items():
            text = (SKILLS_ROOT / skill / "SKILL.md").read_text(encoding="utf-8")
            description = text.split("description:", 1)[1].split("\n", 1)[0].strip()
            self.assertTrue(description.startswith("Use "), skill)
            self.assertLessEqual(len(description), 220, skill)
            self.assertIn(needle, description, skill)


if __name__ == "__main__":
    unittest.main()

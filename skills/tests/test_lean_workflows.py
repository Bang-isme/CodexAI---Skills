"""Lean workflow contracts: short default path, deep path kept, aliases and safety intact."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"

LEAN_SKILLS = (
    "codex-workflow-autopilot",
    "codex-intent-context-analyzer",
    "codex-logical-decision-layer",
    "codex-reasoning-rigor",
    "codex-plan-writer",
    "codex-spec-driven-development",
    "codex-subagent-execution",
    "codex-test-driven-development",
    "codex-systematic-debugging",
    "codex-verification-discipline",
)

ON_DEMAND = (
    "codex-intent-context-analyzer",
    "codex-verification-discipline",
)

WORD_CEILING = {
    "codex-workflow-autopilot": 1100,
    "codex-intent-context-analyzer": 1000,
    "codex-logical-decision-layer": 550,
    "codex-reasoning-rigor": 750,
    "codex-plan-writer": 850,
    "codex-spec-driven-development": 700,
    "codex-subagent-execution": 800,
    "codex-test-driven-development": 700,
    "codex-systematic-debugging": 750,
    "codex-verification-discipline": 550,
}

REMOVED_OVERHEAD = (
    "always-loaded",
    "Announce at start",
    "2-5 minutes",
    "First-time fix rate",
    "You MUST complete each phase before proceeding",
    "Design Self-Review",
)


def skill_text(name: str) -> str:
    return (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")


def description_of(text: str) -> str:
    return text.split("description:", 1)[1].split("\n", 1)[0].strip()


class LeanWorkflowTests(unittest.TestCase):
    def test_intent_and_verification_are_on_demand(self) -> None:
        for name in ON_DEMAND:
            text = skill_text(name)
            with self.subTest(skill=name):
                self.assertIn("\nload_priority: on-demand\n", text)
                self.assertNotIn("load_priority: always", text)
                self.assertNotIn("always-loaded", text)

    def test_each_skill_has_a_default_and_a_deep_path(self) -> None:
        for name in LEAN_SKILLS:
            text = skill_text(name)
            with self.subTest(skill=name):
                self.assertIn("\n## Default\n", text)
                self.assertIn("\n## Deep\n", text)
                self.assertLessEqual(len(text.split()), WORD_CEILING[name])
                description = description_of(text)
                self.assertTrue(description.startswith("Use "), name)
                self.assertLessEqual(len(description), 220, name)
                for phrase in REMOVED_OVERHEAD:
                    self.assertNotIn(phrase, text, name)

    def test_aliases_and_safety_contracts_remain(self) -> None:
        expected = {
            "codex-intent-context-analyzer": ("$intent", "needs_confirmation", "4-Tier", "workflow-routing-contract.json"),
            "codex-verification-discipline": ("$verify", "$evidence", "NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE"),
            "codex-workflow-autopilot": ("$route", "$create", "$prototype", "$brainstorm", "$teach", "SILC"),
            "codex-logical-decision-layer": ("$think", "$decide", "chain-of-thought"),
            "codex-reasoning-rigor": ("$rigor", "precision-ladder.md", "trust-boundary validation"),
            "codex-plan-writer": ("$plan", "workflow-routing-contract.json", "explicitly requested implementation", "SILC"),
            "codex-spec-driven-development": ("$spec", "init_spec.py", "check_spec.py", "SILC-001"),
            "codex-subagent-execution": ("$sdd", "$dispatch", "$review-feedback", "disjoint"),
            "codex-test-driven-development": ("$tdd", "$red-green", "NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST"),
            "codex-systematic-debugging": ("$root-cause", "$trace", "flaky", "NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST", "precision-ladder.md"),
        }
        for name, needles in expected.items():
            text = skill_text(name)
            for needle in needles:
                with self.subTest(skill=name, needle=needle):
                    self.assertIn(needle, text)

    def test_intent_json_fields_and_conditional_confirmation_stay(self) -> None:
        text = skill_text("codex-intent-context-analyzer")
        for field in (
            "pain_points",
            "normalized_prompt",
            "design_operation",
            "surface_mode",
            "supporting_agents",
            "ambiguity_reasons",
            "required_evidence",
            "suggested_agent",
        ):
            self.assertIn(field, text)
        self.assertNotIn("Keep `needs_confirmation` true by default", text)
        self.assertNotIn('If user says "just do it", still ask 2 short boundary questions.', text)
        self.assertIn("unified-memory-architecture.md", text)

    def test_route_object_and_lean_depth_policy(self) -> None:
        skill = skill_text("codex-workflow-autopilot")
        for field in ("workflow_type", "exit_criteria", "coordination_overlay", "ceremony"):
            self.assertIn(field, skill)
        self.assertNotIn("wait for explicit user approval before Phase 3", skill)
        self.assertNotIn("Activate after intent analysis is confirmed.", skill)
        self.assertNotIn("confirm requirements and constraints", skill.lower())

        contract = json.loads(
            (SKILLS / "codex-workflow-autopilot" / "references" / "workflow-routing-contract.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(contract["depth_policy"]["default"], "lean")
        self.assertGreaterEqual(len(contract["depth_policy"]["deep_triggers"]), 4)
        self.assertNotIn("acceptance criteria", contract["overlays"]["scrum"]["signals"])
        self.assertIn("release readiness", contract["overlays"]["scrum"]["signals"])
        self.assertTrue(contract["confirmation_policy"]["plan_only_request"]["stop_after_plan"])

    def test_plan_and_create_refs_keep_authorization_rules(self) -> None:
        plan = skill_text("codex-plan-writer").lower()
        self.assertIn("explicitly requested implementation", plan)
        self.assertNotIn("user has reviewed and approved the plan", plan)

        workflow_plan = (
            SKILLS / "codex-workflow-autopilot" / "references" / "workflow-plan.md"
        ).read_text(encoding="utf-8")
        self.assertIn("plan-only", workflow_plan)
        self.assertIn("continue within the authorized scope", workflow_plan.lower())
        self.assertIn("SILC", workflow_plan)
        self.assertNotIn("Stop before implementation and ask for explicit approval to proceed.", workflow_plan)
        self.assertNotIn("confirm requirements, inspect patterns", workflow_plan.lower())

        created = (
            SKILLS / "codex-workflow-autopilot" / "references" / "workflow-create.md"
        ).read_text(encoding="utf-8")
        self.assertIn("workflow-routing-contract.json", created)
        self.assertIn("SILC", created)
        self.assertNotIn("suggest_improvements.py", created)
        self.assertNotIn("confirm implementation scope with user constraints", created.lower())

        handoff = (
            SKILLS / "codex-workflow-autopilot" / "references" / "workflow-handoff.md"
        ).read_text(encoding="utf-8")
        self.assertIn("SILC", handoff)

    def test_deep_references_stay_operational(self) -> None:
        ladder = (SKILLS / "codex-reasoning-rigor" / "references" / "precision-ladder.md").read_text(encoding="utf-8")
        self.assertIn("Caller-Grep Rule", ladder)
        self.assertIn("CODEX_PRECISION_MODE", ladder)

        evidence = (SKILLS / "codex-reasoning-rigor" / "references" / "evidence-ladder.md").read_text(encoding="utf-8")
        self.assertIn("Tier 3", evidence)
        self.assertNotIn("â", evidence)

        anti = (SKILLS / "codex-test-driven-development" / "references" / "testing-anti-patterns.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("One test per behavior", anti)
        self.assertNotIn("One assertion per test", anti)

        defense = (
            SKILLS / "codex-systematic-debugging" / "references" / "defense-in-depth.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Do not add four checks", defense)
        self.assertIn("commonpath", defense)

        reviewer = (
            SKILLS / "codex-plan-writer" / "references" / "plan-document-reviewer-prompt.md"
        ).read_text(encoding="utf-8")
        self.assertIn("does not commit", reviewer)

        waiting = (
            SKILLS / "codex-systematic-debugging" / "references" / "condition-based-waiting.md"
        ).read_text(encoding="utf-8")
        self.assertIn("def wait_for(", waiting)
        self.assertNotIn("Pass rate: 60%", waiting)

    def test_frontmatter_names_match_directories(self) -> None:
        for name in LEAN_SKILLS:
            text = skill_text(name)
            match = re.search(r"(?m)^name:\s*(\S+)\s*$", text)
            self.assertIsNotNone(match, name)
            assert match is not None
            self.assertEqual(match.group(1), name)


if __name__ == "__main__":
    unittest.main()

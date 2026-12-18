#!/usr/bin/env python3
"""Proportionate paths for the eight craft and document skills.

These checks lock the small-edit path and the accessibility overrides.
They do not weaken substantial UI evidence or the existing craft tokens.
"""
from __future__ import annotations

import unittest
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[1]


def text(relative: str) -> str:
    return (SKILLS / relative).read_text(encoding="utf-8")


class LeanCraftTests(unittest.TestCase):
    def test_design_patch_is_fast_and_accessibility_wins(self) -> None:
        design = text("codex-frontend-design/SKILL.md").lower()
        self.assertIn("patch", design)
        self.assertIn("do not demand a spec", design)
        self.assertIn("references/existing-product-audit.md", design)
        self.assertIn("existing product", design)
        self.assertIn("references/pricing-architecture.md", design)
        self.assertIn("references/motion.md", design)
        self.assertIn("scroll narrative", design)
        self.assertIn("before choosing gsap", design)
        self.assertIn("/codex-frontend", design)
        self.assertIn("4.5:1", design)
        self.assertIn("not a focus ring", design)
        self.assertIn("degraded", design)
        for pillar in (
            "golden-ratio-grids.md",
            "typography-harmonic-scales.md",
            "anti-slop-borders-motion.md",
            "rounding-visual-balance.md",
        ):
            self.assertIn(pillar, design)

    def test_pillars_say_when_not_to_apply(self) -> None:
        grids = text("codex-frontend-design/references/golden-ratio-grids.md")
        self.assertIn("Phi Grid", grids)
        self.assertIn("Skip this pillar when", grids)
        self.assertIn("checkout", grids.lower())
        self.assertIn("104px", grids)

        borders = text("codex-frontend-design/references/anti-slop-borders-motion.md").lower()
        self.assertIn("3:1", borders)
        self.assertIn("4.5:1", borders)
        self.assertIn("prefers-reduced-motion", borders)
        self.assertIn("focus-visible", borders)
        self.assertIn("cubic-bezier(0.16, 1, 0.3, 1)", borders)

        type_doc = text("codex-frontend-design/references/typography-harmonic-scales.md").lower()
        self.assertIn("vietnamese", type_doc)
        self.assertIn("1.5", type_doc)
        self.assertIn("clamp(", type_doc)

        radii = text("codex-frontend-design/references/rounding-visual-balance.md").lower()
        self.assertIn("squircle", radii)
        self.assertIn("44px", radii)
        self.assertIn("proximity", radii)

        brief = text("codex-frontend-design/references/design-brief-template.md")
        self.assertIn("7-Point Frontend Design Blueprint", brief)
        self.assertIn("Skip this file for a patch", brief)
        self.assertIn("three priced tiers", brief.lower())

    def test_starter_css_keeps_craft_tokens_and_adds_a_visible_control(self) -> None:
        css = text("codex-frontend-implementation/starters/design-system.css")
        for token in (
            "--space-26: 6.5rem",
            "104px",
            "calc(var(--inner-r) + var(--panel-pad))",
            "cubic-bezier(0.16, 1, 0.3, 1)",
            "--border-control",
            "--focus-ring",
            ":focus-visible",
            "prefers-reduced-motion",
            "line-height: 1.5",
        ):
            self.assertIn(token, css)
        self.assertIn("Do not import Fraunces", css)
        self.assertIn("Vietnamese", css)

    def test_implementation_patch_does_not_load_the_starter(self) -> None:
        skill = text("codex-frontend-implementation/SKILL.md").lower()
        self.assertIn("do not load `starters/design-system.css`", skill)
        self.assertIn("keep design exploration in `codex-frontend-design`", skill)
        self.assertIn("distinctive, product-fit direction first", skill)
        self.assertIn("minmax(0, 1fr)", skill)
        self.assertIn("fixed height", skill)
        self.assertIn("layout contract", skill)
        self.assertIn("preserve", skill)
        self.assertIn("4.5:1", skill)
        self.assertIn("checkout", text("codex-frontend-implementation/SKILL.md").split("description:", 1)[1].split("\n", 1)[0])

    def test_visual_gate_keeps_substantial_evidence_and_adds_a_patch_path(self) -> None:
        gate = text("codex-visual-quality-gate/SKILL.md").lower()
        for phrase in (
            "degraded",
            "stitched",
            "capture key",
            "first-time-user",
            "returning-user",
            "before and after",
            "breakpoint edges",
            "paused, fast, and backward scrolling",
            "reduced-motion static state",
            "evaluate_motion_contract",
            "evaluate_originality_check",
            "missing capture of the affected surface",
            "seven-anchor matrix",
        ):
            self.assertIn(phrase, gate)
        self.assertIn("keyboard focus", text("codex-visual-quality-gate/SKILL.md").split("description:", 1)[1].split("\n", 1)[0])

    def test_document_skills_load_one_path_and_do_not_install(self) -> None:
        writer = text("codex-document-writer/SKILL.md").lower()
        self.assertIn("load one structure reference", writer)
        self.assertIn("it is important to note that", writer)
        self.assertIn("4.5:1", writer)
        self.assertIn("a memo, email, or chat answer is not a report", writer)
        self.assertNotIn("apply content writing patterns", writer)

        renderer = text("codex-doc-renderer/SKILL.md").lower()
        self.assertIn("do not install", renderer)
        self.assertIn("render_docx.py", renderer)
        self.assertIn("python-docx", renderer)
        self.assertIn("layout was not visually verified", renderer)
        self.assertIn("vietnamese diacritics", renderer)

        design_md = text("codex-design-md/SKILL.md").lower()
        self.assertIn("do not scaffold", design_md)
        self.assertIn("design_contract.py", design_md)
        self.assertIn("#1f6b4a", design_md)
        self.assertIn("3:1", design_md)

    def test_docs_sync_can_stop_and_domain_routes_with_examples(self) -> None:
        sync = text("codex-docs-change-sync/SKILL.md").lower()
        rules = text("codex-docs-change-sync/references/mapping-rules.md").lower()
        self.assertIn("no-doc-update", sync)
        self.assertIn("do not edit docs unless the user asks", sync)
        self.assertIn("14", sync)
        self.assertIn("30", sync)
        self.assertIn("no-doc-update", rules)
        self.assertIn("14-day refund", rules)

        domain = text("codex-domain-specialist/SKILL.md")
        self.assertIn("at most 4", domain.lower())
        self.assertIn("Loading:", domain)
        self.assertIn("Skipping:", domain)
        self.assertIn("codex-frontend-design", domain)
        self.assertIn("do not open `references/index.md` when the compact table already names the domain", domain.lower())
        index = text("codex-domain-specialist/references/INDEX.md").lower()
        self.assertIn("do not open `references/output-quality-gates.md`", index)
        self.assertIn("single-file fix", index)


if __name__ == "__main__":
    unittest.main()

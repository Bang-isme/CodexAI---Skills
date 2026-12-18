from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SKILLS_ROOT = ROOT / "skills"
DESIGN_REFS = SKILLS_ROOT / "codex-frontend-design" / "references"
IMPL_ROOT = SKILLS_ROOT / "codex-frontend-implementation"
GATE_SCRIPTS = SKILLS_ROOT / "codex-visual-quality-gate" / "scripts"
ROUTER_DIR = SKILLS_ROOT / ".system" / "scripts"

sys.path.insert(0, str(GATE_SCRIPTS))
sys.path.insert(0, str(ROUTER_DIR))

import prompt_router  # noqa: E402
from visual_quality_gate import evaluate_design_review_evidence  # noqa: E402


def _make_evidence(**overrides) -> dict:
    checks = {
        "foundations_and_tokens": {"status": "pass", "evidence": "OKLCH tokens verified in light and dark CSS."},
        "visual_hierarchy_and_proportion": {"status": "pass", "evidence": "Desktop 1.618 split and mobile 61.8/38.2 thumb dock verified."},
        "expressive_and_creative_intent": {"status": "pass", "evidence": "Passed 5-question governing test in brief."},
        "interaction_states_and_motion": {"status": "pass", "evidence": "All 6 states + reduced motion still frame tested."},
        "adaptive_mobile_desktop_layout": {"status": "pass", "evidence": "390x844 and 1440x900 captures show 0 overflow."},
        "accessibility_and_i18n": {"status": "pass", "evidence": "Focus ring 3:1, body text 4.5:1, Vietnamese wrap verified."},
        "platform_and_code_correctness": {"status": "pass", "evidence": "CSS logical properties and semantic controls verified."},
        "verification_evidence": {"status": "pass", "evidence": "Capture manifest and unit tests passed."},
    }
    for key, val in overrides.items():
        if val is None:
            checks.pop(key, None)
        else:
            checks[key] = val
    return {"project": "Demo", "checks": checks}


class FrontendExpressiveAndGoldenRatioTests(unittest.TestCase):
    def test_expressive_design_system_reference_covers_all_required_pillars(self) -> None:
        path = DESIGN_REFS / "expressive-design-system.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")

        for phrase in (
            "5-Question Expressive Governing Test",
            "Size & Component Flexibility",
            "Shape Vocabulary & Morphing",
            "Semantic Color Roles",
            "Expressive Typography Contrast",
            "Intentional Containment",
            "Dual-Channel Physics Motion",
            "Inline state",
            "Component state",
            "Transient message",
            "Modal interruption",
            "Editorial Kinetic",
            "Precision Workbench",
            "Tactile Expressive",
            "Architectural Swiss",
            "Atmospheric Showcase",
            "Jetpack Compose",
            "Wear OS",
            "Flutter",
            "React Native",
            "SwiftUI",
            "padding-inline",
            "margin-block",
            'dir="rtl"',
            "Vietnamese",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_golden_ratio_grids_covers_both_desktop_and_mobile_proportions(self) -> None:
        grids = (DESIGN_REFS / "golden-ratio-grids.md").read_text(encoding="utf-8")
        for desktop_token in ("61.8% / 38.2%", "1.618fr", "Phi Grid", "16 / 10", "Extra-Large"):
            with self.subTest(desktop_token=desktop_token):
                self.assertIn(desktop_token, grids)
        for mobile_token in (
            "Compact",
            "Medium",
            "Expanded",
            "Large",
            "Vertical Y-Axis",
            "38.2%",
            "env(safe-area-inset-bottom)",
            "1 / 1.618",
            "44×44px",
            "48×48dp",
            "@container",
        ):
            with self.subTest(mobile_token=mobile_token):
                self.assertIn(mobile_token, grids)

    def test_micro_interactions_upgraded_without_reduced_motion_anti_pattern(self) -> None:
        micro = (DESIGN_REFS / "micro-interactions.md").read_text(encoding="utf-8")
        self.assertNotIn("animation-duration: 0.01ms", micro)
        self.assertNotIn("transition-duration: 0.01ms", micro)
        self.assertIn("designed still frame", micro.lower())
        self.assertIn("grid-template-rows: 0fr", micro)
        self.assertIn("scaleX(var(--progress, 0))", micro)
        self.assertIn("State-Driven Shape Morph", micro)
        self.assertIn("document.startViewTransition", micro)

    def test_starter_design_system_css_includes_expressive_and_mobile_desktop_tokens(self) -> None:
        css = (IMPL_ROOT / "starters" / "design-system.css").read_text(encoding="utf-8")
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
            "--ease-spring-expressive",
            "--ease-effects",
            "--primary-container",
            ".mobile-golden-stage",
            ".frame-golden-portrait",
            ".layout-list-detail",
            ".shape-morph",
        ):
            with self.subTest(token=token):
                self.assertIn(token, css)

    def test_evaluate_design_review_evidence_scoring_and_na_normalization(self) -> None:
        full_pass = evaluate_design_review_evidence(_make_evidence())
        self.assertEqual(full_pass["status"], "pass")
        self.assertTrue(full_pass["ok"])
        self.assertEqual(full_pass["score"], 100.0)
        self.assertEqual(full_pass["applicable_weight"], 100)
        self.assertFalse(full_pass["blocker_override"])

        mixed = evaluate_design_review_evidence(
            _make_evidence(
                expressive_and_creative_intent={"status": "na", "evidence": "Dense admin form."},
                interaction_states_and_motion={"status": "partial", "evidence": "Missing slow-network state."},
            )
        )
        # applicable = 100 - 15 = 85; earned = 85 - 5 = 80; 80 / 85 * 100 = 94.1
        self.assertEqual(mixed["status"], "pass")
        self.assertEqual(mixed["applicable_weight"], 85)
        self.assertEqual(mixed["score"], 94.1)

    def test_evaluate_design_review_evidence_enforces_blocker_override(self) -> None:
        blocked_a11y = evaluate_design_review_evidence(
            _make_evidence(
                accessibility_and_i18n={"status": "fail", "evidence": "Focus ring missing on primary CTA."},
            )
        )
        self.assertEqual(blocked_a11y["score"], 90.0)
        self.assertEqual(blocked_a11y["status"], "fail")
        self.assertFalse(blocked_a11y["ok"])
        self.assertTrue(blocked_a11y["blocker_override"])

        explicit_blocker = evaluate_design_review_evidence(
            _make_evidence(
                foundations_and_tokens={"status": "partial", "evidence": "Contrast broken on dark card.", "blocker": True},
            )
        )
        self.assertEqual(explicit_blocker["status"], "fail")
        self.assertTrue(explicit_blocker["blocker_override"])

    def test_evaluate_design_review_evidence_rejects_invalid_documents(self) -> None:
        self.assertEqual(evaluate_design_review_evidence("not-a-dict")["issues"][0]["code"], "invalid-review-document")  # type: ignore[arg-type]

        missing = evaluate_design_review_evidence(_make_evidence(verification_evidence=None))
        self.assertEqual(missing["status"], "fail")
        self.assertIn("missing-review-category", {i["code"] for i in missing["issues"]})

        unknown = evaluate_design_review_evidence(_make_evidence(extra_bucket={"status": "pass", "evidence": "ok"}))
        self.assertEqual(unknown["status"], "fail")
        self.assertIn("unknown-review-category", {i["code"] for i in unknown["issues"]})

        empty_ev = evaluate_design_review_evidence(_make_evidence(verification_evidence={"status": "pass", "evidence": "   "}))
        self.assertEqual(empty_ev["status"], "fail")
        self.assertIn("missing-category-evidence", {i["code"] for i in empty_ev["issues"]})

        all_na = evaluate_design_review_evidence(
            _make_evidence(**{
                k: {"status": "na", "evidence": "Not applicable."}
                for k in (
                    "foundations_and_tokens",
                    "visual_hierarchy_and_proportion",
                    "expressive_and_creative_intent",
                    "interaction_states_and_motion",
                    "adaptive_mobile_desktop_layout",
                    "accessibility_and_i18n",
                    "platform_and_code_correctness",
                    "verification_evidence",
                )
            })
        )
        self.assertEqual(all_na["status"], "fail")
        self.assertIn("no-applicable-categories", {i["code"] for i in all_na["issues"]})

    def test_visual_quality_gate_cli_review_evidence_flag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            evidence_file = root / "review.json"
            evidence_file.write_text(json.dumps(_make_evidence()), encoding="utf-8")
            completed = subprocess.run(
                [
                    sys.executable,
                    str(GATE_SCRIPTS / "visual_quality_gate.py"),
                    "--project-root",
                    str(root),
                    "--review-evidence",
                    "review.json",
                    "--format",
                    "json",
                ],
                check=False,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            self.assertEqual(completed.returncode, 0, completed.stderr or completed.stdout)
            payload = json.loads(completed.stdout)
            self.assertEqual(payload["status"], "pass")
            self.assertEqual(payload["score"], 100.0)

    def test_prompt_router_routes_golden_ratio_expressive_and_motion_prompts(self) -> None:
        prompts = (
            "Thiết kế giao diện mobile và desktop theo tỉ lệ vàng và Material Expressive",
            "Create an expressive UI creative design system with Material 3 Expressive tokens",
            "Thiết kế motion design và micro-interaction cho trải nghiệm trang sản phẩm",
        )
        for prompt in prompts:
            with self.subTest(prompt=prompt):
                route = prompt_router.route_prompt(prompt)
                self.assertEqual(route["intent"], "build")
                self.assertEqual(route["suggested_agent"], "design-lead")
                self.assertIn("codex-frontend-design", route["required_skills"])


if __name__ == "__main__":
    unittest.main()

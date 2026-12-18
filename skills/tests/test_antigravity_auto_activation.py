from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
ANTIGRAVITY_ROOT = REPO_ROOT / "antigravity"
SCRIPTS_DIR = REPO_ROOT / "skills" / ".system" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import build_antigravity_plugin  # noqa: E402
import install_antigravity_native  # noqa: E402
import validate_antigravity_plugin  # noqa: E402


class AntigravityAutoActivationTests(unittest.TestCase):
    def _run_hook(self, script: Path, payload: dict, env_extra: dict[str, str] | None = None) -> dict:
        env = dict(os.environ)
        if env_extra:
            env.update(env_extra)
        completed = subprocess.run(
            [sys.executable, str(script)],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr or completed.stdout)
        return json.loads(completed.stdout)

    def test_hooks_json_wires_session_start_pre_invocation_and_agy2_pre_tool_use(self) -> None:
        hooks = json.loads((ANTIGRAVITY_ROOT / "hooks.json").read_text(encoding="utf-8"))
        self.assertIn("codexai-session", hooks)
        self.assertIn("codexai-router", hooks)
        self.assertIn("codexai-ui-write", hooks)
        pre_inv = hooks["codexai-router"]["PreInvocation"][0]
        self.assertIn("pre_invocation.py", pre_inv["command"])
        matcher = hooks["codexai-ui-write"]["PreToolUse"][0]["matcher"]
        for tool in ("write_file", "edit_file", "write_to_file", "replace_file_content"):
            self.assertIn(tool, matcher)

    def test_pre_invocation_routes_ui_prompts_deduplicates_and_skips_questions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pkg = root / "pkg"
            data_dir = root / "plugin-data"
            build_antigravity_plugin.build_package(REPO_ROOT, pkg, apply=True)
            validation = validate_antigravity_plugin.validate_package(pkg)
            self.assertEqual(validation["status"], "pass", validation)

            script = pkg / "scripts" / "pre_invocation.py"
            self.assertTrue(script.is_file())
            env = {"PLUGIN_ROOT": str(pkg), "PLUGIN_DATA": str(data_dir)}

            # 1. UI/Golden-ratio prompt injects matched skills once
            first = self._run_hook(
                script,
                {
                    "conversationId": "conv-1",
                    "invocationNum": 1,
                    "lastUserInput": "Thiết kế giao diện mobile và desktop theo tỉ lệ vàng và Material Expressive",
                },
                env,
            )
            steps = first.get("injectSteps") or []
            self.assertEqual(len(steps), 1)
            msg = steps[0]["systemMessage"]["systemMessage"]
            self.assertIn("codex-master-instructions", msg)
            self.assertIn("codex-frontend-design", msg)
            self.assertIn("Plan Mode", msg)

            # 2. Same prompt on second invocation in same conversation deduplicates (no spam)
            duplicate = self._run_hook(
                script,
                {
                    "conversationId": "conv-1",
                    "invocationNum": 2,
                    "lastUserInput": "Thiết kế giao diện mobile và desktop theo tỉ lệ vàng và Material Expressive",
                },
                env,
            )
            self.assertEqual(duplicate.get("injectSteps"), [])

            # 3. New prompt in same conversation routes again
            second_prompt = self._run_hook(
                script,
                {
                    "conversationId": "conv-1",
                    "invocationNum": 3,
                    "lastUserInput": "Fix traceback when login auth fails",
                },
                env,
            )
            steps2 = second_prompt.get("injectSteps") or []
            self.assertEqual(len(steps2), 1)
            self.assertIn("codex-systematic-debugging", steps2[0]["systemMessage"]["systemMessage"])

            # 4. Standalone greeting or definition stays silent
            for trivial in ("Chào bạn!", "What is CSS?"):
                with self.subTest(trivial=trivial):
                    res = self._run_hook(
                        script,
                        {"conversationId": "conv-2", "invocationNum": 1, "lastUserInput": trivial},
                        env,
                    )
                    self.assertEqual(res.get("injectSteps"), [])

    def test_pre_tool_use_recognizes_uppercase_path_for_write_and_edit_file(self) -> None:
        script = ANTIGRAVITY_ROOT / "scripts" / "pre_tool_use.py"
        for tool_name in ("write_file", "edit_file"):
            with self.subTest(tool=tool_name):
                res = self._run_hook(
                    script,
                    {
                        "toolCall": {
                            "name": tool_name,
                            "args": {"Path": "d:/demo/src/components/Hero.tsx"},
                        }
                    },
                )
                self.assertEqual(res.get("decision"), "allow")
                self.assertEqual(res.get("warning"), "ui_write")

    def test_upgrade_install_removes_stale_codexai_core_rule_and_preserves_user_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pkg = root / "pkg"
            target = root / "installed"
            build_antigravity_plugin.build_package(REPO_ROOT, pkg, apply=True)

            # Simulate legacy 18.2.0 installation with stale rules/codexai-core.md + user file
            (target / "rules").mkdir(parents=True)
            (target / "rules" / "codexai-core.md").write_text("legacy 18.2.0 rule\n", encoding="utf-8")
            (target / "KEEP.txt").write_text("keep-me\n", encoding="utf-8")

            report = install_antigravity_native.install(pkg, [target], apply=True, uninstall=False)
            self.assertEqual(report["status"], "pass")
            self.assertTrue(report["results"][0]["removed_stale_rule"])
            self.assertFalse((target / "rules" / "codexai-core.md").exists())
            self.assertTrue((target / "rules" / "AGENTS.md").is_file())
            self.assertTrue((target / "scripts" / "pre_invocation.py").is_file())
            self.assertEqual((target / "KEEP.txt").read_text(encoding="utf-8"), "keep-me\n")

            hooks_installed = json.loads((target / "hooks.json").read_text(encoding="utf-8"))
            pre_inv_cmd = hooks_installed["codexai-router"]["PreInvocation"][0]["command"]
            self.assertIn("pre_invocation.py", pre_inv_cmd)
            self.assertIn(str(target), pre_inv_cmd)


if __name__ == "__main__":
    unittest.main()

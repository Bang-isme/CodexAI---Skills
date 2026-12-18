"""Install and release-zip roundtrips. Homes and outputs stay temporary."""
from __future__ import annotations

import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_DIR = REPO_ROOT / "skills" / ".system" / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

import build_release_zip  # noqa: E402
import install  # noqa: E402
import install_antigravity_native  # noqa: E402


FLAT_TARGETS = {
    "codex": Path(".agents") / "skills",
    "claude": Path(".claude") / "skills",
    "cursor": Path(".cursor") / "skills",
}
EXACT_FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    ".cursor/rules/codexai-core.mdc",
    ".agents/plugins/marketplace.json",
)


def _run(module, argv: list[str], home: Path | None = None) -> tuple[int, dict]:
    stdout = io.StringIO()
    env = {"HOME": str(home), "USERPROFILE": str(home)} if home is not None else {}
    with patch.object(module.sys, "argv", argv), patch.dict(os.environ, env, clear=False), contextlib.redirect_stdout(stdout):
        code = module.main()
    try:
        payload = json.loads(stdout.getvalue())
    except json.JSONDecodeError:
        payload = {"raw": stdout.getvalue()}
    return code, payload


def _skill(folder: Path, name: str, body: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: Use when testing {name}.\n---\n\n{body}\n",
        encoding="utf-8",
    )


def _plugin_source(root: Path) -> None:
    _skill(root / "skills" / "codex-master-instructions", "codex-master-instructions", "fresh-skill")
    workflows = root / "skills" / ".workflows"
    workflows.mkdir(parents=True)
    (workflows / "plan.md").write_text(
        "---\nname: plan\ndescription: Use when planning work before coding.\n---\n\n## Step Outline\n\n1. Plan the work.\n",
        encoding="utf-8",
    )
    antigravity = root / "antigravity"
    (antigravity / "rules").mkdir(parents=True)
    (antigravity / "scripts").mkdir(parents=True)
    (antigravity / "plugin.json").write_text(
        '{"name":"codexai-agentic-workflow","description":"fresh package"}\n',
        encoding="utf-8",
    )
    (antigravity / "rules" / "AGENTS.md").write_text("# CodexAI\n", encoding="utf-8")
    (antigravity / "hooks.json").write_text('{"codexai-session":{"SessionStart":[]}}\n', encoding="utf-8")
    (antigravity / "scripts" / "pre_tool_use.py").write_text("print('pre')\n", encoding="utf-8")
    (antigravity / "scripts" / "session_start.py").write_text("print('start')\n", encoding="utf-8")


class InstallRoundtripTests(unittest.TestCase):
    def test_real_repo_installs_are_complete_and_repeatable(self):
        for host in (*FLAT_TARGETS, "antigravity"):
            with self.subTest(host=host), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                project = root / "my app"
                project.mkdir()
                args = ["--host", host, "--scope", "repo", "--repo-root", str(project)]
                for _ in range(2):
                    code, report = _run(install, ["install.py", *args, "--apply"], root)
                    self.assertEqual(code, 0, str(report)[:500])
                code, doctor = _run(install, ["install.py", "doctor", *args], root)
                self.assertEqual(code, 0, doctor)
                checks = {x["name"]: x["status"] for x in doctor["hosts"][0]["checks"]}
                for key in ("catalog", "version", "core_bridge"):
                    self.assertEqual(checks[key], "pass", doctor)
                self.assertFalse((project / "antigravity").exists())
                self.assertFalse((root / "AGENTS.md").exists())

    def test_flat_hosts_keep_personal_and_unrelated_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            home = root / "home"
            source = root / "skills"
            _skill(source / "codex-master-instructions", "codex-master-instructions", "fresh-skill")
            for relative in FLAT_TARGETS.values():
                target = home / relative
                _skill(target / "codex-personal", "codex-personal", "personal-skill")
                _skill(target / "codex-master-instructions", "codex-master-instructions", "old-skill")
                (target / "unrelated.txt").write_text("keep-unrelated\n", encoding="utf-8")
            for host in FLAT_TARGETS:
                code, payload = _run(
                    install,
                    ["install.py", "install", "--host", host, "--scope", "user", "--source", str(source), "--apply", "--format", "json"],
                    home,
                )
                self.assertEqual(code, 0, payload)
                target = home / FLAT_TARGETS[host]
                self.assertIn("fresh-skill", (target / "codex-master-instructions" / "SKILL.md").read_text(encoding="utf-8"))
                self.assertIn("personal-skill", (target / "codex-personal" / "SKILL.md").read_text(encoding="utf-8"))
                self.assertEqual((target / "unrelated.txt").read_text(encoding="utf-8"), "keep-unrelated\n")
                self.assertFalse((target / ".codexai-owned.json").exists())
            self.assertFalse((home / "AGENTS.md").exists())

    def test_antigravity_apply_ignores_stale_dist_and_keeps_user_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture = root / "fixture"
            home = root / "home"
            _plugin_source(fixture)
            dist = fixture / "dist" / "antigravity-plugin"
            (dist / "skills" / "from-dist").mkdir(parents=True)
            (dist / "plugin.json").write_text('{"name":"stale-dist-marker","description":"stale"}\n', encoding="utf-8")
            (dist / "skills" / "from-dist" / "SKILL.md").write_text("from-dist\n", encoding="utf-8")
            (dist / "DIST_NOTE.txt").write_text("dist-note\n", encoding="utf-8")
            targets = [
                home / ".gemini" / "config" / "plugins" / "codexai-agentic-workflow",
                home / ".gemini" / "antigravity-cli" / "plugins" / "codexai-agentic-workflow",
            ]
            for target in targets:
                _skill(target / "skills" / "codex-personal", "codex-personal", "personal-skill")
                (target / "KEEP.txt").write_text("user-note\n", encoding="utf-8")
            code, payload = _run(
                install,
                ["install.py", "install", "--host", "antigravity", "--scope", "user", "--source", str(fixture / "skills"), "--apply", "--format", "json"],
                home,
            )
            self.assertEqual(code, 0, payload)
            self.assertIn("stale-dist-marker", (dist / "plugin.json").read_text(encoding="utf-8"))
            self.assertEqual((dist / "DIST_NOTE.txt").read_text(encoding="utf-8"), "dist-note\n")
            self.assertTrue((dist / "skills" / "from-dist" / "SKILL.md").is_file())
            for target in targets:
                self.assertIn("fresh-skill", (target / "skills" / "codex-master-instructions" / "SKILL.md").read_text(encoding="utf-8"))
                self.assertIn("fresh package", (target / "plugin.json").read_text(encoding="utf-8"))
                self.assertFalse((target / "skills" / "from-dist").exists())
                self.assertFalse((target / "DIST_NOTE.txt").exists())
                self.assertIn("personal-skill", (target / "skills" / "codex-personal" / "SKILL.md").read_text(encoding="utf-8"))
                self.assertEqual((target / "KEEP.txt").read_text(encoding="utf-8"), "user-note\n")
                workflow = (target / "skills" / "workflow-plan" / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("disable-model-invocation: true", workflow)
                self.assertIn("Plan the work.", workflow)
                self.assertNotIn("disable-model-invocation:", (target / "skills" / "codex-master-instructions" / "SKILL.md").read_text(encoding="utf-8"))
                self.assertFalse((target / ".codexai-owned.json").exists())

    def test_explicit_package_dir_is_prebuilt_input(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            package = root / "prebuilt"
            project = root / "project"
            _skill(package / "skills" / "codex-master-instructions", "codex-master-instructions", "prebuilt-skill")
            (package / "plugin.json").write_text('{"name":"prebuilt-marker","description":"keep"}\n', encoding="utf-8")
            (package / "KEEP_PACKAGE.txt").write_text("package-note\n", encoding="utf-8")
            before = (package / "plugin.json").read_bytes()
            target = project / ".agents" / "plugins" / "codexai-agentic-workflow"
            (target / "USER.txt").parent.mkdir(parents=True)
            (target / "USER.txt").write_text("user-note\n", encoding="utf-8")
            code, payload = _run(
                install_antigravity_native,
                [
                    "install_antigravity_native.py",
                    "--plugin-root",
                    str(root / "unused"),
                    "--package-dir",
                    str(package),
                    "--project-root",
                    str(project),
                    "--scope",
                    "workspace",
                    "--surface",
                    "ide",
                    "--apply",
                    "--format",
                    "json",
                ],
            )
            self.assertEqual(code, 0, payload)
            self.assertEqual(payload["build"]["status"], "prebuilt")
            self.assertEqual((package / "plugin.json").read_bytes(), before)
            self.assertEqual((package / "KEEP_PACKAGE.txt").read_text(encoding="utf-8"), "package-note\n")
            self.assertIn("prebuilt-marker", (target / "plugin.json").read_text(encoding="utf-8"))
            self.assertIn("prebuilt-skill", (target / "skills" / "codex-master-instructions" / "SKILL.md").read_text(encoding="utf-8"))
            self.assertEqual((target / "USER.txt").read_text(encoding="utf-8"), "user-note\n")

    def test_dry_run_and_failed_build_write_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture = root / "fixture"
            home = root / "home"
            _plugin_source(fixture)
            dist = fixture / "dist" / "antigravity-plugin"
            dist.mkdir(parents=True)
            (dist / "DIST_NOTE.txt").write_text("dist-note\n", encoding="utf-8")
            code, payload = _run(
                install,
                ["install.py", "install", "--host", "antigravity", "--scope", "user", "--source", str(fixture / "skills"), "--format", "json"],
                home,
            )
            self.assertEqual(code, 0, payload)
            self.assertEqual(sorted(path.name for path in dist.iterdir()), ["DIST_NOTE.txt"])
            self.assertFalse((home / ".gemini").exists())

            project = root / "project"
            code, payload = _run(
                install_antigravity_native,
                [
                    "install_antigravity_native.py",
                    "--plugin-root",
                    str(root / "empty"),
                    "--project-root",
                    str(project),
                    "--scope",
                    "workspace",
                    "--apply",
                    "--format",
                    "json",
                ],
            )
            self.assertEqual(code, 1, payload)
            self.assertFalse((project / ".agents").exists())

    def test_release_zip_allowlist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("agents\n", encoding="utf-8")
            (root / "CLAUDE.md").write_text("claude\n", encoding="utf-8")
            (root / "README.md").write_text("readme\n", encoding="utf-8")
            (root / ".cursor" / "rules").mkdir(parents=True)
            (root / ".cursor" / "rules" / "codexai-core.mdc").write_text("rule\n", encoding="utf-8")
            (root / ".cursor" / "rules" / "other.mdc").write_text("nope\n", encoding="utf-8")
            _skill(root / ".agents" / "skills" / "codex-personal", "codex-personal", "local-skill")
            _skill(root / ".cursor" / "skills" / "codex-personal", "codex-personal", "local-skill")
            (root / ".agents" / "plugins").mkdir(parents=True)
            (root / ".agents" / "plugins" / "marketplace.json").write_text("{}\n", encoding="utf-8")
            (root / "skills" / "codex-master-instructions").mkdir(parents=True)
            (root / "skills" / "codex-master-instructions" / "SKILL.md").write_text("skill\n", encoding="utf-8")
            relatives = {path.relative_to(root).as_posix() for path in build_release_zip.iter_release_files(root)}
        for exact in EXACT_FILES:
            self.assertIn(exact, relatives)
        self.assertIn("skills/codex-master-instructions/SKILL.md", relatives)
        self.assertNotIn(".cursor/rules/other.mdc", relatives)
        self.assertFalse(any(path.startswith(".agents/skills/") for path in relatives))
        self.assertFalse(any(path.startswith(".cursor/skills/") for path in relatives))

        repo_files = {path.relative_to(REPO_ROOT).as_posix() for path in build_release_zip.iter_release_files(REPO_ROOT)}
        for exact in EXACT_FILES:
            self.assertIn(exact, repo_files)
        self.assertFalse(any(path.startswith(".agents/") and path != ".agents/plugins/marketplace.json" for path in repo_files))
        self.assertFalse(any(path.startswith(".cursor/") and path != ".cursor/rules/codexai-core.mdc" for path in repo_files))
        self.assertFalse(any(path.startswith(".claude/") for path in repo_files))


if __name__ == "__main__":
    unittest.main()

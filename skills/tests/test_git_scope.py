"""Git automation must not infer permission to stage or push."""
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "codex-git-autopilot/scripts"))
import auto_commit


class GitScopeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.git("init", "-q")
        (self.root / "sample.md").write_text("example", encoding="utf-8")
        (self.root / "other.md").write_text("unrelated", encoding="utf-8")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True)

    def invoke(self, *args):
        stream = io.StringIO()
        with patch.object(sys, "argv", ["auto_commit.py", "--project-root", str(self.root), *args]), \
                redirect_stdout(stream), patch.object(auto_commit, "stage_files", return_value=(False, "unexpected")) as stage:
            code = auto_commit.main()
            stage.assert_not_called()
        return code, json.loads(stream.getvalue())

    def test_dry_run_preserves_index_and_does_not_push(self):
        self.git("add", "other.md")
        before = self.git("diff", "--cached")
        code, result = self.invoke("--files", "sample.md", "--dry-run")
        self.assertEqual(code, 0)
        self.assertFalse(result["would_push"])
        self.assertEqual(result["gate"], "not_run")
        self.assertEqual(before, self.git("diff", "--cached"))
        self.assertTrue(self.invoke("--files", "sample.md", "--push", "--dry-run")[1]["would_push"])

    def test_commit_refuses_unspecified_or_ambiguous_paths_and_occupied_index(self):
        for args in ((), ("--files", "."), ("--files", "sample.md", "missing.md")):
            self.assertNotEqual(self.invoke(*args)[0], 0)
        self.git("add", "other.md")
        self.assertNotEqual(self.invoke("--files", "sample.md")[0], 0)
        self.assertEqual(self.git("diff", "--cached", "--name-only").strip(), "other.md")

    def test_failed_gate_without_details_blocks_even_before_first_commit(self):
        with patch.object(sys, "argv", ["auto_commit.py", "--project-root", str(self.root), "--files", "sample.md"]), \
                patch.object(auto_commit, "run_pre_commit_gate", return_value={"passed": False}), \
                patch.object(auto_commit, "git_commit") as commit, redirect_stdout(io.StringIO()):
            self.assertEqual(auto_commit.main(), 1)
            commit.assert_not_called()
        self.assertEqual(self.git("diff", "--cached", "--name-only"), "")
        self.assertTrue((self.root / "sample.md").exists())

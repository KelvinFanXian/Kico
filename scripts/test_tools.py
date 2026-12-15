"""Regression checks for the publication scan and documentation bootstrap."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCAN = ROOT / "scripts/check-public-content.sh"
BOOTSTRAP = ROOT / "skills/initialize-project-docs/scripts/bootstrap.py"


class ToolTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        # A hook may supply Git's real index or worktree. Keep the fixture independent.
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.call("git", "init", "-q")

    def call(self, *args, status=0):
        r = subprocess.run(args, cwd=self.root, env=self.env, capture_output=True)
        self.assertEqual(r.returncode, status, args)
        return r.stdout + r.stderr

    def test_scan_checks_index_without_echoing_content(self):
        value = b"ghp_" + b"0" * 34
        sample = self.root / "example.md"
        sample.write_bytes(value)
        self.call("git", "add", "-f", sample.name)
        sample.write_text("clean")
        report = self.call(SCAN, status=1)
        self.assertNotIn(value, report)
        self.assertIn("暂存区".encode(), report)
        self.assertIn(sample.name.encode(), report)

    def test_scan_handles_local_patterns_and_untracked_files(self):
        (self.root / ".gitignore").write_text(".local/\n")
        local = self.root / ".local"
        local.mkdir()
        value = b"example.[1]"
        (local / "private-patterns.txt").write_bytes(b" # comment\r\n\r\n" + value)
        self.call(SCAN)
        (self.root / "new file.md").write_bytes(value)
        report = self.call(SCAN, status=1)
        self.assertNotIn(value, report)
        self.assertIn("工作区".encode(), report)

    def test_bootstrap_is_repeatable_and_links_optional_indexes(self):
        ignore = self.root / ".gitignore"
        ignore.write_bytes(b"/ai/local.md\r\n!/ai/local.md")
        args = (sys.executable, BOOTSTRAP, "--target", ".", "--stack", "python", "--with-change")
        plan = self.call(*args, "--dry-run")
        readme = self.root / "README.md"
        self.assertFalse(readme.exists())
        self.assertEqual(plan, self.call(*args))
        self.assertIn("(change/README.md)", readme.read_text())
        self.assertIn("(experience/README.md)", (self.root / "ai/rules.md").read_text())
        self.call("git", "check-ignore", "-q", "ai/local.md")
        readme.write_bytes(b"custom\r\n")
        self.call(*args)
        self.assertEqual(readme.read_bytes(), b"custom\r\n")
        self.assertEqual(ignore.read_bytes(), b"/ai/local.md\r\n!/ai/local.md\r\n/ai/local.md\r\n")

    def test_bootstrap_refuses_tracked_local_config_before_writing(self):
        (self.root / "ai").mkdir()
        (self.root / "ai/local.md").touch()
        self.call("git", "add", "-f", "ai/local.md")
        self.call(sys.executable, BOOTSTRAP, "--target", ".", status=1)
        self.assertFalse((self.root / "README.md").exists())


if __name__ == "__main__":
    unittest.main()

"""Exercise each invocation as a new agent with an isolated home and checkout."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "hoplin-prd-writer/scripts/destination.py"


class DestinationTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.project = self.home / "project with spaces"
        self.project.mkdir()
        self.config = self.project / ".my-agent-skills/prd.json"

    def invoke(self, *args, root=None, error=False):
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(root or self.project), *args],
            env=dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home)),
            capture_output=True, text=True)
        if error:
            self.assertNotEqual(proc.returncode, 0)
            return
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_precedence_across_sessions(self):
        self.assertEqual(self.invoke(), dict(source="default", provider="github-issue",
                                             target="current"))
        self.invoke("--destination", "linear", "OPS", "--save", "global")
        self.assertEqual(self.invoke()["source"], "global")
        self.invoke("--destination", "markdown", "기획 문서", "--save", "project")
        self.assertEqual(self.invoke("--destination", "clickup", "42"),
                         dict(source="request", provider="clickup", target="42"))
        self.assertEqual(self.invoke(), dict(source="project", provider="markdown",
                                             target="기획 문서"))
        self.assertEqual(self.invoke(root=self.home)["target"], "OPS")

    def test_shared_across_git_worktrees(self):
        def git(*args):
            subprocess.run(["git", *args], cwd=self.project, check=True,
                           env=dict(HOME=str(self.home), PATH=os.environ["PATH"],
                                    GIT_CONFIG_NOSYSTEM="1"), capture_output=True)

        git("init")
        git("-c", "user.name=Test", "-c", "user.email=test@example.com",
            "commit", "--allow-empty", "-m", "base")
        self.invoke("--destination", "linear", "OPS", "--save", "project")
        child = self.home / "child"
        git("worktree", "add", "--detach", str(child))
        self.assertEqual(self.invoke(root=child)["target"], "OPS")
        self.invoke("--destination", "markdown", "docs", "--save", "project", root=child)
        self.assertEqual(self.invoke()["target"], "docs")
        self.assertFalse(self.config.exists())

    def test_one_off_leaves_no_file(self):
        self.invoke("--destination", "linear", "TEAM")
        self.assertEqual(self.invoke()["source"], "default")
        self.assertFalse(self.config.parent.exists())

    def test_bad_settings_are_not_ignored_or_overwritten(self):
        self.config.parent.mkdir()
        for data in ['{', '{}', '{"provider":"a","target":"b","target":"c"}',
                     '{"provider":"x","target":" "}', '{"provider":"x","target":2}']:
            with self.subTest(data=data):
                self.config.write_text(data)
                self.invoke(error=True)
                self.invoke("--destination", "linear", "OPS", "--save", "project", error=True)
                self.assertEqual(self.config.read_text(), data)

    def test_refuse_linked_settings(self):
        self.config.parent.mkdir()
        other = self.home / "other"
        self.config.symlink_to(other)
        self.invoke("--destination", "linear", "OPS", "--save", "project", error=True)
        self.assertFalse(other.exists())

    def test_save_requires_selection(self):
        self.invoke("--save", "project", error=True)
        self.assertFalse(self.config.exists())

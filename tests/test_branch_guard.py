"""Run the branch guard against a disposable local origin and real linked checkouts."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

GUARD = Path(__file__).resolve().parents[1] / "create-pr/scripts/branch_guard.py"


class WorktreeTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.env = dict(PATH=os.environ["PATH"], HOME=str(self.root), GIT_CONFIG_NOSYSTEM="1")
        self.origin = self.root / "origin"
        self.repo = self.root / "parent"
        self.git(self.root, "init", str(self.origin))
        self.git(self.origin, "symbolic-ref", "HEAD", "refs/heads/main")
        self.commit(self.origin, "initial")
        self.git(self.root, "clone", str(self.origin), str(self.repo))
        self.git(self.repo, "config", "user.name", "Tester")

    def git(self, cwd, *args):
        return subprocess.check_output(["git", *args], cwd=cwd, env=self.env,
                                       stderr=subprocess.PIPE, text=True).strip()

    def commit(self, repo, message):
        self.git(repo, "-c", "user.name=Tester", "-c", "user.email=test@example.org",
                 "commit", "--allow-empty", "-m", message)
        return self.git(repo, "rev-parse", "HEAD")

    def guard(self, cwd, *args, blocked=False):
        proc = subprocess.run([sys.executable, str(GUARD), *args], cwd=cwd,
                              env=self.env, capture_output=True, text=True)
        if blocked:
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("Blocked:", proc.stderr)
        else:
            self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

    def test_two_independent_tasks_leave_integration_work_untouched(self):
        self.guard(self.repo, "start", "integration")
        parent = self.commit(self.repo, "coordinator only")
        pending = self.repo / "pending"
        pending.write_text("keep me")
        tip = self.commit(self.origin, "new upstream tip")
        for task in ("search", "export"):
            path = self.root / ("worker " + task)
            output = self.guard(self.repo, "start", task, "--worktree", str(path))
            self.assertIn("head=" + tip, output)
            self.assertEqual(self.git(path, "rev-parse", "HEAD"), tip)
            self.assertEqual(self.git(path, "branch", "--show-current"), "Tester/" + task)
            self.assertFalse(self.git(path, "status", "--porcelain"))
            self.guard(path, "check", task)
            self.guard(path, "check", "integration", blocked=True)
            (path / "task.txt").write_text(task)
        self.guard(self.repo, "check", "integration")
        self.assertEqual(self.git(self.repo, "rev-parse", "HEAD"), parent)
        self.assertEqual(pending.read_text(), "keep me")
        self.assertEqual((self.root / "worker search/task.txt").read_text(), "search")
        self.assertFalse((self.repo / "task.txt").exists())

    def test_refuse_existing_or_nested_destination(self):
        existing = self.root / "occupied"
        existing.mkdir()
        for path in (existing, self.repo / "nested", self.repo / ".git/worker"):
            self.guard(self.repo, "start", "search", "--worktree", str(path), blocked=True)
        self.assertFalse(self.git(self.repo, "branch", "--list", "Tester/search"))
        self.assertFalse(list(existing.iterdir()))

    def test_refuse_existing_local_or_remote_branch(self):
        self.git(self.repo, "branch", "Tester/local")
        self.git(self.origin, "branch", "Tester/remote")
        for name in ("local", "remote"):
            path = self.root / name
            self.guard(self.repo, "start", name, "--worktree", str(path), blocked=True)
            self.assertFalse(path.exists())

    def test_no_creation_on_check_or_detached_head(self):
        path = self.root / "worker"
        self.guard(self.repo, "check", "search", "--worktree", str(path), blocked=True)
        self.git(self.repo, "switch", "--detach")
        self.guard(self.repo, "start", "search", "--worktree", str(path), blocked=True)
        self.assertFalse(path.exists())

    def test_cleanup_preflight_is_read_only_and_conservative(self):
        check = GUARD.parents[2] / "autonomous-orchestration/scripts/check_cleanup.py"
        worker = self.root / "worker"
        self.guard(self.repo, "start", "search", "--worktree", str(worker))
        base = self.git(worker, "rev-parse", "HEAD")

        def preflight(path=worker, name="Tester/search"):
            return subprocess.run([sys.executable, str(check), str(path), name, base],
                                  cwd=self.repo, env=self.env, capture_output=True).returncode

        self.assertEqual(preflight(), 0)
        self.assertNotEqual(preflight(self.repo), 0)
        self.assertNotEqual(preflight(name="Tester/wrong"), 0)
        self.git(self.repo, "worktree", "lock", str(worker))
        self.assertNotEqual(preflight(), 0)
        self.git(self.repo, "worktree", "unlock", str(worker))
        (worker / "local.txt").write_text("keep")
        self.assertNotEqual(preflight(), 0)
        (self.repo / ".git/info/exclude").write_text("local.txt\n")
        self.assertEqual(self.git(worker, "status", "--porcelain"), "")
        self.assertNotEqual(preflight(), 0)
        self.assertEqual((worker / "local.txt").read_text(), "keep")
        (worker / "local.txt").unlink()
        self.commit(worker, "worker only")
        self.assertNotEqual(preflight(), 0)
        self.assertTrue(worker.exists())

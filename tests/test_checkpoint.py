"""Exercise checkpoints in standard and linked worktrees with disposable Git repos."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "autonomous-context/scripts/checkpoint.py"


class CheckpointTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.repo = self.home / "project directory"
        self.child = self.home / "worker"
        self.env = dict(PATH=os.environ["PATH"], HOME=str(self.home), GIT_CONFIG_NOSYSTEM="1")
        self.git(self.home, "init", str(self.repo))
        self.git(self.repo, "-c", "user.name=Test", "-c", "user.email=t@example.org",
                 "commit", "--allow-empty", "-m", "start")
        self.git(self.repo, "worktree", "add", "-b", "worker", str(self.child))
        self.store = self.repo / ".git/my-agent-skills/runs"

    def git(self, cwd, *args):
        return subprocess.check_output(["git", *args], cwd=cwd, env=self.env,
                                       stderr=subprocess.PIPE, text=True).strip()

    def call(self, *args, body="", cwd=None, error=False):
        result = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd or self.repo,
                                input=body, env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 2 if error else 0, result.stderr)
        return result.stdout.strip()

    def begin(self):
        return self.call("init", "검색 개선", body="사용자 결과 확인").split()[0]

    def test_no_files_on_read_and_no_fallback_outside_git(self):
        self.assertEqual(self.call("list"), "")
        self.assertFalse(self.store.exists())
        self.call("init", "no repo", body="brief", cwd=self.home, error=True)
        self.assertFalse((self.home / "my-agent-skills").exists())

    def test_linked_worktrees_and_git_add_dot(self):
        rid = self.begin()
        self.call("save", rid, "1", body='{"tasks":{"a":{"status":"running","owner":"worker"}}}')
        self.call("note", rid, "task:a", body="tests passed", cwd=self.child)
        self.assertEqual(self.call("show", rid, "task:a"), "tests passed")
        self.assertEqual(self.call("show", rid, "brief", cwd=self.child), "사용자 결과 확인")
        for repo in [self.repo, self.child]:
            (repo / "app.txt").write_text("product")
            self.git(repo, "add", ".")
            self.assertEqual(self.git(repo, "diff", "--cached", "--name-only"), "app.txt")
        self.git(self.repo, "-c", "user.name=Test", "-c", "user.email=t@example.org",
                 "commit", "-m", "product")
        self.assertEqual(self.git(self.repo, "ls-tree", "-r", "--name-only", "HEAD"), "app.txt")
        self.git(self.home, "clone", str(self.repo), "other")
        self.assertEqual(self.call("list", cwd=self.home / "other"), "")

    def test_concurrent_notes_and_stale_coordinator(self):
        rid = self.begin()
        self.call("save", rid, "1", body='{"tasks":{"a":{"status":"running"},"b":{"status":"pending","depends":["a"]}}}')
        with ThreadPoolExecutor(2) as pool:
            def note(task):
                self.call("note", rid, "task:" + task, body=task, cwd=self.child)
            list(pool.map(note, ["a", "b"]))
        for task in ("a", "b"):
            self.assertEqual(self.call("show", rid, "task:" + task), task)
        self.call("save", rid, "2", body='{"stage":"paused","next":"verify"}')
        self.call("save", rid, "2", body='{"stage":"review"}', error=True)
        state = json.loads(self.call("show", rid))
        self.assertEqual((state["revision"], state["next"]), (3, "verify"))

    def test_worker_cannot_save_from_another_branch(self):
        rid = self.begin()
        self.call("save", rid, "1", body='{"stage":"review"}', cwd=self.child, error=True)
        self.call("note", rid, "decisions", body="overwrite", cwd=self.child, error=True)
        self.assertEqual(json.loads(self.call("show", rid))["stage"], "planned")

    def test_corrupt_state_is_preserved(self):
        rid = self.begin()
        path = self.store / rid / "state.json"
        path.write_text("broken")
        self.call("save", rid, "1", body='{"stage":"paused"}', error=True)
        self.assertEqual(path.read_text(), "broken")

    def test_resume_and_archive(self):
        rid = self.begin()
        other = self.begin()
        self.call("save", rid, "1", body='{"stage":"implementing","tasks":{"a":{"status":"running"}}}')
        self.call("note", rid, "handoff", body="verify branch")
        self.call("note", rid, "decisions", body="keep API stable")
        self.assertEqual(self.call("show", rid, "handoff", cwd=self.child), "verify branch")
        self.call("save", rid, "2", body='{"stage":"complete"}', error=True)
        self.call("save", rid, "2", body='{"stage":"complete","tasks":{"a":{"status":"done"}}}')
        self.assertEqual(json.loads(self.call("list"))["id"], other)
        self.assertIn(rid, self.call("list", "--all"))
        self.call("note", rid, "handoff", body="overwrite", error=True)

    def test_no_traversal_or_linked_storage(self):
        rid = self.begin()
        self.call("show", "../other", error=True)
        self.call("note", rid, "task:../../escape", body="bad", error=True)
        self.call("note", rid, "task:unassigned", body="bad", error=True)
        (self.store / rid / "handoff.md").symlink_to(self.repo / "visible")
        self.call("note", rid, "handoff", body="bad", error=True)
        self.assertFalse((self.repo / "visible").exists())
        self.store.rename(self.store.with_name("saved"))
        self.store.symlink_to(self.repo, target_is_directory=True)
        self.call("init", "blocked", body="brief", error=True)
        self.assertEqual(self.git(self.repo, "status", "--porcelain"), "")

    def test_invalid_data_preserves_previous_record(self):
        rid = self.begin()
        before = self.call("show", rid)
        for value in ('{"approval":true}', '{"stage":"unknown"}', '{"tasks":{"x":{"status":"running","depends":["unknown"]}}}', 'bad', "x"*8193):
            self.call("save", rid, "1", body=value, error=True)
        self.assertEqual(self.call("show", rid), before)

    def test_resume_retains_decisions_dependencies_and_selected_results(self):
        rid = self.begin()
        tasks = {
            "api": {"status": "done", "result": "format v2"},
            "search": {"status": "done", "depends": ["api"]},
            "export": {"status": "running", "depends": ["search"]},
            "review": {"status": "done", "result": "verified abc", "retain": True},
            "ui": {"status": "done", "result": "text labels"},
            "unused": {"status": "cancelled", "result": "omit me"},
        }
        self.call("save", rid, "1", body=json.dumps({"tasks": tasks}))
        self.call("note", rid, "handoff", body="verify new head")
        view = json.loads(self.call("resume", rid, "--include", "ui", cwd=self.child))
        self.assertEqual(view["handoff"], "verify new head")
        self.assertEqual(view["omitted"], {"unused": "cancelled"})
        self.assertNotIn("omit me", json.dumps(view))
        self.assertEqual(view["tasks"], {k: v for k, v in tasks.items() if k != "unused"})
        self.assertEqual(json.loads(self.call("show", rid))["tasks"], tasks)
        self.call("resume", rid, "--include", "unknown", error=True)
        self.call("save", rid, "2", body='{"tasks":{"x":{"status":"done","retain":"no"}}}', error=True)

    def test_noop_writes_do_not_advance_revision(self):
        rid = self.begin()
        patch = '{"stage":"implementing"}'
        self.call("save", rid, "1", body=patch)
        self.call("note", rid, "handoff", body="unchanged")
        path = self.store / rid / "handoff.md"
        os.utime(path, (100, 100))
        self.call("note", rid, "handoff", body="unchanged")
        self.assertEqual(path.stat().st_mtime, 100)
        self.assertEqual(self.call("save", rid, "2", body=patch), rid + " 2 implementing")
        self.git(self.repo, "-c", "user.name=Test", "-c", "user.email=t@example.org",
                 "commit", "--allow-empty", "-m", "new revision")
        self.assertEqual(self.call("save", rid, "2", body=patch), rid + " 3 implementing")

"""Exercise the adapter generator without installing or dispatching real workers."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "autonomous-orchestration/scripts/create_adapter.py"
EXAMPLE = {
    "host": "example-ide",
    "evidence": "Synthetic offline fixture v1",
    "dispatch": "Attach a child to the active parent and record its visible child ID",
    "status": "Inspect the child ID for active, failed, unknown or complete state",
    "result": "Wait for completion and collect the patch and verification",
    "messaging": "Relay through the parent",
    "workspace": "Serialize edits on the guarded checkout",
    "recovery": "Inspect the child before resuming. Cancellation is unavailable."
}


class AdapterTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "skill directory"
        self.root.mkdir()
        self.spec = Path(tmp.name) / "config.json"
        self.spec.write_text(json.dumps(EXAMPLE))
        self.path = self.root / "example-ide-orchestration" / "SKILL.md"

    def call(self, *args, error=False):
        result = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root),
                                 "--spec", str(self.spec), *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2 if error else 0, result.stderr)
        return result.stdout

    def test_preview_then_create(self):
        preview = self.call()
        self.assertEqual(list(self.root.iterdir()), [])
        self.call("--approved-create")
        content = self.path.read_text()
        self.assertEqual(content, preview.split("\n", 1)[1].rstrip() + "\n")
        for value in EXAMPLE.values():
            self.assertIn(value, content)

    def test_preserve_existing(self):
        self.path.parent.mkdir()
        self.path.write_text("existing")
        self.call("--approved-create", error=True)
        self.assertEqual(self.path.read_text(), "existing")

    def test_invalid_hosts(self):
        for host in ("../escape", "/tmp", "a--b", "orca", "claude-code", "codex",
                     "autonomous", "x" * 51):
            with self.subTest(host=host):
                self.spec.write_text(json.dumps(dict(EXAMPLE, host=host)))
                self.call("--approved-create", error=True)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_incomplete_or_ambiguous(self):
        missing = dict(EXAMPLE)
        del missing["result"]
        for data in (json.dumps(missing), json.dumps(dict(EXAMPLE, status=" ")),
                     json.dumps(dict(EXAMPLE, messaging="a\nb")),
                     '{"host":"second",' + json.dumps(EXAMPLE)[1:]):
            self.spec.write_text(data)
            self.call("--approved-create", error=True)
        self.assertEqual(list(self.root.iterdir()), [])

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "autonomous-context/scripts/usage.py"


class UsageTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)

    def write(self, name, rows):
        file = self.path / (name + ".jsonl")
        file.write_text("".join(json.dumps(row) + "\n" for row in rows))
        return str(file)

    def measure(self, *args, error=False, start=0, stop=1):
        result = subprocess.run([sys.executable, str(SCRIPT),
                                 "--since", f"2026-12-01T0{start}:00:00Z",
                                 "--until", f"2026-12-01T0{stop}:00:00Z", *args],
                                text=True, capture_output=True)
        self.assertNotIn("PRIVATE", result.stdout + result.stderr)
        self.assertEqual(result.returncode, 2 if error else 0, result.stderr)
        if not error:
            return json.loads(result.stdout)

    def codex(self, timestamp, inputs, cached, output):
        return {"timestamp": timestamp, "type": "event_msg",
                "payload": {"type": "token_count", "info": {
                    "total_token_usage": dict(input_tokens=inputs, cached_input_tokens=cached,
                                              output_tokens=output),
                    "last_token_usage": dict(input_tokens=20, cached_input_tokens=5,
                                             output_tokens=2)}}}

    def test_provider_totals_dedup_and_range(self):
        meta = {"type": "session_meta", "payload": {"id": "PRIVATE"}}
        event = self.codex("2026-12-01T00:00:00Z", 1050, 830, 209)
        c = self.write("codex", [meta, self.codex("2026-11-30T23:59:00Z", 1000, 800, 200),
                                 event, event, self.codex("2026-12-01T01:00:00Z", 2000, 950, 300)])
        messages = [{"type": "assistant", "timestamp": "2026-12-01T00:30:00Z",
                     "message": {"id": "m1", "content": "PRIVATE", "usage": {
                         "input_tokens": 3, "cache_creation_input_tokens": 10,
                         "cache_read_input_tokens": 100, "output_tokens": out}}}
                    for out in (2, 7)]
        a = self.write("claude", messages)
        totals = self.measure("--codex", c, "--codex", c, "--claude", a)
        self.assertEqual(totals["combined"], dict(calls=2, input=163, output=16,
                                                  cache_read=130, total=179, excluding_cache_reads=49))

    def test_fork_does_not_inherit_first_total(self):
        c = self.write("fork", [{"type": "session_meta", "payload": {"id": "fork"}},
                                self.codex("2026-12-01T00:00:00Z", 5000, 4000, 700)])
        self.assertEqual(self.measure("--codex", c)["codex"]["total"], 22)

    def test_missing_and_malformed_data_are_not_zero(self):
        self.measure("--claude", self.write("empty", []), error=True)
        self.measure("--claude", self.write("bad", [{"type": "assistant", "message": {
            "id": "PRIVATE", "usage": {"input_tokens": 8}}}]), error=True)

    def test_claude_stream_belongs_to_first_interval_across_files(self):
        def event(key, t, output):
            return {"type": "assistant", "timestamp": t,
                    "message": {"id": key, "usage": {
                        "input_tokens": 100, "cache_read_input_tokens": 200,
                        "cache_creation_input_tokens": 0, "output_tokens": output}}}

        first = self.write("first", [event("m1", "2026-12-01T09:59:59+09:00", 5)])
        last = self.write("last", [event("m1", "2026-12-01T01:00:01Z", 10),
                                   event("m2", "2026-12-01T01:00:00Z", 2)])

        def interval(start, stop, *paths):
            files = [arg for p in paths for arg in ("--claude", p)]
            return self.measure(*files, start=start, stop=stop)["combined"]
        left = interval(0, 1, last, first)
        right = interval(1, 2, first, last)
        whole = interval(0, 2, first, last)
        self.assertEqual((left["total"], right["total"]), (310, 302))
        self.assertEqual({k: left[k] + right[k] for k in whole}, whole)


        split = self.write("split", [event("m1", "2026-12-01T00:59:59Z", 5),
                                     event("m1", "2026-12-01T01:00:01Z", 10)])
        self.assertEqual(interval(0, 1, split)["total"], 310)
        self.assertEqual(interval(1, 2, split)["total"], 0)

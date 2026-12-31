"""The optimization screen must not reward a faster but incomplete run."""
import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "autonomous-optimize/scripts/compare.py"


class ComparisonTest(unittest.TestCase):
    def check(self, direction, after, code, marker, **change):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "runs.csv"
            with path.open("w", newline="") as stream:
                for i, result in enumerate(after):
                    row = dict(pair=i, before=100, after=result, work_before=50, work_after=50,
                               errors_before=0, errors_after=0, outputs_match=1, guards_ok=1)
                    if i == 0:
                        writer = csv.DictWriter(stream, fieldnames=list(row))
                        writer.writeheader()
                        row.update(change)
                    writer.writerow(row)
            proc = subprocess.run([sys.executable, str(SCRIPT), str(path),
                                   "--direction", direction, "--min-gain", "5"],
                                  text=True, capture_output=True)
            self.assertEqual(proc.returncode, code, proc.stderr)
            self.assertIn(marker, proc.stdout + proc.stderr)

    def test_latency_and_throughput(self):
        self.check("lower", [90, 91, 92, 90, 95], 0, "CANDIDATE")
        self.check("higher", [110, 108, 109, 112, 106], 0, "CANDIDATE")

    def test_noise_and_regressions(self):
        self.check("lower", [86, 87, 95, 88, 111], 1, "NO_CLEAR_GAIN")
        self.check("higher", [90] * 5, 1, "NO_CLEAR_GAIN")

    def test_invalid_workloads(self):
        for key, value in (("outputs_match", 0), ("guards_ok", 0), ("work_after", 49),
                           ("errors_after", 1), ("pair", 1)):
            with self.subTest(key=key):
                self.check("lower", [60] * 5, 2, "INVALID", **{key: value})
        self.check("lower", [60] * 4, 2, "INVALID")

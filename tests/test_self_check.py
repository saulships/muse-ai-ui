from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_content_rules.py"


class BundledDemoSelfCheckTests(unittest.TestCase):
    """The shipped demos must satisfy the repository's own content rules.

    CI only fails on errors, so warnings used to pass unnoticed. This test
    fails on warnings too, which keeps the bundled samples aligned with the
    label-length guidance they document. Reasoned inline exemptions stay
    allowed and are still reported by the checker.
    """

    def test_bundled_demos_and_gallery_report_no_errors_or_warnings(self):
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "assets/", "index.html", "--json"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["exit_code"], 0)
        self.assertEqual(payload["invalid_inputs"], [])
        self.assertEqual(payload["errors"], 0, payload["results"])
        self.assertEqual(payload["warnings"], 0, payload["results"])


if __name__ == "__main__":
    unittest.main()

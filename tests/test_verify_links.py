from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skill" / "design-personal-profile" / "scripts" / "verify_links.py"
FIXTURES = Path(__file__).parent / "fixtures"


def load_script():
    spec = importlib.util.spec_from_file_location("verify_links", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class VerifyLinksTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_script()

    def test_existing_local_file_and_anchor_pass(self):
        path = FIXTURES / "profile-good.md"
        report = self.module.verify(path, check_http=False)

        self.assertEqual(report["failures"], [])
        self.assertFalse(any("assets/example.svg" in item["url"] for item in report["checked"]))

    def test_missing_local_file_and_anchor_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "README.md"
            path.write_text(
                "# Profile\n\n[Missing file](missing.md) · [Missing section](#missing)\n",
                encoding="utf-8",
            )
            report = self.module.verify(path, check_http=False)
            failure_types = {result["type"] for result in report["failures"]}

        self.assertIn("local", failure_types)
        self.assertIn("anchor", failure_types)


if __name__ == "__main__":
    unittest.main()

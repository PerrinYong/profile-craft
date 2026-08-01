from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skill" / "design-personal-profile" / "scripts" / "audit_profile.py"
FIXTURES = Path(__file__).parent / "fixtures"


def load_script():
    spec = importlib.util.spec_from_file_location("audit_profile", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class AuditProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_script()

    def test_compact_profile_passes_core_checks(self):
        path = FIXTURES / "profile-good.md"
        report = self.module.audit(path.read_text(encoding="utf-8"), str(path))

        self.assertEqual(report["errors"], [])
        self.assertEqual(report["summary"]["projects"], 2)
        self.assertTrue(all(project["words"] <= 30 for project in report["projects"]))
        self.assertFalse(
            any("unfamiliar section labels" in warning.lower() for warning in report["warnings"])
        )

    def test_noisy_profile_surfaces_design_and_privacy_risks(self):
        path = FIXTURES / "profile-noisy.md"
        report = self.module.audit(path.read_text(encoding="utf-8"), str(path))
        warnings = "\n".join(report["warnings"]).lower()
        errors = "\n".join(report["errors"]).lower()

        self.assertIn("multiple level-one headings", warnings)
        self.assertIn("unfamiliar section labels", warnings)
        self.assertIn("template-style widgets", warnings)
        self.assertIn("long project summaries", warnings)
        self.assertIn("implementation rationale", warnings)
        self.assertIn("potential sensitive content", errors)


if __name__ == "__main__":
    unittest.main()

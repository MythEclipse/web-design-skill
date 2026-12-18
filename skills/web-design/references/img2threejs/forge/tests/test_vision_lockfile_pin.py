from __future__ import annotations

import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCKFILE = ROOT.parent / "integrations" / "vision" / "uv.lock"


class VisionLockfilePinTests(unittest.TestCase):
    def test_vision_lockfile_pins_expected_setuptools_version(self) -> None:
        data = tomllib.loads(LOCKFILE.read_text(encoding="utf-8"))
        versions = {str(pkg["name"]): str(pkg["version"]) for pkg in data.get("package", [])}
        self.assertIn("setuptools", versions, "vision uv.lock must pin setuptools")
        self.assertEqual(versions["setuptools"], "84.1.0")


if __name__ == "__main__":
    unittest.main()

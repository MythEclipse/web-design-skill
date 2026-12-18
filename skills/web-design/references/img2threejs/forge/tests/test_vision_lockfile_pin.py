from __future__ import annotations

import re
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

    def test_vision_lockfile_keeps_the_current_lock_revision(self) -> None:
        """A hand-edited bump must not downgrade the lock format uv writes.

        Every bump in this repo landed at revision 5 (the current `uv lock`
        output); a revision rollback means the lockfile was edited by hand
        instead of re-resolved, and an older revision loses fields newer uv
        relies on.
        """
        data = tomllib.loads(LOCKFILE.read_text(encoding="utf-8"))
        revision = data.get("revision")
        self.assertIsInstance(revision, int, "vision uv.lock must declare a numeric revision")
        assert isinstance(revision, int)
        self.assertGreaterEqual(revision, 5, "vision uv.lock revision must not roll back below 5")

    def test_vision_lockfile_pins_the_bumped_pillow_release(self) -> None:
        """The pillow security bump (GHSA-p4wg-p73j-c528 and friends) must stay locked in."""
        data = tomllib.loads(LOCKFILE.read_text(encoding="utf-8"))
        versions = {str(pkg["name"]): str(pkg["version"]) for pkg in data.get("package", [])}
        self.assertIn("pillow", versions, "vision uv.lock must pin pillow")
        raw = versions["pillow"]
        match = re.match(r"(\d+(?:\.\d+)*)", raw)
        self.assertIsNotNone(match, f"pillow version {raw!r} has no numeric release component")
        assert match is not None
        release = tuple(int(part) for part in match.group(1).split("."))
        padded = release + (0,) * max(0, 3 - len(release))
        self.assertGreaterEqual(
            padded,
            (13, 0, 0),
            "pillow must stay on the security-bumped >=13.0.0 release in uv.lock",
        )

        pillow_block = next(
            block
            for block in re.split(r"(?m)^\[\[package\]\][ \t]*$", LOCKFILE.read_text(encoding="utf-8"))[1:]
            if re.search(r'(?m)^name = "pillow"', block)
        )
        hashes = re.findall(r'hash = "(sha256:[0-9a-f]{64})"', pillow_block)
        self.assertGreaterEqual(
            len(hashes),
            1,
            "pillow must keep at least one hash-pinned artifact in uv.lock",
        )


if __name__ == "__main__":
    unittest.main()

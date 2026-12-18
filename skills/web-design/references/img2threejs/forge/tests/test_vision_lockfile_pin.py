from __future__ import annotations

import importlib.util
import re
import tomllib
import unittest
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]
LOCKFILE = ROOT.parent / "integrations" / "vision" / "uv.lock"
REPO = ROOT.parents[4]
PILLOW_GUARD = REPO / "scripts" / "check_vision_pillow_pin.py"


def _load_pillow_guard() -> ModuleType:
    spec = importlib.util.spec_from_file_location("check_vision_pillow_pin", PILLOW_GUARD)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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

    def test_pillow_guard_accepts_the_checked_in_lock(self) -> None:
        guard = _load_pillow_guard()
        self.assertEqual(guard.check(LOCKFILE.read_text(encoding="utf-8")), [])

    def test_pillow_guard_rejects_a_lower_bound_rollback(self) -> None:
        """`>=11,<14` still resolves down to a vulnerable pillow; the guard must catch it."""
        guard = _load_pillow_guard()
        text = LOCKFILE.read_text(encoding="utf-8").replace(
            '{ name = "pillow", specifier = ">=13,<14" }',
            '{ name = "pillow", specifier = ">=11,<14" }',
        )
        self.assertIn(
            'specifier = ">=11,<14"',
            text,
            "fixture lock must carry a rolled-back pillow specifier",
        )
        errors = guard.check(text)
        self.assertTrue(errors, "lower-bound rollback must fail the pillow guard")
        self.assertIn("does not exclude <13.0.0", " ".join(errors))

    def test_pillow_guard_rejects_a_locked_downgrade(self) -> None:
        guard = _load_pillow_guard()
        text = re.sub(
            r'(name = "pillow"\nversion = )"13\.0\.0"',
            r'\1"12.3.0"',
            LOCKFILE.read_text(encoding="utf-8"),
        )
        errors = guard.check(text)
        self.assertTrue(any("pillow locked at" in error for error in errors), errors)

    def test_pillow_guard_accepts_an_open_upper_bound(self) -> None:
        """A bare lower bound such as `>=13` is a valid pin and must be accepted."""
        guard = _load_pillow_guard()
        text = LOCKFILE.read_text(encoding="utf-8").replace(
            '{ name = "pillow", specifier = ">=13,<14" }',
            '{ name = "pillow", specifier = ">=13" }',
        )
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_an_upper_bound_that_excludes_13(self) -> None:
        guard = _load_pillow_guard()
        text = LOCKFILE.read_text(encoding="utf-8").replace(
            '{ name = "pillow", specifier = ">=13,<14" }',
            '{ name = "pillow", specifier = ">=13,<13" }',
        )
        errors = guard.check(text)
        self.assertTrue(any("does not admit 13.0.0" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()

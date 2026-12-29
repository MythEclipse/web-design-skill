from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]
LOCKFILE = ROOT.parent / "integrations" / "vision" / "uv.lock"


def _guard_path() -> Path:
    """Find the guard without assuming how deep this test sits in the repo."""
    for parent in (ROOT, *ROOT.parents):
        candidate = parent / "scripts" / "check_vision_pillow_pin.py"
        if candidate.is_file():
            return candidate
    raise AssertionError("scripts/check_vision_pillow_pin.py not found above the tests")


PILLOW_GUARD = _guard_path()


def _locked_pillow_versions() -> list[str]:
    """The pillow versions the checked-in lock actually pins."""
    data = tomllib.loads(LOCKFILE.read_text(encoding="utf-8"))
    return [str(pkg["version"]) for pkg in data.get("package", []) if pkg["name"] == "pillow"]


def _load_pillow_guard() -> ModuleType:
    spec = importlib.util.spec_from_file_location("check_vision_pillow_pin", PILLOW_GUARD)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _pillow_pin_meets_floor(version: str, guard: ModuleType) -> bool:
    """Whether a locked pillow version meets the guard's security floor.

    Uses the guard's own stage-aware key so a pre-release (`13.0.0rc1`) is not
    read as the bare release `13.0.0` and accepted.
    """
    return guard._release_key(version) >= guard.MIN_KEY


_PILLOW_SPEC_RE = re.compile(r'(\{ name = "pillow"[^{}\n]*?specifier = ")[^"]*(")')


def _with_pillow_specifier(text: str, specifier: str) -> str:
    """Rewrite every pillow requires-dist specifier without assuming its text."""
    updated, count = _PILLOW_SPEC_RE.subn(lambda m: m.group(1) + specifier + m.group(2), text)
    if count == 0:
        raise AssertionError("fixture lock must carry a pillow specifier entry")
    return updated


_PILLOW_SPEC_ENTRY_RE = re.compile(
    r'\{ name = "pillow"[^{}\n]*?specifier = "[^"]*"[^{}\n]*\}'
)


def _with_pillow_spec_entries(text: str, *entries: str) -> str:
    """Replace the pillow requires-dist entry without assuming its exact text."""
    match = _PILLOW_SPEC_ENTRY_RE.search(text)
    if match is None:
        raise AssertionError("fixture lock must carry a pillow specifier entry")
    replacement = ",\n    ".join(entries)
    return text[: match.start()] + replacement + text[match.end() :]


_PILLOW_PACKAGE_RE = re.compile(
    r'(?m)^(\[\[package\]\]\n)(name = "pillow"\n)(version = "[^"]+"\n)'
)


def _with_reordered_pillow_block(text: str) -> str:
    """Write the pillow block's `version` before `name`, as a re-serializer might."""
    updated, count = _PILLOW_PACKAGE_RE.subn(r"\1\3\2", text, count=1)
    if count == 0:
        raise AssertionError("fixture lock must carry a pillow package block")
    return updated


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
        guard = _load_pillow_guard()
        minimum = tuple(guard.MIN_PILLOW)
        self.assertTrue(
            _pillow_pin_meets_floor(raw, guard),
            f"pillow must stay on the security-bumped >={'.'.join(map(str, minimum))} "
            f"release in uv.lock (locked {raw!r})",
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

    def test_pillow_pin_floor_rejects_a_pre_release_of_the_fix(self) -> None:
        """The lockfile floor reads the release stage: `13.0.0rc1` is below the fix.

        A leading-digits parse would read `13.0.0rc1` as `13.0.0` and accept a
        pre-release the guard rejects; both must agree on the same input.
        """
        guard = _load_pillow_guard()
        for below in ("13.0.0rc1", "13.0.0a1", "13.0.0.dev0"):
            with self.subTest(version=below):
                self.assertFalse(
                    _pillow_pin_meets_floor(below, guard),
                    f"{below!r} must not meet the pillow security floor",
                )
        for at_or_above in ("13.0.0", "13.0.0.post1", "1!13.0.0"):
            with self.subTest(version=at_or_above):
                self.assertTrue(
                    _pillow_pin_meets_floor(at_or_above, guard),
                    f"{at_or_above!r} must meet the pillow security floor",
                )
        with self.assertRaises(ValueError):
            _pillow_pin_meets_floor("13.0.0foo", guard)

    def test_pillow_guard_accepts_the_checked_in_lock(self) -> None:
        guard = _load_pillow_guard()
        self.assertEqual(guard.check(LOCKFILE.read_text(encoding="utf-8")), [])

    def test_pillow_guard_accepts_the_pyproject_requirement(self) -> None:
        """The manifest's own pillow requirement must pass the same guard.

        The lock records the specifier uv resolved from pyproject.toml, so a
        rollback that leaves the lock untouched is only caught when the
        manifest is checked too (`uv lock --check` does this when uv is
        installed; this asserts it without uv, and keeps the >=13 lower bound
        the pillow security bump tightened the manifest to).
        """
        guard = _load_pillow_guard()
        project = tomllib.loads(
            (LOCKFILE.parent / "pyproject.toml").read_text(encoding="utf-8")
        )
        requirements = [
            dependency
            for dependency in project["project"]["dependencies"]
            if re.match(r"(?i)^pillow(?![A-Za-z0-9_.-])", dependency)
        ]
        self.assertEqual(len(requirements), 1, requirements)
        specifier = requirements[0][len("pillow") :].strip()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_reads_a_reordered_package_block(self) -> None:
        """A re-serialized lock may write `version` before `name`; still find pillow."""
        guard = _load_pillow_guard()
        locked = _locked_pillow_versions()
        self.assertEqual(len(locked), 1, "fixture lock must carry one pillow block")
        text = _with_reordered_pillow_block(LOCKFILE.read_text(encoding="utf-8"))
        self.assertIn(
            f'version = "{locked[0]}"\nname = "pillow"',
            text,
            "fixture must reorder the block",
        )
        self.assertEqual(guard.locked_pillow(text), locked[0])
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_reads_a_padded_package_block(self) -> None:
        """An extra key between `name` and `version` must not hide the pillow pin."""
        guard = _load_pillow_guard()
        locked = _locked_pillow_versions()
        self.assertEqual(len(locked), 1, "fixture lock must carry one pillow block")
        text = re.sub(
            r'(?m)^(\[\[package\]\]\nname = "pillow"\n)(version = "[^"]+"\n)',
            r'\1source = { registry = "https://pypi.org/simple" }\n\2',
            LOCKFILE.read_text(encoding="utf-8"),
            count=1,
        )
        self.assertEqual(guard.locked_pillow(text), locked[0])
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_a_lower_bound_rollback(self) -> None:
        """`>=11,<14` still resolves down to a vulnerable pillow; the guard must catch it."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=11,<14")
        errors = guard.check(text)
        self.assertTrue(errors, "lower-bound rollback must fail the pillow guard")
        self.assertIn("does not exclude <13.0.0", " ".join(errors))

    def test_pillow_guard_rejects_a_locked_downgrade(self) -> None:
        guard = _load_pillow_guard()
        text = re.sub(
            r'(name = "pillow"\nversion = )"[^"]*"',
            r'\1"12.3.0"',
            LOCKFILE.read_text(encoding="utf-8"),
        )
        errors = guard.check(text)
        self.assertTrue(any("pillow locked at" in error for error in errors), errors)

    def test_pillow_guard_checks_every_pillow_package_block(self) -> None:
        """A second, downgraded pillow block must fail even when the first is fine."""
        guard = _load_pillow_guard()
        text = (
            LOCKFILE.read_text(encoding="utf-8")
            + '\n[[package]]\nname = "pillow"\nversion = "12.3.0"\n'
        )
        errors = guard.check(text)
        self.assertTrue(
            any("pillow locked at" in error and "12.3.0" in error for error in errors),
            errors,
        )
        self.assertEqual(guard.locked_pillow(text), "12.3.0")

    def test_pillow_guard_accepts_a_post_epoch_locked_version(self) -> None:
        """`1!13.0.0` sorts above 13.0.0; the epoch must not be read as the release."""
        guard = _load_pillow_guard()
        text = re.sub(
            r'(name = "pillow"\nversion = )"[^"]*"',
            r'\1"1!13.0.0"',
            LOCKFILE.read_text(encoding="utf-8"),
        )
        self.assertEqual(guard.release("1!13.0.0"), (1, 13, 0, 0))
        self.assertEqual(guard.release("13.0.0"), (0, 13, 0, 0))
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_accepts_a_post_release_of_the_fix(self) -> None:
        """`13.0.0.post1` sits above 13.0.0 and still excludes every vulnerable release."""
        guard = _load_pillow_guard()
        text = re.sub(
            r'(name = "pillow"\nversion = )"[^"]*"',
            r'\1"13.0.0.post1"',
            LOCKFILE.read_text(encoding="utf-8"),
        )
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_a_pre_release_below_the_minimum(self) -> None:
        """`13.0.0rc1` sorts below 13.0.0; it must not pass as the fix."""
        guard = _load_pillow_guard()
        text = re.sub(
            r'(name = "pillow"\nversion = )"[^"]*"',
            r'\1"13.0.0rc1"',
            LOCKFILE.read_text(encoding="utf-8"),
        )
        errors = guard.check(text)
        self.assertTrue(any("pillow locked at" in error for error in errors), errors)

    def test_pillow_guard_rejects_a_locked_version_with_an_unknown_suffix(self) -> None:
        """`13.0.0foo` is not a final release; an unknown suffix must not pass."""
        guard = _load_pillow_guard()
        for bogus in ("13.0.0foo", "13.0.0-foo", "13.0.0.post1foo"):
            with self.subTest(version=bogus):
                text = re.sub(
                    r'(name = "pillow"\nversion = )"[^"]*"',
                    lambda m: m.group(1) + f'"{bogus}"',
                    LOCKFILE.read_text(encoding="utf-8"),
                )
                errors = guard.check(text)
                self.assertTrue(any("pillow locked at" in error for error in errors), errors)

    def test_pillow_guard_rejects_a_clause_with_an_unknown_suffix(self) -> None:
        """A bogus suffix in a specifier clause must fail closed, not read as final."""
        guard = _load_pillow_guard()
        for specifier in (">=13.0.0foo", ">=13,<14.0.0foo", "==13.0.0foo", "~=13.0postfoo"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                errors = guard.check(text)
                self.assertTrue(
                    any("unreadable clause" in error for error in errors), errors
                )

    def test_pillow_guard_accepts_valid_suffix_combinations(self) -> None:
        """Valid PEP 440 suffixes (`post`, `post.dev`) stay ordered above the floor."""
        guard = _load_pillow_guard()
        for specifier in (">=13.0.0.post1.dev2", ">=13.0.0.post1", ">=13.0.0-1"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                self.assertEqual(guard.check(text), [])

    def test_pillow_guard_accepts_a_post_epoch_lower_bound(self) -> None:
        """`>=1!13` excludes every 0-epoch release below the fix; read the epoch."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=1!13")
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_a_pre_release_lower_bound(self) -> None:
        """`>=13.0.0rc1` admits the pre-release below the fix; it must fail."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13.0.0rc1")
        errors = guard.check(text)
        self.assertTrue(any("does not exclude <13.0.0" in error for error in errors), errors)

    def test_pillow_guard_accepts_a_strange_post_release_floor(self) -> None:
        """A floor naming a post-release of the fix stays above it; it must pass.

        `>=13.0.0.post0` excludes every release below 13.0.0 (the floor sits on
        the fixed release, its post-release stage only tightens it), so the
        pre-release rejection below must not spill over onto post-releases.
        """
        guard = _load_pillow_guard()
        for specifier in (">=13.0.0.post0", ">=13.0.0.post1", ">13.0.0.post1"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_a_pre_release_floor_at_every_stage(self) -> None:
        """Every pre-release floor of 13.0.0 admits a pre-release below it.

        `>13.0.0rc1` sits a stage below `MIN_KEY` just like `>=13.0.0a1`, so the
        exclusive and inclusive operators must agree and both fail the guard.
        """
        guard = _load_pillow_guard()
        for specifier in (
            ">=13.0.0a1",
            ">=13.0.0b1",
            ">=13.0.0rc1",
            ">=13.0.0.dev0",
            ">13.0.0b1",
            ">13.0.0rc1",
        ):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                errors = guard.check(text)
                self.assertTrue(
                    any("does not exclude <13.0.0" in error for error in errors), errors
                )

    def test_pillow_guard_rejects_an_upper_bound_pre_release_below_the_fix(self) -> None:
        """`<=13.0.0rc1` caps below the fix, so 13.0.0 is never admitted."""
        guard = _load_pillow_guard()
        for specifier in (">=13,<=13.0.0rc1", ">=13,<13.0.0rc1"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                errors = guard.check(text)
                self.assertTrue(
                    any("does not admit 13.0.0" in error for error in errors), errors
                )

    def test_pillow_guard_accepts_an_open_upper_bound(self) -> None:
        """A bare lower bound such as `>=13` is a valid pin and must be accepted."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13")
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_an_upper_bound_that_excludes_13(self) -> None:
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13,<13")
        errors = guard.check(text)
        self.assertTrue(any("does not admit 13.0.0" in error for error in errors), errors)

    def test_pillow_guard_reads_a_marker_bearing_specifier(self) -> None:
        """uv writes `marker = ...` before `specifier`; the guard must still find it."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", marker = "sys_platform == \'linux\'", specifier = ">=11,<14" }',
        )
        self.assertIn('marker = "sys_platform', text, "fixture lock must carry a marker")
        errors = guard.check(text)
        self.assertTrue(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_reads_a_multiline_specifier_entry(self) -> None:
        """A uv entry split across lines must still be parsed, not silently missed."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{\n    name = "pillow",\n    specifier = ">=11,<14"\n}',
        )
        errors = guard.check(text)
        self.assertTrue(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_reads_a_multiline_entry_with_a_nested_object(self) -> None:
        """Newlines after `{`, a marker and a nested object must not hide the specifier."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{\n    name = "pillow",\n'
            '    marker = "sys_platform == \'win32\'",\n'
            '    source = { registry = "https://pypi.org/simple" },\n'
            '    specifier = ">=11,<14"\n}',
        )
        self.assertIn("    specifier = \">=11,<14\"", text)
        self.assertEqual(guard.pillow_specifiers(text), [">=11,<14"])
        errors = guard.check(text)
        self.assertTrue(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_reads_an_entry_with_a_nested_source_object(self) -> None:
        """A nested `source = {...}` before `specifier` must not truncate the entry."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", specifier = ">=13,<14" }',
            '{ name = "pillow", source = { registry = "https://pypi.org/simple" }, specifier = ">=11,<14" }',
        )
        self.assertIn('source = { registry = "https://pypi.org/simple" }', text)
        errors = guard.check(text)
        self.assertTrue(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_accepts_an_entry_with_a_nested_source_object(self) -> None:
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", source = { registry = "https://pypi.org/simple" }, specifier = ">=13,<14" }',
        )
        self.assertEqual(guard.pillow_specifiers(text), [">=13,<14"])
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_ignores_a_nested_objects_specifier_key(self) -> None:
        """A nested `specifier` must not shadow the entry's own top-level one."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", source = { specifier = ">=11,<14" }, specifier = ">=13,<14" }',
        )
        self.assertEqual(guard.pillow_specifiers(text), [">=13,<14"])
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_a_nested_specifier_hiding_a_rollback(self) -> None:
        """A nested `specifier` must not mask the entry's own rolled-back specifier."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", source = { specifier = ">=13,<14" }, specifier = ">=11,<14" }',
        )
        self.assertEqual(guard.pillow_specifiers(text), [">=11,<14"])
        errors = guard.check(text)
        self.assertTrue(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_ignores_a_specifier_lookalike_in_a_top_level_string(
        self,
    ) -> None:
        """A `, specifier = "..."` inside a top-level string value must not shadow
        the entry's own top-level specifier.

        The old matcher searched the whole masked entry for `[{,] specifier = "..."`,
        so a quoted string value such as a marker that itself contained `,
        specifier = "..."` could match first and return the wrong specifier,
        letting a rolled-back requires-dist constraint slip through.
        """
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", marker = "os == linux, specifier = \\">=11,<14\\"", specifier = ">=13,<14" }',
        )
        self.assertEqual(guard.pillow_specifiers(text), [">=13,<14"])
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_accepts_a_stricter_lower_bound_above_the_minimum(self) -> None:
        """A floor above 13.0.0 admits only fixed releases; it must not be rejected."""
        guard = _load_pillow_guard()
        for specifier in (
            ">13.0.0",
            ">=13.0.0,>13.0.0",
            ">=13.0.1",
            ">=13.0.0,<14,>13.0.0",
            ">=13.0.0.post1",
        ):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                self.assertEqual(guard.check(text), [])

    def test_pillow_guard_scans_a_nested_source_object_entry(self) -> None:
        """Entries nested inside a brace-balanced object are still inspected."""
        guard = _load_pillow_guard()
        text = (
            '{ name = "pillow", specifier = ">=13,<14" },\n'
            '{ name = "pillow", source = { registry = "https://pypi.org/simple" }, '
            'specifier = ">=13,<14" }'
        )
        self.assertEqual(guard.pillow_specifiers(text), [">=13,<14", ">=13,<14"])

    def test_pillow_guard_ignores_a_specifier_lookalike_field(self) -> None:
        """Only the entry's own `specifier` key counts; a suffixed field does not."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", requires_specifier = ">=11,<14", specifier = ">=13,<14" }',
        )
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_reports_a_missing_specifier_with_a_lookalike_field(self) -> None:
        """A lookalike key alone must not satisfy the guard's specifier check."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", requires_specifier = ">=13,<14" }',
        )
        errors = guard.check(text)
        self.assertTrue(
            any("requires-dist specifier missing" in error for error in errors),
            errors,
        )

    def test_pillow_guard_rejects_a_requires_dist_entry_without_a_specifier(
        self,
    ) -> None:
        """A pillow requires-dist entry with no `specifier` must fail closed.

        uv can split one requirement across marker branches; a branch that
        names `pillow` but omits `specifier` admits every version, including
        vulnerable releases below 13.0.0. The guard must reject the lock even
        when another branch still carries a valid `>=13,<14` specifier.
        """
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", specifier = ">=13,<14" }',
            '{ name = "pillow" }',
        )
        errors = guard.check(text)
        self.assertTrue(
            any("lacks a specifier" in error for error in errors),
            errors,
        )

    def test_pillow_guard_ignores_a_rolled_back_specifier_in_a_package_dependencies_entry(
        self,
    ) -> None:
        """A `dependencies = [{ name = "pillow", specifier = ... }]` entry inside
        a `[[package]]` block is another package's dependency on pillow, not
        the project's own requires-dist entry, so its specifier must not be
        checked as if it were.

        A rolled-back specifier there must not fail a lock whose own
        requires-dist entry still excludes every release below 13.0.0.
        """
        guard = _load_pillow_guard()
        text = (
            LOCKFILE.read_text(encoding="utf-8")
            + '\n[[package]]\nname = "pillow-consumer"\nversion = "1.0.0"\n'
            'dependencies = [{ name = "pillow", specifier = ">=11,<14" }]\n'
        )
        self.assertEqual(
            guard.pillow_specifiers(text),
            [">=13,<14"],
            "a [[package]] dependencies entry must not be collected as a requires-dist specifier",
        )
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_does_not_collect_a_specifier_from_a_package_dependencies_entry(
        self,
    ) -> None:
        """A valid `specifier` on a pillow `dependencies` entry inside a
        `[[package]]` block does not stand in for the project's own
        requires-dist `specifier`: the top-level entry must carry one itself."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow" }',
        )
        text = (
            text
            + '\n[[package]]\nname = "pillow-consumer"\nversion = "1.0.0"\n'
            'dependencies = [{ name = "pillow", specifier = ">=13,<14" }]\n'
        )
        # The in-span dependencies entry is not a requires-dist specifier.
        self.assertEqual(guard.pillow_specifiers(text), [])
        errors = guard.check(text)
        self.assertTrue(
            any(
                "lacks a specifier" in error
                or "specifier missing" in error
                for error in errors
            ),
            errors,
        )

    def test_pillow_guard_checks_every_marker_branch(self) -> None:
        """A rolled-back branch must fail even when another branch is still >=13."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ name = "pillow", specifier = ">=13,<14" }',
            '{ name = "pillow", marker = "sys_platform == \'win32\'", specifier = ">=11,<14" }',
        )
        errors = guard.check(text)
        self.assertTrue(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_rejects_a_second_excluding_upper_bound(self) -> None:
        """`>=13,<14,<12` still excludes 13.0.0; every upper bound must be checked."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13,<14,<12")
        errors = guard.check(text)
        self.assertTrue(any("does not admit 13.0.0" in error for error in errors), errors)

    def test_pillow_guard_accepts_a_redundant_lower_bound_below_the_minimum(self) -> None:
        """`>=11,>=13` conjuncts to `>=13`: it excludes every vulnerable release.

        PEP 440 clauses in a specifier all apply, so the effective floor is the
        strongest one; a redundant lax clause (either order) must not fail.
        """
        guard = _load_pillow_guard()
        for specifier in (">=13,>=11", ">=11,>=13", ">11,>=13"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_every_lower_bound_below_the_minimum(self) -> None:
        """A specifier whose strongest lower comparator stays below 13.0.0 fails."""
        guard = _load_pillow_guard()
        for specifier in (">=11,<14", ">=11,>12", ">=12.3,<14"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                errors = guard.check(text)
                self.assertTrue(
                    any("does not exclude <13.0.0" in error for error in errors), errors
                )

    def test_pillow_guard_accepts_a_four_part_upper_bound(self) -> None:
        """`<13.0.0.1` admits 13.0.0; truncating it to 13.0.0 would mis-flag it."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13,<13.0.0.1")
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_accepts_an_inclusive_upper_bound_at_the_minimum(self) -> None:
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13,<=13.0.0")
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_accepts_an_exact_pin_at_the_minimum(self) -> None:
        """`==13.0.0` excludes every release below 13.0.0; it must pass."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==13.0.0")
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_an_exact_pin_below_the_minimum(self) -> None:
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==12.0.0")
        errors = guard.check(text)
        self.assertTrue(any("does not exclude <13.0.0" in error for error in errors), errors)

    def test_pillow_guard_accepts_an_exact_pin_wildcard_on_the_fixed_line(self) -> None:
        """`==13.*` caps at 14 and floors at 13; it must pass."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==13.*")
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_an_exact_pin_wildcard_below_the_minimum(self) -> None:
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==12.*")
        errors = guard.check(text)
        self.assertTrue(any("does not exclude <13.0.0" in error for error in errors), errors)

    def test_pillow_guard_rejects_a_wildcard_pin_contradicting_a_lower_bound(self) -> None:
        """`==13.*,>=13.5` is fine, but `==13.*,>=14` admits no version at all."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==13.*,>=14")
        errors = guard.check(text)
        self.assertTrue(any("does not admit 13.0.0" in error for error in errors), errors)

    def test_pillow_guard_rejects_an_exact_pin_contradicting_a_lower_bound(self) -> None:
        """`==13.0.0,>=14` admits no version; the pin's own ceiling must be checked."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==13.0.0,>=14")
        errors = guard.check(text)
        self.assertTrue(any("does not admit 13.0.0" in error for error in errors), errors)

    def test_pillow_guard_reports_a_contradictory_wildcard_pin_as_not_admitting(self) -> None:
        """`==12.*,>=13` matches nothing, so it never admits a <13 release either."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==12.*,>=13")
        errors = guard.check(text)
        self.assertTrue(any("does not admit 13.0.0" in error for error in errors), errors)
        self.assertFalse(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_rejects_a_contradictory_interval(self) -> None:
        """`>=13,<=13.0.0,>13.0.0` leaves no version; it must not silently pass."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13,<=13.0.0,>13.0.0")
        errors = guard.check(text)
        self.assertTrue(any("does not admit 13.0.0" in error for error in errors), errors)

    def test_pillow_guard_rejects_an_excluded_exact_pin(self) -> None:
        """`==13.0.0,!=13.0.0` excludes its own only candidate."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==13.0.0,!=13.0.0")
        errors = guard.check(text)
        self.assertTrue(any("does not admit 13.0.0" in error for error in errors), errors)

    def test_pillow_guard_accepts_a_wildcard_pin_with_a_lower_bound(self) -> None:
        """`==13.*,>=13.5` still pins the fixed line and excludes <13.0.0."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==13.*,>=13.5")
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_accepts_a_space_after_the_operator(self) -> None:
        """A clause may separate operator and version with whitespace (PEP 440)."""
        guard = _load_pillow_guard()
        for specifier in ("== 13.0.0", ">= 13, < 14", "~= 13.0", "== 13.*", ">= 13.0.0, < 14"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_a_wildcard_clause_on_a_plain_comparator(self) -> None:
        """PEP 440 allows `.*` only on `==`/`!=`; `>=13.*` must not read as `>=13`."""
        guard = _load_pillow_guard()
        for specifier in (">=13.*", "<=14.*", "~=13.*", ">13.*"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                errors = guard.check(text)
                self.assertTrue(
                    any("unsupported wildcard clause" in error for error in errors), errors
                )

    def test_pillow_guard_rejects_an_unrecognised_clause(self) -> None:
        """A clause the parser cannot read must fail closed, not be dropped."""
        guard = _load_pillow_guard()
        for specifier in (">=13,=12", ">=13,bogus", ">=13,<<12"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                errors = guard.check(text)
                self.assertTrue(
                    any("unrecognised clause" in error or "unreadable clause" in error for error in errors),
                    errors,
                )

    def test_pillow_guard_requires_the_canonical_arbitrary_equality_string(self) -> None:
        """`===` compares the raw string: `===13.0` admits only the literal "13.0".

        PEP 440 arbitrary equality does not normalize, so `===13.0` never
        admits the 13.0.0 release uv would resolve; only the fixed release's
        own text pins it. A post-release or patch literal such as
        `===13.0.0-post999` also pins a different literal, so it never admits
        13.0.0 either and must fail closed.
        """
        guard = _load_pillow_guard()
        for specifier in ("===13.0.0",):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                self.assertEqual(guard.check(text), [])
        for specifier in ("===13.0", "===13", "===13.0.0rc1", "===13.0.0.post1", "===13.0.1", "===13.0.0-post999"):
            with self.subTest(specifier=specifier):
                text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), specifier)
                errors = guard.check(text)
                self.assertTrue(
                    any("does not admit 13.0.0" in error for error in errors), errors
                )

    def test_pillow_guard_accepts_a_compatible_release_at_the_minimum(self) -> None:
        """`~=13.0` is `>=13.0,<14`; it must pass."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "~=13.0")
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_a_compatible_release_below_the_minimum(self) -> None:
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "~=12.0")
        errors = guard.check(text)
        self.assertTrue(any("does not exclude <13.0.0" in error for error in errors), errors)

    def test_pillow_guard_rejects_a_compatible_release_beside_a_valid_lower_bound(self) -> None:
        """`>=13,~=12.0` leaves no version; the `~=12.0` ceiling must still be checked."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13,~=12.0")
        errors = guard.check(text)
        self.assertTrue(any("does not admit 13.0.0" in error for error in errors), errors)

    def test_pillow_guard_accepts_a_four_part_compatible_release(self) -> None:
        """`~=13.0.0.1` is `>=13.0.0.1,<13.0.1` and excludes every vulnerable release.

        PEP 440 computes the `~=X.Y.Z.W` upper bound as `<X.Y.(Z+1)`, so
        `~=13.0.0.1` caps at `<13.0.1` (not `<13.1`). The guard must not
        mis-truncate the four-part release and mis-flag a valid pin.
        """
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "~=13.0.0.1")
        self.assertEqual(guard.check(text), [])

        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "~=12.0.0.1")
        errors = guard.check(text)
        self.assertTrue(any("does not exclude <13.0.0" in error for error in errors), errors)

    def test_pillow_guard_rejects_a_bare_exclusion(self) -> None:
        """`!=12.0.0` is not a lower bound and must not satisfy the guard."""
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "!=12.0.0")
        errors = guard.check(text)
        self.assertTrue(any("does not exclude <13.0.0" in error for error in errors), errors)

    def test_pillow_guard_accepts_an_exclusion_beside_a_valid_lower_bound(self) -> None:
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13,!=12.0.0")
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_rejects_a_wildcard_exclusion_of_the_fixed_line(self) -> None:
        """`!=13.*` excludes every 13.x release, so `==13.0.0,!=13.*` admits nothing.

        The `!=` clause with a `.*` wildcard must still record its exclusion so
        an exact pin of the fixed release that is itself excluded is caught as
        admitting no version at all.
        """
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), "==13.0.0,!=13.*")
        errors = guard.check(text)
        self.assertTrue(
            any("does not admit 13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_accepts_a_wildcard_exclusion_of_the_fixed_line_with_floor(self) -> None:
        """`>=13,!=13.*` excludes every 13.x release but admits 14+, so it passes.

        The wildcard exclusion removes the floor release 13.0.0 itself, yet
        with no upper bound the specifier still admits every release above 13,
        which is above the security floor; no vulnerable release is admitted,
        so the guard passes it.
        """
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(LOCKFILE.read_text(encoding="utf-8"), ">=13,!=13.*")
        errors = guard.check(text)
        # >=13 sets the floor correctly, but !=13.* excludes every release at
        # that floor; with no upper bound the specifier admits 14+, which is
        # fine for the guard. The fix release 13.0.0 itself is excluded but
        # the specifier still admits >=14, so it passes the floor check.
        self.assertEqual(errors, [])

    def test_pillow_guard_rejects_a_wildcard_exclusion_that_closes_at_the_fix(self) -> None:
        """`>=13,<=13.0.0,!=13.*` admits nothing: the wildcard exclusion
        removes the only version the closed range allows, so it must fail closed.
        """
        guard = _load_pillow_guard()
        text = _with_pillow_specifier(
            LOCKFILE.read_text(encoding="utf-8"), ">=13,<=13.0.0,!=13.*"
        )
        errors = guard.check(text)
        self.assertTrue(
            any("does not admit 13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_reads_a_pillow_entry_with_name_after_source(self) -> None:
        """A re-serialized lock may write `source` before `name`; still find pillow.

        `_pillow_entry_has_name` must match `name = "pillow"` at any top-level
        position in the entry, not only first.
        """
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ source = { registry = "https://pypi.org/simple" }, name = "pillow", specifier = ">=11,<14" }',
        )
        self.assertEqual(guard.pillow_specifiers(text), [">=11,<14"])
        errors = guard.check(text)
        self.assertTrue(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )

    def test_pillow_guard_reads_a_pillow_entry_with_name_after_marker(self) -> None:
        """`marker` before `name` must not hide the pillow requires-dist entry."""
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ marker = "sys_platform == \'linux\'", name = "pillow", specifier = ">=11,<14" }',
        )
        self.assertEqual(guard.pillow_specifiers(text), [">=11,<14"])
        errors = guard.check(text)
        self.assertTrue(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )


    def test_pillow_guard_reads_a_specifier_first_entry(self) -> None:
        '''A re-serialized lock may write `specifier` before `name`; still find it.

        `_top_level_specifier` must recognize `specifier = "..."` right after
        the opening brace, so key reordering does not look like a missing
        specifier and fail verify.sh closed.
        '''
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ specifier = ">=13,<14", name = "pillow" }',
        )
        self.assertEqual(guard.pillow_specifiers(text), [">=13,<14"])
        self.assertEqual(guard.check(text), [])

    def test_pillow_guard_still_rejects_a_rollback_specifier_first_entry(self) -> None:
        '''Reordering keys must not let a rolled-back specifier slip through.'''
        guard = _load_pillow_guard()
        text = _with_pillow_spec_entries(
            LOCKFILE.read_text(encoding="utf-8"),
            '{ specifier = ">=11,<14", name = "pillow" }',
        )
        errors = guard.check(text)
        self.assertTrue(
            any("does not exclude <13.0.0" in error for error in errors),
            errors,
        )

_CERTIFI_GUARD_SNIPPET_RE = re.compile(
    r"python3 - \"\$vision_lock\" <<'PY' [^\n]*\n(.*?)\nPY\n", re.DOTALL
)


def _certifi_guard_snippet() -> str:
    """The certifi lockfile guard verify.sh embeds, so it can be exercised directly."""
    verify = PILLOW_GUARD.with_name("verify.sh")
    match = _CERTIFI_GUARD_SNIPPET_RE.search(verify.read_text(encoding="utf-8"))
    if match is None:
        raise AssertionError("scripts/verify.sh must carry the certifi lockfile guard")
    return match.group(1)


def _run_certifi_guard(lock_text: str) -> subprocess.CompletedProcess[str]:
    with tempfile.TemporaryDirectory() as tmp:
        lock = Path(tmp) / "uv.lock"
        lock.write_text(lock_text, encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-c", _certifi_guard_snippet(), str(lock)],
            capture_output=True,
            text=True,
            check=False,
        )


_GUARD_TESTS_SNIPPET_RE = re.compile(
    r"python3 - \"\$skill/references/image-to-3d-procedural/forge/tests\" <<'PY'[^\n]*\n(.*?)\nPY\n",
    re.DOTALL,
)


def _guard_tests_snippet() -> str:
    """The guard-test runner verify.sh embeds, so its zero-test failure can be exercised."""
    verify = PILLOW_GUARD.with_name("verify.sh")
    match = _GUARD_TESTS_SNIPPET_RE.search(verify.read_text(encoding="utf-8"))
    if match is None:
        raise AssertionError("scripts/verify.sh must carry the vision pillow guard test runner")
    return match.group(1)


def _run_guard_tests_snippet(tests_dir: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-c", _guard_tests_snippet(), str(tests_dir)],
        capture_output=True,
        text=True,
        check=False,
    )


class VisionGuardTestRunnerTests(unittest.TestCase):
    def test_guard_test_runner_fails_closed_when_no_tests_are_discovered(self) -> None:
        """A zero-test discover must fail verify.sh, not exit 0 as older unittest does."""
        with tempfile.TemporaryDirectory() as tmp:
            result = _run_guard_tests_snippet(Path(tmp))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("no vision pillow guard tests discovered", result.stderr)

    def test_guard_test_runner_passes_when_it_runs_a_test(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "test_vision_lockfile_pin.py").write_text(
                "import unittest\n\n\nclass Sanity(unittest.TestCase):\n"
                "    def test_ok(self) -> None:\n        pass\n",
                encoding="utf-8",
            )
            result = _run_guard_tests_snippet(Path(tmp))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Ran 1 test", result.stderr)

    def test_guard_test_runner_fails_when_a_discovered_test_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "test_vision_lockfile_pin.py").write_text(
                "import unittest\n\n\nclass Broken(unittest.TestCase):\n"
                "    def test_fails(self) -> None:\n        self.fail('boom')\n",
                encoding="utf-8",
            )
            result = _run_guard_tests_snippet(Path(tmp))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("FAILED", result.stderr)
        self.assertIn("vision pillow guard tests failed", result.stderr)


class VisionCertifiLockfilePinTests(unittest.TestCase):
    def test_certifi_guard_skips_a_versionless_certifi_block(self) -> None:
        """A certifi `[[package]]` block without `version` must not shadow the pin.

        The block scan keeps looking when a matching-name block carries no
        top-level `version` key, so a re-serialized lock that emits such an
        entry first still resolves the pinned release from a later block.
        """
        result = _run_certifi_guard(
            'version = 1\n'
            '[[package]]\nname = "certifi"\n\n'
            '[[package]]\nname = "certifi"\nversion = "2026.10.18"\n'
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_certifi_guard_reads_a_reordered_certifi_block(self) -> None:
        """`version` before `name` inside the block must still be read."""
        result = _run_certifi_guard(
            '[[package]]\nversion = "2026.10.18"\nname = "certifi"\n'
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_certifi_guard_rejects_a_stale_certifi_pin(self) -> None:
        result = _run_certifi_guard(
            '[[package]]\nname = "certifi"\nversion = "2025.11.12"\n'
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("2026.10.18", result.stderr)

    def test_certifi_guard_rejects_a_stale_block_behind_the_pinned_one(self) -> None:
        """Every certifi block is inspected; a stale second block must not hide.

        uv can emit more than one `[[package]]` block for a name (a marker
        split), so stopping at the first pinned block would accept a lock that
        still resolves a stale certifi alongside it.
        """
        result = _run_certifi_guard(
            '[[package]]\nname = "certifi"\nversion = "2026.10.18"\n\n'
            '[[package]]\nname = "certifi"\nversion = "2025.11.12"\n'
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("2025.11.12", result.stderr)

    def test_certifi_guard_rejects_only_versionless_certifi_blocks(self) -> None:
        """No certifi block carries a `version` key, so the pin is unverified."""
        result = _run_certifi_guard(
            '[[package]]\nname = "certifi"\n\n'
            '[[package]]\nname = "certifi"\nsource = { registry = "https://pypi.org/simple" }\n'
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("None", result.stderr)


if __name__ == "__main__":
    unittest.main()

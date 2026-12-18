from __future__ import annotations

import ast
import importlib.util
import re
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "stage1_intake" / "run_vision_adapter.py"
SPEC = importlib.util.spec_from_file_location("run_vision_adapter", MODULE_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

PACKAGE_FIELD = re.compile(r'^(name|version)\s*=\s*"([^"]*)"$')


def locked_package_versions(lock_text: str, package: str) -> list[str]:
    """Collect the versions a uv.lock pins for one package.

    Reads the lock text directly so this module stays importable on the Python 3.10
    floor documented for forge/, where the stdlib tomllib module does not exist.
    """
    versions: list[str] = []
    in_package = False
    pending_name: str | None = None
    for raw_line in lock_text.splitlines():
        line = raw_line.strip()
        if line == "[[package]]":
            in_package = True
            pending_name = None
            continue
        if not in_package:
            continue
        match = PACKAGE_FIELD.match(line)
        if match is None:
            continue
        field, value = match.groups()
        if field == "name":
            pending_name = value
        elif pending_name == package:
            versions.append(value)
            pending_name = None
    return versions


RELEASE_AND_SUFFIX = re.compile(r"^(\d+(?:\.\d+)*)(.*)$")
PRE_RELEASE_MARKERS = ("a", "b", "c", "rc", "alpha", "beta", "pre", "dev")


def version_tuple(version: str) -> tuple[tuple[int, ...], int, int]:
    """Turn a dotted release string into an orderable key, handling pre-releases.

    The release numbers are nested with a finality marker so that a pre-release of
    the floor version (e.g. ``2.8.0rc1`` or ``2.8.0.dev0``) sorts below ``2.8.0``,
    while a pre-release of a newer version (e.g. ``2.8.1.dev0``) still sorts above.

    A PEP 440 local segment (``2.8.0+cpu``) is split off before pre-release
    detection so its ``a``/``b``/``c`` prefix is not mistaken for a pre-release
    marker, and is ordered above the matching plain release (``2.8.0+cpu > 2.8.0``).
    """
    match = RELEASE_AND_SUFFIX.match(version.strip())
    if match is None:
        return ((), 0, 0)
    release, suffix = match.groups()
    public, plus, local = suffix.partition("+")
    parts = tuple(int(part) for part in release.split("."))
    suffix = public.lstrip(".-_").lower()
    is_pre_release = suffix.startswith(PRE_RELEASE_MARKERS)
    return (parts, 0 if is_pre_release else 1, 1 if plus and local else 0)


def imported_top_level_modules(paths: list[Path]) -> set[str]:
    imported: set[str] = set()
    for path in paths:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
    return imported


VISION_TOOLING_SOURCES = (
    Path(__file__).resolve(),
    MODULE_PATH,
    *sorted((ROOT.parent / "integrations" / "vision").glob("*.py")),
)


class OptionalVisionToolingTests(unittest.TestCase):
    def test_bridge_keeps_optional_runtime_outside_forge(self) -> None:
        expected = ROOT.parent / "integrations" / "vision" / ".venv" / "bin" / "python"
        self.assertEqual(MODULE.resolve_python(None), expected)
        command = MODULE.build_command(expected, ["health"])
        self.assertEqual(command[0], str(expected))
        self.assertEqual(command[1], str(ROOT.parent / "integrations" / "vision" / "reference_vision.py"))
        self.assertEqual(command[-1], "health")

    def test_explicit_interpreter_override_is_resolved(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "python"
            self.assertEqual(MODULE.resolve_python(str(candidate)), candidate.resolve())

    def test_documentation_preserves_evidence_boundaries(self) -> None:
        documentation = (ROOT.parent / "docs" / "integrations" / "reference_fidelity_tooling.md").read_text(
            encoding="utf-8"
        )
        for phrase in (
            "diagnostic only",
            "relative prior only",
            "Never accept an MCP-only scene edit",
            "MCP diagnosis when needed",
        ):
            self.assertIn(phrase, documentation)

    def test_optional_environment_declares_all_three_vision_routes(self) -> None:
        project = (ROOT.parent / "integrations" / "vision" / "pyproject.toml").read_text(encoding="utf-8")
        for dependency in ("mediapipe", "torch", "transformers"):
            self.assertIn(f'"{dependency}', project)

    def test_lockfile_pins_urllib3_at_or_above_minimum_version(self) -> None:
        # Compare numerically so the next dependabot bump (2.9.0, 2.10.0, ...) passes
        # without editing this file, while a downgrade below the reviewed floor fails.
        minimum = version_tuple("2.8.0")
        lock_path = ROOT.parent / "integrations" / "vision" / "uv.lock"
        pinned = locked_package_versions(lock_path.read_text(encoding="utf-8"), "urllib3")
        self.assertTrue(
            pinned,
            "uv.lock must pin urllib3 for this integration",
        )
        for version in pinned:
            self.assertGreaterEqual(
                version_tuple(version),
                minimum,
                f"uv.lock resolves urllib3 to {version}, below the reviewed minimum 2.8.0",
            )

    def test_version_floor_comparison_accepts_newer_bumps_and_rejects_downgrades(self) -> None:
        minimum = version_tuple("2.8.0")
        for accepted in ("2.8.0", "2.9.0", "2.10.0", "3.0.0", "2.8.1.dev0", "2.8.0.post1"):
            self.assertGreaterEqual(version_tuple(accepted), minimum, accepted)
        for rejected in (
            "2.7.0",
            "2.7.18",
            "1.26.20",
            "2.8",
            "2.8.0rc1",
            "2.8.0.dev0",
            "2.8.0a1",
            "2.8.0b1",
        ):
            self.assertLess(version_tuple(rejected), minimum, rejected)

    def test_pre_release_of_minimum_does_not_satisfy_the_floor(self) -> None:
        minimum = version_tuple("2.8.0")
        for candidate in ("2.8.0rc1", "2.8.0.dev0", "2.8.0a1", "2.8.0b1", "2.8.0-rc1"):
            self.assertLess(
                version_tuple(candidate),
                minimum,
                f"{candidate} predates the 2.8.0 final release and must not satisfy the security floor",
            )

    def test_local_version_of_minimum_satisfies_the_floor(self) -> None:
        minimum = version_tuple("2.8.0")
        for candidate in ("2.8.0+cpu", "2.8.0+cu118", "2.8.0.post1+cpu"):
            self.assertGreaterEqual(
                version_tuple(candidate),
                minimum,
                f"{candidate} is the 2.8.0 release with a local identifier and must satisfy the floor",
            )
        self.assertGreater(version_tuple("2.8.0+cpu"), minimum, "2.8.0+cpu sorts above 2.8.0")
        for rejected in ("2.7.9+cpu", "2.8.0rc1+cpu", "2.8.0.dev0+cuda"):
            self.assertLess(version_tuple(rejected), minimum, rejected)

    def test_lockfile_reader_ignores_other_packages_and_top_level_version(self) -> None:
        lock_text = "\n".join(
            (
                "version = 1",
                "requires-python = \">=3.11,<3.13\"",
                "",
                "[[package]]",
                'name = "requests"',
                'version = "2.34.2"',
                "dependencies = [",
                '    { name = "urllib3" },',
                "]",
                "",
                "[[package]]",
                'name = "urllib3"',
                'version = "2.8.0"',
                "[package.metadata]",
                'version = "0.0.0-never-read"',
                "",
            )
        )
        self.assertEqual(locked_package_versions(lock_text, "urllib3"), ["2.8.0"])
        self.assertEqual(locked_package_versions(lock_text, "requests"), ["2.34.2"])
        self.assertEqual(locked_package_versions(lock_text, "missing"), [])
        self.assertEqual(locked_package_versions(lock_text, "2.34.2"), [])

    def test_optional_vision_tooling_avoids_python_311_only_modules(self) -> None:
        self.assertIn(MODULE_PATH, VISION_TOOLING_SOURCES)
        self.assertIn(
            ROOT.parent / "integrations" / "vision" / "reference_vision.py",
            VISION_TOOLING_SOURCES,
        )
        imported = imported_top_level_modules(list(VISION_TOOLING_SOURCES))
        self.assertEqual(imported & {"tomllib", "tomli"}, set())

    def test_module_scan_detects_a_python_311_only_import(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            suspect = Path(directory) / "adapter.py"
            suspect.write_text("import tomllib\n", encoding="utf-8")
            self.assertEqual(
                imported_top_level_modules([suspect]) & {"tomllib", "tomli"},
                {"tomllib"},
            )


if __name__ == "__main__":
    unittest.main()

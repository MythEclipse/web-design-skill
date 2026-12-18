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


def version_tuple(version: str) -> tuple[int, ...]:
    """Turn a dotted release string into an orderable tuple, ignoring any suffix."""
    parts: list[int] = []
    for chunk in version.split("."):
        digits = re.match(r"\d+", chunk)
        if digits is None:
            break
        parts.append(int(digits.group()))
    return tuple(parts)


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
        minimum = (2, 8, 0)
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
        minimum = (2, 8, 0)
        for accepted in ("2.8.0", "2.9.0", "2.10.0", "3.0.0", "2.8.1.dev0"):
            self.assertGreaterEqual(version_tuple(accepted), minimum, accepted)
        for rejected in ("2.7.0", "2.7.18", "1.26.20", "2.8"):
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
        tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
        imported: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        self.assertEqual(imported & {"tomllib", "tomli"}, set())


if __name__ == "__main__":
    unittest.main()

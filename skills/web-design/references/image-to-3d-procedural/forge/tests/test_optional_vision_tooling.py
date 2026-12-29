from __future__ import annotations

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


def _numeric_version(raw: str) -> tuple[int, ...] | None:
    """Return the numeric release prefix of a version string, ignoring any suffix.

    uv.lock may pin a pre/post release such as ``4.4.0rc1`` or ``4.3.0.post1``;
    only the leading ``X.Y.Z`` components are needed for ordering checks.
    """
    match = re.match(r"(\d+(?:\.\d+)*)", raw.strip())
    if match is None:
        return None
    return tuple(int(part) for part in match.group(1).split("."))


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

    def test_vision_lockfile_pins_the_bumped_filelock_release(self) -> None:
        """A dependabot bump must land in uv.lock and keep it consistent with pyproject.

        uv.lock is TOML, but forge is Python 3.10+ stdlib, so parse only the fields this
        guard needs without tomllib: the shared Python range, every direct dependency, and
        the hash-pinned filelock artifacts (the package this change bumps to >=4.3.0).
        """
        vision = ROOT.parent / "integrations" / "vision"
        project = (vision / "pyproject.toml").read_text(encoding="utf-8")
        lock = (vision / "uv.lock").read_text(encoding="utf-8")

        project_python_match = re.search(r'(?m)^requires-python = "([^"]+)"', project)
        lock_python_match = re.search(r'(?m)^requires-python = "([^"]+)"', lock)
        assert project_python_match is not None and lock_python_match is not None
        project_python = project_python_match.group(1)
        lock_python = lock_python_match.group(1)
        self.assertEqual(
            lock_python.replace(" ", ""),
            project_python.replace(" ", ""),
            "uv.lock requires-python drifted from pyproject.toml",
        )

        blocks = re.split(r"(?m)^\[\[package\]\][ \t]*$", lock)[1:]
        locked: dict[str, str] = {}
        for block in blocks:
            name = re.search(r'(?m)^name = "([^"]+)"', block)
            version = re.search(r'(?m)^version = "([^"]+)"', block)
            if name and version:
                locked[name.group(1).lower()] = version.group(1)

        dependencies_match = re.search(r"(?ms)^dependencies = \[(.*?)^\]", project)
        assert dependencies_match is not None
        for dependency in re.findall(r'"([A-Za-z0-9_.-]+)', dependencies_match.group(1)):
            self.assertIn(
                dependency.lower(),
                locked,
                f"project dependency {dependency} is missing from uv.lock",
            )

        self.assertIn("filelock", locked)
        filelock_version = _numeric_version(locked["filelock"])
        self.assertIsNotNone(
            filelock_version,
            f"filelock version {locked['filelock']!r} has no numeric release component",
        )
        assert filelock_version is not None
        padded_version = filelock_version + (0,) * max(0, 3 - len(filelock_version))
        self.assertGreaterEqual(
            padded_version,
            (4, 3, 0),
            "filelock must stay on the bumped >=4.3.0 release in uv.lock",
        )

        filelock_block = next(
            block for block in blocks if re.search(r'(?m)^name = "filelock"', block)
        )
        hashes = re.findall(r'hash = "(sha256:[0-9a-f]{64})"', filelock_block)
        self.assertGreaterEqual(
            len(hashes),
            1,
            "filelock must keep at least one hash-pinned artifact in uv.lock",
        )


class NumericVersionTests(unittest.TestCase):
    def test_plain_release_is_parsed(self) -> None:
        self.assertEqual(_numeric_version("4.3.0"), (4, 3, 0))

    def test_non_numeric_suffix_is_ignored(self) -> None:
        self.assertEqual(_numeric_version("4.4.0rc1"), (4, 4, 0))
        self.assertEqual(_numeric_version("4.3.0.post1"), (4, 3, 0))

    def test_unparseable_version_returns_none(self) -> None:
        self.assertIsNone(_numeric_version("unknown"))


if __name__ == "__main__":
    unittest.main()

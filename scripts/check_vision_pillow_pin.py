#!/usr/bin/env python3
"""Guard the pillow security bump (GHSA-p4wg-p73j-c528 and friends).

The vision uv.lock must carry a >=13.0.0 pillow release, and the lock's own
requires-dist specifier for pillow must exclude every release below 13.0.0 —
a lower-bound rollback in pyproject.toml would otherwise re-resolve onto a
vulnerable pillow while the version pin alone still passed. An open upper
bound, or one that sits above 13.0.0, is fine.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

MIN_PILLOW = (13, 0, 0)

_PACKAGE_RE = re.compile(r'\[\[package\]\]\nname = "([^"]+)"\nversion = "([^"]+)"')
_SPEC_RE = re.compile(r'\{ name = "pillow", specifier = "([^"]+)" \}')
_LOWER_RE = re.compile(r">=?\s*(\d+(?:\.\d+)*)")
_UPPER_RE = re.compile(r"<\s*=?\s*(\d+(?:\.\d+)*)")


def release(version: str) -> tuple[int, int, int]:
    """Return the numeric release of a version string, padded to three parts."""
    match = re.match(r"(\d+(?:\.\d+)*)", version)
    if match is None:
        raise ValueError(f"no numeric release in {version!r}")
    parts = tuple(int(part) for part in match.group(1).split("."))
    return (parts + (0, 0, 0))[:3]


def locked_pillow(text: str) -> str | None:
    for match in _PACKAGE_RE.finditer(text):
        if match.group(1) == "pillow":
            return match.group(2)
    return None


def pillow_specifier(text: str) -> str | None:
    match = _SPEC_RE.search(text)
    return match.group(1) if match else None


def check(text: str) -> list[str]:
    """Return the reasons `text` fails the pillow guard (empty means it passes)."""
    lock_text = text
    errors: list[str] = []
    pillow = locked_pillow(lock_text)
    if pillow is None:
        return ["pillow missing from vision uv.lock"]
    if release(pillow) < MIN_PILLOW:
        errors.append(f"pillow locked at {pillow!r}, expected >=13.0.0")
    specifier = pillow_specifier(lock_text)
    if specifier is None:
        return errors + ["pillow requires-dist specifier missing from vision uv.lock"]
    lower = _LOWER_RE.search(specifier)
    upper = _UPPER_RE.search(specifier)
    if lower is None or release(lower.group(1)) < MIN_PILLOW:
        errors.append(f"pillow specifier {specifier!r} does not exclude <13.0.0")
    if upper is not None and release(upper.group(1)) <= MIN_PILLOW:
        errors.append(f"pillow specifier {specifier!r} does not admit 13.0.0")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: check_vision_pillow_pin.py PATH_TO_UV_LOCK", file=sys.stderr)
        return 2
    try:
        text = Path(argv[1]).read_text(encoding="utf-8")
    except OSError as exc:
        print(f"cannot read {argv[1]}: {exc}", file=sys.stderr)
        return 1
    errors = check(text)
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

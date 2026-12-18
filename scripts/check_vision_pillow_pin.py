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
# A uv.lock entry can carry extra fields (for example `marker = "..."`) between
# the name and the specifier, and uv may split one entry across lines, so match
# the whole entry (newlines included) and pull the specifier out of it rather
# than assuming the two are adjacent.
_PILLOW_ENTRY_RE = re.compile(r'\{\s*name = "pillow"[^{}]*\}')
# Anchor to the entry's own top-level `specifier` key: a comma or the opening
# brace must precede it, so a similarly suffixed field (or one nested inside
# another value) is not mistaken for the specifier.
_SPECIFIER_RE = re.compile(r'[{,]\s*specifier = "([^"]+)"')
# A specifier is a comma-separated list of PEP 440 clauses. Parse every clause
# as an operator/version pair instead of matching bare numbers, so operators
# that read differently still classify correctly: `==13.0.0`, `==13.*` and
# `~=13.0` all exclude <13.0.0, while their <13 counterparts must not slip
# through, and `!=12.0.0` is an exclusion rather than a lower bound.
_CLAUSE_RE = re.compile(r"(===|==|!=|~=|<=|>=|<|>)\s*([^\s,]+)")
_WILDCARD_SUFFIX = ".*"


def release(version: str) -> tuple[int, int, int]:
    """Return the numeric release of a version string, padded to three parts."""
    match = re.match(r"(\d+(?:\.\d+)*)", version)
    if match is None:
        raise ValueError(f"no numeric release in {version!r}")
    parts = tuple(int(part) for part in match.group(1).split("."))
    return (parts + (0, 0, 0))[:3]


def _release_key(version: str) -> tuple[int, ...]:
    """Comparable release tuple: trailing zero components are not significant.

    Unlike `release`, this keeps four-part versions intact so an upper bound
    such as `<13.0.0.1` is not truncated into `13.0.0` and mis-flagged.
    """
    parts = [int(part) for part in version.split(".")]
    while len(parts) > 1 and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


MIN_KEY = _release_key(".".join(str(part) for part in MIN_PILLOW))


def locked_pillow(text: str) -> str | None:
    for match in _PACKAGE_RE.finditer(text):
        if match.group(1) == "pillow":
            return match.group(2)
    return None


def pillow_specifiers(text: str) -> list[str]:
    """Every pillow requires-dist specifier in the lock (one per marker branch)."""
    specifiers: list[str] = []
    for entry in _PILLOW_ENTRY_RE.finditer(text):
        match = _SPECIFIER_RE.search(entry.group(0))
        if match:
            specifiers.append(match.group(1))
    return specifiers


def _clause_key(version: str) -> tuple[int, ...] | None:
    """Comparable release tuple for a clause version, or None if it has none."""
    match = re.match(r"\d+(?:\.\d+)*", version)
    if match is None:
        return None
    return _release_key(match.group(0))


def _specifier_errors(specifier: str) -> list[str]:
    errors: list[str] = []
    lowers: list[tuple[int, ...]] = []
    for operator, version in _CLAUSE_RE.findall(specifier):
        if operator == "!=":
            # Excluding one release never raises the floor above it.
            continue
        if operator in (">=", ">", "~="):
            # `>=X`/`>X` floor the range at X; `~=X.Y` means `>=X.Y, ==X.*`, so
            # its floor is X.Y too.
            key = _clause_key(version)
            if key is not None:
                lowers.append(key)
        elif operator in ("==", "==="):
            # `==X` or `==X.*` pins to X, which excludes everything below X.
            raw = version[: -len(_WILDCARD_SUFFIX)] if version.endswith(_WILDCARD_SUFFIX) else version
            key = _clause_key(raw)
            if key is not None:
                lowers.append(key)
        elif operator in ("<", "<="):
            key = _clause_key(version)
            if key is None:
                continue
            inclusive = operator == "<="
            # An exclusive upper bound must sit strictly above 13.0.0 to admit it;
            # an inclusive one (`<=13.0.0`) admits 13.0.0 as long as it is not lower.
            if key < MIN_KEY or (key == MIN_KEY and not inclusive):
                errors.append(f"pillow specifier {specifier!r} does not admit 13.0.0")
    if not lowers or any(lower < MIN_KEY for lower in lowers):
        errors.append(f"pillow specifier {specifier!r} does not exclude <13.0.0")
    return errors


def check(text: str) -> list[str]:
    """Return the reasons `text` fails the pillow guard (empty means it passes)."""
    errors: list[str] = []
    pillow = locked_pillow(text)
    if pillow is None:
        return ["pillow missing from vision uv.lock"]
    if release(pillow) < MIN_PILLOW:
        errors.append(f"pillow locked at {pillow!r}, expected >=13.0.0")
    specifiers = pillow_specifiers(text)
    if not specifiers:
        return errors + ["pillow requires-dist specifier missing from vision uv.lock"]
    for specifier in specifiers:
        errors.extend(_specifier_errors(specifier))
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

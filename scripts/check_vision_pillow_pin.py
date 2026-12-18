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

# uv writes `name` then `version` at the top of every `[[package]]` block, but a
# re-serialized lockfile may order or pad those keys differently. Identify the
# block by its own top-level keys instead of requiring the two lines adjacent
# (an inline `{ name = "pillow" }` dependency is indented, so `^` excludes it).
_PACKAGE_BLOCK_RE = re.compile(r"(?ms)^\[\[package\]\][ \t]*\n(.*?)(?=^\[|\Z)")
_PACKAGE_NAME_RE = re.compile(r'(?m)^name = "([^"]+)"')
_PACKAGE_VERSION_RE = re.compile(r'(?m)^version = "([^"]+)"')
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
    for block in _PACKAGE_BLOCK_RE.finditer(text):
        body = block.group(1)
        name = _PACKAGE_NAME_RE.search(body)
        if name is None or name.group(1) != "pillow":
            continue
        version = _PACKAGE_VERSION_RE.search(body)
        if version is not None:
            return version.group(1)
    return None


def pillow_specifiers(text: str) -> list[str]:
    """Every pillow requires-dist specifier in the lock (one per marker branch)."""
    specifiers: list[str] = []
    for entry in _PILLOW_ENTRY_RE.finditer(text):
        match = _SPECIFIER_RE.search(entry.group(0))
        if match:
            specifiers.append(match.group(1))
    return specifiers


def _numeric_parts(version: str) -> list[int] | None:
    """Raw numeric release components of a clause version, or None."""
    match = re.match(r"\d+(?:\.\d+)*", version)
    if match is None:
        return None
    return [int(part) for part in match.group(0).split(".")]


def _bump_last(parts: list[int]) -> tuple[int, ...]:
    """Exclusive upper bound of a prefix pin: `12.*` stops at 13, `12.3.*` at 12.4."""
    return tuple(parts[:-1] + [parts[-1] + 1])


def _tighten_lower(
    current: tuple[tuple[int, ...], bool] | None, key: tuple[int, ...], exclusive: bool
) -> tuple[tuple[int, ...], bool]:
    """Keep the strongest lower bound; a `(key, exclusive)` pair with the flag set."""
    if current is None or key > current[0] or (key == current[0] and exclusive and not current[1]):
        return (key, exclusive)
    return current


def _tighten_upper(
    current: tuple[tuple[int, ...], bool] | None, key: tuple[int, ...], exclusive: bool
) -> tuple[tuple[int, ...], bool]:
    """Keep the strongest upper bound (lowest key, exclusive winning a tie)."""
    if current is None or key < current[0] or (key == current[0] and exclusive and not current[1]):
        return (key, exclusive)
    return current


def _specifier_errors(specifier: str) -> list[str]:
    """Reasons a pillow specifier fails the guard.

    A clause's `==X`/`==X.*` pin is an interval (`[X, X]` / `[X, next(X))`), not
    a floor: rejecting every clause that mentions a sub-13 release on its own is
    not enough, because a pin also caps the range and can leave a specifier that
    admits no version at all (`>=13,==12.*`).
    """
    errors: list[str] = []
    # Per-clause lower comparators: `>=X`/`>X` floor the range at X and
    # `~=X.Y` means `>=X.Y, ==X.*`, so a single lax lower comparator beside a
    # strict one must still fail.
    floors: list[tuple[int, ...]] = []
    lower: tuple[tuple[int, ...], bool] | None = None
    upper: tuple[tuple[int, ...], bool] | None = None
    excluded: list[tuple[int, ...]] = []
    for operator, version in _CLAUSE_RE.findall(specifier):
        wildcard = version.endswith(_WILDCARD_SUFFIX)
        raw = version[: -len(_WILDCARD_SUFFIX)] if wildcard else version
        parts = _numeric_parts(raw)
        if operator == "!=":
            # An exclusion never raises the floor, but excluding the one release
            # an exact pin admits empties the specifier.
            if parts is not None and not wildcard:
                excluded.append(_release_key(".".join(str(part) for part in parts)))
            continue
        if parts is None:
            continue
        key = _release_key(".".join(str(part) for part in parts))
        if operator in (">=", ">", "~="):
            floors.append(key)
            lower = _tighten_lower(lower, key, operator == ">")
            if operator == "~=" and len(parts) > 1:
                upper = _tighten_upper(upper, _bump_last(parts[:-1]), True)
        elif operator in ("==", "==="):
            lower = _tighten_lower(lower, key, False)
            if wildcard:
                upper = _tighten_upper(upper, _bump_last(parts), True)
            else:
                upper = _tighten_upper(upper, key, False)
        else:  # `<`, `<=`
            upper = _tighten_upper(upper, key, operator == "<")
    exhausted = lower is not None and upper is not None and (
        lower[0] > upper[0]
        or (
            lower[0] == upper[0]
            and (lower[1] or upper[1] or lower[0] in excluded)
        )
    )
    # An exclusive upper bound must sit strictly above 13.0.0 to admit it; an
    # inclusive one (`<=13.0.0`) admits 13.0.0 as long as it is not lower.
    if exhausted or (
        upper is not None and (upper[0] < MIN_KEY or (upper[0] == MIN_KEY and upper[1]))
    ):
        errors.append(f"pillow specifier {specifier!r} does not admit 13.0.0")
    if (
        lower is None
        or lower[0] < MIN_KEY
        or any(floor < MIN_KEY for floor in floors)
    ):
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

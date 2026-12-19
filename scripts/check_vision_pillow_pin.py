#!/usr/bin/env python3
"""Guard the pillow security bump (GHSA-p4wg-p73j-c528 and friends).

The vision uv.lock must carry a >=13.0.0 pillow release, and the lock's own
requires-dist specifier for pillow must exclude every release below 13.0.0 —
a lower-bound rollback in pyproject.toml would otherwise re-resolve onto a
vulnerable pillow while the version pin alone still passed. An open upper
bound, or one that sits above 13.0.0, is fine.

The locked version and the specifier are checked as separate guarantees: the
guard owns the security floor, while lock/manifest consistency (a lock pinned
outside the range its own specifier allows) is `uv lock --check`'s job and is
run by verify.sh whenever uv is installed. A stricter specifier floor than the
locked release is therefore accepted, not cross-checked here.
"""

from __future__ import annotations

import re
import sys
from collections.abc import Iterator
from pathlib import Path

MIN_PILLOW = (13, 0, 0)

# A PEP 440 version may carry an epoch (`1!13.0.0`) ahead of its release
# segment and a pre/post-release suffix after it. Reading the bare digits would
# see `1!13.0.0` as `1.0.0` (flagging a valid post-epoch pin) and `13.0.0rc1`
# as `13.0.0` (accepting a pre-release below the fix), so parse both.
_VERSION_RE = re.compile(r"(?:(\d+)!)?(\d+(?:\.\d+)*)")
# PEP 440 suffixes in their canonical order: pre-release, post-release, dev
# release, then a local label. The suffix is matched whole: trailing text that
# is none of these is not a version the guard can order, so `13.0.0foo` must be
# rejected rather than read as the final release `13.0.0`.
_PRE_SUFFIX = r"[-_.]?(?:a|b|c|rc|alpha|beta|pre|preview)\d*"
_POST_SUFFIX = r"(?:[-_.]?(?:post|rev)\d*|-\d+)"
_DEV_SUFFIX = r"[-_.]?dev\d*"
_LOCAL_SUFFIX = r"\+[a-z0-9]+(?:[-_.][a-z0-9]+)*"
_SUFFIX_RE = re.compile(
    rf"^(?:(?P<pre>{_PRE_SUFFIX}))?(?:(?P<post>{_POST_SUFFIX}))?"
    rf"(?:(?P<dev>{_DEV_SUFFIX}))?(?:{_LOCAL_SUFFIX})?$",
    re.IGNORECASE,
)
# Version comparison keys: `(epoch, release, stage)` where `stage` orders a
# suffix against its own release (pre-release 0, final 1, post-release 2).
_VersionKey = tuple[int, tuple[int, ...], int]
_FINAL_STAGE = 1

# uv writes `name` then `version` at the top of every `[[package]]` block, but a
# re-serialized lockfile may order or pad those keys differently. Identify the
# block by its own top-level keys instead of requiring the two lines adjacent
# (an inline `{ name = "pillow" }` dependency is indented, so `^` excludes it).
_PACKAGE_BLOCK_RE = re.compile(r"(?ms)^\[\[package\]\][ \t]*\n(.*?)(?=^\[|\Z)")
_PACKAGE_NAME_RE = re.compile(r'(?m)^name = "([^"]+)"')
_PACKAGE_VERSION_RE = re.compile(r'(?m)^version = "([^"]+)"')
# A uv.lock entry can carry extra fields (for example `marker = "..."`) between
# the name and the specifier, and uv may split one entry across lines, so match
# the whole balanced `{...}` object (newlines and nested objects included) and
# pull the specifier out of it rather than assuming the two are adjacent. A
# regex that forbids braces inside an entry stops at the first nested object
# (`source = { registry = "..." }`), truncating the entry before its specifier
# and silently dropping that branch, so braces are matched by a scan instead.
_PILLOW_ENTRY_HEAD_RE = re.compile(r'\{\s*name = "pillow"\s*[,}]')
# Anchor to the entry's own top-level `specifier` key: a comma or the opening
# brace must precede it, so a similarly suffixed field (or one nested inside
# another value) is not mistaken for the specifier. Regex alone cannot tell a
# nested object's key from the top-level one, so nested `{...}` contents are
# masked out by `_top_level_specifier` before this runs.
_SPECIFIER_RE = re.compile(r'[{,]\s*specifier = "([^"]+)"')
# A specifier is a comma-separated list of PEP 440 clauses. Parse every clause
# as an operator/version pair instead of matching bare numbers, so operators
# that read differently still classify correctly: `==13.0.0`, `==13.*` and
# `~=13.0` all exclude <13.0.0, while their <13 counterparts must not slip
# through, and `!=12.0.0` is an exclusion rather than a lower bound.
# Each comma-separated clause must be consumed whole (operator, optional space,
# version) so a clause the parser cannot read is reported instead of dropped:
# a dropped clause could be the lower bound that rules a rollback out.
_CLAUSE_RE = re.compile(r"^(===|==|!=|~=|<=|>=|<|>)\s*(\S+)$")
_WILDCARD_SUFFIX = ".*"
# `===` compares version strings literally (PEP 440 arbitrary equality), so the
# only literal that admits the fixed release is the release's own text.
_MIN_VERSION_TEXT = ".".join(str(part) for part in MIN_PILLOW)


def _version_stage(suffix: str) -> int:
    """Order a version suffix against its release: pre 0, final 1, post 2.

    Raises `ValueError` for a suffix that is not valid PEP 440: unknown text
    must not be ordered as a final release (which would let `13.0.0foo` pass
    as `13.0.0`).
    """
    match = _SUFFIX_RE.match(suffix)
    if match is None:
        raise ValueError(f"unrecognised version suffix {suffix!r}")
    # A pre-release of the release stays below it even when it also carries a
    # post segment (`13.0.0rc1.post1`); a post-release's own dev segment stays
    # above it (`13.0.0.post1.dev2`); a bare dev release is a pre-release.
    if match.group("pre") is not None:
        return 0
    if match.group("post") is not None:
        return 2
    if match.group("dev") is not None:
        return 0
    return _FINAL_STAGE


def _parse_version(version: str) -> tuple[int, list[int], int]:
    """Return `(epoch, release_parts, stage)` for a PEP 440 version string."""
    match = _VERSION_RE.match(version)
    if match is None:
        raise ValueError(f"no numeric release in {version!r}")
    epoch = int(match.group(1)) if match.group(1) is not None else 0
    parts = [int(part) for part in match.group(2).split(".")]
    return epoch, parts, _version_stage(version[match.end() :])


def release(version: str) -> tuple[int, int, int, int]:
    """Return `(epoch, major, minor, patch)` for a version string.

    The epoch is the first component rather than being dropped, so a
    post-epoch pin (`1!13.0.0`) never reports the same release as a 0-epoch
    one (`13.0.0`) and callers cannot read epoch handling into a bare tuple
    that hides it.
    """
    epoch, parts, _stage = _parse_version(version)
    padded = (tuple(parts) + (0, 0, 0))[:3]
    return (epoch, padded[0], padded[1], padded[2])


def _release_parts_key(epoch: int, parts: list[int], stage: int = _FINAL_STAGE) -> _VersionKey:
    """Comparable key: trailing zero release components are not significant."""
    trimmed = list(parts)
    while len(trimmed) > 1 and trimmed[-1] == 0:
        trimmed.pop()
    return (epoch, tuple(trimmed), stage)


def _release_key(version: str) -> _VersionKey:
    """Comparable key for a whole version string.

    Unlike `release`, this keeps four-part versions intact so an upper bound
    such as `<13.0.0.1` is not truncated into `13.0.0` and mis-flagged.
    """
    epoch, parts, stage = _parse_version(version)
    return _release_parts_key(epoch, parts, stage)


MIN_KEY: _VersionKey = _release_key(_MIN_VERSION_TEXT)


def _package_block_spans(text: str) -> list[tuple[int, int]]:
    """Return [(start, end), ...] spans of every `[[package]]` block in `text`.

    Used to distinguish requires-dist entries (outside `[[package]]` blocks)
    from `dependencies` entries (inside them): only the former are the
    project's own pillow requirement and must carry a `specifier`.
    """
    return [(match.start(), match.end()) for match in _PACKAGE_BLOCK_RE.finditer(text)]


def _is_inside_span(position: int, spans: list[tuple[int, int]]) -> bool:
    """Whether `position` falls within any of `spans`."""
    return any(start <= position < end for start, end in spans)


def locked_pillows(text: str) -> list[str]:
    """Every locked pillow version in the lock.

    uv can emit more than one `[[package]]` block for a name (a resolved marker
    split), so collect all of them rather than trusting the first.
    """
    versions: list[str] = []
    for block in _PACKAGE_BLOCK_RE.finditer(text):
        body = block.group(1)
        name = _PACKAGE_NAME_RE.search(body)
        if name is None or name.group(1) != "pillow":
            continue
        version = _PACKAGE_VERSION_RE.search(body)
        if version is not None:
            versions.append(version.group(1))
    return versions


def locked_pillow(text: str) -> str | None:
    """The lowest locked pillow version, or None when pillow is missing."""
    versions = locked_pillows(text)
    if not versions:
        return None
    return min(versions, key=_safe_release_key)


def _safe_release_key(version: str) -> _VersionKey:
    """`_release_key` that sorts an unreadable version below every real one.

    `check` reports an unreadable locked version on its own, but `locked_pillow`
    is also called directly; it must not crash on a hand-edited lock.
    """
    try:
        return _release_key(version)
    except ValueError:
        return (0, (), 0)


def _braced_objects(text: str) -> Iterator[str]:
    """Yield every brace-balanced `{...}` object in `text`, nested ones included."""
    stack: list[int] = []
    for index, char in enumerate(text):
        if char == "{":
            stack.append(index)
        elif char == "}" and stack:
            yield text[stack.pop() : index + 1]


def _braced_objects_with_positions(text: str) -> Iterator[tuple[str, int, int]]:
    """Yield `(entry_text, start, end)` for every brace-balanced `{...}` object.

    The start/end positions let callers tell whether an entry sits inside a
    `[[package]]` block (a `dependencies` entry) or at top level (a
    `requires-dist` entry that must carry a `specifier`).
    """
    stack: list[int] = []
    for index, char in enumerate(text):
        if char == "{":
            stack.append(index)
        elif char == "}" and stack:
            start = stack.pop()
            yield text[start : index + 1], start, index + 1



def _top_level_specifier(entry: str) -> str | None:
    """The value of `entry`'s own top-level `specifier` key, if it has one.

    Walks the entry tracking brace depth and string state so a `specifier`
    key nested inside an object (or hiding inside a top-level string value)
    is never mistaken for the entry's own top-level one. Only a `{` or `,`
    at depth 1, outside any string, can introduce the entry's own `specifier`.
    """
    depth = 0
    in_string = False
    escaped = False
    index = 0
    while index < len(entry):
        char = entry[index]
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            index += 1
            continue
        if char == '"':
            in_string = True
            index += 1
            continue
        if char == "{":
            depth += 1
            if depth == 1:
                # Right after the opening brace: `specifier = "..."` may be the
                # entry's first key (a re-serialized lock can reorder keys).
                match = re.match(r'\s*specifier = "([^"]+)"', entry[index + 1 :])
                if match is not None:
                    return match.group(1)
            index += 1
            continue
        if char == "}":
            depth -= 1
            index += 1
            continue
        if depth == 1 and char in "{,":
            match = _SPECIFIER_RE.match(entry[index:])
            if match is not None:
                return match.group(1)
        index += 1
    return None


def _pillow_entry_has_name(entry: str) -> bool:
    """Whether `entry` carries a top-level `name = "pillow"` key, in any position.

    Walks the entry tracking brace depth and string state so a `name = "pillow"`
    nested inside an object value (for example `source = { name = "pillow" }`)
    is never mistaken for the entry's own top-level key. Only a `{` or `,` at
    depth 1, outside any string, can introduce the entry's own `name`.
    """
    depth = 0
    in_string = False
    escaped = False
    index = 0
    while index < len(entry):
        char = entry[index]
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            index += 1
            continue
        if char == '"':
            in_string = True
            index += 1
            continue
        if char == "{":
            depth += 1
            if depth == 1:
                # Right after the opening brace: `name = "pillow"` may be first.
                if re.match(r'\s*name\s*=\s*"pillow"', entry[index + 1 :]):
                    return True
            index += 1
            continue
        if char == "}":
            depth -= 1
            index += 1
            continue
        if depth == 1 and char == ",":
            # After a top-level comma: `name = "pillow"` may follow any key.
            if re.match(r'\s*name\s*=\s*"pillow"', entry[index + 1 :]):
                return True
        index += 1
    return False


def pillow_specifiers(text: str) -> list[str]:
    """Every pillow requires-dist specifier in the lock (one per marker branch).

    Only entries outside `[[package]]` blocks count: a
    `{ name = "pillow", ... }` object inside a `[[package]]` block's
    `dependencies` array is another package's dependency on pillow, not the
    project's own requires-dist entry for pillow, and must not be checked as if
    it were (nor stand in for a missing top-level `specifier`).
    """
    specifiers: list[str] = []
    package_spans = _package_block_spans(text)
    for entry, start, _end in _braced_objects_with_positions(text):
        if not _pillow_entry_has_name(entry):
            continue
        if _is_inside_span(start, package_spans):
            continue
        specifier = _top_level_specifier(entry)
        if specifier is not None:
            specifiers.append(specifier)
    return specifiers


def _clause_version(version: str) -> tuple[int, list[int], int] | None:
    """Epoch, raw numeric release components and stage of a clause version, or None."""
    try:
        return _parse_version(version)
    except ValueError:
        return None


def _bump_last(parts: list[int]) -> tuple[int, ...]:
    """Exclusive upper bound of a prefix pin: `12.*` stops at 13, `12.3.*` at 12.4."""
    return tuple(parts[:-1] + [parts[-1] + 1])


def _tighten_lower(
    current: tuple[_VersionKey, bool] | None, key: _VersionKey, exclusive: bool
) -> tuple[_VersionKey, bool]:
    """Keep the strongest lower bound; a `(key, exclusive)` pair with the flag set."""
    if current is None or key > current[0] or (key == current[0] and exclusive and not current[1]):
        return (key, exclusive)
    return current


def _tighten_upper(
    current: tuple[_VersionKey, bool] | None, key: _VersionKey, exclusive: bool
) -> tuple[_VersionKey, bool]:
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
    # Comparators conjunct, so the specifier excludes <13.0.0 whenever the
    # strongest lower comparator does: a lax clause beside a strict one
    # (`>=11,>=13`) is redundant and still excludes every vulnerable release,
    # while a strict clause beside a lax one (`>=13,>=11` is the same range)
    # does too. Track the tightened bound rather than every clause.
    lower: tuple[_VersionKey, bool] | None = None
    upper: tuple[_VersionKey, bool] | None = None
    excluded: list[_VersionKey] = []
    for clause in specifier.split(","):
        clause = clause.strip()
        if not clause:
            continue
        match = _CLAUSE_RE.match(clause)
        if match is None:
            # Fail closed: a clause the parser cannot read could be the lower
            # bound that rules a vulnerable release out, so it must not be
            # treated as absent.
            errors.append(f"pillow specifier {specifier!r} has an unrecognised clause {clause!r}")
            continue
        operator, version = match.groups()
        wildcard = operator in ("==", "!=") and version.endswith(_WILDCARD_SUFFIX)
        if version.endswith(_WILDCARD_SUFFIX) and not wildcard and operator != "===":
            # PEP 440 allows a `.*` suffix only on `==` / `!=` (for `===` the
            # suffix is part of the literal string). Silently dropping it would
            # read `>=13.*` as `>=13`, accepting a clause no resolver produces.
            errors.append(
                f"pillow specifier {specifier!r} has an unsupported wildcard clause {clause!r}"
            )
            continue
        raw = version[: -len(_WILDCARD_SUFFIX)] if wildcard else version
        parsed = _clause_version(raw)
        if operator == "!=":
            # An exclusion never raises the floor, but excluding the one release
            # an exact pin admits empties the specifier. A wildcard exclusion
            # (`!=13.*`) still excludes every version in that prefix, so it must
            # be recorded just like a pinned exclusion.
            if parsed is not None:
                excluded.append(_release_parts_key(*parsed))
            continue
        if operator == "===":
            # PEP 440 arbitrary equality compares the raw version string, so
            # `===13.0.0-post999` is a literal that never matches the canonical
            # `13.0.0` release a resolver would pin, even when its parsed
            # release sorts at or above the floor. Only the fixed release's own
            # text satisfies the floor; any other literal admits a different
            # version (or none) and must fail closed instead of reaching the
            # range check.
            if version.lower() != _MIN_VERSION_TEXT:
                errors.append(f"pillow specifier {specifier!r} does not admit 13.0.0")
                continue
            key = MIN_KEY
            lower = _tighten_lower(lower, key, False)
            upper = _tighten_upper(upper, key, False)
            continue
        if parsed is None:
            # A version the parser cannot read could hide a bound of its own.
            errors.append(f"pillow specifier {specifier!r} has an unreadable clause {clause!r}")
            continue
        epoch, parts, stage = parsed
        key = _release_parts_key(epoch, parts, stage)
        if operator in (">=", ">", "~="):
            lower = _tighten_lower(lower, key, operator == ">")
            if operator == "~=" and len(parts) > 1:
                upper = _tighten_upper(
                    upper, (epoch, _bump_last(parts[:-1]), _FINAL_STAGE), True
                )
        elif operator in ("==", "==="):
            lower = _tighten_lower(lower, key, False)
            if wildcard:
                upper = _tighten_upper(
                    upper, (epoch, _bump_last(parts), _FINAL_STAGE), True
                )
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
    if lower is None or lower[0] < MIN_KEY:
        errors.append(f"pillow specifier {specifier!r} does not exclude <13.0.0")
    return errors


def check(text: str) -> list[str]:
    """Return the reasons `text` fails the pillow guard (empty means it passes)."""
    errors: list[str] = []
    versions = locked_pillows(text)
    if not versions:
        return ["pillow missing from vision uv.lock"]
    # Every pillow block must be pinned at >=13.0.0: uv can emit more than one
    # block for a name, so a downgraded second block must not hide behind a
    # compliant first one.
    for pillow in versions:
        try:
            locked_key = _release_key(pillow)
        except ValueError:
            # An unreadable version cannot prove the security floor is met.
            errors.append(f"pillow locked at {pillow!r}, expected >=13.0.0")
            continue
        if locked_key < MIN_KEY:
            errors.append(f"pillow locked at {pillow!r}, expected >=13.0.0")
    specifiers = pillow_specifiers(text)
    if not specifiers:
        return errors + ["pillow requires-dist specifier missing from vision uv.lock"]
    # Fail closed when a pillow requires-dist entry omits its specifier: uv can
    # split one requirement across marker branches, and a branch that names
    # pillow but carries no `specifier` admits every version, including
    # vulnerable releases below 13.0.0. Only entries outside `[[package]]`
    # blocks count — those inside are `dependencies` of other packages, not
    # the project's own requires-dist entry for pillow.
    package_spans = _package_block_spans(text)
    for entry, start, _end in _braced_objects_with_positions(text):
        if not _pillow_entry_has_name(entry):
            continue
        if _top_level_specifier(entry) is None and not _is_inside_span(
            start, package_spans
        ):
            errors.append(
                "pillow requires-dist entry lacks a specifier in vision uv.lock"
            )
            break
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

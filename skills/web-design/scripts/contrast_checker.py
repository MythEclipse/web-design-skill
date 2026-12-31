#!/usr/bin/env python3
"""WCAG 2.2 Color Contrast Checker.

Checks foreground/background color pairs against WCAG 2.2 contrast ratio
thresholds for normal text, large text, and UI components. Supports hex,
rgb(), hsl(), oklch(), named CSS colors, and --batch resolution of
CSS custom properties across :root/@theme and .dark blocks.

Usage:
    python3 contrast_checker.py "#16150f" "#f7f6f3"
    python3 contrast_checker.py "oklch(0.2 0.02 250)" "oklch(0.97 0.005 250)"
    python3 contrast_checker.py "hsl(0 0% 10%)" "hsl(0 0% 98%)"
    python3 contrast_checker.py --suggest "#336699"
    python3 contrast_checker.py --batch styles.css
    python3 contrast_checker.py --demo
"""

import argparse
import colorsys
import json
import math
import re
import sys

# ---------------------------------------------------------------------------
# Named CSS colors (25 common ones)
# ---------------------------------------------------------------------------
NAMED_COLORS = {
    "black": (0, 0, 0),
    "white": (255, 255, 255),
    "red": (255, 0, 0),
    "green": (0, 128, 0),
    "blue": (0, 0, 255),
    "yellow": (255, 255, 0),
    "cyan": (0, 255, 255),
    "magenta": (255, 0, 255),
    "gray": (128, 128, 128),
    "grey": (128, 128, 128),
    "orange": (255, 165, 0),
    "purple": (128, 0, 128),
    "pink": (255, 192, 203),
    "brown": (165, 42, 42),
    "navy": (0, 0, 128),
    "teal": (0, 128, 128),
    "olive": (128, 128, 0),
    "maroon": (128, 0, 0),
    "lime": (0, 255, 0),
    "aqua": (0, 255, 255),
    "silver": (192, 192, 192),
    "gold": (255, 215, 0),
    "coral": (255, 127, 80),
    "salmon": (250, 128, 114),
    "tomato": (255, 99, 71),
    "rebeccapurple": (102, 51, 153),
    "slategray": (112, 128, 144),
    "slategrey": (112, 128, 144),
    "lightgray": (211, 211, 211),
    "lightgrey": (211, 211, 211),
    "darkgray": (169, 169, 169),
    "darkgrey": (169, 169, 169),
    "whitesmoke": (245, 245, 245),
    "indigo": (75, 0, 130),
    "violet": (238, 130, 238),
    "crimson": (220, 20, 60),
    "turquoise": (64, 224, 208),
    "midnightblue": (25, 25, 112),
    "cornflowerblue": (100, 149, 237),
    "forestgreen": (34, 139, 34),
    "steelblue": (70, 130, 180),
}

# WCAG thresholds: (label, required_ratio)
WCAG_THRESHOLDS = [
    ("AA Normal Text", 4.5),
    ("AA Large Text", 3.0),
    ("AA UI Components", 3.0),
    ("AAA Normal Text", 7.0),
    ("AAA Large Text", 4.5),
]


# ---------------------------------------------------------------------------
# Color parsing
# ---------------------------------------------------------------------------
def _linear_to_srgb_byte(v: float) -> int:
    """Convert linear sRGB channel (clamped to 0..1) to 0..255 byte."""
    v = max(0.0, min(1.0, v))
    s = 12.92 * v if v <= 0.0031308 else 1.055 * (v ** (1.0 / 2.4)) - 0.055
    return int(round(max(0.0, min(1.0, s)) * 255))


def _oklch_to_rgb(l_val: float, c_val: float, h_deg: float) -> tuple:
    """Convert OKLCH (L in 0..1, C >= 0, H in degrees) to sRGB (0..255)."""
    h_rad = math.radians(h_deg)
    a = c_val * math.cos(h_rad)
    b = c_val * math.sin(h_rad)

    l_ = l_val + 0.3963377774 * a + 0.2158037573 * b
    m_ = l_val - 0.1055613458 * a - 0.0638541728 * b
    s_ = l_val - 0.0894841775 * a - 1.2914855480 * b

    l3, m3, s3 = l_ * l_ * l_, m_ * m_ * m_, s_ * s_ * s_

    r_lin = +4.0767416621 * l3 - 3.3077115913 * m3 + 0.2309699292 * s3
    g_lin = -1.2684380046 * l3 + 2.6097574011 * m3 - 0.3413193965 * s3
    b_lin = -0.0041960863 * l3 - 0.7034186147 * m3 + 1.7076147010 * s3

    return (_linear_to_srgb_byte(r_lin), _linear_to_srgb_byte(g_lin), _linear_to_srgb_byte(b_lin))


def _parse_hue_deg(token: str) -> float:
    t = token.strip().lower()
    if t.endswith("deg"):
        return float(t[:-3])
    if t.endswith("rad"):
        return math.degrees(float(t[:-3]))
    if t.endswith("turn"):
        return float(t[:-4]) * 360.0
    if t.endswith("grad"):
        return float(t[:-4]) * 0.9
    return float(t)


def _parse_alpha(token: str) -> float:
    t = token.strip().lower()
    if t.endswith("%"):
        return max(0.0, min(1.0, float(t[:-1]) / 100.0))
    return max(0.0, min(1.0, float(t)))


def _parse_rgb_channel(token: str) -> int:
    t = token.strip()
    if t.endswith("%"):
        return int(round(max(0.0, min(100.0, float(t[:-1]))) * 2.55))
    return int(round(float(t)))


def parse_color_rgba(color_str: str) -> tuple:
    """Parse a color string into (R, G, B, A) where RGB are 0..255 and A is 0..1."""
    s = color_str.strip().lower()

    if s == "transparent":
        return (0, 0, 0, 0.0)

    if s in NAMED_COLORS:
        r, g, b = NAMED_COLORS[s]
        return (r, g, b, 1.0)

    # Hex: #RGB, #RGBA, #RRGGBB, #RRGGBBAA
    hex_match = re.match(r"^#([0-9a-f]{3}|[0-9a-f]{4}|[0-9a-f]{6}|[0-9a-f]{8})$", s)
    if hex_match:
        h = hex_match.group(1)
        if len(h) in (3, 4):
            r, g, b = int(h[0] * 2, 16), int(h[1] * 2, 16), int(h[2] * 2, 16)
            a = int(h[3] * 2, 16) / 255.0 if len(h) == 4 else 1.0
        else:
            r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
            a = int(h[6:8], 16) / 255.0 if len(h) == 8 else 1.0
        return (r, g, b, a)

    # rgb(r, g, b[, a]) / rgb(r g b / a) — numeric or % channels
    rgb_match = re.match(r"^rgba?\(\s*([^)]+)\s*\)$", s)
    if rgb_match:
        raw = rgb_match.group(1)
        alpha_tok = None
        if "/" in raw:
            body, alpha_tok = raw.split("/", 1)
        else:
            body = raw
        parts = [p for p in re.split(r"[\s,]+", body.strip()) if p]
        if len(parts) >= 3:
            try:
                r, g, b = (_parse_rgb_channel(parts[i]) for i in range(3))
                a = _parse_alpha(alpha_tok) if alpha_tok is not None else (_parse_alpha(parts[3]) if len(parts) >= 4 else 1.0)
            except ValueError as exc:
                raise ValueError(f"Invalid rgb() color: '{color_str}'") from exc
            if not all(0 <= c <= 255 for c in (r, g, b)):
                raise ValueError(f"RGB values must be 0-255, got rgb({r},{g},{b})")
            return (r, g, b, a)

    # hsl(h, s%, l%[, a]) / hsl(h s% l% / a)
    hsl_match = re.match(r"^hsla?\(\s*([^)]+)\s*\)$", s)
    if hsl_match:
        raw = hsl_match.group(1)
        alpha_tok = None
        if "/" in raw:
            body, alpha_tok = raw.split("/", 1)
        else:
            body = raw
        parts = [p for p in re.split(r"[\s,]+", body.strip()) if p]
        if len(parts) >= 3:
            try:
                h_deg = _parse_hue_deg(parts[0]) % 360.0
                sat = float(parts[1].rstrip("%")) / 100.0
                lig = float(parts[2].rstrip("%")) / 100.0
                a = _parse_alpha(alpha_tok) if alpha_tok is not None else (_parse_alpha(parts[3]) if len(parts) >= 4 else 1.0)
            except ValueError as exc:
                raise ValueError(f"Invalid hsl() color: '{color_str}'") from exc
            r, g, b = colorsys.hls_to_rgb(h_deg / 360.0, max(0.0, min(1.0, lig)), max(0.0, min(1.0, sat)))
            return (int(round(r * 255)), int(round(g * 255)), int(round(b * 255)), a)

    # oklch(L C H [/ a])
    oklch_match = re.match(r"^oklch\(\s*([^)]+)\s*\)$", s)
    if oklch_match:
        raw = oklch_match.group(1)
        alpha_tok = None
        if "/" in raw:
            body, alpha_tok = raw.split("/", 1)
        else:
            body = raw
        parts = [p for p in re.split(r"\s+", body.strip()) if p]
        if len(parts) >= 3:
            try:
                l_tok = parts[0]
                l_val = float(l_tok[:-1]) / 100.0 if l_tok.endswith("%") else float(l_tok)
                c_val = float(parts[1])
                h_deg = _parse_hue_deg(parts[2])
                a = _parse_alpha(alpha_tok) if alpha_tok is not None else 1.0
            except ValueError as exc:
                raise ValueError(f"Invalid oklch() color: '{color_str}'") from exc
            r, g, b = _oklch_to_rgb(l_val, c_val, h_deg)
            return (r, g, b, a)

    raise ValueError(
        f"Invalid color format: '{color_str}'. "
        "Use #RRGGBB, #RRGGBBAA, #RGB, rgb(), rgba(), hsl(), oklch(), or a named color."
    )


def composite_over(fg_rgba: tuple, bg_rgb: tuple) -> tuple:
    """Alpha-composite foreground RGBA over an opaque background RGB."""
    fr, fg, fb, fa = fg_rgba
    if fa >= 1.0:
        return (fr, fg, fb)
    br, bg, bb = bg_rgb[:3]
    return (
        int(round(fa * fr + (1.0 - fa) * br)),
        int(round(fa * fg + (1.0 - fa) * bg)),
        int(round(fa * fb + (1.0 - fa) * bb)),
    )


def parse_color(color_str: str) -> tuple:
    """Parse a color string into an opaque (R, G, B) tuple."""
    return parse_color_rgba(color_str)[:3]


def color_to_hex(rgb: tuple) -> str:
    """Convert an (R, G, B) tuple to #RRGGBB."""
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


# ---------------------------------------------------------------------------
# WCAG luminance and contrast
# ---------------------------------------------------------------------------
def relative_luminance(rgb: tuple) -> float:
    """Calculate relative luminance per WCAG 2.2 (sRGB).

    https://www.w3.org/TR/WCAG22/#dfn-relative-luminance
    """
    channels = []
    for c in rgb:
        s = c / 255.0
        channels.append(s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(rgb1: tuple, rgb2: tuple) -> float:
    """Return the WCAG contrast ratio between two colors (>= 1.0)."""
    l1 = relative_luminance(rgb1)
    l2 = relative_luminance(rgb2)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def evaluate_contrast(ratio: float) -> list:
    """Return pass/fail results for each WCAG threshold."""
    results = []
    for label, threshold in WCAG_THRESHOLDS:
        results.append({
            "level": label,
            "required": threshold,
            "ratio": round(ratio, 2),
            "pass": ratio >= threshold,
        })
    return results


# ---------------------------------------------------------------------------
# Suggest accessible backgrounds
# ---------------------------------------------------------------------------
def suggest_backgrounds(fg_rgb: tuple, target_ratio: float = 4.5, count: int = 8) -> list:
    """Given a foreground color, suggest background colors passing AA normal text.

    Strategy: walk luminance in both directions (lighter / darker) from the
    foreground and collect the first colors that meet the target ratio.
    """
    suggestions = []

    # Try a spread of grays and tinted variants
    candidates = []
    for v in range(0, 256, 1):
        candidates.append((v, v, v))  # grays

    # Also try tinted versions toward the complement
    fr, fg, fb = fg_rgb
    for v in range(0, 256, 2):
        candidates.append((v, min(255, v + 20), min(255, v + 40)))
        candidates.append((min(255, v + 40), v, min(255, v + 20)))
        candidates.append((min(255, v + 20), min(255, v + 40), v))

    seen = set()
    scored = []
    for c in candidates:
        cr = contrast_ratio(fg_rgb, c)
        if cr >= target_ratio and c not in seen:
            seen.add(c)
            scored.append((cr, c))

    # Sort by ratio closest to target (prefer minimal-change backgrounds)
    scored.sort(key=lambda x: x[0])
    for cr, c in scored[:count]:
        suggestions.append({"hex": color_to_hex(c), "rgb": list(c), "ratio": round(cr, 2)})
    return suggestions


# ---------------------------------------------------------------------------
# Batch CSS parsing (with custom property & .dark theme resolution)
# ---------------------------------------------------------------------------
_COLOR_RE = re.compile(
    r"(#[0-9a-fA-F]{3,6}"
    r"|rgba?\([^)]+\)"
    r"|hsla?\([^)]+\)"
    r"|oklch\([^)]+\)"
    r"|var\(\s*--[\w-]+(?:\s*,\s*[^)]+)?\))"
)
_VAR_DECL_RE = re.compile(r"(--[\w-]+)\s*:\s*([^;]+)(?:;|$)")
_VAR_USE_RE = re.compile(r"^var\(\s*(--[\w-]+)(?:\s*,\s*(.+))?\)$", re.IGNORECASE)


def _strip_css_comments(css_text: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css_text, flags=re.DOTALL)


def _iter_css_blocks(css_text: str):
    """Yield (at_context, selector, body) for leaf CSS rule blocks, handling @media nesting.

    Quote-aware: { and } inside single/double-quoted CSS strings do not open or
    close blocks, so e.g. `content: "{"` no longer splits a real rule into a
    bogus selector and drops its declarations.
    """
    n = len(css_text)
    i = 0
    stack = []
    buf = []
    quote = None
    while i < n:
        ch = css_text[i]
        if quote:
            buf.append(ch)
            if ch == "\\" and i + 1 < n:
                buf.append(css_text[i + 1])
                i += 2
                continue
            if ch == quote:
                quote = None
        else:
            if ch in ('"', "'"):
                quote = ch
                buf.append(ch)
            elif ch == "{":
                header = " ".join("".join(buf).strip().split())
                buf = []
                stack.append((header, []))
            elif ch == "}":
                if stack:
                    header, body_parts = stack.pop()
                    body = "".join(body_parts) + "".join(buf)
                    buf = []
                    if header and not header.lower().startswith("@media") and not header.lower().startswith("@supports") and not header.lower().startswith("@layer"):
                        at_ctx = " ".join(h for h, _ in stack).lower()
                        yield at_ctx, header, body
                    else:
                        # keep container empty
                        pass
            elif stack and ch == ";" and not any(c in "".join(buf) for c in "{}"):
                buf.append(ch)
                stack[-1][1].append("".join(buf))
                buf = []
            else:
                buf.append(ch)
        i += 1


_DARK_SEL_RE = re.compile(r"(?:^|[ .>+~:])\.dark(?![\w-])")


def _is_dark_selector(sel: str) -> bool:
    """True only for exact dark-theme tokens: `.dark` class, `[data-theme="dark"]`, `[data-theme='dark']`.

    `[data-theme="light"]`, `[data-theme="system"]` and similar are deliberately
    not dark contexts.
    """
    return (
        '[data-theme="dark"]' in sel
        or "[data-theme='dark']" in sel
        or _DARK_SEL_RE.search(sel) is not None
    )


def _extract_var_maps(css_text: str) -> tuple:
    """Return (light_vars, dark_vars) from :root/html/@theme, .dark, and @media dark blocks."""
    light_vars = {}
    dark_vars = {}
    cleaned = _strip_css_comments(css_text)
    for at_ctx, header, body in _iter_css_blocks(cleaned):
        sel = header.lower()
        is_dark_ctx = "prefers-color-scheme: dark" in at_ctx or "prefers-color-scheme:dark" in at_ctx
        if is_dark_ctx or _is_dark_selector(sel):
            for k, v in _VAR_DECL_RE.findall(body):
                dark_vars[k] = v.strip()
        elif sel in (":root", "html") or sel.startswith("@theme"):
            for k, v in _VAR_DECL_RE.findall(body):
                light_vars[k] = v.strip()
    return light_vars, dark_vars


def _resolve_color_value(val: str, var_map: dict, depth: int = 0) -> tuple:
    """Resolve var(--name[, fallback]) recursively. Returns (resolved_str, used_vars)."""
    val = val.strip()
    if depth > 6:
        return val, set()
    vm = _VAR_USE_RE.match(val)
    if not vm:
        return val, set()
    name = vm.group(1)
    fallback = vm.group(2).strip() if vm.group(2) else None
    used = {name}
    if name in var_map:
        resolved, sub = _resolve_color_value(var_map[name], var_map, depth + 1)
        return resolved, used | sub
    if fallback:
        resolved, sub = _resolve_color_value(fallback, var_map, depth + 1)
        return resolved, used | sub
    return val, used


def _extract_token(raw_val: str) -> str:
    c = _COLOR_RE.search(raw_val)
    if c:
        return c.group(1).strip()
    if raw_val.strip().lower() in NAMED_COLORS:
        return raw_val.strip().lower()
    return ""


def extract_css_pairs(css_text: str) -> list:
    """Extract color / background-color pairs from CSS declarations.

    Strips comments and resolves CSS custom properties from :root/html/@theme
    (light) and .dark / [data-theme="dark"] / @media (prefers-color-scheme: dark)
    (dark), emitting separate (light) and (dark) entries when a rule references
    an overridden variable.
    """
    cleaned = _strip_css_comments(css_text)
    light_vars, dark_vars = _extract_var_maps(cleaned)
    merged_dark = {**light_vars, **dark_vars}
    pairs = []

    for at_ctx, selector, body in _iter_css_blocks(cleaned):
        if selector.lower().startswith("@theme"):
            continue
        fg_match = re.search(r"(?<![-])color\s*:\s*([^;]+)(?:;|$)", body, re.IGNORECASE)
        bg_match = re.search(r"background(?:-color)?\s*:\s*([^;]+)(?:;|$)", body, re.IGNORECASE)
        if not (fg_match and bg_match):
            continue

        fg_tok = _extract_token(fg_match.group(1))
        bg_tok = _extract_token(bg_match.group(1))
        if not (fg_tok and bg_tok):
            continue

        fg_l, fg_used = _resolve_color_value(fg_tok, light_vars)
        bg_l, bg_used = _resolve_color_value(bg_tok, light_vars)
        used = fg_used | bg_used
        is_dark_sel = (
            "prefers-color-scheme: dark" in at_ctx
            or "prefers-color-scheme:dark" in at_ctx
            or _is_dark_selector(selector.lower())
        )

        if is_dark_sel:
            # Rule applies only under a dark theme: emit the dark-resolved pair,
            # never the light values masquerading as dark.
            fg_d, _ = _resolve_color_value(fg_tok, merged_dark)
            bg_d, _ = _resolve_color_value(bg_tok, merged_dark)
            pairs.append({"selector": selector, "foreground": fg_d, "background": bg_d})
        elif used & dark_vars.keys():
            # Same rule applies in both themes: light pair, then dark pair.
            fg_d, _ = _resolve_color_value(fg_tok, merged_dark)
            bg_d, _ = _resolve_color_value(bg_tok, merged_dark)
            pairs.append({"selector": f"{selector} (light)", "foreground": fg_l, "background": bg_l})
            pairs.append({"selector": f"{selector} (dark)", "foreground": fg_d, "background": bg_d})
        else:
            pairs.append({"selector": selector, "foreground": fg_l, "background": bg_l})

    return pairs


# ---------------------------------------------------------------------------
# Output formatting
# ---------------------------------------------------------------------------
def format_result_human(fg_str: str, bg_str: str, ratio: float, results: list) -> str:
    """Format a contrast check result for the terminal."""
    lines = [
        f"Foreground : {fg_str}",
        f"Background : {bg_str}",
        f"Contrast   : {ratio:.2f}:1",
        "",
    ]
    for r in results:
        status = "PASS" if r["pass"] else "FAIL"
        lines.append(f"  [{status}] {r['level']:20s}  (requires {r['required']}:1)")
    return "\n".join(lines)


def format_suggestions_human(fg_str: str, suggestions: list) -> str:
    """Format suggested backgrounds for the terminal."""
    lines = [f"Foreground: {fg_str}", "Suggested accessible backgrounds (AA Normal Text):"]
    if not suggestions:
        lines.append("  No suggestions found.")
    for s in suggestions:
        lines.append(f"  {s['hex']}  ratio={s['ratio']}:1")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Demo
# ---------------------------------------------------------------------------
DEMO_PAIRS = [
    ("#16150f", "#f7f6f3"),
    ("oklch(0.2 0.02 250)", "oklch(0.97 0.005 250)"),
    ("hsl(0 0% 10%)", "hsl(0 0% 98%)"),
    ("#ff6600", "#ffffff"),
    ("navy", "white"),
]


def run_demo(as_json: bool) -> None:
    """Run demo checks and print results."""
    all_results = []
    for fg_str, bg_str in DEMO_PAIRS:
        fg_rgb = parse_color(fg_str)
        bg_rgb = parse_color(bg_str)
        ratio = contrast_ratio(fg_rgb, bg_rgb)
        results = evaluate_contrast(ratio)
        entry = {
            "foreground": fg_str,
            "background": bg_str,
            "foreground_hex": color_to_hex(fg_rgb),
            "background_hex": color_to_hex(bg_rgb),
            "ratio": round(ratio, 2),
            "results": results,
        }
        all_results.append(entry)

    if as_json:
        print(json.dumps({"demo": True, "checks": all_results}, indent=2))
    else:
        print("=" * 60)
        print("WCAG 2.2 Contrast Checker - Demo")
        print("=" * 60)
        for entry in all_results:
            print()
            print(
                format_result_human(
                    entry["foreground"], entry["background"],
                    entry["ratio"], entry["results"],
                )
            )
        print()
        print("-" * 60)
        print("Suggestion demo for foreground #336699:")
        suggestions = suggest_backgrounds(parse_color("#336699"))
        print(format_suggestions_human("#336699", suggestions))


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="WCAG 2.2 Color Contrast Checker. "
        "Checks foreground/background pairs against AA and AAA thresholds.",
        epilog="Examples:\n"
        "  %(prog)s '#ffffff' '#000000'\n"
        "  %(prog)s --suggest '#336699'\n"
        "  %(prog)s --batch styles.css\n"
        "  %(prog)s --demo\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "foreground",
        nargs="?",
        help="Foreground (text) color: #RRGGBB, #RGB, rgb(r,g,b), or named color",
    )
    parser.add_argument(
        "background",
        nargs="?",
        help="Background color: #RRGGBB, #RGB, rgb(r,g,b), or named color",
    )
    parser.add_argument(
        "--suggest",
        metavar="COLOR",
        help="Suggest accessible background colors for the given foreground color",
    )
    parser.add_argument(
        "--batch",
        metavar="CSS_FILE",
        help="Extract color pairs from a CSS file and check each",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="json_output",
        help="Output results as JSON",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Show example output with sample color pairs",
    )
    parser.add_argument(
        "--sample",
        action="store_true",
        help="Run with embedded sample color pairs (alias for --demo)",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    # --demo / --sample mode
    if args.demo or args.sample:
        run_demo(args.json_output)
        return 0

    # --suggest mode
    if args.suggest:
        try:
            fg_rgb = parse_color(args.suggest)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1

        suggestions = suggest_backgrounds(fg_rgb)
        if args.json_output:
            print(json.dumps({
                "foreground": args.suggest,
                "foreground_hex": color_to_hex(fg_rgb),
                "suggestions": suggestions,
            }, indent=2))
        else:
            print(format_suggestions_human(args.suggest, suggestions))
        return 0

    # --batch mode
    if args.batch:
        try:
            with open(args.batch, "r", encoding="utf-8") as fh:
                css_text = fh.read()
        except FileNotFoundError:
            print(f"Error: file not found: {args.batch}", file=sys.stderr)
            return 1
        except OSError as exc:
            print(f"Error reading file: {exc}", file=sys.stderr)
            return 1

        pairs = extract_css_pairs(css_text)
        if not pairs:
            msg = "No color/background-color pairs found in the CSS file."
            if args.json_output:
                print(json.dumps({"batch": args.batch, "pairs": [], "message": msg}, indent=2))
            else:
                print(msg)
            return 0

        all_results = []
        has_failure = False
        for pair in pairs:
            try:
                fg_rgba = parse_color_rgba(pair["foreground"])
                bg_rgba = parse_color_rgba(pair["background"])
                bg_rgb = bg_rgba[:3]
                fg_rgb = composite_over(fg_rgba, bg_rgb)
            except ValueError as exc:
                entry = {
                    "selector": pair["selector"],
                    "foreground": pair["foreground"],
                    "background": pair["background"],
                    "error": str(exc),
                }
                all_results.append(entry)
                continue

            ratio = contrast_ratio(fg_rgb, bg_rgb)
            results = evaluate_contrast(ratio)
            if not results[0]["pass"]:  # AA Normal Text
                has_failure = True
            entry = {
                "selector": pair["selector"],
                "foreground": pair["foreground"],
                "background": pair["background"],
                "foreground_hex": color_to_hex(fg_rgb),
                "background_hex": color_to_hex(bg_rgb),
                "ratio": round(ratio, 2),
                "results": results,
            }
            if bg_rgba[3] < 1.0:
                entry["warning"] = "Background has alpha < 1.0; true contrast depends on the surface behind it."
            all_results.append(entry)

        if args.json_output:
            print(json.dumps({"batch": args.batch, "pairs": all_results}, indent=2))
        else:
            print(f"Batch check: {args.batch}")
            print("=" * 60)
            for entry in all_results:
                print(f"\nSelector: {entry['selector']}")
                if "error" in entry:
                    print(f"  Error: {entry['error']}")
                else:
                    print(
                        format_result_human(
                            entry["foreground"], entry["background"],
                            entry["ratio"], entry["results"],
                        )
                    )
            print()
            summary_pass = sum(1 for e in all_results if "ratio" in e and e["results"][0]["pass"])
            summary_total = sum(1 for e in all_results if "ratio" in e)
            print(f"Summary: {summary_pass}/{summary_total} pairs pass AA Normal Text")

        return 1 if has_failure else 0

    # Default: check a single pair
    if not args.foreground or not args.background:
        parser.error(
            "Provide foreground and background colors, or use --suggest, --batch, or --demo."
        )

    try:
        fg_rgba = parse_color_rgba(args.foreground)
    except ValueError as exc:
        print(f"Error (foreground): {exc}", file=sys.stderr)
        return 1

    try:
        bg_rgba = parse_color_rgba(args.background)
    except ValueError as exc:
        print(f"Error (background): {exc}", file=sys.stderr)
        return 1

    bg_rgb = bg_rgba[:3]
    fg_rgb = composite_over(fg_rgba, bg_rgb)
    ratio = contrast_ratio(fg_rgb, bg_rgb)
    results = evaluate_contrast(ratio)
    warning = (
        "Background has alpha < 1.0; true contrast depends on the surface behind it."
        if bg_rgba[3] < 1.0
        else None
    )

    if args.json_output:
        payload = {
            "foreground": args.foreground,
            "background": args.background,
            "foreground_hex": color_to_hex(fg_rgb),
            "background_hex": color_to_hex(bg_rgb),
            "ratio": round(ratio, 2),
            "results": results,
        }
        if warning:
            payload["warning"] = warning
        print(json.dumps(payload, indent=2))
    else:
        print(format_result_human(args.foreground, args.background, ratio, results))
        if warning:
            print(f"\nWarning: {warning}", file=sys.stderr)

    return 0 if results[0]["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())

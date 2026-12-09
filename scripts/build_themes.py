#!/usr/bin/env python3
"""Build themes/christmas.yaml from the palettes and drawings below.

The animated scenery (Santa's sleigh, the decorated tree with its twinkling lights, falling snow,
snowy ground) is drawn here as SVG and embedded in `ha-panel-background` as data URIs — the
background Home Assistant (2026.12+) paints behind every page: dashboards, Settings, side panels — so the theme
stays a single YAML file that the Marketplace installs without any `/local/` asset. The animations
use SMIL, which browsers run inside SVG background images.

    python scripts/build_themes.py          # write themes/christmas.yaml
    python scripts/build_themes.py --check  # fail if themes/christmas.yaml is not up to date
"""

from __future__ import annotations

import random
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "themes" / "christmas.yaml"

# ---------------------------------------------------------------------------------------------
# Status palettes of the ha-* cards (same as ha-neutral / ha-liquid-glass): >= 4.5:1 as text on
# the cards and inner tiles of every theme below, checked by the Validate workflow.
# ---------------------------------------------------------------------------------------------
STATUS = {
    "light": {
        "green": "#1a7a3d", "amber": "#945f09", "orange": "#a95204", "yellow": "#826705",
        "blue": "#2360e8", "light-blue": "#176db5", "cyan": "#077489", "teal": "#05786a",
        "purple": "#7c4dcc", "deep-purple": "#6741b8", "red": "#c53030", "grey": "#666b73",
    },
    "dark": {
        "green": "#5fd08a", "amber": "#f2b84b", "orange": "#ffa05a", "yellow": "#e8cf5a",
        "blue": "#86baff", "light-blue": "#8bd0ff", "cyan": "#5cc8e0", "teal": "#4fd1bd",
        "purple": "#d0bfff", "deep-purple": "#bdabff", "red": "#ff9c98", "grey": "#b2b8be",
    },
}
SEMANTIC = {"success": "green", "warning": "amber", "error": "red", "info": "blue"}

# Christmas red accent, readable as text on the cards (>= 4.5:1).
ACCENT = {"light": "#c8102e", "dark": "#ffa0ad"}

# The app header and the side panel stay as in ha-neutral: the theme does not restyle headers
# (ha-dashboard-header banners keep their own look).
HEADER = {
    "light": {"bg": "#f7f8f9", "text": "#1c1e21", "border": "#e1e4e8", "icon": "#6b7078"},
    "dark": {"bg": "#1a1d20", "text": "#e8eaed", "border": "#2c3035", "icon": "#9aa0a6"},
}

# ---------------------------------------------------------------------------------------------
# Themes: surfaces and scenery per mode.
# ---------------------------------------------------------------------------------------------
THEMES = {
    "Christmas Starry Night": {
        "light": {
            "page": ["#e4ecf8", "#c9d6ee", "#b4c4e3"],
            "card": "#ffffff", "card_border": "#dbe3f0", "tile": "#eef2f9",
            "dialog": "#ffffff", "text": "#17203a", "secondary": "#556079",
            "shadow": "0 4px 16px rgba(30, 50, 100, 0.10)",
            "sky": {"stars": False, "moon": "#ffffff", "moon_opacity": 0.6, "snow": "#ffffff",
                    "snow_opacity": 0.9, "sleigh": "color"},
            "tree": {"needles": "#1f7a3e", "shade": "#17602f", "trunk": "#6b3f1f",
                     "garland": "#e9b949", "lights": ["#ffc61a", "#e8344a", "#2b8ae6"],
                     "balls": ["#c8102e", "#e0a526"], "star": "#f2b51d", "snow": False,
                     "gifts": False},
            "ground": {"back": "#f1f5fc", "front": "#ffffff", "fence": False},
        },
        "dark": {
            "page": ["#0a1230", "#15214a", "#1d2b5c"],
            "card": "rgba(22, 32, 66, 0.9)", "card_border": "rgba(255, 255, 255, 0.10)",
            "tile": "#242d4e", "dialog": "rgba(18, 26, 54, 0.96)",
            "text": "#eef2ff", "secondary": "#b6c0dc",
            "shadow": "0 8px 24px rgba(0, 0, 0, 0.35)", "blur": "blur(10px)",
            "sky": {"stars": True, "moon": "#fdf3c6", "moon_opacity": 1, "snow": "#ffffff",
                    "snow_opacity": 0.6, "sleigh": "color"},
            "tree": {"needles": "#1f7a3e", "shade": "#17602f", "trunk": "#6b3f1f",
                     "garland": "#f6d36b", "lights": ["#ffd34d", "#ff5a5a", "#7dd3fc"],
                     "balls": ["#d62839", "#e9b949"], "star": "#ffd34d", "snow": False,
                     "gifts": False},
            "ground": {"back": "#aebbd8", "front": "#d4dcee", "fence": False},
        },
    },
    "Christmas Chalet": {
        "light": {
            "page": ["#f8f2e8", "#f3eadc", "#ede1cf"],
            "card": "#ffffff", "card_border": "#eadfce", "tile": "#f8f2ea",
            "dialog": "#ffffff", "text": "#3a2618", "secondary": "#6e5a47",
            "shadow": "0 2px 10px rgba(80, 50, 20, 0.10)",
            "sky": {"stars": False, "moon": None, "snow": "#ffffff", "snow_opacity": 0.95,
                    "sleigh": "color", "snow_stroke": "#d9cbb6"},
            "tree": {"needles": "#2b6b3f", "shade": "#225733", "trunk": "#6b3f1f",
                     "garland": "#e0a526", "lights": ["#ffcc33", "#fff4c2", "#ffcc33"],
                     "balls": ["#c8102e", "#e0a526", "#f4f4f4"], "star": "#e0a526",
                     "snow": True, "gifts": True},
            "ground": {"back": "#fbf7f1", "front": "#ffffff", "fence": True,
                       "wood": "#8a5a33", "bulbs": ["#c8102e", "#e0a526", "#2f8f5b"],
                       "chalet": {"roof": "#8a3b22", "wall": "#a0673d", "window": "#ffd970"}},
        },
        "dark": {
            "page": ["#221912", "#1d1510", "#160f0b"],
            "card": "#2b211a", "card_border": "#4a3a2e", "tile": "#352a21",
            "dialog": "#2b211a", "text": "#f3e9dc", "secondary": "#cdbcab",
            "shadow": "0 2px 12px rgba(0, 0, 0, 0.40)",
            "sky": {"stars": True, "moon": "#fff1c9", "moon_opacity": 0.9, "snow": "#ffffff",
                    "snow_opacity": 0.55, "sleigh": "color"},
            "tree": {"needles": "#2b6b3f", "shade": "#225733", "trunk": "#6b3f1f",
                     "garland": "#e0a526", "lights": ["#ffcc33", "#fff4c2", "#ffcc33"],
                     "balls": ["#c8102e", "#e0a526", "#f4f4f4"], "star": "#ffd34d",
                     "snow": True, "gifts": True},
            "ground": {"back": "#8f877c", "front": "#c9c2b7", "fence": True,
                       "wood": "#5a3a22", "bulbs": ["#ff4d5e", "#ffcc33", "#4fd18a"],
                       "chalet": {"roof": "#5e2a18", "wall": "#6e4528", "window": "#ffcf5c"}},
        },
    },
    "Christmas Frosted Glass": {
        "light": {
            "page": ["#e6ecf6", "#cfd9ea", "#bccae2"],
            "card": "rgba(255, 255, 255, 0.74)", "card_border": "rgba(255, 255, 255, 0.70)",
            "tile": "#eef3fa", "dialog": "rgba(246, 248, 252, 0.94)",
            "text": "#16203a", "secondary": "#465370",
            "shadow": "0 8px 28px rgba(40, 60, 110, 0.16)", "blur": "blur(20px) saturate(160%)",
            "sky": {"stars": False, "moon": "#ffffff", "moon_opacity": 0.55, "snow": "#ffffff",
                    "snow_opacity": 0.85, "sleigh": "#5d6b8c"},
            "tree": {"needles": "#ffffff", "needles_opacity": 0.75, "shade": None,
                     "outline": "#9fb2d4", "trunk": "#8090ad", "garland": "#c9d6ee",
                     "lights": ["#2b8ae6", "#ffffff", "#e8344a"],
                     "balls": ["#d7263d", "#e8eef9"], "star": "#ffffff", "snow": False,
                     "gifts": False},
            "ground": {"back": "#eef2f9", "front": "#ffffff", "fence": False},
        },
        "dark": {
            "page": ["#161d30", "#212b46", "#2a3556"],
            "card": "rgba(36, 46, 74, 0.88)", "card_border": "rgba(255, 255, 255, 0.14)",
            "tile": "#353e58", "dialog": "rgba(28, 36, 58, 0.95)",
            "text": "#eef2fb", "secondary": "#c2cbe0",
            "shadow": "0 8px 30px rgba(0, 0, 0, 0.45)", "blur": "blur(20px) saturate(160%)",
            "sky": {"stars": True, "moon": "#e8eefc", "moon_opacity": 0.45, "snow": "#ffffff",
                    "snow_opacity": 0.5, "sleigh": "#4a5678"},
            "tree": {"needles": "#ffffff", "needles_opacity": 0.35, "shade": None,
                     "outline": "#dfe6f5", "trunk": "#7c8aa8", "garland": "#8e9cc0",
                     "lights": ["#5aa9ff", "#ffffff", "#ff5a6e"],
                     "balls": ["#d7263d", "#c9d3ea"], "star": "#ffffff", "snow": False,
                     "gifts": False},
            "ground": {"back": "#465270", "front": "#5c6a8e", "fence": False},
        },
    },
}


# ---------------------------------------------------------------------------------------------
# Drawings
# ---------------------------------------------------------------------------------------------
def twinkle(delay: float, dur: float = 1.6, animated: bool = True) -> str:
    if not animated:
        return ""
    return (f'<animate attributeName="opacity" values="1;0.2;1" dur="{dur}s" '
            f'begin="{delay}s" repeatCount="indefinite"/>')


SLEIGH_COLORS = {
    "fur": "#8a5a33", "belly": "#c89a6a", "antler": "#d9b98c", "hoof": "#3b2a1c",
    "harness": "#b3122a", "bell": "#f2c14e", "body": "#d62839", "body_dark": "#9e1426",
    "gold": "#f2c14e", "runner": "#e9b949", "coat": "#d62839", "coat_dark": "#a3172b",
    "fur_white": "#ffffff", "skin": "#f5cba7", "cheek": "#f08a8a", "beard": "#ffffff",
    "belt": "#2b1b14", "mitten": "#1f6b3a", "sack": "#8b5e3c", "sack_dark": "#6e4729",
    "gift1": "#2f9e5b", "gift2": "#3b82f6", "ribbon": "#f2c14e", "eye": "#2b1b14",
    "rein": "#f2c14e", "sparkle": "#ffe08a",
}


def _reindeer(c: dict, x: float, y: float, rudolph: bool, animated: bool, phase: float) -> str:
    """A leaping reindeer facing right, about 70 x 60 units, legs galloping when animated."""
    legs_a = (f'<g stroke="{c["fur"]}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" fill="none">'
              '<path d="M45 35L57 44L63 42"/><path d="M40 37L50 47L55 49"/>'
              '<path d="M15 35L4 42L-2 40"/><path d="M19 37L9 47L4 48"/></g>'
              f'<g fill="{c["hoof"]}"><circle cx="63" cy="42" r="1.8"/><circle cx="55" cy="49" r="1.8"/>'
              '<circle cx="-2" cy="40" r="1.8"/><circle cx="4" cy="48" r="1.8"/></g>')
    legs_b = (f'<g stroke="{c["fur"]}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" fill="none">'
              '<path d="M45 35L50 45L57 47"/><path d="M40 37L44 47L50 50"/>'
              '<path d="M15 35L18 45L12 49"/><path d="M19 37L24 46L19 50"/></g>'
              f'<g fill="{c["hoof"]}"><circle cx="57" cy="47" r="1.8"/><circle cx="50" cy="50" r="1.8"/>'
              '<circle cx="12" cy="49" r="1.8"/><circle cx="19" cy="50" r="1.8"/></g>')
    if animated:
        legs = (f'<g>{legs_a}<animate attributeName="opacity" values="1;0" dur="0.7s" begin="{phase}s" calcMode="discrete" repeatCount="indefinite"/></g>'
                f'<g opacity="0">{legs_b}<animate attributeName="opacity" values="0;1" dur="0.7s" begin="{phase}s" calcMode="discrete" repeatCount="indefinite"/></g>')
    else:
        legs = legs_a
    nose = c["harness"] if not rudolph else "#ff2a2a"
    glow = f'<circle cx="70" cy="9" r="6" fill="#ff4d4d" opacity="0.35"/>' if rudolph else ""
    return (
        f'<g transform="translate({x} {y})">{legs}'
        f'<path d="M6 26Q2 22 6 19Q10 22 9 26Z" fill="{c["fur_white"]}"/>'
        f'<ellipse cx="30" cy="29" rx="23" ry="10.5" fill="{c["fur"]}" transform="rotate(-8 30 29)"/>'
        f'<ellipse cx="30" cy="34" rx="15" ry="4" fill="{c["belly"]}" transform="rotate(-8 30 34)"/>'
        f'<path d="M44 27Q48 15 55 6L62 9Q57 19 52 31Z" fill="{c["fur"]}"/>'
        f'<ellipse cx="62" cy="7" rx="8" ry="5" fill="{c["fur"]}" transform="rotate(18 62 7)"/>'
        f'<ellipse cx="68" cy="10" rx="4.2" ry="3.2" fill="{c["belly"]}"/>'
        f'<path d="M57 2Q53 -3 51 1Q54 3 57 4Z" fill="{c["fur"]}"/>'
        f'<circle cx="63" cy="5" r="1.2" fill="{c["eye"]}"/>'
        f'{glow}<circle cx="70.5" cy="9.5" r="2.4" fill="{nose}"/>'
        f'<path d="M59 1C57 -6 53 -10 48 -12M55 -6L51 -10M56 -3L52 -4M62 1C63 -6 67 -10 71 -12M64 -6L68 -9M63 -3L67 -3" '
        f'stroke="{c["antler"]}" stroke-width="1.8" stroke-linecap="round" fill="none"/>'
        f'<path d="M37 19Q35 29 37 39" stroke="{c["harness"]}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
        f'<path d="M48 22Q42 26 37 27" stroke="{c["harness"]}" stroke-width="2.4" fill="none"/>'
        f'<g fill="{c["bell"]}"><circle cx="36.5" cy="25" r="2"/><circle cx="36.2" cy="31" r="2"/><circle cx="36.6" cy="37" r="2"/></g>'
        "</g>"
    )


def sleigh(mode: str, animated: bool = True) -> str:
    """Santa in his sleigh pulled by two reindeer, flying right; about 320 x 110 units."""
    c = dict(SLEIGH_COLORS)
    if mode != "color":  # one-colour silhouette, Rudolph's nose still glows
        c = {k: mode for k in c}
    sparkles = ""
    for i, (sx, sy, r) in enumerate([(-14, 70, 4), (-38, 58, 3), (-60, 76, 3.5), (-84, 62, 2.5), (-104, 72, 2)]):
        star = (f'<path d="M{sx} {sy - r * 2}L{sx + r * 0.5} {sy - r * 0.5}L{sx + r * 2} {sy}L{sx + r * 0.5} {sy + r * 0.5}'
                f'L{sx} {sy + r * 2}L{sx - r * 0.5} {sy + r * 0.5}L{sx - r * 2} {sy}L{sx - r * 0.5} {sy - r * 0.5}Z" '
                f'fill="{c["sparkle"]}" opacity="{1 - i * 0.16:.2f}">')
        sparkles += star + (twinkle(i * 0.25, 1.2, animated) if animated else "") + "</path>"
    reindeer = _reindeer(c, 158, 50, False, animated, 0.35) + _reindeer(c, 232, 38, True, animated, 0)
    return (
        f'<g>{sparkles}</g>'
        f'<path d="M112 50Q170 58 195 70M112 50Q200 50 268 58" stroke="{c["rein"]}" stroke-width="1.3" fill="none"/>'
        + reindeer +
        # gift sack behind Santa
        f'<path d="M22 54Q16 30 34 22Q50 18 56 34Q60 48 54 56Z" fill="{c["sack"]}"/>'
        f'<path d="M34 22Q40 30 38 50" stroke="{c["sack_dark"]}" stroke-width="2" fill="none"/>'
        f'<rect x="28" y="12" width="13" height="12" rx="1.5" fill="{c["gift1"]}" transform="rotate(-12 34 18)"/>'
        f'<rect x="33.5" y="11" width="2.4" height="13" fill="{c["ribbon"]}" transform="rotate(-12 34 18)"/>'
        f'<rect x="42" y="16" width="11" height="10" rx="1.5" fill="{c["gift2"]}" transform="rotate(10 47 21)"/>'
        f'<rect x="46.5" y="15" width="2.2" height="11" fill="{c["ribbon"]}" transform="rotate(10 47 21)"/>'
        # Santa
        f'<path d="M66 64Q62 40 76 34Q92 30 98 44Q102 56 100 64Z" fill="{c["coat"]}"/>'
        f'<path d="M66 60H100V66H66Z" fill="{c["belt"]}"/><rect x="80" y="59.5" width="7" height="7" rx="1" fill="none" stroke="{c["gold"]}" stroke-width="1.6"/>'
        f'<path d="M94 42Q104 44 112 50" stroke="{c["coat"]}" stroke-width="7" stroke-linecap="round" fill="none"/>'
        f'<path d="M106 47L109 49" stroke="{c["fur_white"]}" stroke-width="7" stroke-linecap="round"/>'
        f'<circle cx="113" cy="50.5" r="3.6" fill="{c["mitten"]}"/>'
        f'<circle cx="88" cy="24" r="8" fill="{c["skin"]}"/>'
        f'<circle cx="92.5" cy="26" r="2" fill="{c["cheek"]}" opacity="0.8"/>'
        f'<circle cx="91" cy="22" r="1.1" fill="{c["eye"]}"/>'
        f'<path d="M80 26Q80 44 90 44Q99 42 97 27Q93 31 88 29Q84 31 80 26Z" fill="{c["beard"]}"/>'
        f'<path d="M86 28Q90 25 95 28Q91 31 86 28Z" fill="{c["beard"]}"/>'
        f'<path d="M79 19Q80 6 92 8Q99 10 97 18Z" fill="{c["coat"]}"/>'
        f'<path d="M80 9Q72 6 68 16" stroke="{c["coat"]}" stroke-width="5" stroke-linecap="round" fill="none"/>'
        f'<circle cx="67" cy="18" r="3.6" fill="{c["fur_white"]}"/>'
        f'<rect x="78" y="16.5" width="20" height="4.5" rx="2.2" fill="{c["fur_white"]}"/>'
        # sleigh body and runner
        f'<path d="M14 58Q8 58 9 66L14 88Q16 95 25 95H106Q122 95 128 80Q136 60 146 56Q151 54 148 49Q138 47 128 59Q120 69 108 69H46Q44 58 14 58Z" fill="{c["body"]}"/>'
        f'<path d="M16 84H120Q116 95 106 95H25Q17 95 16 88Z" fill="{c["body_dark"]}"/>'
        f'<path d="M12 59Q44 57 47 69H108Q120 69 128 59Q138 47 148 49" stroke="{c["gold"]}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        f'<path d="M36 76Q44 70 52 76Q60 82 68 76M76 76Q84 70 92 76" stroke="{c["gold"]}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
        f'<path d="M30 95V103M100 95V103" stroke="{c["runner"]}" stroke-width="2.4"/>'
        f'<path d="M4 103H124Q142 103 144 90Q145 82 137 83" stroke="{c["runner"]}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
    )


def sky_svg(s: dict, animated: bool = True) -> str:
    """Sky layer, 1600 x 900: stars, moon, falling snow and Santa's sleigh crossing it."""
    rnd = random.Random(25)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMin slice">']
    if s.get("stars"):
        for k in range(3):
            dots = "".join(
                f'<circle cx="{rnd.randint(0, 1600)}" cy="{rnd.randint(0, 520)}" r="{rnd.choice((1, 1.4, 1.8))}"/>'
                for _ in range(22)
            )
            parts.append(f'<g fill="#ffffff" opacity="0.8">{dots}{twinkle(k * 0.9, 2.8, animated)}</g>')
    if s.get("moon"):
        parts.append(f'<circle cx="1280" cy="170" r="64" fill="{s["moon"]}" opacity="{s["moon_opacity"]}"/>')
        parts.append(f'<circle cx="1280" cy="170" r="96" fill="{s["moon"]}" opacity="{s["moon_opacity"] * 0.07:.2f}"/>')
    # Falling snow: the same field drawn twice, 900 units apart, slid down in a loop.
    field = "".join(
        f'<circle cx="{rnd.randint(0, 1600)}" cy="{y}" r="{rnd.choice((1.5, 2, 2.5, 3))}"/>'
        for y in (rnd.randint(0, 900) for _ in range(70))
    )
    stroke = f' stroke="{s["snow_stroke"]}" stroke-width="0.8"' if s.get("snow_stroke") else ""
    if animated:
        parts.append(
            f'<g fill="{s["snow"]}" opacity="{s["snow_opacity"]}"{stroke}>'
            '<animateTransform attributeName="transform" type="translate" values="0 -900;0 0" dur="40s" repeatCount="indefinite"/>'
            f'<g>{field}</g><g transform="translate(0 900)">{field}</g></g>'
        )
        # Santa: crosses the sky every 30 s, gently rising and falling.
        parts.append(
            '<g><animateTransform attributeName="transform" type="translate" values="-420 300;1900 240" dur="30s" repeatCount="indefinite"/>'
            '<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -14;0 0" dur="3s" repeatCount="indefinite"/>'
            f'<g transform="scale(1.3)">{sleigh(s["sleigh"])}</g></g></g>'
        )
    else:  # still scene: settled snow field, Santa caught in mid-flight
        parts.append(f'<g fill="{s["snow"]}" opacity="{s["snow_opacity"]}"{stroke}>{field}</g>')
        parts.append(f'<g transform="translate(1010 300) scale(1.3)">{sleigh(s["sleigh"], False)}</g>')
    parts.append("</svg>")
    return "".join(parts)


def _tier(cx: float, top: float, bottom: float, w: float, scallops: int) -> tuple[str, str]:
    """A tier of branches: soft sides, scalloped lower edge; returns (outline, lower edge) paths."""
    h = bottom - top
    left = f"M{cx} {top}C{cx - w * 0.3:.1f} {top + h * 0.45:.1f} {cx - w * 0.8:.1f} {bottom - h * 0.15:.1f} {cx - w:.1f} {bottom:.1f}"
    step = 2 * w / scallops
    edge = "".join(f"Q{cx - w + step * (i + 0.5):.1f} {bottom + 9:.1f} {cx - w + step * (i + 1):.1f} {bottom:.1f}" for i in range(scallops))
    right = f"C{cx + w * 0.8:.1f} {bottom - h * 0.15:.1f} {cx + w * 0.3:.1f} {top + h * 0.45:.1f} {cx} {top}Z"
    return left + edge + right, f"M{cx - w:.1f} {bottom:.1f}" + edge


def tree_svg(t: dict, animated: bool = True) -> str:
    """Decorated Christmas tree, 200 x 300 units: four soft tiers, tinsel garlands with glowing
    bulbs, shiny baubles, a glowing star, and a wooden tub (or presents)."""
    op = t.get("needles_opacity", 1)
    outline = f' stroke="{t["outline"]}" stroke-width="1.6"' if t.get("outline") else ""
    tiers = [(150, 258, 96, 7), (102, 206, 78, 6), (58, 152, 60, 5), (22, 98, 40, 4)]
    p = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300">']
    # trunk and tub
    p.append(f'<rect x="90" y="250" width="20" height="24" fill="{t["trunk"]}"/>')
    if not t.get("gifts"):
        p.append(f'<path d="M70 268H130L124 296H76Z" fill="{t["trunk"]}"/>'
                 f'<path d="M71 274H129M73 286H127" stroke="{t["garland"]}" stroke-width="2.4"/>')
    for top, bottom, w, n in tiers:
        body, edge = _tier(100, top, bottom, w, n)
        p.append(f'<path d="{body}" fill="{t["needles"]}" fill-opacity="{op}"{outline}/>')
        if t.get("shade"):
            h = bottom - top
            p.append(f'<path d="M100 {top}C{100 + w * 0.3:.1f} {top + h * 0.45:.1f} {100 + w * 0.8:.1f} {bottom - h * 0.15:.1f} {100 + w:.1f} {bottom:.1f}'
                     f'Q{100 + w * 0.5:.1f} {bottom + 9:.1f} {100 + w * 0.2:.1f} {bottom + 2:.1f}Q{100 + w * 0.35:.1f} {top + h * 0.5:.1f} 100 {top}Z" fill="{t["shade"]}"/>')
        if t.get("snow"):
            p.append(f'<path d="{edge}" stroke="#ffffff" stroke-width="4.5" fill="none" stroke-linecap="round"/>')
    # tinsel garlands with bulbs
    lights, groups = t["lights"], ["", "", ""]
    for k, (top, bottom, w, _) in enumerate(tiers[::-1]):
        y0, x0, x1 = top + (bottom - top) * 0.62, 100 - w * 0.62, 100 + w * 0.62
        y1, ctrl = y0 + 8, y0 + 24
        p.append(f'<path d="M{x0:.1f} {y0:.1f}Q100 {ctrl:.1f} {x1:.1f} {y1:.1f}" stroke="{t["garland"]}" stroke-width="2" fill="none" stroke-dasharray="1 2.4" stroke-linecap="round"/>')
        count = 4 + k
        for i in range(count):
            u = (i + 0.5) / count
            bx = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * 100 + u * u * x1
            by = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * ctrl + u * u * y1
            col = lights[(i + k) % len(lights)]
            groups[(i + k) % 3] += (f'<circle cx="{bx:.1f}" cy="{by + 3:.1f}" r="7" fill="{col}" opacity="0.28"/>'
                                    f'<circle cx="{bx:.1f}" cy="{by + 3:.1f}" r="3.4" fill="{col}"/>')
    for k, g in enumerate(groups):
        p.append(f"<g>{g}{twinkle(k * 0.5, 1.6, animated)}</g>")
    # baubles with a highlight
    balls = t["balls"]
    for i, (x, y, r) in enumerate([(84, 80, 6), (114, 128, 7.5), (78, 176, 7.5), (126, 186, 6.5), (98, 232, 8), (60, 238, 7), (142, 240, 7), (104, 160, 5.5)]):
        p.append(f'<rect x="{x - 2}" y="{y - r - 3}" width="4" height="3" fill="{t["garland"]}"/>'
                 f'<circle cx="{x}" cy="{y}" r="{r}" fill="{balls[i % len(balls)]}"/>'
                 f'<circle cx="{x - r * 0.35:.1f}" cy="{y - r * 0.35:.1f}" r="{r * 0.28:.1f}" fill="#ffffff" opacity="0.75"/>')
    # star with a glow
    star = "M100 0L105.3 11.7 118 13 108.5 21.6 111.2 34 100 27.6 88.8 34 91.5 21.6 82 13 94.7 11.7Z"
    p.append(f'<circle cx="100" cy="19" r="20" fill="{t["star"]}" opacity="0.25">{twinkle(0, 2.4, animated)}</circle>'
             f'<path d="{star}" fill="{t["star"]}"/>')
    if t.get("gifts"):
        p.append('<rect x="40" y="262" width="40" height="32" rx="3" fill="#c8102e"/><rect x="57" y="262" width="6" height="32" fill="#e0a526"/>'
                 '<path d="M60 262Q50 250 54 248Q60 248 60 262Q60 248 66 248Q70 250 60 262Z" fill="#e0a526"/>'
                 '<rect x="118" y="268" width="46" height="26" rx="3" fill="#2f8f5b"/><rect x="138" y="268" width="6" height="26" fill="#ffffff"/>'
                 '<rect x="88" y="274" width="26" height="20" rx="2" fill="#2b6fd6"/><rect x="99" y="274" width="4" height="20" fill="#f2c14e"/>')
    p.append("</svg>")
    return "".join(p)


def ground_svg(g: dict, animated: bool = True) -> str:
    """Snowy hills, 1600 x 220 units; the Chalet adds a chalet and a fence strung with lights."""
    p = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 220">',
         f'<path d="M0 110Q260 40 560 96T1100 84T1600 72V220H0Z" fill="{g["back"]}"/>']
    if g.get("chalet"):
        c = g["chalet"]
        p.append(
            '<g transform="translate(120 34)">'
            f'<rect x="20" y="58" width="120" height="58" fill="{c["wall"]}"/>'
            f'<path d="M4 62L80 8L156 62Z" fill="{c["roof"]}"/>'
            '<path d="M2 62L80 6L158 62" stroke="#ffffff" stroke-width="7" fill="none" stroke-linejoin="round"/>'
            f'<rect x="38" y="72" width="22" height="18" fill="{c["window"]}"/><rect x="100" y="72" width="22" height="18" fill="{c["window"]}"/>'
            '<rect x="70" y="80" width="18" height="36" fill="#4a2a18"/><rect x="118" y="14" width="12" height="24" fill="#6b3420"/></g>'
        )
    if g.get("fence"):
        posts = "".join(f'<rect x="{x}" y="96" width="8" height="44" rx="2"/>' for x in range(330, 760, 70))
        p.append(f'<g fill="{g["wood"]}">{posts}</g>')
        wire = "".join(f"Q{x + 35} 128 {x + 70} 102" for x in range(334, 734, 70))
        p.append(f'<path d="M334 102{wire}" stroke="#2b3a2e" stroke-width="2" fill="none"/>')
        bulbs = [(x + 35, 116) for x in range(334, 734, 70)] + [(x + 18, 110) for x in range(334, 734, 70)] + [(x + 52, 110) for x in range(334, 734, 70)]
        for k in range(3):
            dots = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{g["bulbs"][(k + i) % 3]}"/>' for i, (x, y) in enumerate(bulbs[k::3]))
            p.append(f"<g>{dots}{twinkle(k * 0.45, 1.4, animated)}</g>")
    p.append(f'<path d="M0 160Q380 110 820 150T1600 140V220H0Z" fill="{g["front"]}"/>')
    p.append("</svg>")
    return "".join(p)


def data_uri(svg: str) -> str:
    """SVG as a compact data URI: single-quoted attributes, only the characters that must be
    escaped are (`<`, `>`, `#`, `%`…)."""
    return "data:image/svg+xml," + quote(svg.replace('"', "'"), safe=" ='\":/;,()-._~!*")


# ---------------------------------------------------------------------------------------------
# Theme YAML
# ---------------------------------------------------------------------------------------------
def rgb(color: str) -> str:
    return ", ".join(str(int(color[i:i + 2], 16)) for i in (1, 3, 5))


def background(v: dict, animated: bool = True) -> str:
    """Four layers: tree, snowy ground, sky, gradient.

    Home Assistant paints `ha-panel-background` on a fixed layer the size of the window, so sizes
    and positions are in viewport units, measured from the top; the scenery stays put behind every
    page, Safari on iPhone / iPad included.
    """
    page = v["page"]
    tree = "min(46vh, 440px)"
    ground = "13.75vw"  # 100vw wide, 1600 x 220 drawing
    layers = [
        f'right 4vw top calc(98vh - {tree}) / auto {tree} no-repeat fixed url("{data_uri(tree_svg(v["tree"], animated))}")',
        f'left top calc(100vh - {ground}) / 100vw auto no-repeat fixed url("{data_uri(ground_svg(v["ground"], animated))}")',
        f'center top / max(100vw, 177.78vh) auto no-repeat fixed url("{data_uri(sky_svg(v["sky"], animated))}")',
        f"linear-gradient(180deg, {page[0]} 0%, {page[1]} 60%, {page[2]} 100%) fixed",
    ]
    return ", ".join(layers)


# ---------------------------------------------------------------------------------------------
# Readability over the scenery
# ---------------------------------------------------------------------------------------------
def _parse(c: str) -> list[float]:
    c = c.strip()
    if c.startswith("#"):
        return [int(c[i:i + 2], 16) for i in (1, 3, 5)] + [1.0]
    p = [float(x) for x in c[c.index("(") + 1:c.index(")")].split(",")]
    return p[:3] + [p[3] if len(p) > 3 else 1.0]


def _over(fg: list[float], bg: list[float]) -> list[float]:
    return [fg[i] * fg[3] + bg[i] * (1 - fg[3]) for i in range(3)] + [1.0]


def _ratio(a: list[float], b: list[float]) -> float:
    def lum(c: list[float]) -> float:
        ch = [x / 255 for x in c[:3]]
        ch = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in ch]
        return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def scenery_errors() -> list[str]:
    """Tiles (secondary-background-color) must be opaque: panels lay them straight on the page, over the
    scenery. Cards are translucent on some themes: every status color and the secondary text must stay
    readable (4.5:1 as text, 3:1 as an icon on its 20 % pastille) on the card and its inner tile
    when the card sits over the large shapes of the scenery — snowy ground, moon, glass tree —
    and not only over the gradient that the Validate workflow checks."""
    errors = []
    for name, modes in THEMES.items():
        for mode, v in modes.items():
            page = _parse(v["page"][1])
            backs = {f"page {c}": _parse(c) for c in v["page"]}
            backs["ground"] = _parse(v["ground"]["front"])
            backs["far ground"] = _parse(v["ground"]["back"])
            if v["sky"].get("moon"):
                backs["moon"] = _over(_parse(v["sky"]["moon"])[:3] + [v["sky"]["moon_opacity"]], page)
            backs["tree"] = _over(_parse(v["tree"]["needles"])[:3] + [v["tree"].get("needles_opacity", 1)], page)
            card, tile = _parse(v["card"]), _parse(v["tile"])
            if tile[3] != 1:
                # Panels lay tiles straight on the page: a translucent tile lets the scenery run under its text.
                errors.append(f"{name} {mode}: tile {v['tile']} must be an opaque #rrggbb color")
            colors = dict(STATUS[mode], secondary=v["secondary"], text=v["text"], accent=ACCENT[mode])
            for where, back in backs.items():
                c = _over(card, back)
                for surface, bg in (("card", c), ("tile", _over(tile, c))):
                    for key, col in colors.items():
                        fg = _parse(col)
                        text = _ratio(fg, bg)
                        if text < 4.5:
                            errors.append(f"{name} {mode}: {key} {col} is {text:.2f}:1 on the {surface} over the {where} (< 4.5:1)")
                        if key in STATUS[mode] and _ratio(fg, _over(fg[:3] + [0.2], bg)) < 3:
                            errors.append(f"{name} {mode}: {key} {col} icon below 3:1 on its pastille, {surface} over the {where}")
    return errors


def mode_block(mode: str, v: dict, animated: bool) -> list[str]:
    s, h, a = STATUS[mode], HEADER[mode], ACCENT[mode]
    on_accent = "#ffffff" if mode == "light" else "#2a0b11"
    rows = [
        ("# Accent: Christmas red", None),
        ("primary-color", a), ("accent-color", a), ("rgb-primary-color", rgb(a)), ("rgb-accent-color", rgb(a)),
        ("# Every page (dashboards, Settings, side panels): scenery (tree, snowy ground, sky with snow and Santa's sleigh) over a gradient"
         + ("" if animated else " — still, no animation"), None),
        ("ha-panel-background", background(v, animated)),
        ("# Dashboards: transparent, so the panel background shows (one painted layer, not two)", None),
        ("lovelace-background", "transparent"),
        ("primary-background-color", v["page"][1]),
        ("secondary-background-color", v["tile"]),
        ("# Cards and dialogs", None),
        ("card-background-color", v["card"] if v["card"].startswith("#") else v["dialog"]),
        ("ha-card-background", v["card"]), ("ha-card-border-color", v["card_border"]),
        ("ha-card-box-shadow", v["shadow"]), ("divider-color", v["card_border"]),
        ("ha-dialog-surface-background", v["dialog"]),
        ("mdc-dialog-scrim-color", "rgba(0, 0, 0, 0.32)" if mode == "light" else "rgba(0, 0, 0, 0.6)"),
    ]
    if v.get("blur"):
        rows.append(("ha-card-backdrop-filter", v["blur"]))
        rows.append(("dialog-backdrop-filter", "blur(14px) saturate(140%)"))
    rows += [
        ("# Text and icons", None),
        ("primary-text-color", v["text"]), ("secondary-text-color", v["secondary"]),
        ("text-primary-color", on_accent), ("rgb-primary-text-color", rgb(v["text"])),
        ("rgb-text-primary-color", rgb(on_accent)), ("disabled-text-color", "#a3a8af" if mode == "light" else "#5f656c"),
        ("state-icon-color", v["secondary"]), ("state-icon-active-color", s["amber"]),
        ("# App header and side panel: unchanged, as in ha-neutral", None),
        ("app-header-background-color", h["bg"]), ("app-header-text-color", h["text"]),
        ("app-header-border-bottom", f"1px solid {h['border']}"),
        ("sidebar-background-color", h["bg"]), ("sidebar-text-color", h["text"]),
        ("sidebar-icon-color", h["icon"]), ("sidebar-selected-text-color", a), ("sidebar-selected-icon-color", a),
        ("# Status palette of the ha-* cards (green OK, amber active, blue open, cyan cold, purple media, red alert, gray idle)", None),
    ]
    rows += [(f"{k}-color", c) for k, c in s.items()]
    rows += [(f"{k}-color", s[base]) for k, base in SEMANTIC.items()]
    rows += [(f"rgb-{k}-color", rgb(c)) for k, c in s.items()]
    rows += [(f"rgb-{k}-color", rgb(s[base])) for k, base in SEMANTIC.items()]
    out = [f"    {mode}:"]
    for key, value in rows:
        if value is None:
            out.append(f"      {key}")
        else:
            out.append(f"      {key}: '{str(value).replace(chr(39), chr(39) * 2)}'")
    return out


def build() -> str:
    lines = [
        "# Generated by scripts/build_themes.py — edit the script, not this file.",
        "# Christmas themes for Home Assistant: Starry Night, Chalet and Frosted Glass, light and dark,",
        "# each animated and as a still « Lite » version for wall panels and low-power devices.",
    ]
    for name, modes in THEMES.items():
        for animated in (True, False):
            lines += [
                f"{name}{'' if animated else ' Lite'}:",
                "  ha-card-border-radius: '14px'",
                "  ha-card-border-width: '1px'",
                "  mdc-shape-medium: '14px'",
                "  ha-dialog-border-radius: '16px'",
                "  modes:",
            ]
            for mode in ("light", "dark"):
                lines += mode_block(mode, modes[mode], animated)
    return "\n".join(lines) + "\n"


def main() -> int:
    errors = scenery_errors()
    for error in errors:
        print(f"::error::{error}", file=sys.stderr)
    text = build()
    if "--check" in sys.argv:
        if not OUT.is_file() or OUT.read_text() != text:
            print(f"{OUT.relative_to(ROOT)} is not up to date: run python scripts/build_themes.py", file=sys.stderr)
            return 1
        return 1 if errors else 0
    if errors:
        return 1
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(text)
    print(f"wrote {OUT.relative_to(ROOT)} ({len(text) // 1024} KiB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

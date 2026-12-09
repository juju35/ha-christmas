#!/usr/bin/env python3
"""Build themes/christmas.yaml from the palettes and drawings below.

The animated scenery (Santa's sleigh, the decorated tree with its twinkling lights, falling snow,
snowy ground) is drawn here as SVG and embedded in `lovelace-background` as data URIs, so the theme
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
            "tile": "rgba(255, 255, 255, 0.06)", "dialog": "rgba(18, 26, 54, 0.96)",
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
            "tile": "rgba(238, 243, 250, 0.92)", "dialog": "rgba(246, 248, 252, 0.94)",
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
            "tile": "rgba(255, 255, 255, 0.08)", "dialog": "rgba(28, 36, 58, 0.95)",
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


def sleigh(mode: str) -> str:
    """Santa, his sleigh and two reindeer, 230 x 50 units, facing right."""
    if mode != "color":  # one-colour silhouette
        c = mode
        return (
            f'<g fill="{c}"><ellipse cx="22" cy="30" rx="12" ry="5"/><rect x="14" y="33" width="2" height="9"/>'
            f'<rect x="28" y="33" width="2" height="9"/><circle cx="35" cy="24" r="4"/>'
            f'<ellipse cx="72" cy="30" rx="12" ry="5"/><rect x="64" y="33" width="2" height="9"/>'
            f'<rect x="78" y="33" width="2" height="9"/><circle cx="85" cy="24" r="4"/>'
            f'<path d="M124 22h46q14 0 14 14v4h-58q-8 0-8-8z"/><path d="M150 22q-2-14 10-16q12 2 10 16z"/>'
            f'<circle cx="160" cy="10" r="4.5"/><path d="M154 7q6-9 13 0z"/><rect x="132" y="12" width="14" height="12" rx="2"/></g>'
            f'<path d="M34 20l-3-8M36 20l2-8M84 20l-3-8M86 20l2-8M8 30q30 6 70 0M84 30q20 4 40 0M118 44h70q8 0 10-6" '
            f'stroke="{c}" stroke-width="1.6" fill="none"/><circle cx="39" cy="24" r="2" fill="#ff3b30"/>'
        )
    return (
        '<path d="M8 30q30 6 70 0M84 30q20 4 40 0" stroke="#c9a24a" stroke-width="1" fill="none"/>'
        '<g fill="#8a5a33"><ellipse cx="22" cy="30" rx="12" ry="5"/><rect x="14" y="33" width="2" height="9"/>'
        '<rect x="28" y="33" width="2" height="9"/><circle cx="35" cy="24" r="4"/>'
        '<ellipse cx="72" cy="30" rx="12" ry="5"/><rect x="64" y="33" width="2" height="9"/>'
        '<rect x="78" y="33" width="2" height="9"/><circle cx="85" cy="24" r="4"/></g>'
        '<path d="M34 20l-3-8M36 20l2-8M84 20l-3-8M86 20l2-8" stroke="#c9a27a" stroke-width="1.4"/>'
        '<circle cx="39" cy="24" r="1.8" fill="#ff3b30"/>'
        '<path d="M124 22h46q14 0 14 14v4h-58q-8 0-8-8z" fill="#d62839"/>'
        '<path d="M118 44h70q8 0 10-6" stroke="#e9b949" stroke-width="2" fill="none"/>'
        '<path d="M150 22q-2-14 10-16q12 2 10 16z" fill="#d62839"/><circle cx="160" cy="10" r="4.5" fill="#f5d0b0"/>'
        '<path d="M155 12q5 8 10 0" fill="#fff"/><path d="M154 7q6-9 13 0z" fill="#d62839"/>'
        '<circle cx="168" cy="4" r="2" fill="#fff"/>'
        '<rect x="132" y="12" width="14" height="12" rx="2" fill="#2f9e5b"/><rect x="138" y="12" width="2" height="12" fill="#e9b949"/>'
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
            f'<g transform="scale(1.6)">{sleigh(s["sleigh"])}</g></g></g>'
        )
    else:  # still scene: settled snow field, Santa caught in mid-flight
        parts.append(f'<g fill="{s["snow"]}" opacity="{s["snow_opacity"]}"{stroke}>{field}</g>')
        parts.append(f'<g transform="translate(500 270) scale(1.6)">{sleigh(s["sleigh"])}</g>')
    parts.append("</svg>")
    return "".join(parts)


def tree_svg(t: dict, animated: bool = True) -> str:
    """Decorated Christmas tree, 120 x 170 units: baubles, garlands, twinkling lights, star."""
    op = t.get("needles_opacity", 1)
    outline = f' stroke="{t["outline"]}" stroke-width="1.2"' if t.get("outline") else ""
    p = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 170">',
         f'<rect x="52" y="140" width="16" height="22" fill="{t["trunk"]}"/>',
         f'<path d="M60 18L95 70H80L108 112H86L114 146H6L34 112H12L40 70H25Z" fill="{t["needles"]}" fill-opacity="{op}"{outline}/>']
    if t.get("shade"):
        p.append(f'<path d="M60 18L95 70H80L60 40ZM80 70L108 112H86L72 90ZM86 112L114 146H90L78 124Z" fill="{t["shade"]}"/>')
    if t.get("snow"):
        p.append('<path d="M14 66q16-6 18 0M86 64q10-6 20 2M8 108q14-6 22 0M92 106q12-6 20 2" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>')
    p.append(f'<path d="M32 66Q60 82 90 64M22 106Q60 126 100 104M14 140Q60 160 108 138" stroke="{t["garland"]}" stroke-width="1.3" fill="none"/>')
    spots = [
        [(40, 70), (74, 72), (30, 112), (82, 114), (24, 146), (96, 144)],
        [(56, 76), (48, 118), (100, 108), (60, 152), (20, 108)],
        [(86, 66), (66, 120), (40, 150), (82, 152), (46, 74)],
    ]
    lights = t["lights"]
    for k, group in enumerate(spots):
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{lights[(k + i) % len(lights)]}"/>' for i, (x, y) in enumerate(group))
        p.append(f"<g>{dots}{twinkle(k * 0.5, animated=animated)}</g>")
    balls = t["balls"]
    for i, (x, y, r) in enumerate([(62, 96, 5), (38, 130, 5), (90, 128, 5), (60, 56, 4), (44, 92, 3.5), (78, 104, 3.5)]):
        p.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{balls[i % len(balls)]}"/>')
    p.append(f'<path d="M60 3l3.5 7.5 8 .8-6 5.4 1.8 8-7.3-4.2-7.3 4.2 1.8-8-6-5.4 8-.8z" fill="{t["star"]}">{twinkle(0, 2.4, animated)}</path>')
    if t.get("gifts"):
        p.append('<rect x="8" y="150" width="20" height="16" rx="2" fill="#c8102e"/><rect x="17" y="150" width="3" height="16" fill="#e0a526"/>'
                 '<rect x="92" y="148" width="22" height="18" rx="2" fill="#2f8f5b"/><rect x="101" y="148" width="3" height="18" fill="#ffffff"/>')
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
    return "data:image/svg+xml," + quote(svg, safe=" =:/;,()-._~!*")


# ---------------------------------------------------------------------------------------------
# Theme YAML
# ---------------------------------------------------------------------------------------------
def rgb(color: str) -> str:
    return ", ".join(str(int(color[i:i + 2], 16)) for i in (1, 3, 5))


def background(v: dict, animated: bool = True) -> str:
    """Four layers: tree, snowy ground, sky, gradient.

    Sizes and positions are in viewport units, measured from the top: where `fixed` is honoured
    the scenery stays put behind the dashboard; where it is not (Safari on iPhone / iPad, so the
    companion app) the layers are still laid out on the first screen and scroll with the page,
    instead of being stretched over the whole dashboard height.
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
    """Cards are translucent on some themes: every status color and the secondary text must stay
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
        ("# Page: scenery (tree, snowy ground, sky with snow and Santa's sleigh) over a gradient"
         + ("" if animated else " — still, no animation"), None),
        ("lovelace-background", background(v, animated)),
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
            out.append(f"      {key}: '{value}'")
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

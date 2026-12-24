#!/usr/bin/env python3
"""Build themes/christmas.yaml and scenery/ from the palettes below.

The scenery (Santa's sleigh, the decorated tree with its twinkling lights, falling snow, snowy
country) is drawn by scenery.py and written to scenery/ as SVG files, which the theme loads from the
jsDelivr CDN in `ha-panel-background` — the background Home Assistant (2026.12+) paints behind every page:
dashboards, Settings, side panels. Home Assistant sends every installed theme to every browser each time it
opens: the YAML must stay small, so no image is embedded in it. The animations use SMIL, which
browsers run inside SVG background images.

    python scripts/build_themes.py          # write themes/christmas.yaml and scenery/
    python scripts/build_themes.py --check  # fail if they are not up to date
"""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

import scenery

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "themes" / "christmas.yaml"
SCENERY = ROOT / "scenery"
CDN = "https://cdn.jsdelivr.net/gh/juju35/ha-christmas@v{version}/scenery/{file}"
MAX_KIB = 256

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
            "sky": {"stars": False, "moon": "#ffffff", "seas": "#aebfde", "moon_opacity": 0.75, "snow": "#ffffff", "snow_opacity": 0.9},
            "tree": {"greens": {"deep": "#0c3a20", "shade": "#15552d", "mid": "#1f7040", "light": "#3f9a58"}, "trunk": "#6b3f1f", "garland": "#e9b949",
                     "lights": ["#ffc61a", "#e8344a", "#2b8ae6"], "balls": ["#c8102e", "#e0a526"], "star": "#f2b51d", "drift": "#ffffff"},
            "ground": {"far": "#d9e4f5", "back": "#eaf0fb", "front": "#ffffff", "shade": "#c3d2ec", "hollow": "#9fb5dc", "wood": "#93abc9", "fir": "#2f5d4c"},
        },
        "dark": {
            "page": ["#0a1230", "#15214a", "#1d2b5c"],
            "card": "rgba(22, 32, 66, 0.9)", "card_border": "rgba(255, 255, 255, 0.10)",
            "tile": "#242d4e", "dialog": "rgba(18, 26, 54, 0.96)",
            "text": "#eef2ff", "secondary": "#b6c0dc",
            "shadow": "0 8px 24px rgba(0, 0, 0, 0.35)", "blur": "blur(10px)",
            "sky": {"stars": True, "moon": "#fdf3c6", "seas": "#a89c86", "moon_opacity": 1, "snow": "#ffffff", "snow_opacity": 0.6},
            "tree": {"greens": {"deep": "#0c3a20", "shade": "#15552d", "mid": "#1f7040", "light": "#3f9a58"}, "trunk": "#6b3f1f", "garland": "#f6d36b",
                     "lights": ["#ffd34d", "#ff5a5a", "#7dd3fc"], "balls": ["#d62839", "#e9b949"], "star": "#ffd34d", "drift": "#dfe6f4"},
            "ground": {"far": "#6f80ad", "back": "#a3b2d5", "front": "#dbe3f3", "shade": "#7f90bd", "hollow": "#5f71a3", "wood": "#2a3a66", "fir": "#1b3a3c"},
        },
    },
    "Christmas Chalet": {
        "light": {
            "page": ["#f8f2e8", "#f3eadc", "#ede1cf"],
            "card": "#ffffff", "card_border": "#eadfce", "tile": "#f8f2ea",
            "dialog": "#ffffff", "text": "#3a2618", "secondary": "#6e5a47",
            "shadow": "0 2px 10px rgba(80, 50, 20, 0.10)",
            "sky": {"stars": False, "moon": None, "snow": "#ffffff", "snow_opacity": 0.95, "snow_stroke": "#d9cbb6"},
            "tree": {"greens": {"deep": "#123522", "shade": "#1c4c2f", "mid": "#2b6b3f", "light": "#4f8f5e"}, "laden": True, "trunk": "#6b3f1f", "garland": "#e0a526",
                     "lights": ["#ffcc33", "#fff4c2", "#ffb52e"], "balls": ["#c8102e", "#e0a526", "#f4f1ea"], "star": "#e0a526", "drift": "#ffffff"},
            "ground": {"far": "#ece1d2", "back": "#f7f1e8", "front": "#ffffff", "shade": "#e2d6c6", "hollow": "#cbb9a2", "wood": "#b9a98f", "fir": "#3a5a44",
                       "chalet": "day", "logs": "#8a5a33", "bulbs": ["#d8202f", "#f0b429", "#2f9e5b"]},
        },
        "dark": {
            "page": ["#221912", "#1d1510", "#160f0b"],
            "card": "#2b211a", "card_border": "#4a3a2e", "tile": "#352a21",
            "dialog": "#2b211a", "text": "#f3e9dc", "secondary": "#cdbcab",
            "shadow": "0 2px 12px rgba(0, 0, 0, 0.40)",
            "sky": {"stars": True, "moon": "#fff1c9", "seas": "#a58f6c", "moon_opacity": 0.9, "snow": "#ffffff", "snow_opacity": 0.55},
            "tree": {"greens": {"deep": "#123522", "shade": "#1c4c2f", "mid": "#2b6b3f", "light": "#4f8f5e"}, "laden": True, "trunk": "#6b3f1f", "garland": "#e0a526",
                     "lights": ["#ffcc33", "#fff4c2", "#ffb52e"], "balls": ["#c8102e", "#e0a526", "#f4f1ea"], "star": "#ffd34d", "drift": "#d3ccc1"},
            "ground": {"far": "#5d5449", "back": "#8f877c", "front": "#c9c2b7", "shade": "#7a7166", "hollow": "#5a5147", "wood": "#372b21", "fir": "#26382c",
                       "chalet": "night", "logs": "#5a3a22", "bulbs": ["#ff4d5e", "#ffcc33", "#4fd18a"]},
        },
    },
    "Christmas Frosted Glass": {
        "light": {
            "page": ["#e6ecf6", "#cfd9ea", "#bccae2"],
            "card": "rgba(255, 255, 255, 0.74)", "card_border": "rgba(255, 255, 255, 0.70)",
            "tile": "#eef3fa", "dialog": "rgba(246, 248, 252, 0.94)",
            "text": "#16203a", "secondary": "#465370",
            "shadow": "0 8px 28px rgba(40, 60, 110, 0.16)", "blur": "blur(20px) saturate(160%)",
            "sky": {"stars": False, "moon": "#ffffff", "seas": "#aebfde", "moon_opacity": 0.75, "snow": "#ffffff", "snow_opacity": 0.85,
                    "engraved": ("#33446f", "#ffffff")},
            "tree": {"greens": {"deep": "#a2b6d8", "shade": "#afc1e0", "mid": "#c6d5ee", "light": "#ffffff"}, "trunk": "#8090ad", "garland": "#dbe5f6", "ink": "#4a5c88",
                     "lights": ["#2b8ae6", "#ffffff", "#e8344a"], "balls": ["#d7263d", "#e8eef9"], "star": "#f4f8ff", "drift": "#ffffff",
                     "papers": [("#dfe8f7", "#c8202f"), ("#c8202f", "#ffffff"), ("#8fa9d6", "#ffffff")]},
            "ground": {"far": "#d5dff0", "back": "#eaf0f9", "front": "#ffffff", "shade": "#c3d0e8", "hollow": "#a3b5d6", "wood": "#a3b5d6", "fir": "#7389b5"},
        },
        "dark": {
            "page": ["#161d30", "#212b46", "#2a3556"],
            "card": "rgba(36, 46, 74, 0.88)", "card_border": "rgba(255, 255, 255, 0.14)",
            "tile": "#353e58", "dialog": "rgba(28, 36, 58, 0.95)",
            "text": "#eef2fb", "secondary": "#c2cbe0",
            "shadow": "0 8px 30px rgba(0, 0, 0, 0.45)", "blur": "blur(20px) saturate(160%)",
            "sky": {"stars": True, "moon": "#e8eefc", "seas": "#8492b8", "moon_opacity": 0.8, "snow": "#ffffff", "snow_opacity": 0.5,
                    "engraved": ("#26335a", "#dce6fb")},
            "tree": {"greens": {"deep": "#2a3963", "shade": "#435583", "mid": "#6276a6", "light": "#b4c5ea"}, "trunk": "#7c8aa8", "garland": "#a9b8da", "ink": "#141d3a",
                     "lights": ["#5aa9ff", "#ffffff", "#ff5a6e"], "balls": ["#d7263d", "#c9d3ea"], "star": "#eef4ff", "drift": "#8c9bc0",
                     "papers": [("#dfe8f7", "#c8202f"), ("#c8202f", "#ffffff"), ("#8fa9d6", "#ffffff")]},
            "ground": {"far": "#37436a", "back": "#4d5a80", "front": "#7583a8", "shade": "#3f4b72", "hollow": "#303c62", "wood": "#28335a", "fir": "#26325a"},
        },
    },
}


# ---------------------------------------------------------------------------------------------
# Theme YAML
# ---------------------------------------------------------------------------------------------
def rgb(color: str) -> str:
    return ", ".join(str(int(color[i:i + 2], 16)) for i in (1, 3, 5))


def _git(*args: str) -> str:
    done = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=False)
    return done.stdout if done.returncode == 0 else ""


class Images:
    """The scenery files of a build and their addresses. An address names the release in which the
    file last changed: browsers keep it for a year, and an update of the theme only makes them
    download again the scenes it redraws."""

    def __init__(self) -> None:
        self.files: dict[str, str] = {}
        self.errors: list[str] = []
        self.current = re.search(r"^## (\d+\.\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text(), re.M)[1]
        published = OUT.read_text() if OUT.is_file() else ""
        self.versions = {file: version for version, file in re.findall(r"@v([\d.]+)/scenery/([\w-]+\.svg)", published)}
        self.released = {tag: self._blobs(tag) for tag in _git("tag", "-l", "v*").split()
                         if tag[1:] in {self.current, *self.versions.values()}}
        self.has_tags = bool(_git("tag", "-l", "v*"))
        if not self.has_tags:
            print("no release tag here, scenery addresses not verified: run git fetch --tags", file=sys.stderr)

    @staticmethod
    def _blobs(tag: str) -> dict[str, str]:
        """Git blob of each scenery file in a release."""
        lines = _git("ls-tree", f"refs/tags/{tag}:scenery").splitlines()
        return {file: meta.split()[2] for meta, file in (line.split("\t") for line in lines)}

    def url(self, name: str, svg: str) -> str:
        file = f"{name}.svg"
        lost = set(re.findall(r"""(?:url\(#|href=["']#)([^)"']+)""", svg)) - set(re.findall(r"""\bid=["']([^"']+)""", svg))
        if lost:
            self.errors.append(f"scenery/{file} uses {', '.join(sorted(lost))}, declared nowhere in it")
        if self.files.setdefault(file, svg) != svg:
            raise ValueError(f"two different drawings are named {file}")
        path = SCENERY / file
        version = self.versions.get(file, self.current)
        if not self._holds(version, file, svg) or not path.is_file() or path.read_text() != svg:
            version = self.current
            if not self._holds(version, file, svg):
                self.errors.append(f"scenery/{file} changed since v{version} was released: bump the version in CHANGELOG.md, then rebuild")
        return CDN.format(version=version, file=file)

    def _holds(self, version: str, file: str, svg: str) -> bool:
        """Whether that release serves this very drawing. The version being prepared will; an older one
        without a tag was never released on its own, and never will be: its address leads nowhere."""
        if f"v{version}" not in self.released:
            return version == self.current or not self.has_tags
        data = svg.encode()
        blob = hashlib.sha1(b"blob %d\0" % len(data) + data, usedforsecurity=False).hexdigest()
        return self.released[f"v{version}"].get(file) == blob


def background(name: str, mode: str, v: dict, animated: bool, images: Images) -> str:
    """The layers of the scenery over the page gradient: tree, snowy ground, sky.

    Home Assistant paints `ha-panel-background` on a fixed layer the size of the window, so sizes
    and positions are in viewport units, measured from the top; the scenery stays put behind every
    page, Safari on iPhone / iPad included. Animated, the twinkling lights are layers of their own over
    the still tree and fence: the browser redraws only them.
    """
    slug = f"{name.removeprefix('Christmas ').lower().replace(' ', '-')}-{mode}"
    ground = v["ground"]

    def put(place: str, part: str, svg: str) -> str:
        return f'{place} no-repeat fixed url("{images.url(f"{slug}-{part}", svg)}")'
    at_tree = "right 4vw top calc(98vh - min(46vh, 440px)) / auto min(46vh, 440px)"
    at_ground = "left top calc(100vh - 17.5vw) / 100vw auto"  # 100vw wide, 1600 x 280 drawing
    layers = [put(at_tree, f"tree-{part}", scenery.tree_svg(v["tree"], animated, part)) for part in (("motion", "base") if animated else ("all",))]
    split = animated and "bulbs" in ground
    if split:
        layers.append(put(at_ground, "lights", scenery.lights_svg(ground)))
    layers += [
        put(at_ground, "ground-base" if split else "ground", scenery.ground_svg(ground, not split)),
        put("center top / max(100vw, 177.78vh) auto", "sky" if animated else "sky-all", scenery.sky_svg(v["sky"], animated)),
        "linear-gradient(180deg, {} 0%, {} 60%, {} 100%) fixed".format(*v["page"]),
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
    when the card sits over the large shapes of the scenery — snowy ground, moon, tree —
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
            backs |= {f"tree ({part})": _parse(c) for part, c in v["tree"]["greens"].items()}
            backs |= {f"snow ({part})": _parse(v["ground"][part]) for part in ("far", "shade", "hollow")}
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


def mode_block(name: str, mode: str, v: dict, animated: bool, images: Images) -> list[str]:
    s, h, a = STATUS[mode], HEADER[mode], ACCENT[mode]
    on_accent = "#ffffff" if mode == "light" else "#2a0b11"
    rows = [
        ("# Accent: Christmas red", None),
        ("primary-color", a), ("accent-color", a), ("rgb-primary-color", rgb(a)), ("rgb-accent-color", rgb(a)),
        ("# Every page (dashboards, Settings, side panels): scenery (tree, snowy ground, sky with snow and Santa's sleigh) over a gradient"
         + ("" if animated else " — still, no animation"), None),
        ("ha-panel-background", background(name, mode, v, animated, images)),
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


def build(images: Images) -> str:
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
                lines += mode_block(name, mode, modes[mode], animated, images)
    return "\n".join(lines) + "\n"


def main() -> int:
    images = Images()
    text = build(images)
    errors = scenery_errors() + images.errors
    if len(text) > MAX_KIB * 1024:
        errors.append(f"{OUT.name} is {len(text) // 1024} KiB (> {MAX_KIB} KiB): Home Assistant sends it whole to every browser")
    for error in errors:
        print(f"::error::{error}", file=sys.stderr)
    built = {OUT: text, **{SCENERY / file: svg for file, svg in images.files.items()}}
    orphans = sorted(set(SCENERY.glob("*")) - set(built))
    if "--check" in sys.argv:
        stale = [path for path, content in built.items() if not path.is_file() or path.read_text() != content] + orphans
        for path in stale:
            print(f"{path.relative_to(ROOT)} is not up to date: run python scripts/build_themes.py", file=sys.stderr)
        return 1 if stale or errors else 0
    if errors:
        return 1
    for path, content in built.items():
        path.parent.mkdir(exist_ok=True)
        path.write_text(content)
    for path in orphans:
        path.unlink()
    print(f"wrote {OUT.relative_to(ROOT)} ({len(text) // 1024} KiB) and {len(images.files)} files in {SCENERY.name}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())

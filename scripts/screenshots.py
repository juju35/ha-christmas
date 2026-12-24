#!/usr/bin/env python3
"""Render the README captures: a mock dashboard on each theme, in light and dark.

    pip install playwright pyyaml && playwright install chromium
    python scripts/screenshots.py

Captures: starry-night-light/dark, chalet-light/dark, frosted-glass-light/dark (screenshots/*.png).
They render the still « Lite » version of each theme (same scenery, Santa caught in mid-flight, no
animation), so a capture only changes when the theme does.
"""

from __future__ import annotations

import base64
import re
from pathlib import Path

import yaml
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
THEMES = {
    "starry-night": "Christmas Starry Night",
    "chalet": "Christmas Chalet",
    "frosted-glass": "Christmas Frosted Glass",
}

ICONS = {
    "tree": '<path d="M12 3l5 7h-3l4 6H6l4-6H7z"/><path d="M12 16v5"/>',
    "lights": '<path d="M3 6c5 5 13 5 18 0"/><path d="M7 10v3M12 11v3M17 10v3"/>',
    "gift": '<rect x="3" y="8" width="18" height="4"/><path d="M5 12v9h14v-9M12 8v13M12 8C10 4 6 4 6 6.5S12 8 12 8s6-1 6-1.5S14 4 12 8"/>',
    "thermo": '<path d="M14 14V5a2 2 0 0 0-4 0v9a4 4 0 1 0 4 0z"/>',
    "snow": '<path d="M12 2v20M3.5 7l17 10M3.5 17l17-10"/>',
    "door": '<path d="M6 21V4h12v17M4 21h16M14 12h.01"/>',
}
TILES = [
    ("tree", "green", "Christmas tree", "On · 42 W"),
    ("lights", "amber", "Front lights", "Twinkle"),
    ("gift", "red", "Christmas in", "16 days"),
    ("thermo", "amber", "Living room", "21.5 °C · Heating"),
    ("snow", "cyan", "Tomorrow", "Snow · −1 °C"),
    ("door", "grey", "Front door", "Closed"),
]
SCENES = ["Christmas Eve", "Morning", "Lights only", "All off"]


def variables(name: str, mode: str) -> dict:
    data = yaml.safe_load((ROOT / "themes" / "christmas.yaml").read_text())[f"{name} Lite"]
    merged = {k: v for k, v in data.items() if k != "modes"}
    merged.update(data["modes"][mode])
    return merged


def local(background: str) -> str:
    """The images come from scenery/, not from the CDN: a new drawing is only there once released."""
    def uri(m: re.Match) -> str:
        return "data:image/svg+xml;base64," + base64.b64encode((ROOT / "scenery" / m[1]).read_bytes()).decode()
    return re.sub(r"https://[^\"]*/scenery/([\w-]+\.svg)", uri, background)


def page(v: dict) -> str:
    v = {**v, "ha-panel-background": local(v["ha-panel-background"])}
    css = ";".join(f"--{k}:{val}" for k, val in v.items())
    tiles = "".join(
        f'<div class="card tile"><span class="pastille" style="background:rgba(var(--rgb-{c}-color),.2);color:var(--{c}-color)">'
        f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round">{ICONS[i]}</svg></span>'
        f'<span><b>{n}</b><small style="color:var(--{c}-color)">{s}</small></span></div>'
        for i, c, n, s in TILES
    )
    scenes = "".join(f'<span class="chip{" on" if k == 0 else ""}">{s}</span>' for k, s in enumerate(SCENES))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;height:100%}}
body{{{css};background:var(--ha-panel-background);font-family:Inter,Roboto,system-ui,sans-serif;color:var(--primary-text-color)}}
header{{height:56px;display:flex;align-items:center;padding:0 24px;font-size:20px;font-weight:500;
background:var(--app-header-background-color);color:var(--app-header-text-color);border-bottom:var(--app-header-border-bottom)}}
main{{padding:24px;max-width:780px;display:flex;flex-direction:column;gap:12px}}
h2{{margin:8px 0 0;font-size:15px;font-weight:600;color:var(--secondary-text-color)}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}
.card{{background:var(--ha-card-background);border:var(--ha-card-border-width) solid var(--ha-card-border-color);
border-radius:var(--ha-card-border-radius);box-shadow:var(--ha-card-box-shadow);backdrop-filter:var(--ha-card-backdrop-filter, none)}}
.tile{{display:flex;align-items:center;gap:12px;padding:14px}}
.pastille{{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}}
.tile b{{display:block;font-size:15px;font-weight:600}} .tile small{{font-size:13px}}
.list{{padding:6px 16px}}
.row{{display:flex;align-items:center;justify-content:space-between;padding:10px 0;border-bottom:1px solid var(--divider-color);font-size:15px}}
.row:last-child{{border:0}} .row span{{color:var(--secondary-text-color);font-size:13px}}
.toggle{{width:36px;height:20px;border-radius:10px;background:var(--primary-color);position:relative}}
.toggle::after{{content:"";position:absolute;right:2px;top:2px;width:16px;height:16px;border-radius:50%;background:var(--text-primary-color)}}
.toggle.off{{background:var(--secondary-background-color);border:1px solid var(--divider-color)}}
.toggle.off::after{{left:2px;right:auto;background:var(--secondary-text-color)}}
.chips{{display:flex;gap:8px}}
.chip{{padding:10px 16px;border-radius:999px;font-size:14px;font-weight:600;background:var(--ha-card-background);
border:1px solid var(--ha-card-border-color);backdrop-filter:var(--ha-card-backdrop-filter, none)}}
.chip.on{{color:var(--primary-color);border-color:var(--primary-color)}}
</style></head><body><header>Home</header><main>
<div class="grid">{tiles}</div>
<h2>Christmas lights</h2>
<div class="card list">
<div class="row">Tree <div class="toggle"></div></div>
<div class="row">Front garland <div class="toggle"></div></div>
<div class="row">Window stars <div class="toggle off"></div></div>
</div>
<h2>Scenes</h2><div class="chips">{scenes}</div>
</main></body></html>"""


def main() -> None:
    out = ROOT / "screenshots"
    out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--disable-partial-raster"])
        ctx = browser.new_context(viewport={"width": 1280, "height": 800})
        tab = ctx.new_page()
        for slug, name in THEMES.items():
            for mode in ("light", "dark"):
                tab.set_content(page(variables(name, mode)))
                tab.wait_for_timeout(300)
                tab.screenshot(path=str(out / f"{slug}-{mode}.png"))
                print(f"screenshots/{slug}-{mode}.png")
        browser.close()


if __name__ == "__main__":
    main()

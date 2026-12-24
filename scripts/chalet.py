"""The chalet: stone base, log walls, a carved balcony and deep snow on the roof, by day and by night."""

from __future__ import annotations

import re

GRANITE = ["#a9a39a", "#bcb5aa", "#968f86", "#c6bfb3", "#b0a08e"]
LIT = {"#ffe39a", "#ffe08a", "#ffcf70", "#ffb44a"}  # the lamps inside keep their colour at night
SNOW = {"#fff": "#ddd6cb", "#ffffff": "#ddd6cb", "#e4edf6": "#bdb4a7", "#dbe8f4": "#c8bfb2", "#b9cfe6": "#948a7d", "#dcedfa": "#c4bbae", "#a9bfd8": "#6d6358"}


def n(v: float) -> str:
    return f"{v:.1f}".removesuffix(".0")


class Rng:
    """A small seeded generator: the drawings never change from one Python version to the next."""

    def __init__(self, seed: int) -> None:
        self.s = seed

    def __call__(self) -> float:
        self.s = self.s * 16807 % 2147483647
        return self.s / 2147483647

    def pick(self, items):
        return items[int(self() * len(items))]


class Ink:
    """Shapes gathered by paint: one path per colour, in the order the colours first appear."""

    def __init__(self) -> None:
        self.d: dict[str, list[str]] = {}

    def add(self, color: str, path: str) -> None:
        self.d.setdefault(color, []).append(path)

    def fill(self, extra: str = "") -> str:
        return "".join(f'<path d="{"".join(p)}" fill="{c}"{extra}/>' for c, p in self.d.items())


def rect(x, y, w, h) -> str:
    return f"M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z"


def oval(x, y, rx, ry) -> str:
    return f"M{n(x - rx)} {n(y)}a{n(rx)} {n(ry)} 0 1 0 {n(2 * rx)} 0a{n(rx)} {n(ry)} 0 1 0 {n(-2 * rx)} 0"


def night(svg: str) -> str:
    """The same drawing by night, under the warm sky of the theme: colours sink, snow keeps a glow."""
    def sink(m: re.Match) -> str:
        c = m[0].lower()
        if c in LIT:
            return c
        if c in SNOW:
            return SNOW[c]
        return "#" + "".join(f"{round(int(c[i:i + 2], 16) * k + 7):02x}" for i, k in ((1, .56), (3, .52), (5, .5)))
    return re.sub(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", sink, svg)


def vert(gid: str, a: str, b: str) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'


def spill_def(u: str) -> str:
    return f'<linearGradient id="{u}sp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffcf70" stop-opacity=".42"/><stop offset="1" stop-color="#ffcf70" stop-opacity="0"/></linearGradient>'


def spill(x, w, y, h, u) -> str:
    """The light of a door or a window falling on the ground: a fading beam, never a disc."""
    return f'<path d="M{x} {y}h{w}l{n(h * .7)} {h}H{n(x - h * .7)}Z" fill="url(#{u}sp)"/>'


def stones(x, y, w, h, seed, colors, sw=24, sh=11, mortar="#cfc2a8") -> str:
    """A wall of coursed stone."""
    r, ink = Rng(seed), Ink()
    row, b = 0, 0
    while b < h:
        a = -sw / 2 if row % 2 else 0
        while a < w:
            p, q, hh = max(0, a + .8), min(w, a + sw - .8 - r() * 2), min(sh - 1.4, h - b)
            if q - p > 1.5 and hh > 1:
                ink.add(r.pick(colors), rect(x + p, y + b + .7, q - p, hh))
            a += sw
        b += sh
        row += 1
    return f'<path d="{rect(x, y, w, h)}" fill="{mortar}"/>' + ink.fill()


def lantern(x, y, on) -> str:
    glass = "#ffe39a" if on else "#e3e9ef"
    return (f'<path d="M{x - 9} {y - 11}H{x}V{y - 8}" stroke="#2b313c" stroke-width="2.2" fill="none"/><path d="M{x - 5} {y - 7}H{x + 5}L{x + 3.5} {y + 6}H{x - 3.5}Z" fill="{glass}" stroke="#2b313c" stroke-width="1.6"/>'
            f'<path d="M{x - 7} {y - 7}L{x} {y - 13}L{x + 7} {y - 7}Z" fill="#2b313c"/>')


def window(x, y, w, h, on, frame="#ffffff", nx=2, ny=3) -> str:
    """A window with small panes: the sky and net curtains by day, a warm room by night."""
    s = f'<path d="{rect(x - 3, y - 3, w + 6, h + 6)}" fill="{frame}"/><path d="{rect(x, y, w, h)}" fill="{"#ffe08a" if on else "#a9cbe2"}"/>'
    if on:
        s += (f'<path d="M{x} {y}h{n(w * .3)}q{n(-w * .05)} {n(h * .6)} {n(-w * .3)} {n(h * .8)}ZM{x + w} {y}h{n(-w * .3)}q{n(w * .05)} {n(h * .6)} {n(w * .3)} {n(h * .8)}Z'
              f'M{x} {y + h}v{n(-h * .16)}h{w}v{n(h * .16)}Z" fill="#ffb44a" opacity=".55"/>')
    else:
        s += (f'<path d="M{x} {y + h}V{n(y + h * .62)}L{x + w} {n(y + h * .42)}V{y + h}Z" fill="#7fa6c2"/>'
              f'<path d="M{x} {y}h{n(w * .24)}q{n(-w * .03)} {n(h * .5)} {n(-w * .24)} {n(h * .7)}ZM{x + w} {y}h{n(-w * .24)}q{n(w * .03)} {n(h * .5)} {n(w * .24)} {n(h * .7)}Z" fill="#f4f8fa" opacity=".75"/>'
              f'<path d="M{n(x + w * .2)} {n(y + h * .85)}L{n(x + w * .7)} {n(y + h * .15)}" stroke="#ffffff" stroke-width="4" opacity=".35"/>')
    bars = "".join(f"M{n(x + w * i / nx)} {y}v{h}" for i in range(1, nx)) + "".join(f"M{x} {n(y + h * i / ny)}h{w}" for i in range(1, ny))
    return s + f'<path d="{bars}" stroke="{frame}" stroke-width="2.4"/><path d="M{x} {y + 1.5}h{w}" stroke="#000000" stroke-width="3" opacity=".18"/>'


def shutter(x, y, w, h, c, d, heart=False) -> str:
    planks = "".join(f"M{x + i * 6 + 6} {y}v{h}" for i in range(w // 6))
    s = f'<path d="{rect(x, y, w, h)}" fill="{c}"/><path d="{planks}" stroke="{d}" stroke-width="1"/><path d="M{x} {n(y + h * .16)}h{w}M{x} {n(y + h * .84)}h{w}" stroke="{d}" stroke-width="4"/>'
    if heart:
        return s + f'<path d="M{n(x + w / 2)} {n(y + h * .42 + 5)}l-5 -6q0 -5 5 -2q5 -3 5 2z" fill="{d}"/>'
    return s + f'<path d="M{x + 2} {n(y + h * .82)}L{x + w - 2} {n(y + h * .2)}" stroke="{d}" stroke-width="3"/>'


def _drawing(on: bool) -> str:
    """Shutters with hearts, firewood, skis at the wall. 600 wide, 440 high, its foot at y = 0."""
    u, r = "hc", Rng(23)
    gable = "M-196 -52V-236L0 -356L196 -236V-52Z"
    rows = range(-344, -52, 13)
    grain = "".join(f"M{n(-190 + r() * 380)} {n(-330 + r() * 270)}h{n(8 + r() * 26)}" for _ in range(70))
    ends = [-228 + k * 13 for k in range(14)]
    b = -150
    balcony = (f'<path d="{rect(-206, b - 34, 412, 44)}" fill="#5b3a22"/><path d="M-206 {b + 1.5}H206" stroke="#a06b3e" stroke-width="2"/><path d="{"".join(f"M{-200 + k * 49} {b + 10}h12l-3 12h-6Z" for k in range(9))}" fill="#4a2e1a"/>'
               f'<path d="{rect(-204, b - 34, 408, 6)}" fill="#8d5a32"/>'
               + "".join(f'<path d="{"".join(rect(-201 + k * 14.6, b - 28, 12, 28) for k in range(i, 28, 2))}" fill="{c}"/>' for i, c in enumerate(("#a87244", "#9a6538")))
               + f'<path d="{"".join(f"M{n(-195 + k * 14.6)} {b - 10}l-3 -4q0 -4 3 -2q3 -2 3 2Z" for k in range(28))}" fill="#4a2e1a"/><path d="M-206 {b - 35}q26 -7 60 -4t80 0t84 -1t90 1t98 4v2H-206Z" fill="#ffffff"/>')

    def box(x, w):
        ks = [x + 3 + k * 7 for k in range(w // 7)]
        twig = lambda v: f"M{v} {b - 42}q-5 -9 -8 -7M{v} {b - 42}q1 -10 4 -11M{v} {b - 42}q-1 9 -4 12"  # noqa: E731
        return (f'<path d="{rect(x, b - 44, w, 12)}" fill="#5b3a22"/>' + "".join(f'<path d="{"".join(twig(v) for v in ks[i::2])}" stroke="{c}" stroke-width="2.6" stroke-linecap="round" fill="none"/>' for i, c in enumerate(("#3f8456", "#2f6b45")))
                + f'<path d="{"".join(oval(v, b - 44, 2.6, 2.6) for v in ks[1::2])}" fill="#d23b3b"/><path d="M{x - 2} {b - 49}q{n(w / 4)} -7 {n(w / 2)} -3t{n(w / 2 + 4)} 1q-6 4 -14 3t-20 1t-20 -1t-20 1Z" fill="#ffffff"/>')

    def win(x, y, w, h, sh=20):
        return (shutter(x - sh - 5, y - 3, sh, h + 6, "#b8433a", "#7d231f", True) + shutter(x + w + 5, y - 3, sh, h + 6, "#b8433a", "#7d231f", True)
                + f'<path d="{rect(x - 7, y - 8, w + 14, 6)}" fill="#5b3a22"/>' + window(x, y, w, h, on, "#f3e6cf")
                + f'<path d="{rect(x - 7, y + h + 3, w + 14, 5)}" fill="#5b3a22"/><path d="M{x - 7} {y + h + 3}q{n((w + 4) * .3)} -7 {n((w + 4) * .55)} -5t{n((w + 4) * .45 + 10)} 4v4H{x - 7}Z" fill="#ffffff"/>')

    fringe, ice = [], []
    for k in range(15):
        t = (k + .6) / 15
        for q in (1, -1):
            x, y = q * t * 272, -341 + t * 162
            fringe.append(f"M{n(x - 9)} {n(y - q * 5.8)}Q{n(x)} {n(y + 12)} {n(x + 9)} {n(y + q * 5.8)}Z")
    for d, k in ((8, 20), (20, 12), (31, 25), (43, 10), (56, 17), (72, 9)):
        ice += [f"M{x - 2.8} {n(-184 - d * .6)}l2.8 {k}l2.8 {-k}Z" for x in (-286 + d, 286 - d)]
    roof = ('<path d="M-286 -196L0 -372L286 -196L273 -179L0 -341L-273 -179Z" fill="url(#hcr)"/><path d="M-279 -188L0 -358L279 -188" stroke="#3f2816" stroke-width="1.5" fill="none"/>'
        '<path d="M-276 -183L0 -350L276 -183" stroke="#a06b3e" stroke-width="1.4" fill="none"/>'
            f'<path d="{"".join(fringe)}" fill="#5b3a22"/><path d="M0 -356l11 14l-11 20l-11 -20Z" fill="#6b4226" stroke="#a06b3e" stroke-width="1.5"/><circle cx="0" cy="-340" r="3.2" fill="#f3e3c2"/>')
    drift = ('<path d="M-294 -191Q-297 -212 -272 -223L-24 -389Q0 -402 24 -389L272 -223Q297 -212 294 -191Q283 -185 272 -198L0 -366L-272 -198Q-283 -185 -294 -191Z" fill="url(#hcsn)"/>'
             '<path d="M-292 -192Q-283 -188 -272 -200L0 -368L272 -200Q283 -188 292 -192" stroke="#b9cfe6" stroke-width="4.5" fill="none"/>'
                 '<path d="M-220 -234Q-150 -282 -70 -324M60 -332Q130 -292 190 -258" stroke="#dbe8f4" stroke-width="3" fill="none" stroke-linecap="round"/>'
             f'<path d="{"".join(ice)}" fill="#dcedfa" stroke="#a9c8e4" stroke-width=".7"/>')
    chimney = (stones(112, -418, 48, 130, 9, ["#a59c93", "#b5ada4", "#8f867d", "#bdb3a6"], 16, 10, "#756d65")
               + '<path d="M105 -427h62v10h-62z" fill="#8f867d"/><path d="M102 -426Q102 -441 118 -441H154Q170 -441 170 -426Z" fill="#ffffff"/><path d="M104 -427H168" stroke="#b9cfe6" stroke-width="3"/>')
    door = ('<path d="M-31 -100h62v100h-62z" fill="#5b3a22"/><path d="M-25 0V-80Q0 -104 25 -80V0Z" fill="#7d4b2a"/><path d="M-13 0V-90M0 0V-93M13 0V-90" stroke="#5b3320" stroke-width="1.6"/>'
        '<path d="M-25 -20H25M-25 -62H25" stroke="#2b2622" stroke-width="3"/>'
            + window(-11, -76, 22, 22, on, "#5b3320", 2, 2)
            + '<circle cx="18" cy="-42" r="3" fill="#e6c25a"/><circle cx="0" cy="-42" r="9" fill="none" stroke="#2f6b45" stroke-width="5"/><path d="M-4 -34l4 -4l4 4l-1 6l-3 -4l-3 4Z" fill="#d23b3b"/>')
    logs = Ink()
    for a in range(6):
        for c in range(5):
            logs.add(["#d9ae7c", "#c99762", "#e2bb8c"][(a + c * 2) % 3], oval(-259 + c * 11.5 + a % 2 * 2.5, -6 - a * 10.3, 5.4, 5.4))
    pile = ('<path d="M-274 -66H-198L-194 -76H-278Z" fill="#6b4226"/><path d="M-280 -75Q-276 -89 -262 -88H-208Q-192 -86 -191 -75Z" fill="#ffffff"/><path d="M-268 -66V0M-204 -66V0" stroke="#7a4c29" stroke-width="4"/>'
            + logs.fill(' stroke="#7a4c29" stroke-width="1.3"'))
    skis = ('<path d="M168 0L178 -104Q181 -112 185 -105L175 0ZM182 0L195 -103Q199 -110 202 -102L189 0Z" fill="#2f7fc0"/><path d="M172 -46h7M185 -46h8" stroke="#1c1f24" stroke-width="7"/>'
        '<path d="M170 -20h7M184 -20h7" stroke="#ffd166" stroke-width="3"/>'
            f'<path d="M210 0L216 -88M220 0L223 -88{oval(210.5, -7, 4.5, 4.5)}{oval(220, -7, 4.5, 4.5)}" stroke="#59616c" stroke-width="2" fill="none"/>')
    ground = ('<path d="M-40 0h80l8 9H-48Z" fill="#a39b91"/><path d="M-50 9h100l8 9H-58Z" fill="#8f877d"/><path d="M-42 0h84v3H-42ZM-52 9h104v3H-52Z" fill="#ffffff"/>'
              + (spill(-26, 52, 16, 62, u) + spill(-146, 54, 2, 46, u) + spill(88, 54, 2, 46, u) if on else "")
              + '<path d="M-300 8Q-250 -14 -200 2Q-120 -10 -60 6L-56 22H-300ZM60 8Q120 -12 190 0Q250 -14 312 8V22H56Z" fill="url(#hcsn)"/>')
    return (f'<defs>{vert("hcr", "#8d5a32", "#5b3a22")}{vert("hcsn", "#ffffff", "#e4edf6")}{vert("hcw", "#8f5a31", "#b57d4a")}{spill_def(u)}<clipPath id="hcg"><path d="{gable}"/></clipPath></defs>'
            f'<path d="M-300 4Q-200 -10 0 -6T310 4Q200 16 0 14T-300 4Z" fill="#a9bfd8" opacity=".55"/>{chimney}<path d="{gable}" fill="url(#hcw)"/>'
                f'<g clip-path="url(#hcg)"><path d="{"".join(f"M-200 {y}H200" for y in rows)}" stroke="#6f4322" stroke-width="2"/>'
            f'<path d="{"".join(f"M-200 {y + 3}H200" for y in rows)}" stroke="#cf9760" stroke-width="1.6" opacity=".55"/><path d="{grain}" stroke="#7d4e29" stroke-width="1.2" opacity=".6"/>'
                f'<path d="M-290 -180L0 -354L290 -180V-150L0 -318L-290 -150Z" fill="#2b1608" opacity=".34"/></g>'
            + "".join(f'<path d="{"".join(oval(x, y, 7, 6) for y in ends)}" fill="{c}" stroke="#6f4322" stroke-width="1.6"/>' for x, c in ((-198, "#c98f58"), (198, "#b57b46")))
            + stones(-202, -54, 404, 54, 17, GRANITE, 25, 13, "#7d766d") + '<path d="M-202 -54H202" stroke="#5b3a22" stroke-width="7"/><path d="M-196 -140H196V-120H-196Z" fill="#2b1608" opacity=".3"/>'
            f'<circle cx="0" cy="-296" r="17" fill="#5b3a22"/><circle cx="0" cy="-296" r="12.5" fill="{"#ffe08a" if on else "#a9cbe2"}"/><path d="M-12 -296H12M0 -308V-284" stroke="#5b3a22" stroke-width="2.5"/>'
            + win(-122, -240, 42, 48) + win(80, -240, 42, 48) + '<path d="M-29 -252h58v102h-58z" fill="#5b3a22"/>' + window(-24, -246, 21, 96, on, "#f3e6cf", 1, 4) + window(3, -246, 21, 96, on, "#f3e6cf", 1, 4)
            + win(-142, -116, 50, 46) + win(92, -116, 50, 46) + door + balcony + box(-150, 84) + box(66, 84) + roof + drift + lantern(-46, -92, on) + lantern(56, -92, on) + pile + skis + ground)


def chalet(dark: bool) -> str:
    return night(_drawing(True)) if dark else _drawing(False)

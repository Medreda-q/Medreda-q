"""Signature options for choosing a design direction.

Writes three new ideas plus a copy of the current dossier signature into
design/options/, then a board (design/options/board.html) that shows them all
in dark and light. Nothing here is used by the README.

Run:
    python design/options.py
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import svgkit  # noqa: E402
from svgkit import Font, text, fit, width, save, outline, cut  # noqa: E402

svgkit.FONTS = HERE / "fonts"
OUT = HERE / "options"
NAME = "MOHAMED REDA"
W, H = 1520, 430

THEMES = {
    "dark": dict(
        ink="#EDF0E7", mute="#8B948A", accent="#FF6B2C", on_accent="#0E1210",
        rule="#262C26", paper="#0E1210", panel="#151A15",
    ),
    "light": dict(
        ink="#14180F", mute="#5D6357", accent="#C2410C", on_accent="#FFFFFF",
        rule="#D9D2C1", paper="#FAF7EF", panel="#F1ECDF",
    ),
}

f_disp = lambda w=800: Font("Archivo", wght=w, wdth=76)
f_mono = lambda w=400: Font("JetBrainsMono", wght=w)
f_round = lambda w=700: Font("Unbounded", wght=w)


def line(x1, y1, x2, y2, stroke, sw=1, extra=""):
    return (f'<path d="M{x1:g} {y1:g} L{x2:g} {y2:g}" fill="none" '
            f'stroke="{stroke}" stroke-width="{sw:g}"{extra}/>')


def box(x, y, w, h, fill="none", stroke="none", sw=1.2, extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}"{extra}/>')


# ==============================================================================
# A. SWEEP — radar rings and a rotating sweep behind the name
# ==============================================================================
def draw_sweep(t):
    fn, fm, fb = f_disp(800), f_mono(400), f_mono(600)
    sz = fit(fn, NAME, 1120, track=-0.01)
    cx, cy, R = 1472, 430, 300
    rings = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["mute"]}" '
        f'stroke-width="1" stroke-opacity=".45"/>'
        for r in (100, 200, 300))
    return "".join([
        f'<defs><radialGradient id="sw" cx="{cx}" cy="{cy}" r="{R}" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{t["accent"]}" stop-opacity=".38"/>'
        f'<stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient></defs>',
        rings,
        line(cx - R, cy, cx, cy, t["mute"], 1),
        line(cx, cy - R, cx, cy, t["mute"], 1),
        line(cx - R * .707, cy - R * .707, cx, cy, t["mute"], 1),
        "".join(
            f'<circle cx="{cx + dx}" cy="{cy + dy}" r="5" fill="{t["accent"]}"/>'
            for dx, dy in ((-168, -96), (-96, -206), (-236, -74))),
        text(fm, "3 CONTACTS", 12, cx - 130, cy - 246, t["accent"], track=0.12),
        f'<g class="sweep"><path d="M{cx} {cy} L{cx} {cy - R} A{R} {R} 0 0 0 '
        f'{cx - R:g} {cy:g} Z" fill="url(#sw)"/>'
        f'<path d="M{cx} {cy} L{cx} {cy - R}" stroke="{t["accent"]}" stroke-width="2" opacity=".8"/></g>',
        text(fb, "SWEEP / 360°", 15, 48, 56, t["accent"], track=0.16),
        text(fm, "IDS ALERTS  ·  TÉTOUAN 35.57N 5.37W", 14, 1472, 56, t["mute"], track=0.12, anchor="end"),
        f'<g class="sig-name">{text(fn, NAME, sz, 44, 258, t["ink"], track=sz * -0.01)}</g>',
        line(48, 300, 1300, 300, t["rule"], 1),
        text(fm, "PACKET CAPTURE · SOC & IDS LABS · PYTHON", 16, 48, 342, t["mute"], track=0.1),
        text(fb, "OPEN TO A CYBERSECURITY INTERNSHIP", 16, 1180, 342, t["accent"], track=0.1, anchor="end"),
        text(fm, "CYBERSECURITY & INFORMATION SYSTEMS AUDIT — EST TÉTOUAN", 14, 48, 376, t["mute"], track=0.1),
    ])


CSS_SWEEP = """
.sweep { transform-origin: 1472px 430px; animation: sw 7s linear infinite; }
.sig-name { animation: sn 1.6s cubic-bezier(.16,1,.3,1) both; }
@keyframes sw { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
@keyframes sn { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: translateY(0); } }
"""


# ==============================================================================
# B. TRACE — the name above a signal trace that draws in, with a live playhead
# ==============================================================================
def draw_trace(t):
    fn, fm, fb = f_disp(800), f_mono(400), f_mono(600)
    sz = fit(fn, NAME, 1400, track=-0.02)
    y0 = 318
    d = (f"M48 {y0} L360 {y0} L392 {y0 - 34} L424 {y0 + 58} L456 {y0 - 12} L492 {y0} "
         f"L760 {y0} L788 {y0 - 18} L812 {y0 + 26} L842 {y0} L1120 {y0} "
         f"L1152 {y0 - 96} L1180 {y0 + 74} L1210 {y0 - 30} L1240 {y0} L1472 {y0}")
    return "".join([
        text(fb, "TRACE / 5s WINDOW", 15, 48, 56, t["accent"], track=0.16),
        text(fm, "ALERT-ONLY MONITOR", 14, 1472, 56, t["mute"], track=0.12, anchor="end"),
        f'<g class="sig-name">{text(fn, NAME, sz, 46, 258, t["ink"], track=sz * -0.02)}</g>',
        line(48, y0, 1472, y0, t["rule"], 1),
        "".join(line(x, y0 - 6, x, y0 + 6, t["rule"]) for x in range(48, 1473, 64)),
        f'<g class="draw"><path d="{d}" pathLength="1" fill="none" stroke="{t["accent"]}" '
        f'stroke-width="3.5" stroke-linejoin="round" stroke-linecap="square"/></g>',
        f'<g class="dot"><circle class="play" cx="48" cy="{y0}" r="6" fill="{t["accent"]}"/></g>',
        line(48, 372, 1472, 372, t["rule"], 1),
        text(fm, "PACKET CAPTURE · SOC & IDS LABS · PYTHON", 16, 48, 404, t["mute"], track=0.1),
        text(fb, "OPEN TO A CYBERSECURITY INTERNSHIP", 16, 1472, 404, t["accent"], track=0.1, anchor="end"),
    ])


CSS_TRACE = """
.sig-name { animation: sn 1.5s cubic-bezier(.16,1,.3,1) both; }
.draw path { stroke-dasharray: 0 1.01; animation: dr 1.9s cubic-bezier(.3,0,.2,1) .25s both; }
.play { animation: pl 1.9s cubic-bezier(.3,0,.2,1) .25s both; }
@keyframes sn { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: translateY(0); } }
@keyframes dr { from { stroke-dasharray: 0 1.01; } to { stroke-dasharray: 1.01 0; } }
@keyframes pl { from { transform: translateX(0); } to { transform: translateX(1424px); } }
"""


# ==============================================================================
# C. TYPE — very wide round letters, big, with an accent block cut by the name
# ==============================================================================
def draw_type(t):
    fr, fm, fb = f_round(700), f_mono(400), f_mono(600)
    sz = fit(fr, NAME, 1430, track=-0.02)
    name_path = outline(fr, NAME, sz, 44, 300, track=sz * -0.02)
    return "".join([
        cut("cutName", W, H, f'<path d="{name_path}" fill="#000"/>'),
        text(fb, "01 / SECURITY", 15, 44, 58, t["accent"], track=0.16),
        text(fm, "OPEN TO A CYBERSECURITY INTERNSHIP", 14, 1476, 58, t["mute"], track=0.12, anchor="end"),
        line(44, 92, 1476, 92, t["rule"], 1),
        f'<g class="block"><rect x="40" y="128" width="1440" height="212" fill="{t["accent"]}" '
        f'mask="url(#cutName)"/></g>',
        line(44, 364, 1476, 364, t["rule"], 1),
        text(fm, "PACKET CAPTURE · SOC & IDS LABS · PYTHON", 16, 44, 400, t["mute"], track=0.1),
        text(fb, "TÉTOUAN · MOROCCO", 16, 1476, 400, t["ink"], track=0.12, anchor="end"),
    ])


CSS_TYPE = """
.block { animation: bl 1.2s cubic-bezier(.16,1,.3,1) .2s both; }
@keyframes bl { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    save(OUT, "sweep", W, H, draw_sweep, THEMES,
         "Mohamed Reda: radar sweep and range rings behind the name.", CSS_SWEEP)
    save(OUT, "trace", W, H, draw_trace, THEMES,
         "Mohamed Reda: name above a signal trace that draws across the page.", CSS_TRACE)
    save(OUT, "type", W, H, draw_type, THEMES,
         "Mohamed Reda: very wide round lettering over a cut accent block.", CSS_TYPE)
    for theme in ("dark", "light"):
        src = HERE.parent / "assets" / f"signature-{theme}.svg"
        if src.exists():
            shutil.copyfile(src, OUT / f"dossier-{theme}.svg")
    print("Board images written to design/options.")


if __name__ == "__main__":
    main()

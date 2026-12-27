"""Draws the Soft Slate Serif header SVGs for Medreda-q's profile README.

Run:
    python design/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import svgkit  # noqa: E402
from svgkit import Font, text, fit, save  # noqa: E402

svgkit.FONTS = HERE / "fonts"
OUT = HERE.parent / "assets"

W, H = 1520, 340
NAME = "Mohamed Reda"

THEMES = {
    "dark": dict(
        bg="#0D1117",
        ink="#E6EDF3",
        mute="#7D8590",
        accent="#79C0FF",
        surf="#161B22",
    ),
    "light": dict(
        bg="#FFFFFF",
        ink="#1F2328",
        mute="#59636E",
        accent="#0969DA",
        surf="#F6F8FA",
    ),
}

f_frnc = lambda w=600, soft=90: Font("Fraunces", wght=w, opsz=144, SOFT=soft, WONK=0)
f_mono = lambda w=400: Font("JetBrainsMono", wght=w)


def draw_signature(t):
    fn, fm = f_frnc(600, 90), f_mono(400)
    sz = fit(fn, NAME, 740, track=-0.02)
    defs = (
        '<defs>'
        f'<radialGradient id="bTint" cx="12%" cy="50%" r="48%">'
        f'<stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.10"/>'
        f'<stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>'
        f'</radialGradient>'
        '</defs>'
    )
    return (
        defs
        + f'<rect width="{W}" height="{H}" fill="url(#bTint)"/>'
        + text(fm, "cybersecurity & is audit", 18, 84, 108, t["mute"], track=0.06)
        + f'<g class="fadeUp">{text(fn, NAME, sz, 80, 218, t["ink"], track=sz * -0.02)}</g>'
        + text(fm, "est tétouan, morocco  ·  network defense & security labs", 17, 84, 276, t["mute"], track=0.03)
        + f'<circle class="pulseDot" cx="1178" cy="186" r="6" fill="{t["accent"]}"/>'
        + text(fm, "open to internship", 18, 1198, 192, t["ink"], track=0.03)
        + text(fm, "portfolio  ·  cv  ·  linkedin", 15, 1198, 224, t["mute"], track=0.03)
    )


CSS = """
.fadeUp { animation: fu .75s cubic-bezier(.22,1,.36,1) both; }
.pulseDot { animation: pd 3.6s ease-in-out infinite; }
@keyframes fu { from { transform: translateY(8px); } to { transform: translateY(0); } }
@keyframes pd { 0%,100% { opacity: 0.7; } 50% { opacity: 1; } }
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    save(
        OUT, "signature", W, H, draw_signature, THEMES,
        "Mohamed Reda — Cybersecurity & Information Systems Audit. EST Tétouan, Morocco. Open to internship.",
        CSS,
    )
    print("Soft Slate Serif signature built.")


if __name__ == "__main__":
    main()

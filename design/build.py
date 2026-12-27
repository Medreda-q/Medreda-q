"""Draws every image in Medreda-q's Radar Sweep profile README.

Soft, fluid, dark-native phosphor-mint aesthetic with zero rigid boxes.

Run:
    <venv>/Scripts/python.exe design/build.py

Sources stay here so any word or visual can be updated later:
  design/svgkit.py   drawing & HarfBuzz text shaping helpers
  design/fonts/      open-licence fonts (OFL) with their licence files
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import svgkit  # noqa: E402
from svgkit import Font, text, fit, width, save, image  # noqa: E402

svgkit.FONTS = HERE / "fonts"
OUT = HERE.parent / "assets"

NETSCAN_SHOT = HERE.parent.parent / "NetScan" / "assets" / "netscan_dashboard.png"

THEMES = {
    "dark": dict(
        ink="#ECFDF5",
        mute="#86A19B",
        accent="#2DD4BF",
        accent2="#14B8A6",
        ring="#1E3A36",
        surface="#0E191B",
        pill="#132426",
        on_accent="#05201D",
        glow_op="0.18",
    ),
    "light": dict(
        ink="#0A221E",
        mute="#486660",
        accent="#0D9488",
        accent2="#0F766E",
        ring="#C5E6DF",
        surface="#F3FBF9",
        pill="#E6F5F2",
        on_accent="#FFFFFF",
        glow_op="0.14",
    ),
}

f_unbd = lambda w=500: Font("Unbounded", wght=w)
f_mono = lambda w=400: Font("JetBrainsMono", wght=w)


def rrect(x, y, w, h, r, fill="none", stroke="none", sw=1.5, extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" ry="{r:g}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}"{extra}/>')


def curve_arrow(x1, y1, x2, y2, color, sw=1.8):
    mx = (x1 + x2) / 2
    return (f'<path d="M{x1:g} {y1:g} C{mx:g} {y1:g} {mx:g} {y2:g} {x2:g} {y2:g}" '
            f'fill="none" stroke="{color}" stroke-width="{sw:g}" stroke-linecap="round"/>')


# ==============================================================================
# 1. SIGNATURE — Radar Sweep (1520 x 440)
# ==============================================================================
W_SIG, H_SIG = 1520, 440
NAME = "Mohamed Reda"


def draw_signature(t):
    fn = f_unbd(500)
    fm = f_mono(400)
    cx, cy = 1190, 220
    sz = fit(fn, NAME, 920, track=-0.025)

    defs = (
        '<defs>'
        f'<radialGradient id="rdGlow" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.22"/>'
        f'<stop offset="60%" stop-color="{t["accent"]}" stop-opacity="0.06"/>'
        f'<stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>'
        f'</radialGradient>'
        f'<linearGradient id="rdArc" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.65"/>'
        f'<stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>'
        f'</linearGradient>'
        '</defs>'
    )

    parts = [
        defs,
        f'<circle cx="{cx}" cy="{cy}" r="280" fill="url(#rdGlow)"/>',
    ]
    for idx, r in enumerate((88, 154, 224, 300)):
        op = 0.65 - idx * 0.14
        dash = ' stroke-dasharray="6 8"' if idx % 2 == 1 else ""
        parts.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["ring"]}" '
            f'stroke-width="1.6" opacity="{op:.2f}"{dash}/>'
        )

    wedge = f"M{cx} {cy} L{cx + 224} {cy} A224 224 0 0 0 {cx + 158} {cy - 158} Z"
    parts.append(f'<g class="rd-sweep"><path d="{wedge}" fill="url(#rdArc)" opacity="0.45"/></g>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{t["accent"]}"/>')

    for nx, ny, nr, dly in (
        (cx - 122, cy - 94, 5.5, "0.2s"),
        (cx + 158, cy - 110, 4.0, "0.6s"),
        (cx + 64, cy + 140, 5.0, "1.0s"),
        (cx - 196, cy + 92, 3.5, "1.3s"),
        (cx + 190, cy + 44, 6.5, "0.4s"),
    ):
        parts.append(
            f'<circle cx="{nx}" cy="{ny}" r="{nr}" fill="{t["accent"]}" class="rd-ping" '
            f'style="animation-delay:{dly}"/>'
        )

    parts.append(text(fm, "01 · cybersecurity & information systems audit", 20, 76, 132, t["accent"], track=0.04))
    parts.append(f'<g class="rd-name">{text(fn, NAME, sz, 72, 232, t["ink"], track=sz * -0.025)}</g>')
    parts.append(text(fm, "netscan  ·  packet capture  ·  soc & ids labs  ·  tétouan, ma", 18, 76, 294, t["mute"], track=0.04))
    parts.append(text(fm, "open to a cybersecurity internship", 17, 76, 332, t["accent2"], track=0.04))
    return "".join(parts)


CSS_SIG = """
.rd-sweep { transform-origin: 1190px 220px; animation: rdSpin 9s linear infinite; }
.rd-name { animation: rdIn .9s cubic-bezier(.22,1,.36,1) both; }
.rd-ping { animation: rdBlink 3.2s ease-in-out infinite; }
@keyframes rdSpin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
@keyframes rdIn { from { opacity: 0; transform: translateX(-16px); } to { opacity: 1; transform: translateX(0); } }
@keyframes rdBlink { 0%,100% { opacity: 0.35; } 50% { opacity: 1; } }
"""


# ==============================================================================
# 2. SOFT PILL BUTTONS (height=36)
# ==============================================================================
def build_buttons():
    fm = f_mono(600)
    btns = [
        ("portfolio", "Portfolio", True),
        ("cv", "CV", False),
        ("linkedin", "LinkedIn", False),
        ("hackthebox", "HackTheBox", False),
        ("email", "Email", False),
    ]
    bh = 44
    pad_x = 26
    for slug, label_txt, primary in btns:
        tw = width(fm, label_txt, 17, track=0.5)
        bw = max(112, int(tw + pad_x * 2))

        def draw_btn(t, _l=label_txt, _p=primary, _bw=bw):
            fill = t["accent"] if _p else t["pill"]
            stroke = t["accent"] if _p else t["ring"]
            ink = t["on_accent"] if _p else t["ink"]
            return (
                rrect(1.5, 1.5, _bw - 3, bh - 3, (bh - 3) / 2, fill=fill, stroke=stroke, sw=1.5)
                + text(fm, _l, 17, _bw / 2, bh / 2 + 6, ink, track=0.5, anchor="middle")
            )

        save(OUT, f"btn-{slug}", bw, bh, draw_btn, THEMES, label_txt, size=(int(bw * 36 / bh), 36))


# ==============================================================================
# 3. MAIN PROJECT — NetScan (1520 x 560, soft rounded surface + mint halo)
# ==============================================================================
def build_netscan():
    w, h = 1520, 560
    fn = f_unbd(500)
    fm = f_mono(400)
    fb = f_mono(600)

    shot_uri = image(NETSCAN_SHOT, 804, 444, quality=84) if NETSCAN_SHOT.exists() else None

    def draw(t):
        defs = (
            '<defs>'
            f'<radialGradient id="nsGlow" cx="18%" cy="28%" r="60%">'
            f'<stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{t["glow_op"]}"/>'
            f'<stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>'
            f'</radialGradient>'
            f'<clipPath id="nsShot"><rect x="676" y="58" width="796" height="444" rx="20"/></clipPath>'
            '</defs>'
        )
        parts = [
            defs,
            rrect(1, 1, w - 2, h - 2, 28, fill=t["surface"], stroke=t["ring"], sw=1.4),
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="28" fill="url(#nsGlow)"/>',
            # Left column
            text(fm, "featured project", 17, 56, 74, t["accent"], track=0.05),
            text(fn, "NetScan", 58, 52, 138, t["ink"], track=-0.03),
            text(fm, "unsupervised network anomaly detection", 17, 56, 174, t["mute"], track=0.03),
        ]

        stages = [
            ("Layer 01", "Per-packet forensic  ·  IF (c=0.05)", False),
            ("Layer 02", "5s behavioral window  ·  IF (c=0.02)", True),
            ("Live mode", "Calibrate 120s → alert-only monitor", False),
        ]
        y = 220
        for name, desc, hi in stages:
            fill = t["pill"]
            stroke = t["accent"] if hi else t["ring"]
            sw = 1.8 if hi else 1.2
            parts.append(rrect(52, y, 568, 72, 18, fill=fill, stroke=stroke, sw=sw))
            parts.append(f'<circle cx="84" cy="{y + 36}" r="5.5" fill="{t["accent"] if hi else t["mute"]}" opacity="{1 if hi else 0.55}"/>')
            parts.append(text(fb, name, 18, 108, y + 32, t["accent"] if hi else t["ink"], track=0.02))
            parts.append(text(fm, desc, 15, 108, y + 56, t["mute"], track=0.02))
            y += 90

        parts.append(text(fm, "python  ·  pyshark  ·  scapy  ·  scikit-learn  ·  streamlit", 14, 56, 514, t["mute"], track=0.04))

        # Right column: real NetScan dashboard screenshot inside a soft rounded frame
        if shot_uri:
            parts.append(f'<image href="{shot_uri}" x="676" y="58" width="796" height="444" clip-path="url(#nsShot)" preserveAspectRatio="xMidYMid slice"/>')
            parts.append(rrect(676, 58, 796, 444, 20, fill="none", stroke=t["ring"], sw=1.5))
        return "".join(parts)

    save(
        OUT, "netscan", w, h, draw, THEMES,
        "NetScan: two-layer Isolation Forest architecture (per-packet c=0.05, 5s behavioral window c=0.02, live calibrate-then-monitor alert-only) alongside the real Streamlit dashboard capture.",
    )


# ==============================================================================
# 4. SECONDARY LABS — Soft rounded cards with curved connectors (740 x 400)
# ==============================================================================
def build_soclab():
    w, h = 740, 400
    fn = f_unbd(500)
    fm = f_mono(400)
    fb = f_mono(600)

    def draw(t):
        defs = (
            '<defs>'
            f'<radialGradient id="slGlow" cx="85%" cy="18%" r="60%">'
            f'<stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{t["glow_op"]}"/>'
            f'<stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>'
            f'</radialGradient>'
            '</defs>'
        )
        parts = [
            defs,
            rrect(1, 1, w - 2, h - 2, 24, fill=t["surface"], stroke=t["ring"], sw=1.4),
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="24" fill="url(#slGlow)"/>',
            text(fm, "course work", 15, 36, 48, t["accent"], track=0.05),
            text(fn, "Segmented SOC", 26, 36, 86, t["ink"], track=-0.02),

            # Smooth curved flows
            curve_arrow(194, 224, 260, 162, t["ring"], 2.0),
            curve_arrow(194, 224, 260, 224, t["accent"], 2.0),
            curve_arrow(194, 224, 260, 286, t["ring"], 2.0),
            curve_arrow(416, 224, 474, 178, t["ring"], 2.0),
            curve_arrow(416, 224, 474, 268, t["accent"], 2.0),

            # Soft pill nodes
            rrect(36, 176, 158, 96, 20, fill=t["pill"], stroke=t["ring"], sw=1.4),
            text(fb, "pfSense", 18, 115, 220, t["ink"], anchor="middle"),
            text(fm, "firewall", 13, 115, 244, t["mute"], anchor="middle"),

            rrect(260, 138, 156, 48, 24, fill=t["pill"], stroke=t["ring"], sw=1.2),
            text(fb, "LAN", 15, 338, 168, t["ink"], anchor="middle"),

            rrect(260, 200, 156, 48, 24, fill=t["pill"], stroke=t["accent"], sw=1.6),
            text(fb, "DMZ", 15, 338, 230, t["accent"], anchor="middle"),

            rrect(260, 262, 156, 48, 24, fill=t["pill"], stroke=t["ring"], sw=1.2),
            text(fb, "Admin", 15, 338, 292, t["ink"], anchor="middle"),

            rrect(474, 144, 230, 68, 20, fill=t["pill"], stroke=t["ring"], sw=1.4),
            text(fb, "Suricata IDS", 16, 589, 176, t["ink"], anchor="middle"),
            text(fm, "inspection & rules", 12, 589, 196, t["mute"], anchor="middle"),

            rrect(474, 234, 230, 68, 20, fill=t["pill"], stroke=t["accent"], sw=1.8),
            text(fb, "Wazuh SIEM", 16, 589, 266, t["accent"], anchor="middle"),
            text(fm, "telemetry & alerts", 12, 589, 286, t["mute"], anchor="middle"),

            text(fm, "topology  ·  firewall  ·  ids rules  ·  triage", 13, 36, 362, t["mute"], track=0.04),
        ]
        return "".join(parts)

    save(
        OUT, "soclab", w, h, draw, THEMES,
        "Segmented SOC lab: pfSense firewall separating LAN, DMZ, and Admin subnets monitored by Suricata IDS feeding alerts to Wazuh SIEM.",
    )


def build_snort():
    w, h = 740, 400
    fn = f_unbd(500)
    fm = f_mono(400)
    fb = f_mono(600)

    def draw(t):
        defs = (
            '<defs>'
            f'<radialGradient id="snGlow" cx="85%" cy="22%" r="60%">'
            f'<stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{t["glow_op"]}"/>'
            f'<stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>'
            f'</radialGradient>'
            '</defs>'
        )
        parts = [
            defs,
            rrect(1, 1, w - 2, h - 2, 24, fill=t["surface"], stroke=t["ring"], sw=1.4),
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="24" fill="url(#snGlow)"/>',
            text(fm, "course work", 15, 36, 48, t["accent"], track=0.05),
            text(fn, "Snort IDS / IPS", 26, 36, 86, t["ink"], track=-0.02),

            curve_arrow(226, 186, 274, 186, t["ring"], 2.0),
            curve_arrow(466, 186, 514, 186, t["accent"], 2.0),

            rrect(36, 142, 190, 88, 22, fill=t["pill"], stroke=t["ring"], sw=1.4),
            text(fb, "Packet", 17, 131, 182, t["ink"], anchor="middle"),
            text(fm, "wireshark capture", 12, 131, 206, t["mute"], anchor="middle"),

            rrect(274, 142, 192, 88, 22, fill=t["pill"], stroke=t["ring"], sw=1.6),
            text(fb, "Match", 17, 370, 182, t["ink"], anchor="middle"),
            text(fm, "custom snort rule", 12, 370, 206, t["mute"], anchor="middle"),

            rrect(514, 142, 190, 88, 22, fill=t["accent"], stroke=t["accent"], sw=1.6),
            text(fb, "Drop", 17, 609, 182, t["on_accent"], anchor="middle"),
            text(fm, "alert + block", 12, 609, 206, t["on_accent"], anchor="middle"),

            rrect(36, 260, w - 72, 54, 18, fill=t["pill"], stroke=t["ring"], sw=1.2),
            text(fb, "drop tcp any any -> $HOME_NET any", 15, 58, 293, t["ink"]),
            text(fm, "(sid:1000001;)", 14, w - 58, 293, t["accent"], anchor="end"),

            text(fm, "custom signatures  ·  packet inspection  ·  tuning", 13, 36, 362, t["mute"], track=0.04),
        ]
        return "".join(parts)

    save(
        OUT, "snort", w, h, draw, THEMES,
        "Snort IDS/IPS lab: packet captured in Wireshark, matched against custom Snort rule, then dropped and alerted.",
    )


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    save(
        OUT, "signature", W_SIG, H_SIG, draw_signature, THEMES,
        "Mohamed Reda — Cybersecurity & IS Audit. Soft phosphor mint concentric radar rings and sweeping sonar arc beside Unbounded display type.",
        CSS_SIG,
    )
    build_buttons()
    build_netscan()
    build_soclab()
    build_snort()
    print("All Radar Sweep profile assets built.")


if __name__ == "__main__":
    main()

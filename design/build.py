"""Draws every image in Medreda-q's Minimalist Swiss Editorial profile README.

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

# Where NetScan's real dashboard screenshot lives on disk (optional fallback to diagram-only if missing)
NETSCAN_SHOT = HERE.parent.parent / "NetScan" / "assets" / "netscan_dashboard.png"

# Minimalist Swiss Editorial palette: stark monochrome + Signal Red
THEMES = {
    "dark": dict(
        bg="#0D1117",
        ink="#F4F4F0",
        mute="#8B929E",
        rule="#2A303B",
        band="#141923",
        accent="#FF3B30",
        on_accent="#FFFFFF",
    ),
    "light": dict(
        bg="#FFFFFF",
        ink="#111111",
        mute="#5A5F68",
        rule="#D9DCE2",
        band="#F4F5F7",
        accent="#D9261C",
        on_accent="#FFFFFF",
    ),
}

f_disp = lambda w=850, wd=96: Font("Archivo", wght=w, wdth=wd)
f_mono = lambda w=500: Font("JetBrainsMono", wght=w)


def line(x1, y1, x2, y2, color, sw=1.5, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<line{c} x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{color}" stroke-width="{sw:g}"{extra}/>'


def rect(x, y, w, h, fill="none", stroke="none", sw=1.5, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<rect{c} x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}"{extra}/>'


def arrow_h(x1, x2, y, color, sw=1.8):
    head = 7
    return (f'<path d="M{x1:g} {y:g} H{x2 - head:g} M{x2 - head - 2:g} {y - head + 2:g} '
            f'L{x2:g} {y:g} L{x2 - head - 2:g} {y + head - 2:g}" fill="none" '
            f'stroke="{color}" stroke-width="{sw:g}" stroke-linecap="square"/>')


# ==============================================================================
# 1. SIGNATURE — Signal Baseline (1520 x 420)
# ==============================================================================
W_SIG, H_SIG = 1520, 420
NAME_UPPER = "MOHAMED REDA"


def draw_signature(t):
    fn = f_disp(850, 96)
    fm = f_mono(500)
    fb = f_mono(700)

    parts = [
        line(72, 82, 1448, 82, t["rule"], 1.5, "sb-rule"),
        text(fb, "01", 20, 72, 62, t["accent"], track=0.04),
        text(fm, "MOHAMED REDA  ·  CYBERSECURITY & IS AUDIT", 18, 114, 62, t["mute"], track=0.08),
        text(fm, "TÉTOUAN, MA", 18, 1448, 62, t["mute"], track=0.08, anchor="end"),
    ]

    sz = fit(fn, NAME_UPPER, 1376, track=-0.035)
    parts.append(f'<g class="sb-name">{text(fn, NAME_UPPER, sz, 72, 224, t["ink"], track=sz * -0.035)}</g>')

    base_y = 358
    x_start, x_end = 72, 1448
    n_ticks = 48
    dx = (x_end - x_start) / (n_ticks - 1)
    spike_idx = 31

    parts.append(line(x_start, base_y, x_end, base_y, t["rule"], 1.5))

    heights = [16, 22, 14, 20, 18, 24, 15, 19, 21, 14, 23, 17, 16, 20, 15, 22]
    for i in range(n_ticks):
        x = x_start + i * dx
        if i == spike_idx:
            parts.append(
                f'<line class="sb-spike" pathLength="1" x1="{x:g}" y1="{base_y:g}" x2="{x:g}" y2="{base_y - 96:g}" '
                f'stroke="{t["accent"]}" stroke-width="5"/>'
            )
            parts.append(f'<circle class="sb-dot" cx="{x:g}" cy="{base_y - 96:g}" r="6" fill="{t["accent"]}"/>')
            parts.append(text(fb, "OUTLIER · 5s WINDOW", 18, x + 18, base_y - 84, t["accent"], track=0.07))
            parts.append(text(fm, "UNSUPERVISED ISOLATION FOREST", 15, x + 18, base_y - 58, t["mute"], track=0.06))
        else:
            bh = heights[i % len(heights)]
            delay = f"{i * 0.014:.3f}s"
            parts.append(
                f'<line class="sb-tick" style="animation-delay:{delay}" x1="{x:g}" y1="{base_y:g}" '
                f'x2="{x:g}" y2="{base_y - bh:g}" stroke="{t["mute"]}" stroke-width="2" opacity="0.65"/>'
            )

    parts.append(text(fm, "NORMAL TRAFFIC BASELINE", 15, x_start, 392, t["mute"], track=0.08))
    parts.append(text(fm, "ANOMALY DETECTED  [ + ]", 15, x_end, 392, t["accent"], track=0.08, anchor="end"))
    return "".join(parts)


CSS_SIG = """
.sb-rule { stroke-dasharray: 1400; stroke-dashoffset: 0; animation: sbDraw .9s cubic-bezier(.22,1,.36,1) both; }
.sb-name { animation: sbRise .85s cubic-bezier(.22,1,.36,1) both; }
.sb-tick { transform-box: fill-box; transform-origin: bottom center; animation: sbTick .55s ease-out both; }
.sb-spike { stroke-dasharray: 1 1.01; animation: sbSpike .7s .85s cubic-bezier(.16,1,.3,1) both; }
.sb-dot { transform-box: fill-box; transform-origin: center; animation: sbPop .45s 1.35s cubic-bezier(.34,1.56,.64,1) both; }
@keyframes sbDraw { from { stroke-dashoffset: 1400; } to { stroke-dashoffset: 0; } }
@keyframes sbRise { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: translateY(0); } }
@keyframes sbTick { from { opacity: 0; transform: scaleY(0.1); } to { opacity: 0.65; transform: scaleY(1); } }
@keyframes sbSpike { from { stroke-dasharray: 0 1.01; } to { stroke-dasharray: 1 1.01; } }
@keyframes sbPop { from { opacity: 0; transform: scale(0); } to { opacity: 1; transform: scale(1); } }
"""


# ==============================================================================
# 2. SWISS RECTANGULAR BUTTONS (height=36)
# ==============================================================================
def build_buttons():
    fb = f_mono(700)
    btns = [
        ("portfolio", "PORTFOLIO", True),
        ("cv", "CV", False),
        ("linkedin", "LINKEDIN", False),
        ("hackthebox", "HACKTHEBOX", False),
        ("email", "EMAIL", False),
    ]
    bh = 44
    pad_x = 24
    for slug, label_txt, primary in btns:
        tw = width(fb, label_txt, 17, track=1.6)
        bw = max(112, int(tw + pad_x * 2))

        def draw_btn(t, _l=label_txt, _p=primary, _bw=bw):
            fill = t["accent"] if _p else "none"
            stroke = t["accent"] if _p else t["rule"]
            ink = t["on_accent"] if _p else t["ink"]
            return (
                rect(1, 1, _bw - 2, bh - 2, fill=fill, stroke=stroke, sw=2)
                + text(fb, _l, 17, _bw / 2, bh / 2 + 6, ink, track=1.6, anchor="middle")
            )

        save(OUT, f"btn-{slug}", bw, bh, draw_btn, THEMES, label_txt.title(), size=(int(bw * 36 / bh), 36))


# ==============================================================================
# 3. MAIN PROJECT — NetScan (1520 x 560)
# ==============================================================================
def build_netscan():
    w, h = 1520, 560
    fn = f_disp(800, 96)
    fm = f_mono(500)
    fb = f_mono(700)

    shot_uri = None
    if NETSCAN_SHOT.exists():
        shot_uri = image(NETSCAN_SHOT, 800, 448, quality=84)

    def draw(t):
        parts = [
            line(0, 2, w, 2, t["ink"], 3),
            line(0, h - 2, w, h - 2, t["rule"], 1.5),
            # Left column: title + real 2-tier architecture from detection_engine.py
            text(fb, "02 / FEATURED PROJECT", 18, 0, 42, t["accent"], track=0.1),
            text(fn, "NETSCAN", 78, 0, 118, t["ink"], track=-0.03),
            text(fm, "UNSUPERVISED NETWORK ANOMALY DETECTION", 16, 0, 154, t["mute"], track=0.07),
            line(0, 180, 620, 180, t["rule"], 1.5),
        ]

        # Real pipeline stages from detection_engine.py & config.yaml
        tiers = [
            ("LAYER 01", "Per-Packet Forensic", "Length + Timestamp · IF (c=0.05)", False),
            ("LAYER 02", "5s Behavioral Window", "5 aggregate features · IF (c=0.02)", True),
            ("LIVE MODE", "Calibrate 120s → Monitor", "Alert-only · no auto-blocking", False),
        ]
        y = 212
        for code, heading, spec, hi in tiers:
            bar_color = t["accent"] if hi else t["rule"]
            parts.append(rect(0, y, 620, 82, fill=t["band"], stroke=bar_color, sw=2 if hi else 1.2))
            parts.append(rect(0, y, 6, 82, fill=bar_color))
            parts.append(text(fb, code, 14, 24, y + 30, t["accent"] if hi else t["mute"], track=0.1))
            parts.append(text(fb, heading.upper(), 21, 148, y + 32, t["ink"], track=0.04))
            parts.append(text(fm, spec, 15, 148, y + 60, t["mute"], track=0.03))
            y += 102

        parts.append(text(fm, "PYTHON · PYSHARK · SCAPY · SCIKIT-LEARN · STREAMLIT", 14, 0, h - 22, t["mute"], track=0.06))

        # Right column: real NetScan Streamlit dashboard screenshot in a crisp Swiss frame
        fx, fy, fw, fh = 680, 44, 840, 472
        parts.append(rect(fx, fy, fw, fh, fill=t["band"], stroke=t["rule"], sw=1.5))
        parts.append(rect(fx, fy, fw, 4, fill=t["accent"]))
        if shot_uri:
            parts.append(
                f'<image href="{shot_uri}" x="{fx + 18}" y="{fy + 20}" width="804" height="432" '
                f'preserveAspectRatio="xMidYMid slice"/>'
            )
            parts.append(rect(fx + 18, fy + 20, 804, 432, fill="none", stroke=t["rule"], sw=1))
        parts.append(text(fm, "REAL DASHBOARD CAPTURE  ·  STREAMLIT UI", 13, fx + fw, h - 22, t["mute"], track=0.06, anchor="end"))
        return "".join(parts)

    save(
        OUT, "netscan", w, h, draw, THEMES,
        "NetScan: two-layer Isolation Forest architecture (per-packet c=0.05, 5s behavioral window c=0.02, live calibrate-then-monitor alert-only) alongside the real Streamlit dashboard capture.",
    )


# ==============================================================================
# 4. SECONDARY LABS — Segmented SOC & Snort IDS/IPS (740 x 390 each)
# ==============================================================================
def build_soclab():
    w, h = 740, 390
    fm = f_mono(500)
    fb = f_mono(700)

    def draw(t):
        parts = [
            rect(1, 1, w - 2, h - 2, fill=t["band"], stroke=t["rule"], sw=1.5),
            line(0, 2, w, 2, t["ink"], 3),
            text(fb, "03 / COURSE WORK", 15, 28, 40, t["mute"], track=0.1),
            text(fb, "SEGMENTED SOC LAB", 24, 28, 76, t["ink"], track=0.04),
            line(28, 96, w - 28, 96, t["rule"], 1.2),

            # pfSense gateway
            rect(28, 134, 152, 168, fill="none", stroke=t["ink"], sw=2),
            text(fb, "PFSENSE", 19, 104, 206, t["ink"], track=0.06, anchor="middle"),
            text(fm, "FIREWALL", 13, 104, 232, t["mute"], track=0.08, anchor="middle"),
            text(fm, "RULES / ACL", 13, 104, 254, t["mute"], track=0.06, anchor="middle"),

            # 3 segments
            arrow_h(180, 240, 162, t["mute"]),
            arrow_h(180, 240, 218, t["mute"]),
            arrow_h(180, 240, 274, t["mute"]),

            rect(240, 138, 170, 48, fill="none", stroke=t["rule"], sw=1.5),
            text(fb, "LAN", 17, 325, 168, t["ink"], track=0.08, anchor="middle"),

            rect(240, 194, 170, 48, fill="none", stroke=t["accent"], sw=1.8),
            text(fb, "DMZ", 17, 325, 224, t["accent"], track=0.08, anchor="middle"),

            rect(240, 250, 170, 48, fill="none", stroke=t["rule"], sw=1.5),
            text(fb, "ADMIN", 17, 325, 280, t["ink"], track=0.08, anchor="middle"),

            # Suricata + Wazuh
            arrow_h(410, 470, 218, t["accent"]),
            rect(470, 138, 242, 72, fill="none", stroke=t["rule"], sw=1.5),
            text(fb, "SURICATA IDS", 17, 591, 172, t["ink"], track=0.06, anchor="middle"),
            text(fm, "INSPECTION & RULES", 12, 591, 194, t["mute"], track=0.06, anchor="middle"),

            rect(470, 226, 242, 72, fill="none", stroke=t["accent"], sw=2),
            text(fb, "WAZUH SIEM", 17, 591, 260, t["accent"], track=0.06, anchor="middle"),
            text(fm, "TELEMETRY & ALERTS", 12, 591, 282, t["mute"], track=0.06, anchor="middle"),

            line(28, 336, w - 28, 336, t["rule"], 1.2),
            text(fm, "TOPOLOGY · FIREWALL · IDS RULES · TRIAGE", 13, 28, 364, t["mute"], track=0.07),
        ]
        return "".join(parts)

    save(
        OUT, "soclab", w, h, draw, THEMES,
        "Segmented SOC lab: pfSense firewall separating LAN, DMZ, and ADMIN subnets monitored by Suricata IDS feeding alerts to Wazuh SIEM.",
    )


def build_snort():
    w, h = 740, 390
    fm = f_mono(500)
    fb = f_mono(700)

    def draw(t):
        parts = [
            rect(1, 1, w - 2, h - 2, fill=t["band"], stroke=t["rule"], sw=1.5),
            line(0, 2, w, 2, t["ink"], 3),
            text(fb, "04 / COURSE WORK", 15, 28, 40, t["mute"], track=0.1),
            text(fb, "SNORT IDS / IPS LAB", 24, 28, 76, t["ink"], track=0.04),
            line(28, 96, w - 28, 96, t["rule"], 1.2),

            # Inspection flow
            rect(28, 138, 196, 86, fill="none", stroke=t["rule"], sw=1.5),
            text(fb, "01 · PACKET", 16, 126, 174, t["ink"], track=0.06, anchor="middle"),
            text(fm, "WIRESHARK CAPTURE", 12, 126, 198, t["mute"], track=0.05, anchor="middle"),

            arrow_h(224, 272, 181, t["mute"]),

            rect(272, 138, 196, 86, fill="none", stroke=t["ink"], sw=2),
            text(fb, "02 · MATCH", 16, 370, 174, t["ink"], track=0.06, anchor="middle"),
            text(fm, "CUSTOM SNORT RULE", 12, 370, 198, t["mute"], track=0.05, anchor="middle"),

            arrow_h(468, 516, 181, t["accent"]),

            rect(516, 138, 196, 86, fill=t["accent"], stroke=t["accent"], sw=2),
            text(fb, "03 · DROP", 16, 614, 174, t["on_accent"], track=0.06, anchor="middle"),
            text(fm, "ALERT + BLOCK", 12, 614, 198, t["on_accent"], track=0.06, anchor="middle"),

            # Minimal rule line strip
            rect(28, 254, w - 56, 52, fill="none", stroke=t["rule"], sw=1.2),
            text(fb, "drop tcp any any -> $HOME_NET any", 16, 48, 286, t["ink"], track=0.02),
            text(fm, "(sid:1000001;)", 15, w - 48, 286, t["accent"], track=0.02, anchor="end"),

            line(28, 336, w - 28, 336, t["rule"], 1.2),
            text(fm, "CUSTOM SIGNATURES · PACKET INSPECTION · TUNING", 13, 28, 364, t["mute"], track=0.07),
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
        "Mohamed Reda — Cybersecurity & IS Audit. Calm traffic baseline grid with one Signal Red Isolation Forest outlier spike.",
        CSS_SIG,
    )
    build_buttons()
    build_netscan()
    build_soclab()
    build_snort()
    print("All Swiss editorial profile assets built.")


if __name__ == "__main__":
    main()

"""Draws every image in Medreda-q's profile README.

Design language: field dossier. Warm paper (light) or deep ink (dark),
square hairline frames, numbered sections, one signal-orange accent.
Nothing rounded, no glow, no gradients.

Run:
    python design/build.py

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
        ink="#F1EEE4",
        mute="#969B90",
        accent="#FF6B2C",
        on_accent="#15100C",
        rule="#2E332C",
        surface="#0F1210",
        panel="#151915",
    ),
    "light": dict(
        ink="#16190F",
        mute="#5D6357",
        accent="#C2410C",
        on_accent="#FFFFFF",
        rule="#D9D2C1",
        surface="#FAF7EF",
        panel="#F1ECDF",
    ),
}

f_disp = lambda w=800: Font("Archivo", wght=w, wdth=76)
f_mono = lambda w=400: Font("JetBrainsMono", wght=w)


def box(x, y, w, h, fill="none", stroke="none", sw=1.2, extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}"{extra}/>')


def line(x1, y1, x2, y2, stroke, sw=1, extra=""):
    return (f'<path d="M{x1:g} {y1:g} L{x2:g} {y2:g}" fill="none" '
            f'stroke="{stroke}" stroke-width="{sw:g}"{extra}/>')


def elbow(pts, stroke, sw=1.2, accent=False):
    d = "M" + " L".join(f"{x:g} {y:g}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw:g}" '
            f'stroke-linecap="square"{"" if not accent else " stroke-opacity=\"1\""}/>')


def ticks(x1, x2, y, color, step=80, major=6, minor=3):
    out, x = [], x1
    while x <= x2:
        h = major if (x - x1) % (step * 4) == 0 else minor
        out.append(line(x, y, x, y + h, color, 1))
        x += step
    return "".join(out)


def corner_ticks(x, y, w, h, color, ln=20, sw=2):
    return "".join([
        line(x, y, x + ln, y, color, sw), line(x, y, x, y + ln, color, sw),
        line(x + w - ln, y, x + w, y, color, sw), line(x + w, y, x + w, y + ln, color, sw),
        line(x, y + h - ln, x, y + h, color, sw), line(x, y + h, x + ln, y + h, color, sw),
        line(x + w - ln, y + h, x + w, y + h, color, sw), line(x + w, y + h - ln, x + w, y + h, color, sw),
    ])


# ==============================================================================
# 1. SIGNATURE — dossier masthead (1520 x 430)
# ==============================================================================
W_SIG, H_SIG = 1520, 430
NAME = "MOHAMED REDA"


def draw_signature(t):
    fn = f_disp(800)
    fm = f_mono(400)
    fm_b = f_mono(600)
    sz = fit(fn, NAME, 1408, track=-0.015)

    parts = [
        # ruler rules
        line(40, 54, 1480, 54, t["rule"], 1),
        ticks(40, 1480, 54, t["rule"]),
        line(40, 388, 1480, 388, t["rule"], 1),
        ticks(40, 1480, 388, t["rule"]),
        # masthead labels
        text(fm_b, "PROFILE / 01", 15, 40, 40, t["accent"], track=0.14),
        text(fm, "TÉTOUAN · MOROCCO", 15, 1480, 40, t["mute"], track=0.14, anchor="end"),
        # the name
        f'<g class="sig-name">{text(fn, NAME, sz, 36, 260, t["ink"], track=sz * -0.015)}</g>',
        # accent underline that draws in
        f'<g class="sig-rule">{line(40, 292, 760, 292, t["accent"], 5)}</g>',
        # captions
        f'<g class="sig-meta">'
        + text(fm, "PACKET CAPTURE  ·  SOC & IDS LABS  ·  PYTHON", 17, 40, 342, t["mute"], track=0.1)
        + text(fm_b, "OPEN TO A CYBERSECURITY INTERNSHIP", 17, 1480, 342, t["accent"], track=0.1, anchor="end")
        + text(fm, "CYBERSECURITY & INFORMATION SYSTEMS AUDIT — EST TÉTOUAN", 14, 40, 372, t["mute"], track=0.1)
        + "</g>",
    ]
    return "".join(parts)


CSS_SIG = """
.sig-name { animation: sigName 1.9s cubic-bezier(.16,1,.3,1) both; }
.sig-rule { transform-origin: 40px 292px; animation: sigRule 1.5s cubic-bezier(.16,1,.3,1) .3s both; }
.sig-meta { animation: sigMeta 1.1s ease-out .5s both; }
@keyframes sigName { from { opacity: 0; transform: translateY(26px); } to { opacity: 1; transform: translateY(0); } }
@keyframes sigRule { from { transform: scaleX(0); } to { transform: scaleX(1); } }
@keyframes sigMeta { from { opacity: 0; } to { opacity: 1; } }
"""


# ==============================================================================
# 2. SQUARE LABEL BUTTONS (height=36)
# ==============================================================================
def build_buttons():
    fm = f_mono(600)
    btns = [
        ("portfolio", "PORTFOLIO", True),
        ("cv", "CV", False),
        ("linkedin", "LINKEDIN", False),
        ("hackthebox", "HACKTHEBOX", False),
        ("email", "EMAIL", False),
    ]
    bh = 46
    pad_x = 22
    for slug, label_txt, primary in btns:
        tw = width(fm, label_txt, 13, track=0.14)
        bw = max(112, int(tw + pad_x * 2))

        def draw_btn(t, _l=label_txt, _p=primary, _bw=bw):
            fill = t["accent"] if _p else "none"
            stroke = t["accent"] if _p else t["rule"]
            ink = t["on_accent"] if _p else t["ink"]
            return (
                box(1, 1, _bw - 2, bh - 2, fill=fill, stroke=stroke, sw=1.4)
                + box(8, bh / 2 - 3, 6, 6, fill=ink if _p else t["accent"])
                + text(fm, _l, 13, _bw / 2 + 7, bh / 2 + 5, ink, track=0.14, anchor="middle")
            )

        save(OUT, f"btn-{slug}", bw, bh, draw_btn, THEMES, label_txt,
             size=(int(bw * 36 / bh), 36))


# ==============================================================================
# 3. MAIN PROJECT — NetScan (1520 x 584)
# ==============================================================================
def build_netscan():
    w, h = 1520, 584
    fn = f_disp(800)
    fm = f_mono(400)
    fb = f_mono(600)

    shot_uri = image(NETSCAN_SHOT, 1208, 678, quality=84) if NETSCAN_SHOT.exists() else None

    def draw(t):
        parts = [
            box(1, 1, w - 2, h - 2, fill=t["surface"], stroke=t["rule"], sw=1.4),
            # header rail
            text(fb, "01", 16, 48, 62, t["accent"], track=0.1),
            text(fm, "FEATURED PROJECT / NETWORK SECURITY", 15, 84, 62, t["mute"], track=0.12),
            text(fm, "MEDREDA-Q", 13, 828, 62, t["mute"], track=0.12, anchor="end"),
            line(48, 84, 828, 84, t["rule"], 1),

            text(fn, "NETSCAN", 68, 44, 156, t["ink"], track=-0.02),
            text(fm, "UNSUPERVISED NETWORK ANOMALY DETECTION", 16, 48, 194, t["mute"], track=0.1),
        ]

        stages = [
            ("LAYER 01", "Per-packet forensic  ·  Isolation Forest  c=0.05", False),
            ("LAYER 02", "5s behavioral window  ·  Isolation Forest  c=0.02", False),
            ("LIVE MODE", "Calibrate 120s → alert-only monitor", True),
        ]
        y = 248
        for name, desc, hi in stages:
            col = t["accent"] if hi else t["ink"]
            parts.append(box(48, y - 14, 8, 8, fill=t["accent"] if hi else t["rule"]))
            parts.append(text(fb, name, 15, 72, y - 4, col, track=0.12))
            parts.append(text(fm, desc, 14, 72, y + 20, t["mute"], track=0.02))
            parts.append(line(48, y + 42, 828, y + 42, t["rule"], 1))
            y += 72

        parts += [
            text(fm, "PYTHON · PYSHARK · SCAPY · SCIKIT-LEARN · STREAMLIT", 13, 48, 500, t["mute"], track=0.1),
            # screenshot, square frame with corner brackets
            box(868, 124, 604, 340, fill=t["panel"], stroke=t["rule"], sw=1.2),
            corner_ticks(868, 124, 604, 340, t["accent"]),
            text(fm, "DASHBOARD / LIVE CAPTURE", 12, 868, 490, t["mute"], track=0.12),
        ]
        if shot_uri:
            parts.append(f'<image href="{shot_uri}" x="868" y="124" width="604" height="340" '
                         f'preserveAspectRatio="xMidYMid slice"/>')
            parts.append(box(868, 124, 604, 340, fill="none", stroke=t["rule"], sw=1.2))
        return "".join(parts)

    save(OUT, "netscan", w, h, draw, THEMES,
         "NetScan: two-layer Isolation Forest architecture (per-packet c=0.05, 5s behavioral window "
         "c=0.02, live calibrate-then-monitor) and the real Streamlit dashboard.")


# ==============================================================================
# 4. LAB SHEETS (740 x 392) — square frame, numbered, right-angle topology
# ==============================================================================
def card_head(t, index, tag, title, fm, fb, fn):
    return (
        text(fb, index, 14, 32, 46, t["accent"], track=0.1)
        + text(fm, tag, 13, 62, 46, t["mute"], track=0.12)
        + text(fm, "COURSE WORK", 13, 708, 46, t["mute"], track=0.12, anchor="end")
        + line(32, 64, 708, 64, t["rule"], 1)
        + text(fn, title, 30, 30, 104, t["ink"], track=-0.01)
    )


def build_soclab():
    w, h = 740, 392
    fn = f_disp(800)
    fm = f_mono(400)
    fb = f_mono(600)

    def draw(t):
        parts = [
            box(1, 1, w - 2, h - 2, fill=t["surface"], stroke=t["rule"], sw=1.4),
            card_head(t, "02", "SOC / SEGMENTATION", "SEGMENTED SOC", fm, fb, fn),
            # firewall
            box(32, 176, 132, 68, fill=t["panel"], stroke=t["ink"], sw=1.6),
            text(fb, "pfSense", 15, 98, 206, t["ink"], anchor="middle"),
            text(fm, "FIREWALL", 10, 98, 226, t["mute"], track=0.1, anchor="middle"),
            # subnets
            box(268, 156, 136, 40, fill=t["panel"], stroke=t["rule"], sw=1.2),
            box(268, 154, 136, 44, fill=t["panel"], stroke=t["rule"], sw=1.2),
            text(fb, "LAN", 14, 336, 182, t["ink"], track=0.06, anchor="middle"),
            box(268, 212, 136, 44, fill=t["panel"], stroke=t["accent"], sw=1.8),
            text(fb, "DMZ", 14, 336, 240, t["accent"], track=0.06, anchor="middle"),
            box(268, 270, 136, 44, fill=t["panel"], stroke=t["rule"], sw=1.2),
            text(fb, "ADMIN", 14, 336, 298, t["ink"], track=0.06, anchor="middle"),
            # sensors
            box(512, 148, 196, 56, fill=t["panel"], stroke=t["rule"], sw=1.4),
            text(fb, "Suricata", 14, 610, 172, t["ink"], anchor="middle"),
            text(fm, "IDS · RULES", 10, 610, 190, t["mute"], track=0.1, anchor="middle"),
            box(512, 248, 196, 56, fill=t["panel"], stroke=t["accent"], sw=1.6),
            text(fb, "Wazuh", 14, 610, 272, t["accent"], anchor="middle"),
            text(fm, "SIEM · ALERTS", 10, 610, 290, t["mute"], track=0.1, anchor="middle"),
            # right-angle wiring
            elbow([(164, 210), (216, 210), (216, 176), (268, 176)], t["rule"]),
            elbow([(164, 210), (216, 210), (216, 234), (268, 234)], t["accent"], 1.8),
            elbow([(164, 210), (216, 210), (216, 292), (268, 292)], t["rule"]),
            elbow([(404, 234), (458, 234), (458, 176), (512, 176)], t["rule"]),
            elbow([(404, 234), (458, 234), (458, 276), (512, 276)], t["accent"], 1.8),
            line(32, 344, 708, 344, t["rule"], 1),
            text(fm, "TOPOLOGY · FIREWALL · IDS RULES · TRIAGE", 11, 32, 370, t["mute"], track=0.1),
            text(fm, "4 SUBNETS", 11, 708, 370, t["accent"], track=0.1, anchor="end"),
        ]
        return "".join(parts)

    save(OUT, "soclab", w, h, draw, THEMES,
         "Segmented SOC lab: pfSense firewall separating LAN, DMZ and Admin subnets, "
         "Suricata IDS inspection and Wazuh SIEM alerts.")


def build_snort():
    w, h = 740, 392
    fn = f_disp(800)
    fm = f_mono(400)
    fb = f_mono(600)

    def arrow(x1, x2, y, color):
        return (line(x1, y, x2 - 8, y, color, 1.6)
                + f'<path d="M{x2 - 9:g} {y - 4:g} L{x2:g} {y:g} L{x2 - 9:g} {y + 4:g}" '
                  f'fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="square"/>')

    def draw(t):
        parts = [
            box(1, 1, w - 2, h - 2, fill=t["surface"], stroke=t["rule"], sw=1.4),
            card_head(t, "03", "IDS / INLINE", "SNORT IDS·IPS", fm, fb, fn),
            box(32, 168, 178, 76, fill=t["panel"], stroke=t["rule"], sw=1.4),
            text(fb, "PACKET", 15, 76, 198, t["ink"], track=0.08),
            text(fm, "WIRESHARK CAPTURE", 10, 76, 218, t["mute"], track=0.08),
            box(282, 168, 178, 76, fill=t["panel"], stroke=t["rule"], sw=1.6),
            text(fb, "MATCH", 15, 326, 198, t["ink"], track=0.08),
            text(fm, "CUSTOM RULE", 10, 326, 218, t["mute"], track=0.08),
            box(532, 168, 176, 76, fill=t["accent"], stroke=t["accent"], sw=1.6),
            text(fb, "DROP", 15, 576, 198, t["on_accent"], track=0.08),
            text(fm, "ALERT + BLOCK", 10, 576, 218, t["on_accent"], track=0.08),
            arrow(210, 282, 206, t["mute"]),
            arrow(460, 532, 206, t["accent"]),
            line(32, 288, 708, 288, t["rule"], 1),
            text(fm, "drop tcp any any -> $HOME_NET any", 13, 32, 318, t["ink"]),
            text(fm, "sid:1000001", 12, 708, 318, t["accent"], anchor="end"),
            line(32, 344, 708, 344, t["rule"], 1),
            text(fm, "SIGNATURES · PACKET INSPECTION · TUNING", 11, 32, 370, t["mute"], track=0.1),
            text(fm, "IPS MODE", 11, 708, 370, t["accent"], track=0.1, anchor="end"),
        ]
        return "".join(parts)

    save(OUT, "snort", w, h, draw, THEMES,
         "Snort IDS/IPS lab: packet captured in Wireshark, matched against a custom Snort rule, "
         "then dropped and alerted.")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    save(OUT, "signature", W_SIG, H_SIG, draw_signature, THEMES,
         "Mohamed Reda — Cybersecurity and Information Systems Audit. Packet capture, SOC and IDS labs. "
         "Tétouan, Morocco.", CSS_SIG)
    build_buttons()
    build_netscan()
    build_soclab()
    build_snort()
    print("All dossier profile assets built.")


if __name__ == "__main__":
    main()

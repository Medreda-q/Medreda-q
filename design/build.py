"""Draws every image in this profile README.

Run:  python design/build.py
Needs: fonttools, uharfbuzz, pillow  (see design/requirements.txt)

Sources live here so a word in the art can be changed later:
  design/svgkit.py   drawing helpers
  design/fonts/      bundled open-licence fonts, each with its -OFL.txt
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import svgkit  # noqa: E402
from svgkit import Font, text, outline, fit, width, save, svg  # noqa: E402

svgkit.FONTS = HERE / "fonts"
OUT = HERE.parent / "assets"

INK, MUTE, LINE = "ink", "mute", "line"
A, B = "accent", "accent2"
CARD, EDGE = "card", "edge"

THEMES = {
    "dark": dict(ink="#EDF2F7", mute="#7D8798", line="#232C38", accent="#9FEF00",
                 accent2="#57A9FF", card="#0E141C", edge="#1F2833", on="#0B1220"),
    "light": dict(ink="#0B1220", mute="#5B6470", line="#DEE4EB", accent="#4E8F00",
                  accent2="#1F6FEB", card="#F7F9FB", edge="#E2E8EF", on="#FFFFFF"),
}

display = lambda w=800, wd=100: Font("Archivo", wght=w, wdth=wd)
mono = lambda w=500: Font("JetBrainsMono", wght=w)
wide = lambda w=700: Font("Unbounded", wght=w)


# ---------- small shapes ----------
def rrect(x, y, w, h, r, fill="none", stroke="none", sw=1.5, extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" ry="{r:g}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}"{extra}/>')


def rule(x1, x2, y, color, t=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:g}" y1="{y:g}" x2="{x2:g}" y2="{y:g}" stroke="{color}" '
            f'stroke-width="{t:g}"{d}/>')


def hline(x, y, h, color, t=1.5):
    return (f'<line x1="{x + .5 * t:g}" y1="{y:g}" x2="{x + .5 * t:g}" y2="{y + h:g}" '
            f'stroke="{color}" stroke-width="{t:g}"/>')


def corners(x, y, w, h, color, s=26, t=2.5):
    out = []
    for cx, cy, dx, dy in ((x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)):
        out.append(f'<path d="M{cx:g} {cy + dy * s:g} V{cy:g} H{cx + dx * s:g}" fill="none" '
                   f'stroke="{color}" stroke-width="{t:g}"/>')
    return "".join(out)


def arrow(x1, x2, y, color, t=1.6):
    head = 7
    return (f'<path d="M{x1:g} {y:g} H{x2 - head:g} M{x2 - head - 2:g} {y - head + 2:g} L{x2:g} {y:g} '
            f'L{x2 - head - 2:g} {y + head - 2:g}" fill="none" stroke="{color}" '
            f'stroke-width="{t:g}" stroke-linecap="round"/>')


def dot(x, y, r, color, ring=None):
    s = f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{color}"/>'
    if ring:
        s += f'<circle cx="{x:g}" cy="{y:g}" r="{r * 2.6:g}" fill="none" stroke="{color}" stroke-width="1" opacity=".45"/>'
    return s


def grain(w, h, color, step=26, r=1.1, opacity=".18"):
    """A faint dot grid: the texture the whole page shares."""
    pts = []
    y = step
    while y < h:
        x = step
        while x < w:
            pts.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}"/>')
            x += step
        y += step
    return f'<g fill="{color}" opacity="{opacity}">{"".join(pts)}</g>'


def label(f, s, size, x, y, fill, track=0.06, anchor="start"):
    return text(f, s.upper(), size, x=x, y=y, fill=fill, track=track, anchor=anchor)


# ---------- 1. signature ----------
W1, H1 = 1520, 420
NAME = "MOHAMED REDA"


def signature(t):
    name_size = fit(display(), NAME, 1350, track=-0.035)
    base = 292
    inks = text(display(), NAME, name_size, x=86, y=base, fill=t[INK], track=-0.035)
    lit = text(display(), NAME, name_size, x=86, y=base, fill=t[A], track=-0.035)

    body = [grain(W1, H1, t[MUTE], step=38, r=1.0, opacity=".22")]
    body.append(label(mono(), "cybersecurity · information systems audit", 21, 86, 74, t[MUTE], .16))
    body.append(label(mono(), "tétouan, ma", 21, 1434, 74, t[MUTE], .16, "end"))
    body.append(rule(86, 1434, 96, t[LINE], 1.2))

    body.append(inks)
    # a scan passes over the letters: they light, then settle back to ink
    body.append(f'<g class="lit">{lit}</g>')
    body.append(f'<rect class="scan" x="0" y="56" width="3" height="{H1 - 140}" fill="{t[A]}" opacity=".6"/>')

    # packet timeline under the name
    ty = 336
    body.append(rule(86, 1434, ty, t[LINE], 1.2))
    steps = [("capture", 0.0), ("detect", 0.42), ("verdict", 0.68), ("respond", 1.0)]
    for word, at in steps:
        x = 86 + at * 1348
        anchor = "start" if at < 0.01 else ("end" if at > 0.99 else "middle")
        lit_here = word in ("detect", "verdict")
        body.append(dot(x, ty, 4.5, t[A] if lit_here else t[MUTE]))
        body.append(text(mono(), word, 22, x=x + (-10 if anchor == "end" else (10 if anchor == "start" else 0)),
                         y=ty + 34, fill=t[A] if lit_here else t[MUTE], track=.04, anchor=anchor))
    body.append(text(mono(), "soc analysis · network security · threat hunting",
                     23, x=86, y=ty + 62, fill=t[MUTE], track=.03))
    return "".join(body)


SIGN_CSS = (
    "@keyframes wipe{0%{clip-path:inset(0 100% 0 0);opacity:1}"
    "62%{clip-path:inset(0 0 0 0);opacity:1}100%{clip-path:inset(0 0 0 0);opacity:0}}"
    "@keyframes sweep{0%{transform:translateX(-40px);opacity:0}8%{opacity:1}"
    "70%{transform:translateX(1533px);opacity:1}78%,100%{transform:translateX(1533px);opacity:0}}"
    ".lit{clip-path:inset(0 100% 0 0);animation:wipe 4s cubic-bezier(.4,0,.2,1) both}"
    ".scan{animation:sweep 4s cubic-bezier(.4,0,.2,1) both}"
)


# ---------- 2. main project: NetScan ----------
W2, H2 = 1200, 660


def netscan(t):
    b = [rrect(2, 2, W2 - 4, H2 - 4, 22, t[CARD], t[EDGE], 1.6), grain(W2, H2, t[MUTE], 30, 1.0, ".10")]
    b.append(corners(26, 26, W2 - 52, H2 - 52, t[A], 30, 2.6))
    b.append(text(display(800, 96), "NetScan", 74, x=60, y=118, fill=t[INK], track=-.02))
    b.append(label(mono(), "ml-powered network intrusion detection", 20, 60, 156, t[MUTE], .14))
    b.append(label(mono(), "01 / main project", 20, W2 - 60, 84, t[MUTE], .14, "end"))
    b.append(rule(60, W2 - 60, 186, t[LINE], 1.2))

    # pipeline
    yb, hb = 216, 92
    boxes = [(60, 330, "raw packets", "live capture"),
             (435, 300, "features", "session shape"),
             (785, 355, "model", "unsupervised")]
    for i, (x, w, big, small) in enumerate(boxes):
        b.append(rrect(x, yb, w, hb, 14, "none", t[EDGE], 1.6))
        b.append(text(display(700, 100), big, 34, x=x + 26, y=yb + 46, fill=t[INK], track=-.01))
        b.append(text(mono(), small, 18, x=x + 26, y=yb + 74, fill=t[MUTE], track=.05))
        if i < len(boxes) - 1:
            nx = boxes[i + 1][0]
            b.append(arrow(x + w + 14, nx - 14, yb + hb / 2, t[MUTE]))

    # chart panel with the anomaly spike
    px, py, pw, ph = 60, 348, W2 - 120, 200
    b.append(rrect(px, py, pw, ph, 16, "none", t[EDGE], 1.4))
    for i in range(1, 4):
        b.append(rule(px + 18, px + pw - 18, py + i * ph / 4, t[LINE], 1, dash="2 7"))
    base_y = py + ph - 42
    xs = [px + 24 + i * (pw - 48) / 26 for i in range(27)]
    line = " ".join(f"{x:.1f},{base_y:.1f}" for x in xs)
    b.append(f'<polyline points="{line}" fill="none" stroke="{t[MUTE]}" stroke-width="2.4" opacity=".7"/>')
    sx = xs[18]
    b.append(f'<polyline points="{xs[17]:.1f},{base_y:.1f} {sx:.1f},{base_y:.1f} {sx + 9:.1f},{py + 40:.1f} '
             f'{sx + 18:.1f},{base_y - 26:.1f} {xs[20]:.1f},{base_y - 8:.1f} {xs[23]:.1f},{base_y:.1f}" '
             f'fill="none" stroke="{t[A]}" stroke-width="3.4" stroke-linejoin="round"/>')
    b.append(dot(sx + 9, py + 40, 6, t[A], ring=True))
    b.append(f'<rect x="{sx + 26:.1f}" y="{py + 22:.1f}" width="196" height="44" rx="10" fill="{t[A]}"/>')
    b.append(text(mono(700), "ANOMALY", 20, x=sx + 46, y=py + 50, fill=t["on"], track=.12))
    b.append(label(mono(), "syn flood · no signature needed", 18, sx + 26, py + 92, t[A], .06))
    b.append(label(mono(), "time", 17, px + pw - 22, py + ph - 12, t[MUTE], .12, "end"))
    b.append(text(mono(), "python · scikit-learn · scapy", 19, x=60, y=H2 - 52, fill=t[MUTE], track=.06))
    return "".join(b)


# ---------- 3. SOC lab card ----------
W3, H3 = 760, 430


def soclab(t):
    b = [rrect(2, 2, W3 - 4, H3 - 4, 20, t[CARD], t[EDGE], 1.6), grain(W3, H3, t[MUTE], 28, 1.0, ".10")]
    b.append(corners(22, 22, W3 - 44, H3 - 44, t[B], 22, 2.2))
    b.append(text(display(800, 100), "Segmented SOC", 40, x=48, y=92, fill=t[INK], track=-.015))
    b.append(label(mono(), "pfsense · suricata · wazuh", 17, 48, 124, t[MUTE], .1))
    b.append(rule(48, W3 - 48, 150, t[LINE], 1.1))

    lanes = [("lan", 196, t[MUTE]), ("dmz", 250, t[MUTE]), ("admin", 304, t[A])]
    for name, y, col in lanes:
        b.append(f'<path d="M150 {y:g} H560" stroke="{col}" stroke-width="1.8" opacity=".55"/>')
        b.append(dot(150, y, 5, col))
        b.append(text(mono(), name, 17, x=150, y=y - 12, fill=col, track=.12))
    b.append(f'<path d="M560 196 V304" stroke="{t[MUTE]}" stroke-width="1.8" opacity=".55"/>')
    b.append(rrect(48, 178, 66, 144, 10, "none", t[B], 1.6))
    b.append(text(mono(700), "fw", 18, x=81, y=258, fill=t[B], track=.1, anchor="middle"))

    b.append(rrect(578, 186, 134, 128, 12, "none", t[EDGE], 1.6))
    b.append(text(mono(700), "SIEM", 19, x=645, y=232, fill=t[INK], track=.1, anchor="middle"))
    b.append(dot(645, 262, 6, t[A], ring=True))
    b.append(text(mono(), "alerts", 15, x=645, y=296, fill=t[MUTE], track=.06, anchor="middle"))
    b.append(text(mono(), "telemetry in · one queue out", 17, x=48, y=H3 - 34, fill=t[MUTE], track=.05))
    return "".join(b)


# ---------- 4. Snort card ----------
W4, H4 = 760, 430


def snort(t):
    b = [rrect(2, 2, W4 - 4, H4 - 4, 20, t[CARD], t[EDGE], 1.6), grain(W4, H4, t[MUTE], 28, 1.0, ".10")]
    b.append(corners(22, 22, W4 - 44, H4 - 44, t[A], 22, 2.2))
    b.append(text(display(800, 100), "Rule to alert", 40, x=48, y=92, fill=t[INK], track=-.015))
    b.append(label(mono(), "snort ids / ips lab", 17, 48, 124, t[MUTE], .1))
    b.append(rule(48, W4 - 48, 150, t[LINE], 1.1))

    # the rule, in a code strip
    b.append(rrect(48, 178, W4 - 96, 88, 10, "none", t[EDGE], 1.4))
    b.append(text(mono(), 'alert tcp any any -> $HOME_NET', 17, x=68, y=212, fill=t[MUTE], track=.01))
    b.append(text(mono(), '(msg:"custom rule"; sid:1000001;)', 17, x=68, y=242, fill=t[A], track=.01))

    for i, (word, x, col, filled) in enumerate((("inspect", 48, t[MUTE], False),
                                                ("match", 288, t[A], True),
                                                ("drop + alert", 528, t[B], False))):
        b.append(rrect(x, 306, 184, 54, 12, t[A] if filled else "none",
                       "none" if filled else t[EDGE], 1.6))
        b.append(text(mono(700 if filled else 500), word, 18,
                      x=x + 92, y=340, fill=t["on"] if filled else t[INK], track=.06, anchor="middle"))
        if i < 2:
            b.append(arrow(x + 194, x + 278, 333, t[MUTE]))
    return "".join(b)


# ---------- 5. link buttons ----------
BH = 76  # drawn at 2x, shown at height 38


def button(word, t, filled=False, wide_=0):
    f = mono(700)
    size = 24
    tw = width(f, word.upper(), size, track=.06)
    w = int(tw + 96 + (26 if not filled else 0) + wide_)
    fill = t[A] if filled else "none"
    stroke = "none" if filled else t[EDGE]
    ink = t["on"] if filled else t[INK]
    b = [rrect(1.5, 1.5, w - 3, BH - 3, 14, fill, stroke, 2)]
    b.append(text(f, word.upper(), size, x=44, y=BH / 2 + 8, fill=ink, track=.06))
    ax = w - 48
    b.append(f'<path d="M{ax - 14:g} {BH / 2:g} H{ax:g} M{ax - 6:g} {BH / 2 - 6:g} L{ax:g} {BH / 2:g} '
             f'L{ax - 6:g} {BH / 2 + 6:g}" fill="none" stroke="{ink if filled else t[MUTE]}" '
             f'stroke-width="2" stroke-linecap="round"/>')
    return "".join(b), w


BUTTONS = [("portfolio", True), ("cv", False), ("linkedin", False),
           ("hackthebox", False), ("email", False)]


def build():
    save(OUT, "signature", W1, H1, signature, THEMES,
         "Mohamed Reda — cybersecurity and information systems audit", css=SIGN_CSS)
    save(OUT, "netscan", W2, H2, netscan, THEMES, "NetScan: packets, features, unsupervised model, anomaly on a traffic chart")
    save(OUT, "soclab", W3, H3, soclab, THEMES, "SOC lab: pfSense firewall, three network lanes, SIEM alerts")
    save(OUT, "snort", W4, H4, snort, THEMES, "Snort lab: a custom rule, a match, drop and alert")
    for word, filled in BUTTONS:
        drawn = {k: button(word, THEMES[k], filled) for k in THEMES}
        w = drawn["dark"][1]
        save(OUT, f"btn-{word}", w, BH,
             lambda t, w=w, word=word, filled=filled: button(word, t, filled)[0],
             THEMES, word.capitalize(), size=(w // 2, BH // 2))


if __name__ == "__main__":
    build()

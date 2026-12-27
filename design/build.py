"""Draws the terminal-style art for Medreda-q's profile README.

Look: a phosphor terminal. ASCII banners, scanlines, one green accent,
coloured tool names. The light theme is the same screen printed on paper.

Run:
    python design/build.py
"""
import sys
from pathlib import Path

import pyfiglet

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import svgkit  # noqa: E402
from svgkit import Font, text, width, save  # noqa: E402

svgkit.FONTS = HERE / "fonts"
OUT = HERE.parent / "assets"

THEMES = {
    "dark": dict(
        surface="#070B08",
        panel="#0C130E",
        ink="#D6E2D3",
        mute="#6C7F6B",
        rule="#203024",
        accent="#8BFF6A",
        accent2="#FF6B6B",
        accent3="#B98BFF",
        accent4="#67E8F9",
        on_accent="#06120A",
    ),
    "light": dict(
        surface="#F3F0E4",
        panel="#E9E5D4",
        ink="#0F1410",
        mute="#5A6657",
        rule="#CFC9B4",
        accent="#166534",
        accent2="#B42318",
        accent3="#6B3FA0",
        accent4="#0E6E8A",
        on_accent="#F3F0E4",
    ),
}

TOOL_HUES = ("accent", "accent4", "accent2", "accent3")

f_mono = lambda w=400: Font("JetBrainsMono", wght=w)


def fig(word, font="small"):
    return [l for l in pyfiglet.figlet_format(word, font=font).rstrip("\n").split("\n")]


def box(x, y, w, h, fill="none", stroke="none", sw=1.2, extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}"{extra}/>')


def line(x1, y1, x2, y2, stroke, sw=1, extra=""):
    return (f'<path d="M{x1:g} {y1:g} L{x2:g} {y2:g}" fill="none" '
            f'stroke="{stroke}" stroke-width="{sw:g}"{extra}/>')


def art(font, lines, size, x, y, lh, color):
    """Draws ASCII art as real glyph outlines. color: a fill, or fn(row, col, ch)."""
    adv = width(font, "M", size)
    out = []
    for r, row in enumerate(lines):
        for c, ch in enumerate(row):
            if ch == " ":
                continue
            fill = color(r, c, ch) if callable(color) else color
            out.append(text(font, ch, size, x + c * adv, y + r * lh, fill))
    cols = max(len(l) for l in lines)
    return "".join(out), cols * adv


def scanlines(t, w, h):
    pat = (f'<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
           f'<rect width="4" height="2" fill="{t["ink"]}" opacity="0.05"/></pattern>')
    return pat + f'<rect class="scan" width="{w}" height="{h}" fill="url(#scan)"/>'


def chrome(t, title, right, w=1520):
    fm = f_mono(400)
    return (
        box(0, 0, w, 42, fill=t["panel"])
        + line(0, 42, w, 42, t["rule"], 1)
        + box(20, 16, 10, 10, fill=t["accent2"])
        + box(38, 16, 10, 10, fill=t["accent3"])
        + box(56, 16, 10, 10, fill=t["accent4"])
        + text(fm, title, 13, 82, 27, t["mute"], track=0.04)
        + text(fm, right, 12, w - 24, 27, t["mute"], track=0.1, anchor="end")
    )


# ==============================================================================
# 1. SIGNATURE — a terminal boot screen (1520 x 476)
# ==============================================================================
W_SIG, H_SIG = 1520, 476
NAME_ART = fig("MOHAMED REDA", "standard")


def draw_signature(t):
    fm = f_mono(400)
    fb = f_mono(700)

    cols = max(len(l) for l in NAME_ART)
    size = 1404 / (cols * width(fm, "M", 1000) / 1000)
    lh = size * 1.12
    top = 94

    def name_color(r, c, ch):
        h = (r * 37 + c * 11) % 41
        if h == 0:
            return t["accent2"]
        if h in (1, 2):
            return t["accent4"]
        return t["accent"]

    name, _ = art(fm, NAME_ART, size, 46, top + size, lh, name_color)
    prompt_y = top + len(NAME_ART) * lh + 52

    parts = [
        box(0, 0, W_SIG, H_SIG, fill=t["surface"]),
        chrome(t, "medreda@tetouan: ~/profile", "SESSION 01 / READ ONLY"),
        f'<g class="boot">{name}</g>',
        # prompt
        text(fb, "$ whoami", 20, 46, prompt_y, t["accent"], track=0.02),
        text(fm, "-> mohamed reda // cybersecurity & information systems audit", 16,
             46 + width(fb, "$ whoami", 20, 0.02) + 26, prompt_y, t["mute"], track=0.02),
        f'<rect class="cursor" x="{46 + width(fb, "$ whoami", 20, 0.02) + 14:g}" '
        f'y="{prompt_y - 17:g}" width="11" height="21" fill="{t["accent"]}"/>',
        # warning strip
        box(40, 402, W_SIG - 80, 36, fill=t["accent2"]),
        text(fb, "!! OPEN TO A CYBERSECURITY INTERNSHIP  --  TETOUAN, MOROCCO !!", 14,
             W_SIG / 2, 426, t["on_accent"], track=0.14, anchor="middle"),
        # footer
        text(fm, "[ design/build.py ]", 12, 40, 460, t["mute"], track=0.1),
        text(fm, "PROFILE v2026.12", 12, W_SIG - 40, 460, t["mute"], track=0.1, anchor="end"),
        scanlines(t, W_SIG, H_SIG),
    ]
    return "".join(parts)


CSS_SIG = """
.boot { animation: boot 1.1s ease-out both; }
.cursor { animation: blink 1.05s steps(1, end) infinite; }
.scan { animation: roll 6s linear infinite; }
@keyframes boot { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
@keyframes blink { 50% { opacity: 0; } }
@keyframes roll { to { transform: translateY(4px); } }
"""


# ==============================================================================
# 2. BUTTONS (height=36)
# ==============================================================================
def build_buttons():
    fm = f_mono(700)
    bh = 46
    btns = [
        ("portfolio", "PORTFOLIO", True),
        ("cv", "CV", False),
        ("linkedin", "LINKEDIN", False),
        ("hackthebox", "HACKTHEBOX", False),
        ("email", "EMAIL", False),
    ]
    for slug, label, primary in btns:
        txt = "> " + label
        tw = width(fm, txt, 13, 0.1)
        bw = max(112, int(tw + 40))

        def draw_btn(t, _txt=txt, _p=primary, _bw=bw):
            fill = t["accent"] if _p else t["panel"]
            stroke = t["accent"] if _p else t["rule"]
            ink = t["on_accent"] if _p else t["ink"]
            return (
                box(1, 1, _bw - 2, bh - 2, fill=fill, stroke=stroke, sw=1.4)
                + text(fm, _txt, 13, _bw / 2, bh / 2 + 5, ink, track=0.1, anchor="middle")
            )

        save(OUT, f"btn-{slug}", bw, bh, draw_btn, THEMES, label,
             size=(int(bw * 36 / bh), 36))


# ==============================================================================
# 3. SKILL CARDS (1520 x 500)
# ==============================================================================
W_CARD, H_CARD = 1520, 430
SKULL = r"""
      .-''''-.
     /  .--.  \
    |  /    \  |
    |  \    /  |
     \  '--'  /
      '-....-'
      /|    |\
     /_|____|_\
""".strip("\n").split("\n")

PENTEST = ["Nmap", "Burp Suite", "Metasploit", "OpenVAS", "Nuclei", "Caldera",
           "OWASP ZAP", "Hydra", "SQLMap", "Semgrep", "Trivy", "Gobuster",
           "Bandit", "Gitleaks", "Pytest"]
SIEM = ["Wazuh", "Graylog", "Suricata", "Snort", "Sysmon", "Wireshark",
        "log parsing: grep, awk, tail, regex"]
NETWORK = ["pfSense", "iptables", "VLANs", "ACLs", "Linux: Kali, Ubuntu, Debian",
           "Windows Server", "Active Directory", "Docker", "VMware"]
PROGRAMMING = ["Python", "Bash", "C", "SQL", "LaTeX", "GitHub"]
AUDIT = ["Nessus", "OpenSCAP", "risk assessment", "ISO 27001", "OpenSSL", "TLS"]
FRAMEWORKS = ["MITRE ATT&CK"]

CARDS = [
    dict(name="offense", word="OFFENSE", skull="accent3",
         sub="PENTESTING / APPSEC / ADVERSARY SIMULATION",
         groups=[("PENTEST & APPSEC", PENTEST), ("FRAMEWORKS", FRAMEWORKS)],
         title="Offensive security tooling: Nmap, Burp Suite, Metasploit, OpenVAS, Nuclei, Caldera, OWASP ZAP, Hydra, SQLMap, Semgrep, Trivy, Gobuster, Bandit, Gitleaks, Pytest, and the MITRE ATT&CK framework."),
    dict(name="signal", word="SIGNAL", skull="accent4",
         sub="SIEM / IDS / NETWORK SEGMENTATION",
         groups=[("SIEM & DETECTION", SIEM), ("NETWORK & SYSTEMS", NETWORK)],
         title="Detection and systems: Wazuh, Graylog, Suricata, Snort, Sysmon, Wireshark, log parsing with grep awk tail and regex, pfSense, iptables, VLANs, ACLs, Linux (Kali, Ubuntu, Debian), Windows Server, Active Directory, Docker, VMware."),
    dict(name="craft", word="CRAFT", skull="accent",
         sub="CODE / CRYPTOGRAPHY / AUDIT",
         groups=[("PROGRAMMING", PROGRAMMING), ("AUDIT & CRYPTOGRAPHY", AUDIT)],
         title="Programming and audit: Python, Bash, C, SQL, LaTeX, GitHub, Nessus, OpenSCAP, risk assessment, ISO 27001, OpenSSL, TLS."),
]


def flow(items, font, size, maxw, sep="   /   "):
    lines, cur = [], ""
    for it in items:
        cand = it if not cur else cur + sep + it
        if width(font, cand, size) <= maxw:
            cur = cand
        else:
            lines.append(cur)
            cur = it
    if cur:
        lines.append(cur)
    return lines


def build_card(spec):
    fm = f_mono(400)
    fb = f_mono(700)
    word_size = 20
    word_lh = 22
    word_cols = max(len(l) for l in fig(spec["word"], "small"))

    def draw(t):
        parts = [
            box(0, 0, W_CARD, H_CARD, fill=t["surface"], stroke=t["rule"], sw=1.4),
            chrome(t, f"medreda@tetouan: ~/skills/{spec['name']}", "ALL MODULES NOMINAL", w=W_CARD),
        ]
        word, _ = art(fm, fig(spec["word"], "small"), word_size, 48, 86, word_lh, t["accent"])
        parts.append(word)
        skull, _ = art(fm, SKULL, 12, 1210, 78, 13.5, t[spec["skull"]])
        parts.append(skull)
        parts.append(text(fm, spec["sub"], 13, 48, 208, t["mute"], track=0.14))
        parts.append(line(48, 222, W_CARD - 48, 222, t["rule"], 1))
        parts.append(text(fm, f"[{len(spec['groups'][0][1]) + len(spec['groups'][1][1])} ENTRIES]",
                          12, W_CARD - 48, 208, t[spec["skull"]], track=0.12, anchor="end"))

        y = 250
        hip = 0
        for label, items in spec["groups"]:
            bar_h = 24
            parts.append(box(48, y, W_CARD - 96, bar_h, fill=t["accent"]))
            parts.append(text(fb, ">> " + label, 12, 60, y + 17, t["on_accent"], track=0.12))
            parts.append(text(fm, f"{len(items):02d} ITEMS", 11, W_CARD - 60, y + 17,
                              t["on_accent"], track=0.12, anchor="end"))
            ly = y + bar_h + 24
            for li, tline in enumerate(flow(items, fm, 15, W_CARD - 110)):
                color = t[TOOL_HUES[(y + li * 3) % len(TOOL_HUES)]]
                parts.append(text(fm, tline, 15, 48, ly + li * 21, color, track=0.02))
            y = ly + len(flow(items, fm, 15, W_CARD - 110)) * 21 + 26
            hip += 1

        parts += [
            line(48, H_CARD - 38, W_CARD - 48, H_CARD - 38, t["rule"], 1),
            text(fm, "seek(skills) -> ready // no gaps reported", 12, 48, H_CARD - 18,
                 t["mute"], track=0.1),
            text(fm, "EOF", 12, W_CARD - 48, H_CARD - 18, t["mute"], track=0.1, anchor="end"),
            scanlines(t, W_CARD, H_CARD),
        ]
        return "".join(parts)

    save(OUT, f"skills-{spec['name']}", W_CARD, H_CARD, draw, THEMES, spec["title"])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    save(OUT, "signature", W_SIG, H_SIG, draw_signature, THEMES,
         "Mohamed Reda — cybersecurity and information systems audit. Tétouan, Morocco. "
         "Open to a cybersecurity internship.", CSS_SIG)
    build_buttons()
    for spec in CARDS:
        build_card(spec)
    print("Terminal profile assets built.")


if __name__ == "__main__":
    main()

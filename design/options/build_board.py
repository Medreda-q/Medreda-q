"""Builds design/options/board.html from board.tpl.html with the SVGs embedded.

The preview server serves the page alone, so linked .svg files do not load.
Each picture goes in as a data URI, which keeps every animation in its own document.

Run:
    python design/options.py      (draws the SVGs)
    python design/build_board.py  (writes the board)
"""
import base64
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
tpl = (HERE / "board.tpl.html").read_text("utf-8")


def embed(match):
    name = match.group(1)
    data = (HERE / name).read_text("utf-8")
    # the finished picture, so nothing hides behind an animation that has not started yet
    data = re.sub(r"<style>.*?</style>", "", data, flags=re.S).encode()
    return f'src="data:image/svg+xml;base64,{base64.b64encode(data).decode()}"'


html = re.sub(r'src="([a-z]+-(?:dark|light)\.svg)"', embed, tpl)
(HERE / "board.html").write_text(html, "utf-8", newline="\n")
print(f"board.html {len(html.encode()) // 1024} KB")

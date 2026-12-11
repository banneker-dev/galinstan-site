"""Make each Scoreboard tab's link preview image (website improvement 8, Antwain, 2026-12-10).

    python3 tools/make_og.py

A shared Scoreboard link used to show the home page's hero. Each tab's preview is now its own chart under its name and
its first finding, both read from the committed Scoreboard page, so the image says nothing the page does not. The
images are made on a Mac (Quick Look renders the SVG; `sips` crops it) and committed under `assets/og/`, as the hero is:
the build copies them and never makes them, so the build itself does not depend on the Mac.
"""

from __future__ import annotations

import html
import pathlib
import re
import subprocess
import sys
import tempfile
import textwrap

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "assets" / "ai-scoreboard.html"
OUT = ROOT / "assets" / "og"
W, H = 1200, 630
# The page's light theme, so the image reads as the page does.
COLOURS = {"fg": "#1c1b19", "muted": "#6b6862", "rule": "#dedad2", "accent": "#1f5f8b", "base": "#8c8a84",
           "unaware": "#b5462f"}
BG = "#fbfaf7"


def _text(fragment: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def panels(page: str) -> dict[str, dict]:
    out = {}
    for ai, body in re.findall(r'<section class="panel" id="p-(\w+)">(.*?)</section>', page, re.S):
        out[ai] = {"name": _text(re.search(r"<p><b>(.*?)</b></p>", body, re.S).group(1)),
                   "finding": _text(re.search(r"<li>(.*?)</li>", body, re.S).group(1)),
                   "chart": re.search(r'<svg class="chart".*?</svg>', body, re.S).group(0),
                   "legend": [(fill, _text(label)) for fill, label in re.findall(
                       r'<span><svg[^>]*><rect[^>]*fill="var\(--(\w+)\)"/></svg>(.*?)</span>',
                       (re.search(r'</svg><div class="legend">(.*?)</div>', body, re.S) or re.match("()", "")).group(1),
                       re.S)]}
    return out


def _legend(items: list) -> str:
    """The chart's key in one row between the finding and the chart, where the page has it under the chart."""
    out, x = [], 60
    for colour, label in items:
        out.append(f'<rect x="{x}" y="262" width="16" height="16" fill="{COLOURS.get(colour, COLOURS["fg"])}"/>'
                   f'<text x="{x + 24}" y="276" font-size="18" fill="{COLOURS["muted"]}">{html.escape(label)}</text>')
        x += 24 + int(len(label) * 9.5) + 28
    return "".join(out)


def compose(p: dict) -> str:
    chart = re.sub(r"var\(--(\w+)\)", lambda m: COLOURS.get(m.group(1), COLOURS["fg"]), p["chart"])
    chart = re.sub(r"<title>.*?</title>", "", chart)
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', chart).group(1).split()]
    scale = min((W - 120) / vb[2], (300 if p["legend"] else 330) / vb[3])
    inner = chart[chart.index(">") + 1:chart.rindex("</svg>")]
    lines = textwrap.wrap(p["finding"], 62)[:3]
    finding = "".join(f'<tspan x="60" dy="{0 if i == 0 else 36}">{html.escape(ln)}</tspan>' for i, ln in enumerate(lines))
    top = (1200 - H) // 2  # Quick Look renders a square; the band is cropped from its middle
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200" '
            f'font-family="Helvetica, Arial, sans-serif"><rect width="1200" height="1200" fill="{BG}"/>'
            f'<g transform="translate(0 {top})">'
            f'<text x="60" y="62" font-size="22" fill="{COLOURS["muted"]}">Galinstan AI Scoreboard</text>'
            f'<text x="60" y="112" font-size="{min(38, int(1080 / (len(p["name"]) * 0.58)))}" font-weight="bold" fill="{COLOURS["fg"]}">{html.escape(p["name"])}</text>'
            f'<text x="60" y="164" font-size="28" fill="{COLOURS["fg"]}">{finding}</text>'
            + _legend(p["legend"]) +
            f'<g transform="translate(60 {H - 30 - vb[3] * scale:.1f}) scale({scale:.4f})" font-family="Helvetica, Arial, sans-serif">'
            f"{inner}</g></g></svg>")


def render(svg: str, target: pathlib.Path) -> None:
    with tempfile.TemporaryDirectory() as d:
        src = pathlib.Path(d) / f"{target.stem}.svg"
        src.write_text(svg, encoding="utf-8")
        subprocess.run(["qlmanage", "-t", "-s", "1200", "-o", d, str(src)], check=True, capture_output=True)
        png = pathlib.Path(d) / f"{src.name}.png"
        subprocess.run(["sips", "-c", str(H), str(W), str(png), "--out", str(target)], check=True, capture_output=True)


def main() -> int:
    OUT.mkdir(exist_ok=True)
    sys.path.insert(0, str(ROOT))
    from build import unnamed  # the images say no more than the page: no language model named

    for ai, p in panels(unnamed(PAGE.read_text(encoding="utf-8"))).items():
        render(compose(p), OUT / f"{ai}.png")
        print(f"assets/og/{ai}.png  {p['name']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

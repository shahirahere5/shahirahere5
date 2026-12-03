"""Shared design tokens, embedded font subsets and the SVG wrapper for every card.

The look is a design-tool canvas in daylight: warm paper, ink, a coral accent, selection
handles, redline annotations and a multiplayer cursor.
"""
from __future__ import annotations

import base64
import html
import io
import os
from functools import lru_cache
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "assets" / "fonts"

# When True, every card renders its final frame. render.py flips it to write the static twins the
# README serves under prefers-reduced-motion (browsers don't pass that preference into <img> SVGs).
STATIC = os.environ.get("STATIC") == "1"

C = dict(
    paper="#F7F4EE", paper2="#EFEAE1", sheet="#FFFFFF", grid="#E3DDD2",
    ink="#1B1A2E", ink2="#4A4860", muted="#8C8A9B", line="#D8D2C6",
    coral="#FF5B3A", coral2="#FFD9CF", lilac="#8F7CFF", lilac2="#E3DDFF",
    mint="#22B98A", mint2="#CFF3E5", sun="#FFC53D", sun2="#FFF0C7", sky="#4AA8FF",
)

FACES = {  # css family -> [(file, weight, style)]
    "display": [("Bricolage-Display.ttf", 800, "normal")],
    "sans": [("Bricolage-Regular.ttf", 400, "normal"), ("Bricolage-SemiBold.ttf", 600, "normal")],
    "mono": [("IBMPlexMono-Regular.ttf", 400, "normal"), ("IBMPlexMono-Medium.ttf", 500, "normal")],
}
CSS_NAME = {"display": "SDisplay", "sans": "SSans", "mono": "SMono"}


@lru_cache(maxsize=None)
def _subset_b64(filename: str, chars: str) -> str:
    font = TTFont(FONTS / filename)
    opts = subset.Options()
    opts.layout_features = ["kern"]
    opts.hinting = False
    opts.name_IDs = []
    sub = subset.Subsetter(opts)
    sub.populate(text=chars)
    sub.subset(font)
    font.flavor = "woff2"
    buf = io.BytesIO()
    font.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def font_css(text: str, families) -> str:
    chars = "".join(sorted(set(text + " ")))
    return "".join(
        f"@font-face{{font-family:'{CSS_NAME[fam]}';font-weight:{w};font-style:{st};"
        f"src:url(data:font/woff2;base64,{_subset_b64(fn, chars)}) format('woff2');}}"
        for fam in families for fn, w, st in FACES[fam])


def esc(s) -> str:
    return html.escape(str(s), quote=True)


BASE_CSS = (
    ".d{font-family:SDisplay,'Arial Black',sans-serif;font-weight:800}"
    ".s{font-family:SSans,system-ui,sans-serif}.sb{font-family:SSans,system-ui,sans-serif;font-weight:600}"
    ".m{font-family:SMono,ui-monospace,monospace}.mm{font-family:SMono,ui-monospace,monospace;font-weight:500}"
    ".pop{animation:pop .6s cubic-bezier(.2,.9,.3,1.25) backwards}"
    "@keyframes pop{from{opacity:0;transform:translateY(10px) scale(.97)}}"
    ".fade{animation:fade .7s ease-out backwards}@keyframes fade{from{opacity:0}}"
)


def document(width, height, body, *, css="", text="", families=("sans", "mono"), title="", desc="", defs="",
             animated=True):
    """Standalone SVG. animated=False marks a card that never moves (no static twin needed)."""
    motion = "" if not animated else ("*{animation:none!important}" if STATIC else
                                      "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    a11y = (f"<title>{esc(title)}</title>" if title else "") + (f"<desc>{esc(desc)}</desc>" if desc else "")
    label = f' aria-label="{esc(title)}"' if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'role="img"{label}>{a11y}<defs>{defs}</defs>'
            f"<style>{font_css(text, families)}{BASE_CSS}{css}{motion}</style>{body}</svg>")


def delay(t: float) -> str:
    return f'style="animation-delay:{t:.2f}s"'


def paper(w, h, r=18, dots=True, fill=None):
    """The canvas: warm paper with a faint dot grid and a hairline border."""
    pat = (f'<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">'
           f'<circle cx="1" cy="1" r="1" fill="{C["grid"]}"/></pattern>') if dots else ""
    return pat, (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r}" fill="{fill or C["paper"]}" stroke="{C["line"]}"/>'
                 + (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r}" fill="url(#dots)"/>' if dots else ""))


def cursor(x, y, name, color, cls="", style="", tag_left=False):
    """A multiplayer cursor with a name tag, tip at (x, y). tag_left puts the tag on the left."""
    tw = len(name) * 7.4 + 16
    tx = -tw - 2 if tag_left else 12
    return (f'<g class="{cls}" style="{style}"><g transform="translate({x} {y})">'
            f'<path d="M0 0 L0 17 L4.6 13 L7.6 20 L10.4 18.8 L7.4 12 L13 12 Z" fill="{color}" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<rect x="{tx:.0f}" y="17" width="{tw:.0f}" height="20" rx="10" fill="{color}"/>'
            f'<text class="mm" x="{tx + tw/2:.0f}" y="31" text-anchor="middle" style="font-size:11px" fill="#fff">{esc(name)}</text></g></g>')


def write(path: Path, svg: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")


@lru_cache(maxsize=None)
def _metrics(filename: str):
    font = TTFont(FONTS / filename)
    return font.getBestCmap(), font["hmtx"].metrics, font["head"].unitsPerEm


def text_width(text: str, size: float, face: str = "Bricolage-Display.ttf") -> float:
    """Advance width of `text` at `size` px, from the font's own metrics (no kerning)."""
    cmap, hmtx, upm = _metrics(face)
    return sum(hmtx[cmap[ord(ch)]][0] for ch in text if ord(ch) in cmap) * size / upm

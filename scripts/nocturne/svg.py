"""Design tokens, embedded font subsets and the SVG wrapper shared by every card."""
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

# When True, cards render their final frame. render.py flips it to write the static twins that the
# README serves under prefers-reduced-motion (browsers don't pass that preference into <img> SVGs).
STATIC = os.environ.get("STATIC") == "1"

C = dict(
    bg="#050B25", navy="#071638", blue2="#102B65", electric="#315FEA",
    cyan="#83D9FF", lavender="#A99BFF", text="#F0F4FF", text2="#A6B5D5",
)

FACES = {
    "display": [("Syncopate-Bold.ttf", 700, "normal")],
    "sans": [("Sora-Light.ttf", 300, "normal"), ("Sora-Regular.ttf", 400, "normal"), ("Sora-SemiBold.ttf", 600, "normal")],
}
CSS_NAME = {"display": "NDisplay", "sans": "NSans"}

BASE_CSS = (
    ".d{font-family:NDisplay,'Arial Black',sans-serif;font-weight:700}"
    ".l{font-family:NSans,system-ui,sans-serif;font-weight:300}"
    ".r{font-family:NSans,system-ui,sans-serif;font-weight:400}"
    ".sb{font-family:NSans,system-ui,sans-serif;font-weight:600}"
    ".in{animation:in 1.2s cubic-bezier(.2,.7,.2,1) backwards}"
    "@keyframes in{from{opacity:0;transform:translateY(6px)}}"
)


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


@lru_cache(maxsize=None)
def _metrics(filename: str):
    font = TTFont(FONTS / filename)
    return font.getBestCmap(), font["hmtx"].metrics, font["head"].unitsPerEm


def text_width(text: str, size: float, face: str, tracking: float = 0.0) -> float:
    """Advance width of `text` at `size` px from the font's metrics, plus letter-spacing in px."""
    cmap, hmtx, upm = _metrics(face)
    glyphs = [ch for ch in text if ord(ch) in cmap]
    return sum(hmtx[cmap[ord(ch)]][0] for ch in glyphs) * size / upm + tracking * max(len(glyphs) - 1, 0)


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def arrow(x, y, size=10, color="#83D9FF", width=1.6):
    """A drawn north-east arrow (neither typeface has the glyph)."""
    return (f'<path d="M{x} {y+size} L{x+size} {y} M{x+size*.35} {y} H{x+size} V{y+size*.65}" fill="none" '
            f'stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def document(width, height, body, *, css="", text="", families=("sans",), title="", desc="", defs="", animated=True):
    """Standalone SVG with embedded fonts. animated=False marks a card that never moves."""
    motion = "" if not animated else ("*{animation:none!important}" if STATIC else
                                      "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    a11y = (f"<title>{esc(title)}</title>" if title else "") + (f"<desc>{esc(desc)}</desc>" if desc else "")
    label = f' aria-label="{esc(title)}"' if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'role="img"{label}>{a11y}<defs>{defs}</defs>'
            f"<style>{font_css(text, families)}{BASE_CSS}{css}{motion}</style>{body}</svg>")


def write(path: Path, svg: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")

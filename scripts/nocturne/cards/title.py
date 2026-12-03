"""Section title: a small setting sun, a spaced label and a hairline fading into the distance.
Transparent, so it ships in a dark and a light variant for GitHub's two themes."""
from __future__ import annotations

from ..svg import C, document, esc, text_width

W, H = 1000, 48
THEMES = {"dark": dict(fg=C["text"], icon=C["cyan"], line=C["electric"]),
          "light": dict(fg=C["navy"], icon=C["electric"], line=C["electric"])}


def render(label: str, theme: str) -> str:
    t = THEMES[theme]
    lw = text_width(label.upper(), 13, "Syncopate-Bold.ttf", 4)
    sun = (f'<clipPath id="half"><rect x="0" y="0" width="30" height="26"/></clipPath>'
           f'<g clip-path="url(#half)"><circle cx="11" cy="26" r="10" fill="{t["icon"]}"/></g>'
           f'<path d="M0 27.5 H22" stroke="{t["icon"]}" stroke-width="1.2"/>')
    body = (sun + f'<text class="d" x="36" y="28" style="font-size:13px;letter-spacing:4px" fill="{t["fg"]}">{esc(label.upper())}</text>'
            f'<rect x="{36 + lw + 22:.0f}" y="23" width="{W - 36 - lw - 22:.0f}" height="1" fill="url(#fade)"/>')
    defs = (f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{t["line"]}" stop-opacity=".7"/>'
            f'<stop offset="1" stop-color="{t["line"]}" stop-opacity="0"/></linearGradient>')
    return document(W, H, body, defs=defs, text=label.upper(), families=("display",), title=label, animated=False)

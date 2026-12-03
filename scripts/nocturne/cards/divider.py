"""Closing divider: the hero's horizon in miniature, a half sun resting on a fading line."""
from __future__ import annotations

from ..svg import C, document

W, H = 1000, 70


def render() -> str:
    cx, hz = W / 2, 34
    streaks = "".join(f'<rect x="{cx - (18 - i*4):.0f}" y="{hz + 5 + i*5}" width="{2*(18 - i*4):.0f}" height="1.2" rx=".6" '
                      f'fill="{C["cyan"]}" opacity="{.5 - i*.12:.2f}"/>' for i in range(4))
    body = (f'<rect y="{hz - .5}" width="{W}" height="1" fill="url(#line)"/>'
            f'<clipPath id="up"><rect width="{W}" height="{hz}"/></clipPath>'
            f'<g clip-path="url(#up)"><circle cx="{cx}" cy="{hz}" r="34" fill="url(#halo)"/>'
            f'<circle cx="{cx}" cy="{hz}" r="11" fill="url(#sun)"/></g>' + streaks)
    defs = (f'<linearGradient id="line" x1="0" x2="1"><stop offset="0" stop-color="{C["electric"]}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{C["cyan"]}" stop-opacity=".9"/><stop offset="1" stop-color="{C["electric"]}" stop-opacity="0"/></linearGradient>'
            f'<radialGradient id="halo"><stop offset="0" stop-color="{C["cyan"]}" stop-opacity=".35"/>'
            f'<stop offset="1" stop-color="{C["cyan"]}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["text"]}"/>'
            f'<stop offset="1" stop-color="{C["lavender"]}"/></linearGradient>')
    return document(W, H, body, defs=defs, families=(), title="", animated=False)

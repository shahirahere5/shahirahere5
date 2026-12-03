"""Technology stack: three quiet groups of monochrome marks, one row, no badges."""
from __future__ import annotations

from .. import content as K
from ..icons import ICONS
from ..svg import C, document, esc

W, H = 1000, 176
SLOT = 76          # width of one icon + label
GAP = 40           # space between groups


def render() -> str:
    total = sum(len(items) for _, items in K.STACK) * SLOT + GAP * (len(K.STACK) - 1)
    x = (W - total) / 2
    out = []
    for g, (group, items) in enumerate(K.STACK):
        gw = len(items) * SLOT
        out.append(f'<text class="d" x="{x + 8:.0f}" y="52" style="font-size:10px;letter-spacing:3px" fill="{C["text2"]}">{esc(group.upper())}</text>'
                   f'<rect x="{x + 8:.0f}" y="62" width="{gw - 16}" height="1" fill="{C["blue2"]}"/>')
        for k, (key, label) in enumerate(items):
            cx = x + k * SLOT + SLOT / 2
            out.append(f'<g transform="translate({cx - 13:.1f} 84) scale({26/24:.4f})"><path d="{ICONS[key]}" fill="{C["text"]}"/></g>'
                       f'<text class="r" x="{cx:.1f}" y="140" text-anchor="middle" style="font-size:11.5px" fill="{C["text2"]}">{esc(label)}</text>')
        if g < len(K.STACK) - 1:
            out.append(f'<rect x="{x + gw + GAP/2 - .5:.1f}" y="84" width="1" height="62" fill="{C["blue2"]}"/>')
        x += gw + GAP
    body = (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{C["navy"]}" stroke="{C["blue2"]}"/>' + "".join(out))
    text = "".join(g.upper() + "".join(l for _, l in items) for g, items in K.STACK)
    desc = "Technology stack. " + " ".join(f"{g}: {', '.join(l for _, l in items)}." for g, items in K.STACK)
    return document(W, H, body, text=text, families=("display", "sans"), title="Technology stack", desc=desc, animated=False)

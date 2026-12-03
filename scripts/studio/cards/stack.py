"""Tech stack as a component sheet: each group is a variant of the same chip component."""
from __future__ import annotations

from .. import content as K
from ..svg import C, cursor, document, esc, paper, text_width

W = 1000
ROW = 78
TOP = 92
X0, X1 = 300, W - 56
FS = 14


def _chip(x, y, label, variant, t):
    w = text_width(label, FS, "Bricolage-SemiBold.ttf") + (40 if variant == "tag" else 28)
    style = {
        "solid": f'fill="{C["ink"]}"', "outline": f'fill="{C["sheet"]}" stroke="{C["ink"]}" stroke-width="1.5"',
        "tag": f'fill="{C["lilac2"]}"', "ghost": f'fill="none" stroke="{C["muted"]}" stroke-width="1.3" stroke-dasharray="4 3"',
    }[variant]
    color = {"solid": "#fff", "outline": C["ink"], "tag": "#4B3BC4", "ghost": C["ink2"]}[variant]
    rx = 17 if variant == "tag" else 9
    tx = x + (26 if variant == "tag" else 14)
    dot = f'<circle cx="{x+14}" cy="{y+17}" r="4" fill="{C["lilac"]}"/>' if variant == "tag" else ""
    return w, (f'<g class="pop" style="animation-delay:{t:.2f}s"><rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="34" rx="{rx}" {style}/>{dot}'
               f'<text class="sb" x="{tx:.1f}" y="{y+22}" style="font-size:{FS}px" fill="{color}">{esc(label)}</text></g>')


def render() -> str:
    rows, focus = [], None
    y = TOP
    for r, (group, variant, items) in enumerate(K.STACK):
        rows.append(f'<text class="m" x="56" y="{y+12}" style="font-size:10.5px;letter-spacing:.08em" fill="{C["coral"]}">CHIP / {variant.upper()}</text>'
                    f'<text class="sb" x="56" y="{y+34}" style="font-size:19px" fill="{C["ink"]}">{esc(group)}</text>')
        x, line = X0, 0
        for k, item in enumerate(items):
            w = text_width(item, FS, "Bricolage-SemiBold.ttf") + (40 if variant == "tag" else 28)
            if x + w > X1:
                x, line = X0, line + 1
            _, svg = _chip(x, y + line * 44, item, variant, 0.2 + r * 0.15 + k * 0.05)
            rows.append(svg)
            if r == 0 and k == 0:
                focus = (x, y, w)
            x += w + 10
        y += ROW + line * 44
        if r < len(K.STACK) - 1:
            rows.append(f'<path d="M56 {y-16} H{W-56}" stroke="{C["line"]}" stroke-dasharray="2 5"/>')
    H = y + 18
    fx, fy, fw = focus
    ring = (f'<rect class="fade" style="animation-delay:1.3s" x="{fx-4:.1f}" y="{fy-4}" width="{fw+8:.1f}" height="42" rx="12" '
            f'fill="none" stroke="{C["coral"]}" stroke-width="2"/>')
    hand = cursor(fx + fw - 10, fy + 26, "hover", C["coral"], cls="fade", style="animation-delay:1.3s")
    head = (f'<text class="m" x="56" y="52" style="font-size:12px" fill="{C["muted"]}">Components <tspan fill="{C["line"]}">/</tspan> '
            f'<tspan fill="{C["ink"]}">Stack</tspan></text>'
            f'<text class="m" x="{W-56}" y="52" text-anchor="end" style="font-size:12px" fill="{C["muted"]}">'
            f'{sum(len(i) for _, _, i in K.STACK)} instances · 4 variants</text>')
    pat, canvas = paper(W, H)
    text = "".join(g + v.upper() + "".join(i) for g, v, i in K.STACK) + "CHIP/Components/Stackinstances·4variants0123456789hover"
    desc = "Tech stack. " + " ".join(f"{g}: {', '.join(i)}." for g, _, i in K.STACK)
    return document(W, H, canvas + head + "".join(rows) + ring + hand, defs=pat, text=text,
                    families=("sans", "mono"), title="Tech stack as a component sheet", desc=desc)

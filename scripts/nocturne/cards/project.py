"""Project card: compact and understated. Index, name, kind, one line, stack, and where it lives."""
from __future__ import annotations

from ..svg import C, arrow, document, esc, text_width

W, H = 1000, 148


def render(p: dict, index: int) -> str:
    no = f"{index:02d}"
    tw = text_width(p["title"], 25, "Sora-SemiBold.ttf")
    kind = p["kind"].upper()
    kw = text_width(kind, 10, "Sora-Regular.ttf", 1.4) + 22
    repo = p["where"].split("/", 1)[1]                       # shahirahere5/Blindspot-AI
    rw = text_width(repo, 12.5, "Sora-Regular.ttf")
    stack = f'<tspan fill="{C["lavender"]}">   ·   </tspan>'.join(esc(s) for s in p["stack"])
    body = (
        f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{C["navy"]}" stroke="{C["blue2"]}"/>'
        f'<rect class="sheen" x="40" y=".5" width="220" height="1" fill="url(#sheen)" opacity="0"/>'
        f'<text class="d" x="40" y="57" style="font-size:12px;letter-spacing:2px" fill="{C["cyan"]}">{no}</text>'
        f'<text class="sb" x="84" y="60" style="font-size:25px" fill="{C["text"]}">{esc(p["title"])}</text>'
        f'<rect x="{84 + tw + 16:.1f}" y="41" width="{kw:.1f}" height="22" rx="11" fill="none" stroke="{C["lavender"]}" stroke-opacity=".55"/>'
        f'<text class="r" x="{84 + tw + 16 + kw/2:.1f}" y="56" text-anchor="middle" style="font-size:10px;letter-spacing:1.4px" fill="{C["lavender"]}">{esc(kind)}</text>'
        f'<text class="l" x="84" y="94" style="font-size:17px" fill="{C["text2"]}">{esc(p["line"])}</text>'
        f'<text class="r" x="84" y="124" style="font-size:13px;letter-spacing:.4px" fill="{C["text2"]}" opacity=".85">{stack}</text>'
        f'<text class="r" x="{W - 62 - rw:.1f}" y="57" style="font-size:12.5px" fill="{C["cyan"]}">{esc(repo)}</text>'
        + arrow(W - 52, 47, 9, C["cyan"]))
    defs = (f'<linearGradient id="sheen" x1="0" x2="1"><stop offset="0" stop-color="{C["cyan"]}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{C["cyan"]}" stop-opacity=".8"/><stop offset="1" stop-color="{C["cyan"]}" stop-opacity="0"/></linearGradient>')
    css = (".sheen{animation:sheen 11s ease-in-out infinite}"
           f"@keyframes sheen{{0%{{transform:translateX(0);opacity:0}}10%{{opacity:1}}50%{{transform:translateX({W-300}px);opacity:0}}100%{{transform:translateX({W-300}px);opacity:0}}}}")
    text = no + p["title"] + kind + p["line"] + "".join(p["stack"]) + "·" + repo
    return document(W, H, body, css=css, defs=defs, text=text, families=("display", "sans"),
                    title=f'{p["title"]} — {p["kind"]}',
                    desc=f'{p["title"]}, {p["kind"]}: {p["line"]} Built with {", ".join(p["stack"])}. Source: {p["where"]}.')

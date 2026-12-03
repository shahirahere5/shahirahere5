"""Contact buttons: the same chip component as the stack sheet, scaled up into links."""
from __future__ import annotations

from .. import content as K
from ..svg import C, document, esc

W, H = 320, 72

ICONS = {
    "linkedin": '<rect x="1" y="1" width="20" height="20" rx="4"/><path d="M6.5 9.5v6M6.5 6.5v.01M10 15.5v-6M10 12.3a2.8 2.8 0 0 1 5.6 0v3.2"/>',
    "email": '<rect x="1" y="4" width="20" height="14" rx="3"/><path d="M2 6l9 6.5l9 -6.5"/>',
    "github": '<path d="M7.5 18.5c-3.6 1-3.6-1.8-5.5-2.3M14 21v-3.2c0-.9.1-1.3-.5-1.8 2.5-.3 5-1.3 5-5.5a4.2 4.2 0 0 0-1.2-2.9 3.8 3.8 0 0 0-.1-2.9s-1-.3-3.2 1.2a11 11 0 0 0-5.6 0C6.2 5.1 5.2 5.4 5.2 5.4a3.8 3.8 0 0 0-.1 2.9A4.2 4.2 0 0 0 3.9 11.2c0 4.2 2.5 5.2 5 5.5-.6.5-.6 1.1-.5 1.8V21"/>',
}


def render(slug: str) -> str:
    _, label, value, _, variant = next(l for l in K.LINKS if l[0] == slug)
    box, fg, sub, ic = {
        "solid": (f'fill="{C["ink"]}"', "#fff", "#B9B7C8", C["coral"]),
        "outline": (f'fill="{C["sheet"]}" stroke="{C["ink"]}" stroke-width="2"', C["ink"], C["ink2"], C["coral"]),
        "tag": (f'fill="{C["lilac2"]}"', "#3A2BB0", "#6C5CE0", "#4B3BC4"),
    }[variant]
    body = (f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="14" {box}/>'
            f'<g transform="translate(22 25)" fill="none" stroke="{ic}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[slug]}</g>'
            f'<text class="sb" x="60" y="33" style="font-size:19px" fill="{fg}">{esc(label)}</text>'
            f'<text class="m" x="60" y="52" style="font-size:11.5px" fill="{sub}">{esc(value)}</text>'
            f'<text class="mm" x="{W-24}" y="42" text-anchor="end" style="font-size:18px" fill="{ic}">↗</text>')
    return document(W, H, body, text=label + value + "↗", families=("sans", "mono"), title=f"{label}: {value}", animated=False)

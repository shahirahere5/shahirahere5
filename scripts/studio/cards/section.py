"""Section header: a frame label on the canvas. Self-contained, so it reads on light and dark pages."""
from __future__ import annotations

from ..svg import C, document, esc, text_width

W, H = 1000, 64


def render(no: str, title: str, note: str) -> str:
    label = f"{no}  {title}"
    pw = text_width(label, 19, "Bricolage-SemiBold.ttf") + 62
    body = (f'<rect x="1" y="12" width="{pw:.0f}" height="40" rx="10" fill="{C["sheet"]}" stroke="{C["line"]}"/>'
            f'<path d="M22 24 l8 8 l-8 8 l-8 -8z" fill="{C["coral"]}"/>'
            f'<text class="sb" x="42" y="38.5" style="font-size:19px" fill="{C["ink"]}">'
            f'<tspan fill="{C["coral"]}">{esc(no)}</tspan>  {esc(title)}</text>'
            f'<path d="M{pw + 14:.0f} 32 H{W-150}" stroke="#A9A396" stroke-opacity=".55" stroke-dasharray="3 5"/>'
            f'<rect x="{W-140}" y="20" width="139" height="24" rx="12" fill="{C["paper2"]}" stroke="{C["line"]}"/>'
            f'<text class="m" x="{W-70.5}" y="36" text-anchor="middle" style="font-size:11px" fill="{C["ink2"]}">{esc(note)}</text>')
    return document(W, H, body, text=label + note, families=("sans", "mono"), title=f"{no} — {title}", animated=False)

"""Hero: a design-tool canvas. Her name is the selected layer on an artboard, measured with
redlines, while her cursor glides in to grab it and an "ai" cursor works alongside."""
from __future__ import annotations

from fontTools.ttLib import TTFont

from .. import content as K
from ..svg import C, FONTS, cursor, document, esc, paper, text_width

W, H = 1000, 540
SIZE = 156                      # display size of the name
X = 94                          # name's left edge
B1, B2 = 262, 412               # baselines of first and last name


def _cap(size):
    font = TTFont(FONTS / "Bricolage-Display.ttf")
    return font["OS/2"].sCapHeight / font["head"].unitsPerEm * size


def _handles(x0, y0, x1, y1):
    pts = [(x0, y0), ((x0 + x1) / 2, y0), (x1, y0), (x1, (y0 + y1) / 2), (x1, y1), ((x0 + x1) / 2, y1), (x0, y1), (x0, (y0 + y1) / 2)]
    return "".join(f'<rect x="{x-4:.1f}" y="{y-4:.1f}" width="8" height="8" fill="#fff" stroke="{C["coral"]}" stroke-width="1.5"/>' for x, y in pts)


def render() -> str:
    first, last = K.NAME
    w1, w2 = text_width(first, SIZE), text_width(last, SIZE)
    cap = _cap(SIZE)
    sx0, sy0, sx1, sy1 = X - 8, B1 - cap - 10, X + w1 + 8, B1 + 10
    rx = X + w1 + 58                                    # right column

    toolbar = (f'<rect x=".5" y=".5" width="{W-1}" height="52" rx="18" fill="{C["sheet"]}"/>'
               f'<rect x=".5" y="30" width="{W-1}" height="23" fill="{C["sheet"]}"/>'
               f'<path d="M0 52.5 H{W}" stroke="{C["line"]}"/>'
               f'<path d="M30 18 l8 8 l-8 8 l-8 -8z" fill="{C["coral"]}"/>'
               f'<text class="mm" x="50" y="31" style="font-size:12px" fill="{C["ink"]}">shahira<tspan fill="{C["muted"]}">.design</tspan></text>'
               f'<text class="m" x="{W/2}" y="31" text-anchor="middle" style="font-size:12px" fill="{C["muted"]}">Page 1 <tspan fill="{C["line"]}">/</tspan> <tspan fill="{C["ink"]}">Hello</tspan></text>'
               f'<circle cx="{W-118}" cy="26" r="11" fill="{C["coral"]}" stroke="#fff" stroke-width="2"/>'
               f'<text class="mm" x="{W-118}" y="30" text-anchor="middle" style="font-size:10px" fill="#fff">S</text>'
               f'<circle cx="{W-100}" cy="26" r="11" fill="{C["lilac"]}" stroke="#fff" stroke-width="2"/>'
               f'<text class="mm" x="{W-100}" y="30" text-anchor="middle" style="font-size:9px" fill="#fff">ai</text>'
               f'<text class="m" x="{W-34}" y="31" text-anchor="end" style="font-size:12px" fill="{C["muted"]}">100%</text>')

    art = (f'<text class="m" x="56" y="90" style="font-size:11px" fill="{C["muted"]}"><tspan fill="{C["coral"]}">#</tspan> Hello</text>'
           f'<rect x="56" y="98" width="{W-112}" height="378" rx="4" fill="{C["sheet"]}" stroke="{C["line"]}"/>')

    name = (f'<text class="d pop" x="{X}" y="{B1}" style="font-size:{SIZE}px;letter-spacing:-.02em;animation-delay:.2s" fill="{C["ink"]}">{esc(first)}</text>'
            f'<text class="d pop" x="{X}" y="{B2}" style="font-size:{SIZE}px;letter-spacing:-.02em;animation-delay:.4s" '
            f'fill="none" stroke="{C["ink"]}" stroke-width="2">{esc(last)}</text>'
            f'<circle class="pop" style="animation-delay:.6s" cx="{X + w2 + 22:.0f}" cy="{B2 - 14}" r="14" fill="{C["coral"]}"/>')

    # selection on the first name: box, handles, size badge, all after the cursor arrives
    badge = f"{w1:.0f} × {cap:.0f}"
    bw = len(badge) * 7 + 18
    selection = (f'<g class="sel"><rect x="{sx0:.1f}" y="{sy0:.1f}" width="{sx1-sx0:.1f}" height="{sy1-sy0:.1f}" fill="none" '
                 f'stroke="{C["coral"]}" stroke-width="1.5"/>{_handles(sx0, sy0, sx1, sy1)}'
                 f'<rect x="{(sx0+sx1)/2 - bw/2:.1f}" y="{sy1 + 12:.1f}" width="{bw}" height="20" rx="4" fill="{C["coral"]}"/>'
                 f'<text class="mm" x="{(sx0+sx1)/2:.1f}" y="{sy1 + 26:.1f}" text-anchor="middle" style="font-size:11px" fill="#fff">{badge}</text>'
                 f'<text class="m" x="{sx0:.1f}" y="{sy0 - 8:.1f}" style="font-size:10.5px" fill="{C["coral"]}">Text · Bricolage Grotesque 800</text></g>')

    # redline between the two names
    gx = sx1 - 36
    g0, g1 = B1 + 10, B2 - _cap(SIZE)
    redline = (f'<g class="red"><path d="M{gx} {g0:.1f} V{g1:.1f} M{gx-5} {g0:.1f} h10 M{gx-5} {g1:.1f} h10" stroke="{C["coral"]}" stroke-width="1.2"/>'
               f'<rect x="{gx-38}" y="{(g0+g1)/2 - 10:.1f}" width="30" height="20" rx="4" fill="{C["coral"]}"/>'
               f'<text class="mm" x="{gx-23}" y="{(g0+g1)/2 + 4:.1f}" text-anchor="middle" style="font-size:11px" fill="#fff">{g1-g0:.0f}</text></g>')

    # right column: the tagline as a text layer and the palette as fills
    sw = "".join(
        f'<g class="pop" style="animation-delay:{1.0 + k*.08:.2f}s"><circle cx="{rx + 16 + k*48}" cy="374" r="16" fill="{hexv}" stroke="{C["line"]}"/>'
        f'<text class="m" x="{rx + 16 + k*48}" y="404" text-anchor="middle" style="font-size:9px" fill="{C["muted"]}">{hexv[1:]}</text></g>'
        for k, (_, hexv) in enumerate(K.PALETTE))
    right = (f'<g class="pop" style="animation-delay:.8s">'
             f'<text class="m" x="{rx}" y="140" style="font-size:10.5px;letter-spacing:.08em" fill="{C["coral"]}">TEXT / ROLE</text>'
             f'<text class="sb" x="{rx}" y="172" style="font-size:24px" fill="{C["ink"]}">Frontend developer</text>'
             f'<text class="sb" x="{rx}" y="202" style="font-size:24px" fill="{C["ink"]}">&amp; CS student.</text>'
             f'<text class="s" x="{rx}" y="238" style="font-size:16px" fill="{C["ink2"]}">I design interfaces, then</text>'
             f'<text class="s" x="{rx}" y="260" style="font-size:16px" fill="{C["ink2"]}">build them, with AI in</text>'
             f'<text class="s" x="{rx}" y="282" style="font-size:16px" fill="{C["ink2"]}">the loop.</text>'
             f'<text class="m" x="{rx}" y="342" style="font-size:10.5px;letter-spacing:.08em" fill="{C["coral"]}">FILL / PALETTE</text></g>'
             + sw)

    you = cursor(0, 0, "shahira", C["coral"], cls="you")
    ai = cursor(rx + 196, 216, "ai", C["lilac"], cls="ai")
    hx, hy = sx1, sy1                                       # her cursor ends on the bottom-right handle
    foot = (f'<text class="m" x="56" y="{H-30}" style="font-size:11.5px" fill="{C["muted"]}"><tspan fill="{C["ink2"]}">{esc(K.SCHOOL)}</tspan>  ·  github.com/{K.USERNAME}</text>'
            f'<text class="m" x="{W-56}" y="{H-30}" text-anchor="end" style="font-size:11.5px" fill="{C["muted"]}">scroll to inspect ↓</text>')

    css = (f".you{{transform:translate({hx:.0f}px,{hy:.0f}px);animation:arrive 1.5s cubic-bezier(.3,.7,.2,1) .4s backwards}}"
           f"@keyframes arrive{{from{{transform:translate({W+40}px,{H+30}px)}}}}"
           ".sel{animation:fade .35s ease-out 1.8s backwards}.red{animation:fade .5s ease-out 2.3s backwards}"
           ".ai{animation:idle 4s ease-in-out 2.6s infinite}@keyframes idle{50%{transform:translate(-14px,6px)}}")
    pat, canvas = paper(W, H)
    body = canvas + toolbar + art + name + right + redline + selection + you + ai + foot
    text = (first + last + K.TAGLINE + K.TAGLINE_2 + badge + "0123456789×" + "shahira.design Page1/Hello100%Sai#Hello"
            + "Text·BricolageGrotesque800TEXT/ROLEFILL/PALETTEFrontenddeveloper&CSstudent.Idesigninterfaces,thenbuildthem,withAIintheloop."
            + "".join(h for _, h in K.PALETTE) + f"github.com/{K.USERNAME}scrolltoinspect↓" + K.SCHOOL + "·")
    return document(W, H, body, css=css, defs=pat, text=text, families=("display", "sans", "mono"),
                    title="Shahira Khan — frontend developer and CS student",
                    desc=f"Shahira Khan, {K.SCHOOL}. Her name set large on a design-tool canvas, selected with handles and measured with "
                         "redlines. Frontend developer and CS student: designs interfaces, then builds them, with AI in the loop.")

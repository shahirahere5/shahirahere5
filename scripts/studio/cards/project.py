"""Case-study card: a browser window with a vector mock-up of the actual app, then the story."""
from __future__ import annotations

from ..svg import C, document, esc, text_width

W, H = 500, 430
BX, BY, BW, BH = 20, 20, 460, 248          # browser window
CX, CY = BX, BY + 28                        # content area origin


def _wrap(text, size, width, face="Bricolage-Regular.ttf"):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and text_width(trial, size, face) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def _crm():
    x, y = CX, CY
    out = [f'<rect x="{x}" y="{y}" width="52" height="{BH-28}" fill="{C["ink"]}"/>']
    out += [f'<rect x="{x+16}" y="{y+18+k*26}" width="20" height="8" rx="4" fill="{"#fff" if k == 1 else "#4A4860"}"/>' for k in range(6)]
    out.append(f'<rect x="{x+66}" y="{y+14}" width="120" height="10" rx="5" fill="{C["ink"]}"/>'
               f'<path d="M{x+330} {y+30} l18 -8 l14 4 l16 -12 l16 6 l18 -14" fill="none" stroke="{C["mint"]}" stroke-width="2.2" stroke-linecap="round"/>')
    cols = [("Lead", C["sky"]), ("Test drive", C["sun"]), ("Won", C["mint"])]
    for c, (name, col) in enumerate(cols):
        cx = x + 66 + c * 124
        out.append(f'<rect x="{cx}" y="{y+44}" width="114" height="168" rx="8" fill="{C["paper2"]}"/>'
                   f'<text class="mm" x="{cx+10}" y="{y+60}" style="font-size:9.5px" fill="{C["ink2"]}">{name}</text>')
        for k in range(3 - c % 2):
            out.append(f'<rect x="{cx+8}" y="{y+70+k*44}" width="98" height="36" rx="6" fill="#fff" stroke="{C["line"]}"/>'
                       f'<rect x="{cx+8}" y="{y+70+k*44}" width="4" height="36" rx="2" fill="{col}"/>'
                       f'<rect x="{cx+18}" y="{y+80+k*44}" width="60" height="6" rx="3" fill="{C["ink2"]}"/>'
                       f'<rect x="{cx+18}" y="{y+92+k*44}" width="40" height="5" rx="2.5" fill="{C["line"]}"/>')
    # a card being dragged from Lead to Test drive
    out.append(f'<g class="drag"><rect x="{x+74}" y="{y+166}" width="98" height="36" rx="6" fill="#fff" stroke="{C["coral"]}" stroke-width="1.5"/>'
               f'<rect x="{x+74}" y="{y+166}" width="4" height="36" rx="2" fill="{C["coral"]}"/>'
               f'<rect x="{x+84}" y="{y+176}" width="56" height="6" rx="3" fill="{C["ink"]}"/></g>')
    css = ".drag{animation:drag 5s ease-in-out 1s infinite}@keyframes drag{0%,15%{transform:translate(0,0)}45%,70%{transform:translate(124px,-8px)}90%,100%{transform:translate(0,0)}}"
    return "".join(out), css


def _landing():
    x, y = CX, CY
    out = [f'<rect x="{x}" y="{y}" width="{BW}" height="{BH-28}" fill="#101024"/>',
           f'<circle cx="{x+24}" cy="{y+20}" r="7" fill="{C["sun"]}"/>',
           *[f'<rect x="{x+250+k*44}" y="{y+17}" width="32" height="6" rx="3" fill="#5A5A78"/>' for k in range(3)],
           f'<rect x="{x+392}" y="{y+11}" width="54" height="18" rx="9" fill="{C["sun"]}"/>',
           f'<rect class="h1" x="{x+40}" y="{y+56}" width="290" height="20" rx="4" fill="#fff"/>',
           f'<rect class="h1" style="animation-delay:.15s" x="{x+40}" y="{y+84}" width="210" height="20" rx="4" fill="{C["sun"]}"/>',
           f'<rect x="{x+40}" y="{y+116}" width="250" height="7" rx="3.5" fill="#5A5A78"/>',
           f'<rect x="{x+40}" y="{y+129}" width="200" height="7" rx="3.5" fill="#5A5A78"/>',
           f'<rect class="cta" x="{x+40}" y="{y+150}" width="96" height="26" rx="13" fill="{C["sun"]}"/>',
           f'<rect x="{x+146}" y="{y+150}" width="86" height="26" rx="13" fill="none" stroke="#5A5A78"/>',
           f'<circle cx="{x+380}" cy="{y+110}" r="46" fill="none" stroke="#2E2E50" stroke-width="10"/>',
           f'<circle class="spin" cx="{x+380}" cy="{y+110}" r="46" fill="none" stroke="{C["sun"]}" stroke-width="10" stroke-dasharray="60 230" stroke-linecap="round"/>']
    logos = "".join(f'<rect x="{k*70}" y="0" width="54" height="14" rx="7" fill="#2E2E50"/>' for k in range(14))
    out.append(f'<clipPath id="mq"><rect x="{x}" y="{y+192}" width="{BW}" height="20"/></clipPath>'
               f'<g clip-path="url(#mq)"><g class="marquee" transform="translate({x} {y+196})">{logos}</g></g>')
    css = (".marquee{animation:mq 10s linear infinite}@keyframes mq{to{transform:translate(-470px,216px)}}"
           ".cta{animation:cta 2.4s ease-in-out infinite}@keyframes cta{50%{opacity:.7}}"
           ".spin{transform-box:fill-box;transform-origin:center;animation:spin 6s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
           ".h1{animation:pop .6s cubic-bezier(.2,.9,.3,1.25) .4s backwards}")
    # marquee keyframe must keep the group's own offset: animate an inner wrapper instead
    out[-1] = out[-1].replace(f'<g class="marquee" transform="translate({x} {y+196})">{logos}</g>',
                              f'<g transform="translate({x} {y+196})"><g class="marquee">{logos}</g></g>')
    css = css.replace("@keyframes mq{to{transform:translate(-470px,216px)}}", "@keyframes mq{to{transform:translateX(-280px)}}")
    return "".join(out), css


def _debate():
    x, y = CX, CY
    cx, cy, r = x + 300, y + 104, 68
    agents = [("Optimist", C["mint"]), ("Skeptic", C["coral"]), ("Security", C["sky"]),
              ("Financial", C["sun"]), ("Ethics", C["lilac"]), ("Legal", C["ink2"])]
    import math
    out = [f'<rect x="{x}" y="{y}" width="{BW}" height="{BH-28}" fill="{C["sheet"]}"/>',
           f'<rect x="{x+26}" y="{y+30}" width="110" height="150" rx="6" fill="#fff" stroke="{C["line"]}"/>',
           f'<path d="M{x+112} {y+30} v18 h24" fill="{C["paper2"]}" stroke="{C["line"]}"/>']
    out += [f'<rect x="{x+38}" y="{y+56+k*14}" width="{[80,70,84,60,76,50,72,64,40][k]}" height="5" rx="2.5" fill="{C["line"]}"/>' for k in range(9)]
    out.append(f'<rect x="{x+38}" y="{y+84}" width="70" height="5" rx="2.5" fill="{C["coral"]}"/>')
    out.append(f'<path d="M{x+140} {y+105} C{x+180} {y+105} {x+190} {cy} {cx-r-14} {cy}" fill="none" stroke="{C["line"]}" stroke-width="1.5" stroke-dasharray="3 4"/>')
    for k, (name, col) in enumerate(agents):
        a = -math.pi / 2 + k * math.pi / 3
        ax, ay = cx + r * math.cos(a), cy + r * math.sin(a)
        out.append(f'<path d="M{cx} {cy} L{ax:.1f} {ay:.1f}" stroke="{C["line"]}" stroke-width="1.2"/>')
        out.append(f'<g class="talk" style="animation-delay:{k*0.7:.1f}s"><circle cx="{ax:.1f}" cy="{ay:.1f}" r="17" fill="{col}"/>'
                   f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="23" fill="none" stroke="{col}" stroke-width="2" class="ring"/></g>'
                   f'<text class="mm" x="{ax:.1f}" y="{ay + (31 if math.sin(a) >= -0.1 else -25):.1f}" text-anchor="middle" style="font-size:8.5px" fill="{C["ink2"]}">{name}</text>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{C["ink"]}"/>'
               f'<text class="mm" x="{cx}" y="{cy+3.5}" text-anchor="middle" style="font-size:8.5px" fill="#fff">mod</text>')
    css = (".talk .ring{opacity:0;animation:talk 4.2s ease-out infinite;animation-delay:inherit}"
           "@keyframes talk{0%{opacity:.9}18%,100%{opacity:0}}")
    return "".join(out), css


def _ab():
    x, y = CX, CY
    out = [f'<rect x="{x}" y="{y}" width="{BW}" height="{BH-28}" fill="{C["paper2"]}"/>']
    for k, (tag, busy) in enumerate((("Theme A", False), ("Theme B", True))):
        px = x + 70 + k * 190
        out.append(f'<rect x="{px}" y="{y+10}" width="130" height="180" rx="18" fill="#fff" stroke="{C["ink"]}" stroke-width="2"/>'
                   f'<rect x="{px+50}" y="{y+16}" width="30" height="5" rx="2.5" fill="{C["ink"]}"/>')
        if not busy:   # calm: one hero image, one clear action
            out.append(f'<rect x="{px+12}" y="{y+30}" width="106" height="66" rx="10" fill="{C["sun2"]}"/>'
                       f'<circle cx="{px+65}" cy="{y+63}" r="18" fill="{C["sun"]}"/>'
                       f'<rect x="{px+12}" y="{y+108}" width="80" height="8" rx="4" fill="{C["ink"]}"/>'
                       f'<rect x="{px+12}" y="{y+122}" width="60" height="6" rx="3" fill="{C["line"]}"/>'
                       f'<rect class="cta2" x="{px+12}" y="{y+156}" width="106" height="24" rx="12" fill="{C["coral"]}"/>')
        else:          # busy: a grid of competing tiles and badges
            cols = [C["sun"], C["mint"], C["sky"], C["lilac"], C["coral"], C["sun"]]
            for j in range(6):
                bx, by = px + 12 + (j % 2) * 55, y + 30 + (j // 2) * 44
                out.append(f'<rect x="{bx}" y="{by}" width="51" height="40" rx="7" fill="{cols[j]}" opacity=".75"/>'
                           f'<rect x="{bx+4}" y="{by+30}" width="30" height="5" rx="2.5" fill="#fff"/>')
            out.append(f'<rect x="{px+86}" y="{y+24}" width="34" height="14" rx="7" fill="{C["coral"]}"/>'
                       f'<rect x="{px+12}" y="{y+164}" width="50" height="18" rx="9" fill="{C["ink"]}"/>'
                       f'<rect x="{px+68}" y="{y+164}" width="50" height="18" rx="9" fill="{C["coral"]}"/>')
        out.append(f'<text class="mm" x="{px+65}" y="{y+208}" text-anchor="middle" style="font-size:10.5px" fill="{C["ink"]}">{tag}</text>')
    # the attention dot: where the eye lands on each theme
    out.append(f'<circle class="eye" cx="{x+135}" cy="{y+168}" r="9" fill="{C["coral"]}" opacity=".35"/>')
    css = (".eye{animation:eye 6s ease-in-out infinite}@keyframes eye{0%,30%{transform:translate(0,0)}"
           "45%{transform:translate(170px,-120px)}55%{transform:translate(230px,-80px)}65%{transform:translate(200px,-20px)}"
           "80%,100%{transform:translate(0,0)}}")
    return "".join(out), css


MOCKS = {"crm": _crm, "landing": _landing, "debate": _debate, "ab": _ab}


def render(p: dict) -> str:
    mock, mock_css = MOCKS[p["mock"]]()
    where = p["where"]
    window = (f'<rect x="{BX}" y="{BY}" width="{BW}" height="{BH}" rx="12" fill="{C["sheet"]}" stroke="{C["line"]}"/>'
              f'<clipPath id="win"><rect x="{BX}" y="{BY}" width="{BW}" height="{BH}" rx="12"/></clipPath>'
              f'<g clip-path="url(#win)">{mock}</g>'
              f'<rect x="{BX}" y="{BY}" width="{BW}" height="28" rx="12" fill="{C["sheet"]}"/>'
              f'<rect x="{BX}" y="{BY+16}" width="{BW}" height="12" fill="{C["sheet"]}"/>'
              f'<path d="M{BX} {BY+28.5} H{BX+BW}" stroke="{C["line"]}"/>'
              + "".join(f'<circle cx="{BX+18+k*14}" cy="{BY+14}" r="4.5" fill="{c}"/>' for k, c in enumerate([C["coral"], C["sun"], C["mint"]]))
              + f'<rect x="{BX+80}" y="{BY+6}" width="{BW-160}" height="16" rx="8" fill="{C["paper2"]}"/>'
              f'<text class="m" x="{BX+BW/2}" y="{BY+17.5}" text-anchor="middle" style="font-size:9.5px" fill="{C["ink2"]}">{esc(where)}</text>')
    lines = _wrap(p["line"], 14, W - 64)
    story = (f'<text class="d" x="30" y="{BY+BH+46}" style="font-size:27px;letter-spacing:-.01em" fill="{C["ink"]}">{esc(p["title"])}</text>'
             f'<text class="mm" x="{W-30}" y="{BY+BH+42}" text-anchor="end" style="font-size:16px" fill="{C["coral"]}">↗</text>'
             + "".join(f'<text class="s" x="30" y="{BY+BH+72+j*19}" style="font-size:14px" fill="{C["ink2"]}">{esc(l)}</text>'
                       for j, l in enumerate(lines)))
    x, ty = 30, H - 36
    tags = []
    for t in p["stack"]:
        w = text_width(t, 11, "IBMPlexMono-Regular.ttf") + 16
        tags.append(f'<rect x="{x:.1f}" y="{ty}" width="{w:.1f}" height="21" rx="5" fill="{C["paper2"]}" stroke="{C["line"]}"/>'
                    f'<text class="m" x="{x+8:.1f}" y="{ty+14.5}" style="font-size:11px" fill="{C["ink"]}">{esc(t)}</text>')
        x += w + 6
    body = (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{C["paper"]}" stroke="{C["line"]}"/>'
            + window + story + "".join(tags))
    names = "OptimistSkepticSecurityFinancialEthicsLegalmodLeadTestdriveWonThemeAThemeB"
    text = p["title"] + p["line"] + "".join(p["stack"]) + where + names + "↗"
    desc = f'{p["title"]}: {p["line"]} Built with {", ".join(p["stack"])}.'
    return document(W, H, body, css=mock_css, text=text, families=("display", "sans", "mono"), title=p["title"], desc=desc)

"""Hero: a cinematic deep-blue horizon. A cool synthwave sun sets behind a distant skyline and
reflects on still water; the name sits on clear sky to the left and stays the focal point."""
from __future__ import annotations

import random

from .. import content as K
from ..svg import C, document, esc, text_width

W, H = 1000, 420
HZ = 292                       # horizon
SX, SR = 772, 92               # sun centre x and radius
SY = HZ - 30                   # sun centre, a little above the horizon
TX = 64                        # text column


def _stars(rnd):
    out, twinkle = [], []
    for _ in range(46):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(18, HZ - 70)
        if TX - 10 < x < TX + 600 and 100 < y < 280:   # keep the text area quiet
            continue
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([.6, .8, 1])}" opacity="{rnd.uniform(.25, .7):.2f}"/>')
    for k, (x, y) in enumerate([(612, 44), (884, 70), (468, 36), (958, 150)]):
        twinkle.append(f'<g class="tw" style="animation-delay:{k * 2.3:.1f}s"><circle cx="{x}" cy="{y}" r="1.4"/>'
                       f'<path d="M{x-5} {y} H{x+5} M{x} {y-5} V{y+5}" stroke="{C["text"]}" stroke-width=".6" opacity=".7"/></g>')
    return f'<g fill="{C["text"]}">{"".join(out)}{"".join(twinkle)}</g>'


def _skyline(rnd):
    """A minimal distant city spanning the sun, low on the left so the text stays clear."""
    x, out, wins = 400.0, [], []
    while x < W:
        w = rnd.uniform(6, 15)
        near_sun = abs(x - SX) < SR + 70
        h = rnd.uniform(10, 30) if near_sun else rnd.uniform(4, 16) * min(1, (x - 400) / 220 + .3)
        if near_sun and rnd.random() < .14:
            h += rnd.uniform(10, 18)                                     # an occasional taller tower
        out.append(f'<rect x="{x:.1f}" y="{HZ-h:.1f}" width="{w:.1f}" height="{h:.1f}"/>')
        if h > 18 and rnd.random() < .45:
            wins.append(f'<rect x="{x + w/2 - .7:.1f}" y="{HZ - h + 5:.1f}" width="1.4" height="1.4"/>')
        x += w + rnd.uniform(1, 4)
    return out, wins


def render() -> str:
    rnd = random.Random(26)
    sky_rects, wins = _skyline(rnd)
    skyline = f'<g fill="{C["bg"]}">{"".join(sky_rects)}</g><g fill="{C["cyan"]}" opacity=".7">{"".join(wins)}</g>'
    reflection_city = (f'<g transform="translate(0 {2*HZ}) scale(1 -1)" opacity=".28" fill="{C["navy"]}">{"".join(sky_rects)}</g>')

    # the sun: gradient disc, slit with widening gaps toward the horizon, inside a breathing glow
    slits = "".join(f'<rect x="{SX-SR-2}" y="{SY - 26 + i*10.5 + i*i*.55:.1f}" width="{2*SR+4}" height="{1.6 + i*1.05:.1f}" fill="#000"/>'
                    for i in range(8))
    sun = (f'<circle class="glow" cx="{SX}" cy="{SY}" r="{SR*2.7:.0f}" fill="url(#halo)"/>'
           f'<g opacity=".028">' + "".join(
               f'<path d="M{SX} {SY} L{SX-5} {SY-430} L{SX+5} {SY-430} Z" fill="{C["cyan"]}" transform="rotate({a} {SX} {SY})"/>'
               for a in (-66, -40, -16, 8, 32, 56)) + '</g>'
           f'<circle cx="{SX}" cy="{SY}" r="{SR}" fill="url(#sun)" mask="url(#slits)"/>')

    clouds = (f'<g filter="url(#soft)">'
              f'<g class="c1"><ellipse cx="640" cy="196" rx="130" ry="9" fill="{C["lavender"]}" opacity=".22"/>'
              f'<ellipse cx="700" cy="187" rx="70" ry="7" fill="{C["text"]}" opacity=".16"/></g>'
              f'<g class="c2"><ellipse cx="900" cy="236" rx="120" ry="7" fill="{C["electric"]}" opacity=".45"/>'
              f'<ellipse cx="860" cy="244" rx="80" ry="5" fill="{C["cyan"]}" opacity=".18"/></g>'
              f'<g class="c3"><ellipse cx="300" cy="74" rx="160" ry="10" fill="{C["blue2"]}" opacity=".9"/>'
              f'<ellipse cx="380" cy="66" rx="90" ry="7" fill="{C["electric"]}" opacity=".25"/></g></g>')

    # water: the sun's reflection as shimmering streaks that narrow with depth
    streaks = []
    for i in range(10):
        y = HZ + 7 + i * 11 + i * i * .45
        w = SR * 1.55 * (1 - i * .075)
        col = C["cyan"] if i % 3 else C["lavender"]
        streaks.append(f'<rect class="sh" style="animation-delay:{i*.45:.2f}s" x="{SX - w/2:.1f}" y="{y:.1f}" width="{w:.1f}" '
                       f'height="{2.2 - i*.08:.1f}" rx="1" fill="{col}" opacity="{.55 - i*.045:.2f}"/>')
    water = (f'<rect y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#water)"/>{reflection_city}'
             f'<g filter="url(#soft1)">{"".join(streaks)}</g>'
             f'<rect y="{HZ-.6}" width="{W}" height="1.4" fill="url(#horizon)"/>')

    # type
    name_w = text_width(K.NAME, 46, "Syncopate-Bold.ttf", 2)
    focus = f'  ·  '.join(K.FOCUS)
    text = (f'<g class="in" style="animation-delay:.2s">'
            f'<text class="d" x="{TX}" y="166" style="font-size:46px;letter-spacing:2px" fill="{C["cyan"]}" opacity=".35" filter="url(#bloom)">{esc(K.NAME)}</text>'
            f'<text class="d" x="{TX}" y="166" style="font-size:46px;letter-spacing:2px" fill="url(#ink)">{esc(K.NAME)}</text></g>'
            f'<text class="l in" style="animation-delay:.6s;font-size:27px" x="{TX}" y="222" fill="{C["text"]}">{esc(K.HEADLINE)}</text>'
            f'<g class="in" style="animation-delay:1s">'
            f'<rect x="{TX}" y="250" width="28" height="1.5" fill="{C["cyan"]}"/>'
            f'<text class="r" x="{TX + 42}" y="255" style="font-size:13.5px;letter-spacing:.06em" fill="{C["text2"]}">'
            + f'<tspan fill="{C["lavender"]}">  ·  </tspan>'.join(esc(f) for f in K.FOCUS) + '</text></g>')

    defs = (
        f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{C["bg"]}"/><stop offset=".42" stop-color="{C["navy"]}"/>'
        f'<stop offset=".62" stop-color="{C["blue2"]}"/><stop offset=".695" stop-color="#1A3C98"/></linearGradient>'
        f'<radialGradient id="aurora" cx=".22" cy=".1" r=".6"><stop offset="0" stop-color="{C["lavender"]}" stop-opacity=".16"/>'
        f'<stop offset="1" stop-color="{C["lavender"]}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="halo"><stop offset="0" stop-color="{C["cyan"]}" stop-opacity=".5"/>'
        f'<stop offset=".35" stop-color="{C["electric"]}" stop-opacity=".22"/><stop offset="1" stop-color="{C["electric"]}" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["text"]}"/>'
        f'<stop offset=".4" stop-color="{C["cyan"]}"/><stop offset=".78" stop-color="{C["lavender"]}"/><stop offset="1" stop-color="{C["electric"]}"/></linearGradient>'
        f'<mask id="slits"><rect width="{W}" height="{H}" fill="#fff"/>{slits}<rect y="{HZ}" width="{W}" height="{H-HZ}" fill="#000"/></mask>'
        f'<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["blue2"]}"/>'
        f'<stop offset=".5" stop-color="{C["navy"]}"/><stop offset="1" stop-color="{C["bg"]}"/></linearGradient>'
        f'<linearGradient id="horizon" x1="0" x2="1"><stop offset="0" stop-color="{C["cyan"]}" stop-opacity="0"/>'
        f'<stop offset=".77" stop-color="{C["cyan"]}" stop-opacity=".85"/><stop offset="1" stop-color="{C["cyan"]}" stop-opacity=".1"/></linearGradient>'
        f'<linearGradient id="ink" x1="0" y1="0" x2="0" y2="1"><stop offset=".2" stop-color="{C["text"]}"/>'
        f'<stop offset="1" stop-color="{C["cyan"]}"/></linearGradient>'
        '<filter id="soft" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="6"/></filter>'
        '<filter id="soft1" x="-10%" y="-200%" width="120%" height="500%"><feGaussianBlur stdDeviation=".8"/></filter>'
        '<filter id="bloom" x="-5%" y="-40%" width="110%" height="180%"><feGaussianBlur stdDeviation="7"/></filter>'
        f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>'
        f'<clipPath id="above"><rect width="{W}" height="{HZ}"/></clipPath>'
    )
    css = (
        ".glow{animation:glow 9s ease-in-out infinite}@keyframes glow{50%{opacity:.72}}"
        ".c1{animation:drift 70s ease-in-out infinite alternate}.c2{animation:drift 90s ease-in-out -30s infinite alternate}"
        ".c3{animation:drift 110s ease-in-out -50s infinite alternate}@keyframes drift{to{transform:translateX(-90px)}}"
        ".sh{transform-box:fill-box;transform-origin:center;animation:sh 6s ease-in-out infinite}"
        "@keyframes sh{50%{transform:scaleX(.82);opacity:.2}}"
        ".tw{animation:tw 9s ease-in-out infinite;opacity:.35}@keyframes tw{8%{opacity:1}16%{opacity:.35}}"
        ".au{animation:au 40s ease-in-out infinite alternate}@keyframes au{to{transform:translateX(60px)}}"
    )
    body = (f'<g clip-path="url(#frame)">'
            f'<rect width="{W}" height="{HZ}" fill="url(#sky)"/>'
            f'<rect class="au" x="-60" width="{W+120}" height="{HZ}" fill="url(#aurora)"/>'
            f'{_stars(rnd)}'
            f'<g clip-path="url(#above)">{sun}</g>{clouds}{skyline}{water}{text}</g>'
            f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{C["blue2"]}"/>')
    words = K.NAME + K.HEADLINE + "".join(K.FOCUS) + "·"
    return document(W, H, body, css=css, defs=defs, text=words, families=("display", "sans"),
                    title="Shahira Khan — Building intelligent systems.",
                    desc="A deep-blue horizon at dusk: a glowing synthwave sun sets behind a distant city skyline and "
                         "reflects on still water. Shahira Khan. Building intelligent systems. "
                         "Full Stack Development, AI Engineering, Agentic Systems.")

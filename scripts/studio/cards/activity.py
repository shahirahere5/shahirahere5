"""Commit palette: the contribution calendar as swatches, with the year read out as design tokens."""
from __future__ import annotations

from ..data import Year
from ..svg import C, document, esc, paper, text_width

W = 1000
CELL, GAP = 12.5, 3.2
GX, GY = 56, 112
SWATCH = {0: "#ECE6DB", 1: "#DCD5FF", 2: "#B4A7FF", 3: "#8F7CFF", 4: "#FF5B3A"}


def render(year: Year) -> str:
    step = CELL + GAP
    cells, months = [], []
    for i, week in enumerate(year.weeks):
        for k, day in enumerate(week):
            if day.count is None:
                continue
            x, y = GX + i * step, GY + k * step
            cells.append(f'<rect class="cell" style="animation-delay:{.2 + i*.025:.2f}s" x="{x:.1f}" y="{y:.1f}" '
                         f'width="{CELL}" height="{CELL}" rx="3.2" fill="{SWATCH[day.level]}"/>')
        for day in week:
            if day.count is not None and day.date.day == 1:
                months.append(f'<text class="m" x="{GX + i*step:.1f}" y="{GY-12}" style="font-size:10.5px" fill="{C["muted"]}">{day.date:%b}</text>')
    best = year.best_day
    bi = next(i for i, w in enumerate(year.weeks) if any(d.date == best.date for d in w))
    bk = next(k for k, d in enumerate(year.weeks[bi]) if d.date == best.date)
    bx, by = GX + bi * step, GY + bk * step
    grid_bottom = GY + 7 * step
    label = f"{best.date.day} {best.date:%b} · {best.count} contributions"
    lw = text_width(label, 11, "IBMPlexMono-Medium.ttf") + 20
    lx = min(max(bx - lw / 2, GX), W - 56 - lw)
    callout = (f'<g class="fade" style="animation-delay:1.8s">'
               f'<rect x="{bx-3:.1f}" y="{by-3:.1f}" width="{CELL+6}" height="{CELL+6}" rx="5" fill="none" stroke="{C["ink"]}" stroke-width="1.6"/>'
               f'<path d="M{bx+CELL/2:.1f} {by+CELL+3:.1f} V{grid_bottom+16:.1f}" stroke="{C["ink"]}" stroke-width="1.2"/>'
               f'<rect x="{lx:.1f}" y="{grid_bottom+16:.1f}" width="{lw:.1f}" height="22" rx="6" fill="{C["ink"]}"/>'
               f'<text class="mm" x="{lx+lw/2:.1f}" y="{grid_bottom+31:.1f}" text-anchor="middle" style="font-size:11px" fill="#fff">{esc(label)}</text></g>')
    legend = "".join(f'<rect x="{W-92-5*17+k*17}" y="47" width="{CELL}" height="{CELL}" rx="3.2" fill="{SWATCH[k]}"/>' for k in range(5))
    tokens = [("--contributions", str(year.total)), ("--active-days", str(year.active_days)),
              ("--longest-streak", f"{year.longest_streak}d"), ("--peak", f"{best.date.day} {best.date:%b}")]
    tx, ty = GX, grid_bottom + 66
    tok = []
    for k, (name, val) in enumerate(tokens):
        w = text_width(f"{name}: {val};", 13, "IBMPlexMono-Regular.ttf") + 24
        tok.append(f'<g class="pop" style="animation-delay:{1.2 + k*.1:.2f}s"><rect x="{tx:.1f}" y="{ty}" width="{w:.1f}" height="32" rx="8" fill="{C["sheet"]}" stroke="{C["line"]}"/>'
                   f'<text class="m" x="{tx+12:.1f}" y="{ty+21}" style="font-size:13px" fill="{C["lilac"]}">{esc(name)}<tspan fill="{C["ink2"]}">: </tspan>'
                   f'<tspan fill="{C["coral"]}">{esc(val)}</tspan><tspan fill="{C["ink2"]}">;</tspan></text></g>')
        tx += w + 10
    H = ty + 54
    head = (f'<text class="sb" x="{GX}" y="58" style="font-size:22px" fill="{C["ink"]}">Commit palette</text>'
            f'<text class="m" x="{GX}" y="80" style="font-size:11.5px" fill="{C["muted"]}">'
            f'every swatch is a day on GitHub · {year.start:%d %b %Y} → {year.end:%d %b %Y}</text>'
            f'<text class="m" x="{W-92-5*17-8}" y="57" text-anchor="end" style="font-size:10.5px" fill="{C["muted"]}">less</text>'
            f'<text class="m" x="{W-92+6}" y="57" style="font-size:10.5px" fill="{C["muted"]}">more</text>')
    css = ".cell{animation:fade .5s ease-out backwards}"
    pat, canvas = paper(W, H)
    text = ("Commitpaletteeveryswatchisadayon GitHub·→lessmore" + label + "".join(n + v + ":;" for n, v in tokens)
            + "JanFebMarAprMayJunJulAugSepOctNovDec0123456789")
    desc = (f"Contribution calendar from {year.start:%d %B %Y} to {year.end:%d %B %Y}: {year.total} contributions on "
            f"{year.active_days} days, longest streak {year.longest_streak} days, peak {best.date:%d %B} with {best.count}.")
    return document(W, H, canvas + head + legend + "".join(months) + "".join(cells) + callout + "".join(tok),
                    css=css, defs=pat, text=text, families=("sans", "mono"), title="Commit palette", desc=desc)

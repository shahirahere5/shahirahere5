"""GitHub activity: the real contribution calendar in the deep-blue palette, with three honest numbers.
Data comes from GitHub's GraphQL API via scripts/fetch_contributions.py (refreshed daily by the workflow)."""
from __future__ import annotations

from ..data import Year
from ..svg import C, document, esc

W = 1000
CELL, GAP = 12, 3.2
LEVEL = {0: "#0C1D49", 1: "#1B3C8C", 2: "#315FEA", 3: "#83D9FF", 4: "#A99BFF"}


def render(year: Year) -> str:
    step = CELL + GAP
    gw = len(year.weeks) * step - GAP
    gx, gy = (W - gw) / 2, 118
    cells, months = [], []
    for i, week in enumerate(year.weeks):
        for k, day in enumerate(week):
            if day.count is None:
                continue
            cells.append(f'<rect x="{gx + i*step:.1f}" y="{gy + k*step:.1f}" width="{CELL}" height="{CELL}" rx="3" fill="{LEVEL[day.level]}"/>')
        for day in week:
            if day.count is not None and day.date.day == 1:
                months.append(f'<text class="r" x="{gx + i*step:.1f}" y="{gy - 12}" style="font-size:10.5px" fill="{C["text2"]}">{day.date:%b}</text>')
    stats = [(str(year.total), "contributions"), (str(year.active_days), "active days"), (f"{year.longest_streak}", "day streak")]
    st = []
    for k, (num, label) in enumerate(stats):
        x = W - 48 - (2 - k) * 124
        st.append(f'<text class="sb" x="{x}" y="58" text-anchor="end" style="font-size:22px" fill="{C["text"]}">{esc(num)}</text>'
                  f'<text class="r" x="{x}" y="77" text-anchor="end" style="font-size:11px" fill="{C["text2"]}">{esc(label)}</text>')
    H = gy + 7 * step + 46
    legend = "".join(f'<rect x="{W - 48 - 5*16 + k*16 - 34:.0f}" y="{H - 34}" width="11" height="11" rx="2.5" fill="{LEVEL[k]}"/>' for k in range(5))
    body = (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{C["navy"]}" stroke="{C["blue2"]}"/>'
            f'<text class="d" x="48" y="54" style="font-size:10px;letter-spacing:3px" fill="{C["text2"]}">CONTRIBUTIONS</text>'
            f'<text class="r" x="48" y="76" style="font-size:12px" fill="{C["text2"]}" opacity=".8">'
            f'{year.start:%d %b %Y} — {year.end:%d %b %Y}</text>'
            + "".join(st) + "".join(months) + "".join(cells)
            + f'<text class="r" x="48" y="{H - 24}" style="font-size:11px" fill="{C["text2"]}" opacity=".75">Updated daily from GitHub</text>'
            + legend
            + f'<text class="r" x="{W - 48 - 5*16 - 42:.0f}" y="{H - 24.5}" text-anchor="end" style="font-size:10.5px" fill="{C["text2"]}">less</text>'
            + f'<text class="r" x="{W - 48 - 34 + 6:.0f}" y="{H - 24.5}" style="font-size:10.5px" fill="{C["text2"]}">more</text>')
    text = ("CONTRIBUTIONS—" + "".join(n + l for n, l in stats) + "UpdateddailyfromGitHublessmore"
            + "JanFebMarAprMayJunJulAugSepOctNovDec0123456789")
    desc = (f"GitHub contributions from {year.start:%d %B %Y} to {year.end:%d %B %Y}: {year.total} contributions on "
            f"{year.active_days} days; longest streak {year.longest_streak} days.")
    return document(W, H, body, text=text, families=("display", "sans"), title="GitHub contributions", desc=desc, animated=False)

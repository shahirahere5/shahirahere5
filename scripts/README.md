# Profile asset generator

Everything in `assets/` is generated. Change the words in `nocturne/content.py`, then render:

```bash
pip install -r scripts/requirements.txt
python scripts/fetch_contributions.py   # needs GITHUB_TOKEN; skips quietly without one
python scripts/render.py
```

| Path | What it is |
|---|---|
| `nocturne/content.py` | Name, headline, focus line, projects, stack groups |
| `nocturne/svg.py` | Palette, font subsetting (fonts are embedded as woff2 subsets), SVG wrapper |
| `nocturne/icons.py` | 11 tech marks from Simple Icons (CC0), drawn monochrome |
| `nocturne/cards/hero.py` | The horizon banner: sky, sun, clouds, skyline, water, type |
| `nocturne/cards/project.py` · `stack.py` · `activity.py` | Project cards, technology row, contribution calendar |
| `nocturne/cards/title.py` · `divider.py` | Section titles (dark and light variants) and the closing horizon |
| `fetch_contributions.py` | GitHub GraphQL fetch of the last 365 days into `data/contributions.json` |

**Motion.** Only the hero and project cards move, slowly. Each has a still twin in `assets/static/` that the README serves through `<picture><source media="(prefers-reduced-motion: reduce)">`, because browsers don't pass that preference into SVGs loaded as images. `STATIC=1 python scripts/render.py` renders everything still.

**Refresh.** `.github/workflows/render-profile.yml` runs daily and on manual dispatch, refetches contributions, re-renders and commits only when something changed. It uses the built-in token with `contents: write` and nothing else.

**Fonts.** Syncopate (Apache 2.0) and Sora (SIL OFL), licences in `assets/fonts/`.

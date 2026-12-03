# Profile card generator

The SVGs in `assets/` are generated. Change the words in `studio/content.py` and the look in `studio/cards/`, then render:

```bash
pip install -r scripts/requirements.txt
python scripts/fetch_contributions.py   # needs GITHUB_TOKEN; skips quietly without one
python scripts/render.py
```

| Path | What it is |
|---|---|
| `studio/content.py` | All copy: tagline, stack, case studies, other projects |
| `studio/svg.py` | Palette, cursor and canvas helpers, font subsetting (fonts are embedded as woff2 subsets) |
| `studio/data.py` | Folds `data/contributions.json` into GitHub-style weeks |
| `studio/cards/*.py` | hero, stack (component sheet), project (browser mock-ups), activity (commit palette), section |
| `fetch_contributions.py` | GraphQL fetch of the last 365 days into `data/contributions.json` |

**Motion.** Animated cards are written twice: `assets/<card>.svg` and a final-frame twin in `assets/static/`. The README serves the twin through `<picture><source media="(prefers-reduced-motion: reduce)">`, since browsers don't pass that preference into SVGs loaded as images.

**Refresh.** `.github/workflows/render-profile.yml` runs daily, on manual dispatch, and when the generator changes. It re-renders the commit palette and commits only when something changed, with `contents: write` and nothing else.

Fonts: Bricolage Grotesque (static instances cut from the variable font) and IBM Plex Mono, both under the SIL Open Font License (see `assets/fonts/`).

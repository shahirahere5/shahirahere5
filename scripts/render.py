"""Render every profile card into assets/.

    python scripts/render.py

Animated cards are written twice: assets/<name>.svg and a final-frame twin in assets/static/,
which the README serves to visitors who prefer reduced motion. STATIC=1 makes everything still.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from studio import content as K  # noqa: E402
from studio import svg  # noqa: E402
from studio.cards import activity, button, hero, project, section, stack  # noqa: E402
from studio.data import load  # noqa: E402

OUT = svg.ROOT / "assets"
SECTIONS = [("01", "Components", "what I build with"), ("02", "Case studies", "selected work"),
            ("03", "Commit palette", "a year on GitHub"), ("04", "Say hi", "find me")]


def animated(year):
    yield "hero.svg", hero.render
    yield "stack.svg", stack.render
    yield "activity.svg", lambda: activity.render(year)
    for p in K.PROJECTS:
        yield f"projects/{p['slug']}.svg", lambda p=p: project.render(p)


def main() -> None:
    year = load()
    forced = svg.STATIC
    for name, make in animated(year):
        svg.STATIC = forced
        svg.write(OUT / name, make())
        svg.STATIC = True
        svg.write(OUT / "static" / name, make())
    svg.STATIC = forced
    for no, title, note in SECTIONS:
        svg.write(OUT / "sections" / f"{no}.svg", section.render(no, title, note))
    for slug, *_ in K.LINKS:
        svg.write(OUT / "links" / f"{slug}.svg", button.render(slug))
    for path in sorted(OUT.rglob("*.svg")):
        print(f"{path.stat().st_size/1024:7.1f} KB  {path.relative_to(svg.ROOT)}")


if __name__ == "__main__":
    main()

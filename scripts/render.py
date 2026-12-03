"""Render every profile asset into assets/.

    python scripts/render.py

Animated assets (hero, project cards) are written twice: assets/<name>.svg and a final-frame twin in
assets/static/, which the README serves to visitors who prefer reduced motion.
STATIC=1 renders everything still (useful for preview screenshots).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from nocturne import content as K  # noqa: E402
from nocturne import svg  # noqa: E402
from nocturne.cards import activity, divider, hero, project, stack, title  # noqa: E402
from nocturne.data import load  # noqa: E402

OUT = svg.ROOT / "assets"
TITLES = ["About", "Selected projects", "Technology", "GitHub activity", "Contact"]


def slug(label: str) -> str:
    return label.lower().replace(" ", "-")


def main() -> None:
    animated = [("hero.svg", hero.render)] + [
        (f"projects/{p['slug']}.svg", lambda p=p, i=i: project.render(p, i)) for i, p in enumerate(K.PROJECTS, 1)]
    forced = svg.STATIC
    for name, make in animated:
        svg.STATIC = forced
        svg.write(OUT / name, make())
        svg.STATIC = True
        svg.write(OUT / "static" / name, make())
    svg.STATIC = forced
    svg.write(OUT / "stack.svg", stack.render())
    svg.write(OUT / "activity.svg", activity.render(load()))
    svg.write(OUT / "dividers" / "horizon.svg", divider.render())
    for label in TITLES:
        for theme in ("dark", "light"):
            svg.write(OUT / "titles" / f"{slug(label)}-{theme}.svg", title.render(label, theme))
    for path in sorted(OUT.rglob("*.svg")):
        print(f"{path.stat().st_size/1024:7.1f} KB  {path.relative_to(svg.ROOT)}")


if __name__ == "__main__":
    main()

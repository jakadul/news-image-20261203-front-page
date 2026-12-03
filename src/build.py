"""Turns stories.py and style.css into one HTML page. One job: assembling markup.

Usage: python3 src/build.py <out.html>
"""
import sys
from pathlib import Path

from icons import icon
import stories

HERE = Path(__file__).parent


def badge(kind: str) -> str:
    return f'<span class="badge {kind}">{kind}</span>'


def card(item: tuple) -> str:
    name, region, head, fact, kind = item
    return (f'<div class="card"><div class="top">{icon(name, 40)}'
            f'<div><div class="tag">{region}</div>{badge(kind)}</div></div>'
            f'<h2>{head}</h2><p>{fact}</p></div>')


def lead_panel() -> str:
    name, region, head, fact, kind = stories.LEAD
    return (f'<div class="lead">{icon(name, 96)}<div>'
            f'<div class="tag">{region} · TOP STORY {badge(kind)}</div>'
            f'<h1>{head}</h1><p>{fact}</p></div></div>')


def numbers_panel() -> str:
    cells = "".join(f'<div><b>{figure}</b><span>{caption}</span></div>' for figure, caption in stories.NUMBERS)
    return f'<div class="numbers">{cells}</div>'


def also_panel() -> str:
    rows = "".join(f"<div>▪ {line}</div>" for line in stories.ALSO)
    return f'<div class="also"><h3>ALSO ON 3 DEC</h3>{rows}</div>'


def page() -> str:
    css = (HERE / "style.css").read_text()
    cards = "".join(card(c) for c in stories.CARDS)
    return (f'<!doctype html><meta charset="utf-8"><style>{css}</style><body>'
            f'<header><div class="kick">WORLD NEWS IN ONE IMAGE</div>'
            f'<div class="date">{stories.DATE}</div><div class="strip">{stories.STRIP}</div></header>'
            f'{numbers_panel()}{lead_panel()}<div class="grid">{cards}</div>{also_panel()}'
            f'<footer><b>DATE CHECK — left out, other days:</b> {stories.LEFT_OUT}</footer></body>')


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(page())

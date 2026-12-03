"""Builds page.html (1024x1024 front page) from stories.json."""
import json, sys
from pathlib import Path
from icons import icon

BADGE = {"OFFICIAL": "#1b7f3b", "REPORTED": "#1d6fb8", "CLAIM": "#b5560a", "SCHEDULED": "#6a3d9a"}
CSS = """
*{box-sizing:border-box;margin:0}
body{width:1024px;height:1024px;background:#f6efdc;font-family:'DejaVu Sans','Liberation Sans',Arial,sans-serif;color:#14213d;padding:14px;display:flex;flex-direction:column;gap:8px}
header{background:#14213d;color:#fff;padding:8px 18px;border-radius:6px;text-align:center}
.kick{font-size:17px;letter-spacing:3px;color:#f4a300;font-weight:800}
.date{font-size:56px;font-weight:900;line-height:1.05}
.strip{font-size:19px;font-weight:700;color:#e8e2cf;margin-top:2px}
.lead{display:flex;gap:18px;align-items:center;background:#fff;border:5px solid #d62828;border-radius:6px;padding:8px 18px}
.lead h1{font-size:36px;line-height:1.05;font-weight:900;margin:4px 0}
.lead p{font-size:22px;font-weight:700;line-height:1.2}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;flex:1}
.card{background:#fff;border:3px solid #14213d;border-radius:6px;padding:7px 10px;display:flex;flex-direction:column;gap:4px;position:relative}
.card .top{display:flex;align-items:center;gap:8px}
.reg{font-size:18px;font-weight:900;letter-spacing:1px;color:#d62828}
.card h2{font-size:23px;line-height:1.08;font-weight:900}
.card p{font-size:17px;font-weight:700;line-height:1.2;color:#2a3558}
.badge{color:#fff;font-size:16px;font-weight:900;padding:2px 8px;border-radius:3px;letter-spacing:1px;display:inline-block}
.lead .badge{font-size:20px;padding:3px 10px}
.src{font-size:16px;font-weight:700;color:#5b6480;margin-top:4px}
.also{background:#fff;border:3px solid #14213d;border-radius:6px;padding:6px 12px;white-space:nowrap;display:grid;grid-template-columns:1fr 1fr;gap:1px 14px;font-size:17px;font-weight:700;line-height:1.25}
.also h3{grid-column:1/3;font-size:17px;letter-spacing:1px;color:#d62828;font-weight:900}
footer{background:#14213d;color:#fff;border-radius:6px;padding:7px 14px;font-size:18px;font-weight:700;line-height:1.25}
footer b{color:#f4a300}
"""


def card(c: dict, size: int) -> str:
    return (f'<div class="card"><div class="top">{icon(c["icon"], size)}<div><div class="reg">{c["region"]}</div>'
            f'<span class="badge" style="background:{BADGE[c["badge"]]}">{c["badge"]}</span></div></div>'
            f'<h2>{c["head"]}</h2><p>{c["fact"]}</p></div>')


def build(data: dict) -> str:
    L = data["lead"]
    lead = (f'<div class="lead">{icon(L["icon"], 120)}<div><div class="reg" style="font-size:24px">{L["region"]} · TOP STORY '
            f'<span class="badge" style="background:{BADGE[L["badge"]]}">{L["badge"]}</span></div>'
            f'<h1>{L["head"]}</h1><p>{L["fact"]}</p></div></div>')
    cards = "".join(card(c, 46) for c in data["cards"])
    also = '<div class="also"><h3>ALSO ON 3 DEC</h3>' + ''.join(f'<div>▪ {a}</div>' for a in data['also']) + '</div>'
    return (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>'
            f'<header><div class="kick">WORLD NEWS IN ONE IMAGE</div><div class="date">{data["date"]}</div>'
            f'<div class="strip">{data["strip"]}</div></header>'
            f'{lead}<div class="grid">{cards}</div>{also}'
            f'<footer><b>DATE CHECK — left out, other days:</b> {data["excluded"]}</footer></body>')


if __name__ == "__main__":
    here = Path(__file__).parent
    data = json.loads((here / "stories.json").read_text())
    Path(sys.argv[1]).write_text(build(data))

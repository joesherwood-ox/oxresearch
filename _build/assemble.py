"""Assemble story sources in _build/stories/src/*.src.html into _build/stories/<slug>.html.
Placeholders: {{CSS}} shared story CSS, {{HELPERS}} shared chart helpers, {{NGRAM}} etc. data files listed below."""
import pathlib, json
R = pathlib.Path(__file__).resolve().parent
css = (R/"stories"/"_shared.css").read_text(); helpers = (R/"stories"/"_shared.js").read_text()
DATA = {"{{NGRAM}}": R.parent/"_data"/"burnout-before-burnout"/"ngram.json"}
for src in (R/"stories"/"src").glob("*.src.html"):
    h = src.read_text().replace("{{CSS}}", css).replace("{{HELPERS}}", helpers)
    for k, p in DATA.items():
        if k in h: h = h.replace(k, p.read_text())
    (R/"stories"/src.name.replace(".src.html", ".html")).write_text(h)
    print("assembled", src.name)

"""Generates the oxresearch.org pages. Run: python3 _build/build.py (from repo root).
Edit content here, not in the generated .html files."""
import os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
FORM = "https://formspree.io/f/mrbaeekj"
EMAIL = "contact@oxresearch.org"
YEAR = 2026

NAV = [("Research", "/research/"), ("Tools", "/tools/"), ("About", "/about/")]

STORIES = [
  {"slug": "black-new-york", "title": "Black New York, 1626 to today",
   "dek": "An animated map of four centuries of Black migration across the five boroughs, tracing how slavery and its aftermath shaped where people lived, what they owned and what was taken.",
   "tags": "History · Housing · Migration", "date": "December 2026",
   "facts": [("42%", "of New York City households held enslaved people in 1703"),
             ("$125", "bought Andrew Williams three lots in Seneca Village in 1825, 32 years before the city razed it for Central Park"),
             ("~200,000", "fewer Black residents lived in New York City in 2020 than in 2000")]},
]

def page(path, title, desc, body, current=None):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h==current else ""}>{t}</a>' for t, h in NAV)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="/assets/brand/icon-64.png">
<link rel="apple-touch-icon" href="/assets/brand/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<header class="site"><div class="wrap"><a href="/" aria-label="Ox Research home"><img src="/assets/brand/logo-white.png" alt="Ox Research" width="480" height="92"></a><nav aria-label="Main">{nav}</nav></div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap"><span>© {YEAR} Ox Research · Research and business inquiries: <a href="mailto:{EMAIL}">{EMAIL}</a></span><span>{" · ".join(f'<a href="{h}">{t}</a>' for t,h in NAV+[("Contact","/contact/")])}</span></div></footer>
</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)

def newsletter(band=True):
    return f"""<section class="section {'band' if band else 'tint'}"><div class="wrap">
<div class="kicker">New research by email</div><h2>Get each new investigation when it's published.</h2>
<p class="{'' if band else 'muted'}" style="max-width:640px">About one story a month. No spam, and your address is never shared.</p>
<form class="inline" action="{FORM}" method="POST"><input type="hidden" name="_subject" value="Ox Research newsletter signup"><input type="hidden" name="type" value="newsletter">
<label class="sr" style="position:absolute;left:-9999px" for="nl">Email</label><input id="nl" type="email" name="email" required placeholder="you@example.com"><button class="btn solid" type="submit">Subscribe</button></form>
</div></section>"""

def story_row(s):
    return f"""<a class="story" href="/research/{s['slug']}/"><img src="/research/{s['slug']}/thumb.jpg" alt="Preview of {s['title']}" loading="lazy" width="1200" height="956">
<div><div class="kicker">{s['tags']} · {s['date']}</div><h2>{s['title']}</h2><p class="muted">{s['dek']}</p><span class="btn">Explore the story →</span></div></a>"""

def facts(s):
    return "".join(f'<a class="card fact" href="/research/{s["slug"]}/"><b>{n}</b><span class="muted">{t}</span></a>' for n,t in s["facts"])

# ---------- HOME ----------
f = STORIES[0]
page("/", "Ox Research · Stories from the data on work, health and history",
     "Ox Research turns public records, census data and published research into visual stories about work, health and the history behind them.",
f"""<section class="band section"><div class="wrap grid2">
<div><div class="kicker">Ox Research</div><h1>The stories behind the numbers.</h1>
<p style="font-size:19px;opacity:.9">We turn public records, census data and published research into visual stories about work, health, place and the history that shaped them.</p>
<p><a class="btn solid" href="/research/{f['slug']}/">Explore the latest story</a></p></div>
<a class="feature" href="/research/{f['slug']}/"><img src="/research/{f['slug']}/thumb.jpg" alt="Animated map of Black New York neighborhoods and migration flows, 1960" width="1200" height="956"><div class="cap"><b>{f['title']}</b><span>{f['dek']}</span></div></a>
</div></section>
<section class="section"><div class="wrap"><div class="kicker">From the latest story</div><h2>{f['title']}</h2>
<div class="grid3" style="margin-top:16px">{facts(f)}</div></div></section>
<section class="section tint"><div class="wrap"><div class="kicker">What we cover</div><h2>Three beats</h2>
<div class="grid3" style="margin-top:16px">
<div class="card"><h3>The history of work</h3><p class="muted">Who did the work, under what terms, and who profited, from slavery and indenture to gig platforms.</p></div>
<div class="card"><h3>Health on the job</h3><p class="muted">Injury, burnout and exposure: what workplace health data shows, and what it leaves out.</p></div>
<div class="card"><h3>Place and opportunity</h3><p class="muted">How land, housing and policy shaped who could build wealth, and where.</p></div>
</div><p style="margin-top:20px"><a href="/research/">All research →</a></p></div></section>
{newsletter()}
""", "/")

# ---------- RESEARCH INDEX ----------
page("/research/", "Research · Ox Research", "Data-driven investigations and visual stories from Ox Research.",
f"""<section class="section"><div class="wrap"><div class="kicker">Research</div><h1>Stories from the data</h1>
<p class="muted prose">Investigations built on public records, census data and peer-reviewed research. Every story lists its sources and methods, and every figure can be traced to them.</p>
{''.join(story_row(s) for s in STORIES)}</div></section>
{newsletter(False)}""", "/research/")

# ---------- TOOLS ----------
page("/tools/", "Tools · Ox Research", "Tools from Ox Research for turning behavioral science into action.",
"""<section class="section"><div class="wrap"><div class="kicker">Tools</div><h1>Ox tools</h1>
<p class="muted prose">Software that puts behavioral science and research methods to work.</p>
<div class="grid3" style="margin-top:24px">
<div class="card"><h3>OxAction</h3><div class="muted">In development</div><p>A goal-tracking app grounded in behavioral science. It connects life domains to initiatives, actions and the patterns in what you actually do.</p><a href="https://oxaction.com">oxaction.com →</a></div>
<div class="card"><h3>Ox Surveys</h3><div class="muted">Prototype</div><p>A survey builder for organizing projects and drafting questionnaires. Data is stored only in your browser.</p><a href="/surveys/">Try the prototype →</a></div>
</div></div></section>""", "/tools/")

# ---------- ABOUT ----------
page("/about/", "About · Ox Research", "About Ox Research: an independent research publication.",
f"""<section class="section"><div class="wrap prose"><div class="kicker">About</div><h1>About Ox Research</h1>
<p>Ox Research is an independent research publication. We dig into public records, census data and published studies to surface the patterns, histories and decisions that shape how people work and live, and we show what we find in maps and charts anyone can explore.</p>
<p>Our work draws on training in social science research, industrial-organizational psychology and occupational health psychology, with fieldwork in English and Spanish.</p>
<h2 style="margin-top:40px">How we work</h2>
<p><b>Sources first.</b> Every story lists its sources and methods. Estimates are labeled as estimates.</p>
<p><b>Uncertainty stated plainly.</b> Where the record is thin or definitions change, we say so on the page.</p>
<p><b>Corrections.</b> If we get something wrong, we fix it and note the change. Send corrections to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2 style="margin-top:40px">Inquiries</h2>
<p class="muted">We also take on a limited number of commissioned studies on workplaces and workforces. Direct research and business inquiries to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>""", "/about/")

# ---------- CONTACT ----------
page("/contact/", "Contact · Ox Research", "Contact Ox Research with story tips, corrections, press or research inquiries.",
f"""<section class="section"><div class="wrap"><div class="kicker">Contact</div><h1>Contact us</h1>
<p class="muted prose">Story tips, corrections, press requests and research or business inquiries. You can also write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<form class="f" action="{FORM}" method="POST">
<label>Name<input name="name" required autocomplete="name"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>Topic<select name="topic"><option>Story tip</option><option>Correction</option><option>Press or media</option><option>Research or business inquiry</option><option>Something else</option></select></label>
<label>Message<textarea name="message" rows="6" required></textarea></label>
<button class="btn solid" type="submit">Send</button></form></div></section>""", "/contact/")

# ---------- REDIRECT STUBS for old URLs ----------
OLD = {"work/index.html": "/contact/", "services.html": "/contact/", "products.html": "/contact/", "courses.html": "/", "research.html": "/research/",
       "surveys.html": "/tools/", "about.html": "/about/", "contact.html": "/contact/"}
for old, new in OLD.items():
    (ROOT / old).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / old).write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{new}"><meta http-equiv="refresh" content="0; url={new}"></head><body><a href="{new}">This page has moved.</a></body></html>\n')

# ---------- STORY: wrap the standalone map with a back bar ----------
src = ROOT / "_build" / "stories" / "black-new-york.html"
if src.exists():
    h = src.read_text()
    bar = ('<div style="background:#161759;padding:8px 22px;font:600 14px/1.4 Inter,system-ui,sans-serif;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px">'
           '<a href="/research/" style="color:#fff;text-decoration:none">← Ox Research</a>'
           f'<a href="mailto:{EMAIL}?subject=Black%20New%20York%20story" style="color:#f0a43a;text-decoration:none">Contact the author</a></div>')
    h = h.replace("<body>", "<body>\n" + bar, 1)
    h = h.replace("<title>", '<link rel="icon" href="/assets/brand/icon-64.png">\n<title>', 1)
    (ROOT / "research" / "black-new-york" / "index.html").write_text(h)
print("built")

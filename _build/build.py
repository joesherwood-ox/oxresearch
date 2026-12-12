"""Generates the oxresearch.org pages. Run: python3 _build/build.py (from repo root).
Edit content here, not in the generated .html files."""
import os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
FORM = "https://formspree.io/f/mrbaeekj"
EMAIL = "contact@oxresearch.org"
YEAR = 2026

NAV = [("Research", "/research/"), ("Ask a question", "/contact/"), ("Tools", "/tools/"), ("About", "/about/")]

# Shown on the home page under "Top stories" until enough published stories exist.
UPCOMING = [
  {"title": "Who does the dangerous work", "dek": "A century of workplace injury and death data, and how the risk has been distributed across workers."},
  {"title": "Burnout before it had a name", "dek": "How work stress was described, measured and blamed, from factory fatigue studies to today's surveys."},
  {"title": "The night shift", "dek": "Who has worked through the night, and what research shows about the toll on sleep, health and family life."},
]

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
<footer class="site"><div class="wrap"><span>© {YEAR} Ox Research · Questions and inquiries: <a href="mailto:{EMAIL}">{EMAIL}</a></span><span>{" · ".join(f'<a href="{h}">{t}</a>' for t,h in NAV)}</span></div></footer>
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
def top_cards():
    pub = [f'''<a class="card top" href="/research/{s['slug']}/"><img src="/research/{s['slug']}/thumb.jpg" alt="" loading="lazy" width="1200" height="956"><div class="kicker">{s['tags']}</div><h3>{s['title']}</h3><p class="muted">{s['dek']}</p></a>''' for s in STORIES[1:4]]
    up = [f'''<div class="card top"><div class="soon">In development</div><h3>{u['title']}</h3><p class="muted">{u['dek']}</p></div>''' for u in UPCOMING]
    return "".join((pub+up)[:3]) if len(pub)<3 else "".join(pub)
page("/", "Ox Research · Stories from the data on work, health and history",
     "Ox Research turns public records, census data and published research into visual stories about human labor over time: working conditions, health and the history behind them.",
f"""<section class="band section"><div class="wrap grid2">
<div><div class="kicker">Featured story · {f['tags']}</div><h1>{f['title']}</h1>
<p style="font-size:19px;opacity:.9">{f['dek']}</p>
<p><a class="btn solid" href="/research/{f['slug']}/">Explore the map</a></p></div>
<a class="feature" href="/research/{f['slug']}/" aria-label="Open {f['title']}"><img src="/research/{f['slug']}/thumb.jpg" alt="Animated map of Black New York neighborhoods and migration flows, 1960" width="1200" height="956"></a>
</div></section>
<section class="section"><div class="wrap"><div class="kicker">From the featured story</div>
<div class="grid3">{facts(f)}</div></div></section>
<section class="section tint"><div class="wrap"><div class="kicker">Top stories</div><h2>More from Ox Research</h2>
<p class="muted prose">Human labor over time: who did the work, under what conditions, and what it did to people's health and lives.</p>
<div class="grid3" style="margin-top:16px">{top_cards()}</div>
<p style="margin-top:20px"><a href="/research/">All research →</a></p></div></section>
<section class="section"><div class="wrap grid2" style="align-items:start">
<div><div class="kicker">Ask a question</div><h2>Have a question you want answered?</h2></div>
<div><p>Bring us a story you want explored or a question about your workplace, your industry or your community. We design the methods to fit your question, your goals and the nature of what you're asking, and we report what we find.</p>
<p class="muted">We don't make recommendations. We answer questions, so you can make your own decisions with a fuller understanding of working conditions and the people involved.</p>
<p><a class="btn" href="/contact/">Ask a question</a></p></div></div></section>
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
page("/about/", "About · Ox Research", "About Ox Research: an independent research publication on human labor over time.",
f"""<section class="section"><div class="wrap prose"><div class="kicker">About</div><h1>About Ox Research</h1>
<p>Ox Research is an independent research publication about human labor over time: who did the work, the conditions they worked under, and the psychological and health effects on workers. We dig into public records, census data and published studies, and we show what we find in maps and charts anyone can explore.</p>
<p>Our work draws on social science research methods, industrial-organizational psychology and occupational health psychology, with fieldwork in English and Spanish.</p>
<h2 style="margin-top:40px">How we work</h2>
<p><b>Sources first.</b> Every story lists its sources and methods. Estimates are labeled as estimates.</p>
<p><b>Uncertainty stated plainly.</b> Where the record is thin or definitions change, we say so on the page.</p>
<p><b>Corrections.</b> If we get something wrong, we fix it and note the change. Send corrections to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2 style="margin-top:40px">Research on request</h2>
<p>Have a story you want explored or a question you want answered? We design methods matched to the question, your goals and the nature of what you're asking. We don't make recommendations. We report what we find, and we trust you to make the best decisions with a fuller understanding of working conditions and the people involved.</p>
<p><a class="btn" href="/contact/">Ask a question</a></p></div></section>""", "/about/")

# ---------- CONTACT / ASK ----------
page("/contact/", "Ask a question · Ox Research", "Ask Ox Research a research question, suggest a story, or send a correction or press request.",
f"""<section class="section"><div class="wrap grid2" style="align-items:start">
<div><div class="kicker">Ask a question</div><h1>What do you want to know?</h1>
<p>Tell us about a story you want explored or a question you want answered, about your organization, an industry, a community or a piece of history.</p>
<h3 style="margin-top:28px">How it works</h3>
<div class="steps" style="grid-template-columns:minmax(0,1fr)">
<div><b>1 · The question</b><p class="muted">We clarify what you want to know and why, and what you already have.</p></div>
<div><b>2 · The method</b><p class="muted">We design an approach that fits the question: records and data analysis, surveys, interviews or a mix.</p></div>
<div><b>3 · The answer</b><p class="muted">We report what we find, with methods and limits stated plainly. We don't make recommendations. The decisions are yours.</p></div></div>
<p class="muted" style="margin-top:20px">We read every message. Scope and cost depend on the question, and we'll tell you up front if a question is outside what we can answer well.</p></div>
<div><form class="f" action="{FORM}" method="POST">
<label>Name<input name="name" required autocomplete="name"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>Organization (optional)<input name="organization" autocomplete="organization"></label>
<label>This is about<select name="topic"><option>A research question</option><option>A story idea or tip</option><option>A correction</option><option>Press or media</option><option>Something else</option></select></label>
<label>Your question<textarea name="message" rows="7" required></textarea></label>
<button class="btn solid" type="submit">Send</button></form>
<p class="muted" style="margin-top:16px">Or write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>
</div></section>""", "/contact/")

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

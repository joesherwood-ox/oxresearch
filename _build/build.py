"""Generates the oxresearch.org pages. Run: python3 _build/build.py (from repo root).
Edit content here, not in the generated .html files."""
import os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
FORM = "https://formspree.io/f/mrbaeekj"
EMAIL = "contact@oxresearch.org"
YEAR = 2026

NAV = [("Research", "/research/"), ("Ask a question", "/contact/"), ("Tools", "/tools/"), ("About", "/about/")]

# Social profiles. Fill in a full URL to show it in the footer; empty entries stay hidden.
SOCIAL = [("Instagram", ""), ("LinkedIn", ""), ("Threads", ""), ("YouTube", ""), ("TikTok", "")]
SITE = "https://oxresearch.org"

# The home page feature. Stays fixed until changed here; newer stories go to Top stories.
FEATURED = "black-new-york"

# Shown on the home page under "Top stories" until enough published stories exist.
UPCOMING = []

STORIES = [
  {"slug": "night-shift", "title": "The night shift",
   "dek": "About 5 million U.S. wage and salary workers usually work nights. Black workers are nearly three times as likely as White workers to be among them.",
   "tags": "Work schedules · Health", "date": "December 2026", "cta": "Read the brief",
   "alt": "Bar chart of the share of workers who usually work nights, by race and ethnicity",
   "facts": [("3.4%", "of U.S. wage and salary workers usually worked nights in 2024–25"),
             ("7.1% vs 2.6%", "night-shift shares for Black and White workers"),
             ("Group 2A", "IARC's 2019 classification of night shift work: probably carcinogenic")]},
  {"slug": "burnout-before-burnout", "title": "Burnout before it had a name",
   "dek": "How Americans have named, measured and assigned blame for being worn down by work, from neurasthenia in 1869 to burnout in today's surveys.",
   "tags": "Work stress · History", "date": "December 2026", "cta": "Explore the story",
   "alt": "Line chart of how often neurasthenia, nervous breakdown and burnout appeared in books, 1860 to 2022",
   "facts": [("1907", "peak year for \"neurasthenia\" in English-language books"),
             ("1974", "\"Staff Burn-Out\" introduces the term to professional literature"),
             ("45.2%", "of U.S. physicians reported a burnout symptom in 2023–24")]},
  {"slug": "dangerous-work", "title": "Who does the dangerous work",
   "dek": "A century of U.S. workplace death data: how far the risk of dying on the job has fallen, which jobs still carry it, and which workers hold those jobs.",
   "tags": "Work safety · History · Labor", "date": "December 2026", "cta": "Explore the story",
   "alt": "Line chart of the U.S. workplace fatality rate falling from 61 per 100,000 workers in 1913 to 3.3 in 2024",
   "facts": [("61 → 3.3", "deaths per 100,000 workers, 1913 estimate vs. 2024"),
             ("33×", "the all-worker rate: logging workers died at 110.4 per 100,000 in 2024"),
             ("24%", "of 2024 workplace deaths were Hispanic or Latino workers, up from 9% in 1992")]},
  {"slug": "black-new-york", "title": "Black New York, 1613 to today",
   "dek": "An animated map of four centuries of Black migration across the five boroughs, from the first non-Native resident in 1613 through slavery, the Great Migration and today, tracing where people lived, what they owned and what was taken.",
   "tags": "History · Housing · Migration", "date": "December 2026", "cta": "Explore the map",
   "alt": "Animated map of Black New York neighborhoods and migration flows, 1960",
   "facts": [("42%", "of New York City households held enslaved people in 1703"),
             ("$125", "bought Andrew Williams three lots in Seneca Village in 1825, 32 years before the city razed it for Central Park"),
             ("~200,000", "fewer Black residents lived in New York City in 2020 than in 2000")]},
]

# Stories in review on a story/<slug> branch. Built to /research/<slug>/ for the preview but not listed
# anywhere on the site. On publish, the desk run moves the entry into STORIES.
DRAFTS = [
  {"slug": "child-labor", "title": "Children at work, then and now",
   "dek": "In 1910 the census counted nearly 2 million working children aged 10 to 15. Federal investigators now find five times as many children working illegally as they did a decade ago.",
   "tags": "Child labor · History", "date": "December 2026", "cta": "Explore the story",
   "alt": "Bar chart of minors found employed in violation of federal child labor law, fiscal years 2013 to 2025",
   "facts": [("18.4%", "of U.S. children aged 10 to 15 were counted as working in 1910"),
             ("5.2×", "minors found working illegally, fiscal 2025 vs. 2015"),
             ("19", "states enacted laws weakening child labor protections, 2021–2026")]},
]

def page(path, title, desc, body, current=None, image=None):
    image = image or f"/research/{FEATURED}/thumb.jpg"
    live = [(n, u) for n, u in SOCIAL if u]
    follow = ('<span>Follow: ' + " · ".join(f'<a href="{u}" rel="me noopener">{n}</a>' for n, u in live) + '</span>') if live else ''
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
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ox Research">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/assets/brand/icon-64.png?v=2">
<link rel="apple-touch-icon" href="/assets/brand/icon-180.png?v=2">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#161759">
<meta name="apple-mobile-web-app-title" content="Ox Research">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=a9e35cae2">
</head>
<body>
<header class="site"><div class="wrap">
<a class="identity" href="/" aria-label="Ox Research home">
<span class="tile"><img src="/assets/brand/ox.png" alt="" width="480" height="270"></span>
<img class="wordmark" src="/assets/brand/research.svg" alt="Ox Research" width="850" height="224">
</a>
<nav aria-label="Main">{nav}</nav></div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap">{follow}<span>© {YEAR} Ox Research · Questions and inquiries: <a href="mailto:{EMAIL}">{EMAIL}</a></span><span>{" · ".join(f'<a href="{h}">{t}</a>' for t,h in NAV)}</span></div></footer>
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
f = next(s for s in STORIES if s['slug'] == FEATURED)
def top_cards():
    pub = [f'''<a class="card top" href="/research/{s['slug']}/"><img src="/research/{s['slug']}/thumb.jpg" alt="" loading="lazy" width="1200" height="956"><div class="kicker">{s['tags']}</div><h3>{s['title']}</h3><p class="muted">{s['dek']}</p></a>''' for s in [x for x in STORIES if x['slug'] != FEATURED][:3]]
    up = [f'''<div class="card top"><div class="soon">In development</div><h3>{u['title']}</h3><p class="muted">{u['dek']}</p></div>''' for u in UPCOMING]
    return "".join((pub+up)[:3]) if len(pub)<3 else "".join(pub)
page("/", "Ox Research · Stories from the data on work, health and history",
     "Ox Research turns public records, census data and published research into visual stories about human labor over time: working conditions, health and the history behind them.",
f"""<section class="band section"><div class="wrap grid2">
<div><div class="kicker">Featured story · {f['tags']}</div><h1>{f['title']}</h1>
<p style="font-size:19px;opacity:.9">{f['dek']}</p>
<p><a class="btn solid" href="/research/{f['slug']}/">{f['cta']}</a></p></div>
<a class="feature" href="/research/{f['slug']}/" aria-label="Open {f['title']}"><img src="/research/{f['slug']}/thumb.jpg" alt="{f['alt']}" width="1200" height="956"></a>
</div></section>
<section class="section"><div class="wrap"><div class="kicker">From the featured story</div>
<div class="grid3">{facts(f)}</div></div></section>
<section class="section tint"><div class="wrap"><div class="kicker">Top stories</div><h2>More from Ox Research</h2>
<p class="muted prose">Human labor over time: who did the work, under what conditions, and what it did to people's health and lives.</p>
<div class="grid3" style="margin-top:16px">{top_cards()}</div>
<p style="margin-top:20px"><a href="/research/">All research →</a></p></div></section>
<section class="section"><div class="wrap grid2" style="align-items:start">
<div><div class="kicker">Ask a question</div><h2>What are you curious about?</h2></div>
<div><p>Send us a question about work, health or history that you'd like answered, or a story you think deserves a closer look. Reader questions help decide what we investigate next.</p>
<p><a class="btn" href="/contact/">Ask a question</a></p>
<p class="muted" style="font-size:15px;margin-top:18px">Have a more serious inquiry about your organization or workforce? <a href="/contact/#organizations">See research for organizations</a>.</p></div></div></section>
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
<div class="card"><h3>OxAction</h3><div class="soon">Coming soon</div><p>A goal-tracking app grounded in behavioral science. It connects life domains to initiatives, actions and the patterns in what you actually do.</p></div>
<div class="card"><h3>Ox Surveys</h3><div class="soon">Coming soon</div><p>A survey builder for designing, organizing and running questionnaires.</p></div>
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
<p class="muted" style="margin-top:40px">Have a more serious inquiry about your organization or workforce? We also conduct research on request. <a href="/contact/#organizations">Learn more</a>.</p></div></section>""", "/about/")

# ---------- CONTACT / ASK ----------
page("/contact/", "Ask a question · Ox Research", "Ask Ox Research a question, suggest a story, or send a correction or press request.",
f"""<section class="section"><div class="wrap grid2" style="align-items:start">
<div><div class="kicker">Ask a question</div><h1>What do you want to know?</h1>
<p>Ask a question about work, health or history, suggest a story, or send a tip or correction. We read everything, and reader questions shape what we investigate next.</p></div>
<div><form class="f" action="{FORM}" method="POST">
<label>Name<input name="name" required autocomplete="name"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>This is<select name="topic"><option>A question I'm curious about</option><option>A story idea or tip</option><option>A correction</option><option>Press or media</option><option>Something else</option></select></label>
<label>Your message<textarea name="message" rows="7" required></textarea></label>
<button class="btn solid" type="submit">Send</button></form></div>
</div></section>
<section class="section tint" id="organizations"><div class="wrap"><div class="prose">
<div class="kicker">For organizations</div><h3>Have a more serious inquiry about your organization or workforce?</h3>
<p class="muted">We also conduct research on request. We design methods to fit your question, your goals and the nature of what you're asking, then report what we find. We don't make recommendations. The decisions stay with you, made with a fuller understanding of working conditions and people.</p>
<p class="muted">Write to <a href="mailto:{EMAIL}?subject=Research%20inquiry">{EMAIL}</a>.</p></div></div></section>""", "/contact/")

# ---------- REDIRECT STUBS for old URLs ----------
OLD = {"work/index.html": "/contact/", "services.html": "/contact/", "products.html": "/contact/", "courses.html": "/", "research.html": "/research/",
       "surveys.html": "/tools/", "about.html": "/about/", "contact.html": "/contact/"}
for old, new in OLD.items():
    (ROOT / old).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / old).write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{new}"><meta http-equiv="refresh" content="0; url={new}"></head><body><a href="{new}">This page has moved.</a></body></html>\n')

# ---------- STORIES: wrap each standalone page with a back bar and share tags ----------
for st in STORIES + DRAFTS:
    src = ROOT / "_build" / "stories" / f"{st['slug']}.html"
    if not src.exists():
        continue
    h = src.read_text()
    bar = ('<div style="background:#161759;padding:8px 22px;font:600 14px/1.4 Inter,system-ui,sans-serif;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px">'
           '<a href="/research/" style="color:#fff;text-decoration:none">← Ox Research</a></div>')
    h = h.replace("<body>", "<body>\n" + bar, 1)
    og = ('<link rel="icon" href="/assets/brand/icon-64.png?v=2">\n'
          '<link rel="apple-touch-icon" href="/assets/brand/icon-180.png?v=2">\n'
          '<link rel="manifest" href="/site.webmanifest">\n'
          '<meta name="theme-color" content="#161759">\n'
          '<meta name="apple-mobile-web-app-title" content="Ox Research">\n'
          f'<meta property="og:title" content="{st["title"]} · Ox Research">\n'
          f'<meta property="og:description" content="{st["dek"]}">\n'
          '<meta property="og:type" content="article">\n'
          f'<meta property="og:url" content="{SITE}/research/{st["slug"]}/">\n'
          f'<meta property="og:image" content="{SITE}/research/{st["slug"]}/thumb.jpg">\n'
          '<meta name="twitter:card" content="summary_large_image">\n')
    h = h.replace("<title>", og + '<title>', 1)
    out = ROOT / "research" / st["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(h)
print("built")

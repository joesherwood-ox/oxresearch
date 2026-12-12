"""Generates the oxresearch.org pages. Run: python3 _build/build.py (from repo root).
Edit content here, not in the generated .html files."""
import os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
FORM = "https://formspree.io/f/mrbaeekj"
EMAIL = "contact@oxresearch.org"
YEAR = 2026

NAV = [("Research", "/research/"), ("Work with me", "/work/"), ("Tools", "/tools/"), ("About", "/about/"), ("Contact", "/contact/")]

STORIES = [
  {"slug": "black-new-york", "title": "Black New York, 1626 to today",
   "dek": "An animated map of four centuries of Black migration across the five boroughs, tracing how slavery and its aftermath shaped where people lived, what they owned and what was taken.",
   "tags": "History · Housing · Migration", "date": "December 2026"},
]

OFFERS = [
  {"name": "Retention & Turnover Diagnostic", "time": "4–8 weeks", "price": "$6k–$12k",
   "items": ["HR and exit data review, plus manager and employee interviews", "Who is leaving, where, and why: risk segments and root causes", "A retention playbook with measures to track"]},
  {"name": "Change Readiness Assessment", "time": "4–8 weeks", "price": "$4k–$10k",
   "items": ["Readiness survey and stakeholder interviews", "Stakeholder heatmap of support, capacity and risk", "Risk and mitigation plan for the rollout"]},
  {"name": "Engagement Pulse → Action Plan", "time": "2–4 weeks", "price": "$3.5k–$7.5k",
   "items": ["Short validated pulse survey, optional interviews", "Driver analysis showing where to act first", "A 90-day action plan for leaders"]},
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
<footer class="site"><div class="wrap"><span>© {YEAR} Ox Research · <a href="mailto:{EMAIL}">{EMAIL}</a></span><span>{" · ".join(f'<a href="{h}">{t}</a>' for t,h in NAV)}</span></div></footer>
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

def offer_cards():
    return "".join(f"""<div class="card"><h3>{o['name']}</h3><div class="muted">{o['time']}</div><div class="price">{o['price']}</div><ul>{''.join(f'<li>{i}</li>' for i in o['items'])}</ul></div>""" for o in OFFERS)

# ---------- HOME ----------
f = STORIES[0]
page("/", "Ox Research · Data-driven investigations into work, health and history",
     "Ox Research publishes data-driven investigations into work, health and the hidden history behind them, and helps organizations act on evidence about their people.",
f"""<section class="band section"><div class="wrap grid2">
<div><div class="kicker">Ox Research</div><h1>Investigating work, health and the history behind them.</h1>
<p style="font-size:19px;opacity:.9">Data-driven stories that uncover the patterns behind how people live and work, from the research practice of Joseph Sherwood, PhD, an industrial-organizational and occupational health psychology researcher.</p>
<p><a class="btn solid" href="/research/{f['slug']}/">Read the latest story</a> <a class="btn" href="/work/" style="color:#fff">Work with me</a></p></div>
<a class="feature" href="/research/{f['slug']}/"><img src="/research/{f['slug']}/thumb.jpg" alt="Animated map of Black New York neighborhoods and migration flows, 1960" width="1200" height="956"><div class="cap"><b>{f['title']}</b><span>{f['dek']}</span></div></a>
</div></section>
<section class="section"><div class="wrap"><div class="kicker">What I investigate</div><h2>Three beats</h2>
<div class="grid3" style="margin-top:16px">
<div class="card"><h3>The history of work</h3><p class="muted">Who did the work, under what terms, and who profited, from slavery and indenture to gig platforms.</p></div>
<div class="card"><h3>Health on the job</h3><p class="muted">Injury, burnout and exposure: what workplace health data shows, and what it leaves out.</p></div>
<div class="card"><h3>Place and opportunity</h3><p class="muted">How land, housing and policy shaped who could build wealth, and where.</p></div>
</div><p style="margin-top:20px"><a href="/research/">All research →</a></p></div></section>
<section class="section tint"><div class="wrap"><div class="kicker">Work with me</div><h2>Research your organization can act on</h2>
<p class="muted prose">The same rigor behind these stories, applied to your workforce. Each engagement is fixed in scope, with a set timeline, a price range and a decision-ready readout.</p>
<div class="grid3" style="margin-top:20px">{offer_cards()}</div><p style="margin-top:20px"><a class="btn" href="/contact/">Start with a scoping call</a></p></div></section>
{newsletter()}
""", "/")

# ---------- RESEARCH INDEX ----------
page("/research/", "Research · Ox Research", "Data-driven investigations and visual stories from Ox Research.",
f"""<section class="section"><div class="wrap"><div class="kicker">Research</div><h1>Stories from the data</h1>
<p class="muted prose">Investigations that use public records, census data and peer-reviewed research to answer questions about work, health, place and power. Every story lists its sources and methods, and every figure can be traced to them.</p>
{''.join(story_row(s) for s in STORIES)}</div></section>
{newsletter(False)}""", "/research/")

# ---------- WORK ----------
page("/work/", "Work with me · Ox Research", "Fixed-scope workforce research engagements: retention, change readiness and engagement.",
f"""<section class="section"><div class="wrap"><div class="kicker">Work with me</div><h1>Evidence for decisions about your people</h1>
<p class="muted prose">I help leaders find out what is really driving turnover, readiness and engagement, then turn the findings into a plan. Each engagement has a set scope, timeline and price range.</p>
<div class="grid3" style="margin-top:24px">{offer_cards()}</div>
<h2 style="margin-top:56px">How an engagement runs</h2>
<div class="steps"><div><b>1 · Align and design</b><p class="muted">1–2 weeks. Agree on the decision the research must inform, then design the instruments and sample.</p></div>
<div><b>2 · Collect and analyze</b><p class="muted">2–4 weeks. Surveys, interviews and your existing data, analyzed with methods suited to the question.</p></div>
<div><b>3 · Read out and plan</b><p class="muted">1–2 weeks. A clear readout with priorities, a plan, and the measures to track it.</p></div></div>
<h2 style="margin-top:56px">Add-ons</h2>
<p class="muted prose">English and Spanish facilitation and analysis · Interactive leadership workshop readout · Lightweight dashboards for tracking progress.</p>
<p style="margin-top:24px"><a class="btn solid" href="/contact/">Request a scope</a></p></div></section>""", "/work/")

# ---------- TOOLS ----------
page("/tools/", "Tools · Ox Research", "Tools from Ox Research for turning behavioral science into action.",
"""<section class="section"><div class="wrap"><div class="kicker">Tools</div><h1>Ox tools</h1>
<p class="muted prose">Software that puts behavioral science and research methods to work.</p>
<div class="grid3" style="margin-top:24px">
<div class="card"><h3>OxAction</h3><div class="muted">In development</div><p>A goal-tracking app grounded in behavioral science. It connects life domains to initiatives, actions and the patterns in what you actually do.</p><a href="https://oxaction.com">oxaction.com →</a></div>
<div class="card"><h3>Ox Surveys</h3><div class="muted">Prototype</div><p>A survey builder for organizing projects and drafting questionnaires. Data is stored only in your browser.</p><a href="/surveys/">Try the prototype →</a></div>
</div></div></section>""", "/tools/")

# ---------- ABOUT ----------
page("/about/", "About · Ox Research", "About Joseph Sherwood, PhD, and the mission of Ox Research.",
"""<section class="section"><div class="wrap prose"><div class="kicker">About</div><h1>Joseph Sherwood, PhD</h1>
<p>I'm a social science researcher trained in industrial-organizational psychology and occupational health psychology (PhD, Portland State University). My work covers evaluation, workforce strategy, organizational performance and change management across federal, nonprofit, higher-education and private-sector organizations, in English and Spanish.</p>
<p>Ox Research is where I publish investigations into the less visible forces that shape work, health and place, and where I help organizations act on rigorous evidence about their people.</p>
<h2 style="margin-top:40px">What guides the work</h2>
<p><b>Rigor and transparency.</b> Methods matter, sources are cited, and uncertainty is stated plainly.</p>
<p><b>Fairness and dignity.</b> People deserve respectful systems and clear expectations. I don't provide information intended to justify terminations.</p>
<p><b>Confidentiality.</b> Honest interviews and surveys require psychological safety, so individual responses stay protected.</p>
<p><b>Community and stewardship.</b> Work should strengthen communities and serve long-term well-being.</p>
<p style="margin-top:28px"><a class="btn" href="/contact/">Get in touch</a></p></div></section>""", "/about/")

# ---------- CONTACT ----------
page("/contact/", "Contact · Ox Research", "Contact Ox Research about research engagements, speaking or stories.",
f"""<section class="section"><div class="wrap"><div class="kicker">Contact</div><h1>Let's talk</h1>
<p class="muted prose">Tell me about the decision you're facing, a story tip, or a speaking request. I reply within two business days.</p>
<form class="f" action="{FORM}" method="POST">
<label>Name<input name="name" required autocomplete="name"></label>
<label>Organization<input name="organization" autocomplete="organization"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>What's this about?<select name="topic"><option>Retention & turnover</option><option>Change readiness</option><option>Engagement</option><option>Story tip or media</option><option>Speaking</option><option>Something else</option></select></label>
<label>Message<textarea name="message" rows="6" required></textarea></label>
<button class="btn solid" type="submit">Send</button></form>
<p class="muted" style="margin-top:20px">Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a>. Your information is used only to reply.</p></div></section>""", "/contact/")

# ---------- REDIRECT STUBS for old URLs ----------
OLD = {"services.html": "/work/", "products.html": "/work/", "courses.html": "/", "research.html": "/research/",
       "surveys.html": "/tools/", "about.html": "/about/", "contact.html": "/contact/"}
for old, new in OLD.items():
    (ROOT / old).write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{new}"><meta http-equiv="refresh" content="0; url={new}"></head><body><a href="{new}">This page has moved.</a></body></html>\n')

# ---------- STORY: wrap the standalone map with a back bar ----------
src = ROOT / "_build" / "stories" / "black-new-york.html"
if src.exists():
    h = src.read_text()
    bar = ('<div style="background:#161759;padding:8px 22px;font:600 14px/1.4 Inter,system-ui,sans-serif">'
           '<a href="/research/" style="color:#fff;text-decoration:none">← Ox Research</a></div>')
    h = h.replace("<body>", "<body>\n" + bar, 1)
    h = h.replace("<title>", '<link rel="icon" href="/assets/brand/icon-64.png">\n<title>', 1)
    (ROOT / "research" / "black-new-york" / "index.html").write_text(h)
print("built")

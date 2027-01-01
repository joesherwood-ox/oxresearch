"""Generates the oxresearch.org pages. Run: python3 _build/build.py (from repo root).
Edit content here, not in the generated .html files."""
import os, pathlib
from reader import masthead, footer, story_edition
ROOT = pathlib.Path(__file__).resolve().parent.parent
FORM = "https://formspree.io/f/mrbaeekj"
EMAIL = "contact@oxresearch.org"
YEAR = 2026

NAV = [("Research", "/research/"), ("About", "/about/"), ("Tools", "/tools/"), ("Ask a question", "/contact/")]

# Social profiles. Fill in a full URL to show it in the footer; empty entries stay hidden.
SOCIAL = [("Instagram", ""), ("LinkedIn", ""), ("Threads", ""), ("YouTube", ""), ("TikTok", "")]
SITE = "https://oxresearch.org"

# The home page feature. Stays fixed until changed here; newer stories go to Top stories.
FEATURED = "how-a-name-travels"

# Shown on the home page under "Top stories" until enough published stories exist.
UPCOMING = []

STORIES = [
  {"slug": "child-labor", "title": "Children at work, then and now",
   "dek": "In 1910 the census counted nearly 2 million working children aged 10 to 15. Federal investigators now find five times as many children working illegally as they did a decade ago.",
   "tags": "Child labor · History", "date": "December 2026", "cta": "Explore the story",
   "alt": "Bar chart of minors found employed in violation of federal child labor law, fiscal years 2013 to 2025",
   "facts": [("18.4%", "of U.S. children aged 10 to 15 were counted as working in 1910"),
             ("5.2×", "minors found working illegally, fiscal 2025 vs. 2015"),
             ("19", "states enacted laws weakening child labor protections, 2021–2026")],
   # Sources for the three facts (not rendered): 1920 Census Vol. IV p. 476 via Gorovitz 1928; DOL WHD child labor data table FY2013–FY2025; EPI state child labor map (Sept. 8, 2026)
   "fact_sources": ["https://gompers.umd.edu/Census%20data.htm", "https://www.dol.gov/agencies/whd/data/charts/child-labor", "https://www.epi.org/?p=279690"]},
  {"slug": "how-a-name-travels", "title": "Please leave your name.",
   "share_title": "Please Leave Your Name. | A Visual History of Graffiti",
   "dek": "From cave walls to subway cars, the history of leaving a name without permission.",
   "tags": "Graffiti · History · Maps", "date": "December 2026", "cta": "Read the story",
   "credit": ("Lexington Avenue line, New York City, July 1974", "Jim Pickerell / National Archives", "https://catalog.archives.gov/id/556811"),
   "alt": "A passenger reads a paper in the open doorway of a graffiti-covered New York subway car, July 1974",
   "facts": [("1894", "the year Jack London followed a stranger’s carved name across Canada"),
             ("100 a day", "how often TAKI 183 estimated he wrote his name when he started"),
             ("32 names", "accounted for half the marks in a study of 248 repeat names in Ghent, Belgium")]},
  {"slug": "black-new-york", "title": "Black New York, 1613 to today",
   "dek": "An animated map of four centuries of Black migration across the five boroughs, from the first non-Native resident in 1613 through slavery, the Great Migration and today, tracing where people lived, what they owned and what was taken.",
   "tags": "History · Housing · Migration", "date": "December 2026", "cta": "Explore the map",
   "alt": "Animated map of Black New York neighborhoods and migration flows, 1960",
   "facts": [("42%", "of New York City households held enslaved people in 1703"),
             ("$125", "bought Andrew Williams three lots in Seneca Village in 1825, 32 years before the city razed it for Central Park"),
             ("~200,000", "fewer Black residents lived in New York City in 2020 than in 2000")]},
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
<link rel="icon" href="/assets/brand/icon-64.png?v=4">
<link rel="apple-touch-icon" href="/assets/brand/icon-180.png?v=4">
<link rel="manifest" href="/site.webmanifest?v=4">
<meta name="theme-color" content="#f7f4ed">
<meta name="apple-mobile-web-app-title" content="Ox Research">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/edition.css?v=5">
<link rel="stylesheet" href="/assets/site.css?v=4">
</head>
<body id="top">
{masthead(nav)}
<main>
{body}
</main>
{footer(YEAR,follow)}
</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)

def newsletter(band=True):
    return f"""<section class="section news"><div class="wrap grid2"><div>
<div class="kicker">Research by email</div><h2>New stories in your inbox</h2>
<p>Get an email when we publish an investigation.</p></div>
<form class="inline" action="{FORM}" method="POST"><input type="hidden" name="_subject" value="Ox Research newsletter signup"><input type="hidden" name="type" value="newsletter">
<input aria-label="Email address" id="nl" type="email" name="email" autocomplete="email" required placeholder="Email address"><button type="submit">Subscribe</button></form>
</div></section>"""

def artwork(s):
    return f"""<div class="artwork"><img src="/research/{s['slug']}/thumb.jpg" alt="{s['alt']}" loading="lazy" width="1200" height="956"></div>"""

def story_row(s):
    return f"""<a class="story" href="/research/{s['slug']}/">{artwork(s)}
<div><div class="kicker">{s['tags']} · {s['date']}</div><h2>{s['title']}</h2><p class="muted">{s['dek']}</p><span class="go">{s['cta']} →</span></div></a>"""

def facts(s):
    return "".join(f'<a class="card fact" href="/research/{s["slug"]}/"><b>{n}</b><span class="muted">{t}</span></a>' for n,t in s["facts"])

# ---------- HOME ----------
f = next(s for s in STORIES if s['slug'] == FEATURED)
def top_cards():
    pub = [f"""<a class="top" href="/research/{s['slug']}/">{artwork(s)}<div class="kicker">{s['tags']}</div><h3>{s['title']}</h3><p class="muted">{s['dek']}</p></a>""" for s in [x for x in STORIES if x['slug'] != FEATURED][:3]]
    up = [f"""<div class="card top"><div class="soon">In development</div><h3>{u['title']}</h3><p class="muted">{u['dek']}</p></div>""" for u in UPCOMING]
    return "".join((pub+up)[:3])

credit=''
if f.get('credit'):
    caption,credit_name,credit_url=f['credit']
    credit=f'<figcaption><span>{caption}</span><cite><a href="{credit_url}">{credit_name} ↗</a></cite></figcaption>'
arrow='<svg viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M1 10H18 M11 3l7 7-7 7"/></svg>'
page("/", "Ox Research · Visual investigations",
     "Independent visual journalism on how people live, work and move. Explore original maps, public data and the evidence behind each story.",
f"""<section class="lead"><div class="wrap grid2">
<div><div class="kicker">Featured story &nbsp;/&nbsp; {f['date']}</div><h1><a href="/research/{f['slug']}/">{f['title']}</a></h1>
<p class="dek">{f['dek']}</p>
<a class="btn solid" href="/research/{f['slug']}/">{f['cta']} {arrow}</a></div>
<figure><a class="feature" href="/research/{f['slug']}/" aria-label="Open {f['title']}"><img src="/research/{f['slug']}/thumb.jpg" alt="{f['alt']}" fetchpriority="high"></a>{credit}</figure>
</div></section>
<section class="numbers wrap"><h2 class="cutline">From the story</h2><div class="grid3">{facts(f)}</div></section>
<section class="spread wrap"><div class="spread-head"><h2>More investigations</h2><a href="/research/">All stories →</a></div>
<div class="grid3">{top_cards()}</div></section>
<section class="callout"><div class="wrap grid2"><div><div class="kicker">Reader questions</div><h2>What should we investigate?</h2></div>
<div class="prose"><p>Is there a pattern in your community you would like to understand? Send us a question, an observation or a source we should look into.</p>
<p><a class="btn" href="/contact/">Ask a question {arrow}</a></p>
<p class="muted" style="font:15px/1.5 var(--ox-sans)"><a href="/contact/#organizations">Research for organizations</a></p></div></div></section>
{newsletter()}
""", "/")
  
# ---------- RESEARCH INDEX ----------
page("/research/", "Research · Ox Research", "Data-driven investigations and visual stories from Ox Research.",
f"""<section class="section"><div class="wrap"><div class="kicker">Research</div><h1>The research archive</h1>
<p class="muted prose">Explore our maps, data stories and historical investigations. Each article includes its sources and methods.</p>
{''.join(story_row(s) for s in STORIES)}</div></section>
{newsletter(False)}""", "/research/")

# ---------- TOOLS ----------
page("/tools/", "Tools · Ox Research", "Tools from Ox Research for turning behavioral science into action.",
"""<section class="section"><div class="wrap"><div class="kicker">Tools</div><h1>Ox tools</h1>
<p class="muted prose">Software that puts behavioral science and research methods to work.</p>
<div class="tool-list">
<div class="card"><h3>OxAction</h3><div class="soon">Coming soon</div><p>A goal-tracking app grounded in behavioral science. It connects life domains to initiatives, actions and the patterns in what you actually do.</p></div>
<div class="card"><h3>Ox Surveys</h3><div class="soon">Coming soon</div><p>A survey builder for designing, organizing and running questionnaires.</p></div>
</div></div></section>""", "/tools/")

# ---------- ABOUT ----------
page("/about/", "About · Ox Research", "About Ox Research, an independent publication covering people, work, history and culture.",
f"""<section class="section"><div class="wrap prose"><div class="kicker">About</div><h1>About Ox Research</h1>
<p>Ox Research is an independent publication about how people live, work and move through the world. We bring together public records, field observations, historical accounts and published research in maps and charts you can explore.</p>
<p>Our work draws on social science research methods, industrial-organizational psychology and occupational health psychology, with fieldwork in English and Spanish.</p>
<h2 id="standards" style="margin-top:40px">How we work</h2>
<p><b>Sources first.</b> Every story lists its sources and methods. Estimates are labeled as estimates.</p>
<p><b>Uncertainty stated plainly.</b> Where the record is thin or definitions change, we say so on the page.</p>
<h2 style="margin-top:40px">Corrections</h2>
<p>Use the form below any story to identify the passage or figure, explain what should change and share a source.</p>
<p><b>Public reports.</b> A GitHub account is required. Your username and report are public. An AI fact-checker reviews new reports daily. It checks the original claim against independent evidence, including a primary record when available, and looks for differences in dates, definitions and populations.</p>
<p><b>What changes.</b> The agent can correct a clear factual error in the text when at least two independent sources support the change. The article shows readers the old and new wording, date, explanation and sources. Changes to charts, quotations or disputed findings need an editor. Reporting an error alone cannot change a story.</p>
<p><b>Private reports.</b> Choose “Private to editors” in the form or email <a href="mailto:{EMAIL}">{EMAIL}</a>. These messages go to the editorial inbox and stay outside the automated review.</p>
<p style="margin-top:40px"><a href="/contact/#organizations">Research for organizations</a></p></div></section>""", "/about/")

# ---------- CONTACT / ASK ----------
page("/contact/", "Ask a question · Ox Research", "Ask Ox Research a question, suggest a story, or send a correction or press request.",
f"""<section class="section"><div class="wrap grid2" style="align-items:start">
<div><div class="kicker">Ask a question</div><h1>What do you want to know?</h1>
<p>Suggest a story, ask about our work or send a private tip. For a public fact check, use the correction form at the end of <a href="/research/">the relevant story</a>.</p></div>
<div><form class="f" action="{FORM}" method="POST">
<label>Name<input name="name" required autocomplete="name"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>This is<select name="topic"><option>A question I'm curious about</option><option>A story idea or tip</option><option>A correction</option><option>Press or media</option><option>Something else</option></select></label>
<label>Your message<textarea name="message" rows="7" required></textarea></label>
<button class="btn solid" type="submit">Send</button></form></div>
</div></section>
<section class="section tint" id="organizations"><div class="wrap"><div class="prose">
<div class="kicker">For organizations</div><h3>What would you like to learn about your organization?</h3>
<p class="muted">We also conduct research on request. We design methods to fit your question, your goals and the nature of what you're asking, then report what we find. We don't make recommendations. The decisions stay with you, made with a fuller understanding of working conditions and people.</p>
<p class="muted">Write to <a href="mailto:{EMAIL}?subject=Research%20inquiry">{EMAIL}</a>.</p></div></div></section>""", "/contact/")

# Stories in review on a story/<slug> branch. Built to /research/<slug>/ for the preview but not listed
# anywhere on the site. On publish, the desk run moves the entry into STORIES.
DRAFTS = [
  {"slug": "heat-deaths", "title": "Working in the heat",
   "dek": "Recorded deaths from heat on the job have risen since the 1990s, faster than the workforce has grown. In 2024, half of them were construction workers.",
   "tags": "Work safety · Climate", "date": "January 2027", "cta": "Read the brief",
   "alt": "Column chart of U.S. workers who died from environmental heat on the job, 1992 to 2024, with construction highlighted",
   "facts": [("45 a year", "U.S. workers recorded as dying from heat on the job, 2017–2024, vs. 26 in 1992–1999"),
             ("~40%", "higher heat-death rate per million employed, 2017–2024 vs. 1992–1999"),
             ("24 of 48", "2024 workplace heat deaths were in construction, the most for the industry in any year with a published count")],
   # Sources for the three facts (not rendered): EPA fig. 1 / BLS CFOI; BLS CPS table 1 (Ox Research calc.); BLS CFOI table A-9 2024
   "fact_sources": ["https://www.bls.gov/iif/fatal-injuries-tables/fatal-occupational-injuries-table-a-9-2024.htm", "https://www.bls.gov/cps/data/aa2024/cpsaat01.htm", "https://www.bls.gov/iif/fatal-injuries-tables/fatal-occupational-injuries-table-a-9-2024.htm"]},
]

# ---------- REDIRECT STUBS for old URLs ----------
OLD = {"work/index.html": "/contact/", "services.html": "/contact/", "products.html": "/contact/", "courses.html": "/", "research.html": "/research/",
       "surveys.html": "/tools/", "about.html": "/about/", "contact.html": "/contact/"}
for old, new in OLD.items():
    (ROOT / old).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / old).write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{new}"><meta http-equiv="refresh" content="0; url={new}"></head><body><a href="{new}">This page has moved.</a></body></html>\n')

# ---------- STORIES: apply the shared masthead, reader desk and share tags ----------
for st in STORIES + DRAFTS:
    src = ROOT / "_build" / "stories" / f"{st['slug']}.html"
    if not src.exists():
        continue
    h = src.read_text()
    nav = "".join(f'<a href="{url}">{label}</a>' for label,url in NAV)
    h = story_edition(h,st,nav,YEAR,FORM,ROOT)
    share_title = st.get("share_title", st["title"] + " · Ox Research")
    og = ('<link rel="icon" href="/assets/brand/icon-64.png?v=4">\n'
          '<link rel="apple-touch-icon" href="/assets/brand/icon-180.png?v=4">\n'
          '<link rel="manifest" href="/site.webmanifest?v=4">\n'
          '<meta name="theme-color" content="#f7f4ed">\n'
          '<meta name="apple-mobile-web-app-title" content="Ox Research">\n'
          f'<meta property="og:title" content="{share_title}">\n'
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

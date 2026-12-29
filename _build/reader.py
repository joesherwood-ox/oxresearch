"""Shared identity, reader submissions and the public record for every edition."""
import json
import re
from html.parser import HTMLParser

def masthead(nav):
    return f'''<div class="oxr-mast" role="banner"><div class="oxr-shell">
<a class="oxr-logo" href="/" aria-label="Ox Research home"><img class="oxr-bull" src="/assets/brand/stride.svg" alt="" width="480" height="270"><img class="oxr-type" src="/assets/brand/research.svg?v=4" alt="Ox Research" width="850" height="224"></a>
<div class="oxr-menu" role="navigation" aria-label="Publication">{nav}</div></div></div>'''

def footer(year,extra=''):
    return f'''<div class="oxr-end" role="contentinfo"><div class="oxr-shell"><div class="oxr-imprint"><a class="oxr-logo" href="/" aria-label="Ox Research home"><img class="oxr-bull" src="/assets/brand/stride.svg" width="480" height="270" alt=""> © {year} Ox Research</a>{extra}</div>
<div class="oxr-menu"><a href="/research/">All stories</a><a href="/about/#standards">Standards</a><a href="/contact/">Contact</a><a href="#top">Back to top ↑</a></div></div></div>'''

def desk(st, form):
    slug=st['slug']
    assert re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*',slug)
    return f'''<section class="oxr-desk" id="corrections" data-ox-corrections="{slug}" aria-labelledby="oxr-desk-title">
<div class="oxr-shell">
<section id="oxr-updates" hidden aria-labelledby="oxr-log-title"><h2 id="oxr-log-title">Corrections to this story</h2><div id="oxr-entries"></div></section>
<div class="oxr-formgrid">
<div class="oxr-intro"><p class="oxr-meta">Corrections</p><h2 id="oxr-desk-title">Did we get something wrong?</h2>
<p>Point us to a specific passage, figure or map entry. A fact-checking agent reviews public reports daily and compares them with independent sources.</p>
<p>Verified changes appear here with a date and supporting evidence. Disputed claims go to an editor.</p>
<a href="/about/#standards">How we check a claim ↗</a></div>
<div><form id="oxr-form" action="{form}" method="post">
<input type="hidden" name="article" value="https://oxresearch.org/research/{slug}/">
<input type="hidden" name="_subject" value="Ox Research correction · {slug}">
<input type="hidden" name="type" value="correction">
<label>Passage or figure<textarea name="passage" id="oxr-claim" required minlength="4" maxlength="420" rows="2" placeholder="Quote the text or identify the chart, date or place."></textarea></label>
<label>What should change?<textarea name="proposed" id="oxr-proposal" required minlength="8" maxlength="700" rows="3" placeholder="Describe the error and what the evidence shows."></textarea></label>
<label>Source<input name="evidence" id="oxr-source" required minlength="5" maxlength="440" placeholder="Public URL, report title, table or archive reference"></label>
<fieldset id="oxr-channel" hidden><legend>Where should it go?</legend>
<label><input type="radio" name="channel" value="public" checked>Public fact check</label>
<label><input type="radio" name="channel" value="private">Private to editors</label></fieldset>
<p id="oxr-public" class="oxr-help" hidden>This opens a draft on GitHub. Sign in and select <b>Create</b> there to submit. The report and your GitHub username will be public. Leave out personal information and private links.</p>
<p id="oxr-private" class="oxr-help">Sent to the editorial inbox through Formspree. Only public reports enter the automated review. Please leave out sensitive information.</p>
<div id="oxr-long" hidden><label>Copy this report into the GitHub description<textarea readonly id="oxr-copy" rows="6"></textarea></label><button type="button" id="oxr-copy-btn">Copy report</button></div>
<button type="submit" id="oxr-send">Send privately</button>
<p id="oxr-status" role="status"></p></form>
<noscript>For a public fact check, <a href="https://github.com/joesherwood-ox/oxresearch/issues/new?title=%5BCorrection%5D%20{slug}" rel="noopener noreferrer">open a GitHub report</a> and include the passage, proposed correction and a source. Your report and username will be public.</noscript></div>
</div></div></section>
<script defer src="/assets/submit.js?v=1"></script><script defer src="/assets/record.js?v=1"></script>'''

class Excerpts(HTMLParser):
    """Small text companion for independent checks of self-contained stories with large embedded media."""
    def __init__(self):
        super().__init__()
        self.ignore=None
        self.lines=[]
        self.links=[]
    def handle_starttag(self,tag,attrs):
        if self.ignore: return
        if tag in ('style','script','svg','noscript','button','select','dialog','nav','footer','sup','head'):
            self.ignore=tag
        if tag=='a':
            href=dict(attrs).get('href','')
            if href.startswith(('https://','http://')) and href not in self.links:self.links.append(href)
    def handle_endtag(self,tag):
        if tag==self.ignore:self.ignore=None
    def handle_data(self,data):
        if self.ignore:return
        text=data.strip()
        if len(text)>3:self.lines.append(text)

def story_edition(h,st,nav,year,form,root):
    slug=st['slug']
    folder=root/'research'/slug
    folder.mkdir(parents=True,exist_ok=True)
    log=folder/'corrections.json'
    if not log.exists():log.write_text('[]\n')
    assert isinstance(json.loads(log.read_text()),list)
    reader=Excerpts()
    reader.feed(h)
    out=root/'_build'/'passages'
    out.mkdir(parents=True,exist_ok=True)
    (out/(slug+'.txt')).write_text('\n'.join(reader.lines+['','Links']+reader.links)+'\n')
    theme={'how-a-name-travels':'atlas','black-new-york':'city','night-shift':'night','burnout-before-burnout':'burnout','dangerous-work':'work'}.get(slug,'report')
    if theme=='atlas':
        h=re.sub(r'<nav aria-label="Article">.*?<div class="row">','<nav aria-label="Article"><a class="oxr-back" href="#corrections">Corrections ↓</a><div class="row">',h,count=1,flags=re.S)
        h=re.sub(r'<footer>.*?</footer>','',h,count=1,flags=re.S)
    if theme=='city':
        h=h.replace('<header>','<header><div class="oxr-meta">Interactive atlas &nbsp; / &nbsp; Migration</div>',1)
    h=h.replace('<p class="note">Corrections: contact@oxresearch.org.</p>','')
    if 'rel="canonical"' not in h:
        h=h.replace('</head>',f'<link rel="canonical" href="https://oxresearch.org/research/{slug}/">\n</head>',1)
    h=h.replace('</head>','<link rel="stylesheet" href="/assets/edition.css?v=5"><link rel="stylesheet" href="/assets/article.css?v=4">\n</head>',1)
    def opened(m):
        attrs=m.group(1)
        anchor='' if 'id=' in attrs else ' id="top"'
        return f'<body{attrs}{anchor} data-edition="{theme}">'+masthead(nav)+'\n'
    h,n=re.subn(r'<body([^>]*)>',opened,h,count=1)
    assert n==1 and '</body>' in h
    return h.replace('</body>',desk(st,form)+footer(year)+'</body>',1)

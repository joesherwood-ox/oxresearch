# oxresearch.org

Static site for Ox Research: an independent research publication of data-driven visual stories.

## Structure
- `_build/build.py` generates every page. Edit content there (STORIES, OFFERS, page bodies), then run `python3 _build/build.py` from the repo root. Do not hand-edit generated `index.html` files.
- `_build/stories/<slug>.html` holds each standalone story page; the build copies it to `research/<slug>/index.html` with a back bar. Each story needs `research/<slug>/thumb.jpg` (~1200px wide) and an entry in STORIES.
- `assets/site.css` is the shared stylesheet. Brand: indigo #161759, accent amber #f0a43a, Source Serif 4 headlines, Inter body.
- `surveys/` is a built Vite/React prototype (Ox Surveys). Leave as is.
- Old `.html` URLs are redirect stubs; `vercel.json` also redirects them.
- Forms post to Formspree (`https://formspree.io/f/mrbaeekj`).

## Hosting
- Vercel project `oxresearch` (team Joe's projects) deploys `main` automatically. oxresearch.org is primary; oxinsights.com redirects to it.
- Pushing to `main` publishes the live site.

## Copy rules
- Site speaks as "we" (Ox Research), anonymous: no personal name or bio. Never use the title "psychologist" (protected in Washington).
- Stories lead; consulting stays low-key (one inquiry line in the footer, About and Contact; no prices or offer pitches).
- Each story page carries a "Contact the author" link.
- No LLC name in the footer until the trade-name registration under DuBois Works LLC is confirmed.

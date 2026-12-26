# oxresearch.org

Static site for Ox Research: an independent research publication of data-driven visual stories.

## Structure
- `_build/build.py` generates every page. Edit content there (STORIES, UPCOMING, page bodies), then run `python3 _build/build.py` from the repo root. Do not hand-edit generated `index.html` files.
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
- Investigate how people live and behave across time and place. Topics include work, health, history, climate, wealth, housing, generations, voting, attitudes, social life and technology. Follow the reporting and source checks in `_build/EDITORIAL.md`. Show the evidence for each main claim and flag uncertainty, missing coverage and conflicting records in the story.
- Stories lead. "Ask a question" is for readers (questions, story ideas, tips, corrections). Research for organizations is a quiet section (/contact/#organizations): we design methods to fit the question and report findings; we don't make recommendations. No prices or service menus.
- Tools (OxAction, Ox Surveys) are both "Coming soon", with no links until they launch.
- The home feature is set by FEATURED in `_build/build.py` (currently Black New York) and does not change when a story publishes.
- Home "Top stories" shows up to three cards: published stories first (excluding the featured one), then UPCOMING items labeled "In development". Remove UPCOMING items as real stories replace them.
- Story pages carry no "Contact the author" link; the site footer and methods notes give contact@oxresearch.org.
- Formats: Brief, Feature, Deep dive; optional documented human story. See `_build/EDITORIAL.md`.
- No LLC name in the footer until the trade-name registration under DuBois Works LLC is confirmed.
- Editorial calendar, data-request process and publishing rules: `_build/EDITORIAL.md`. Story data lives in `_data/<slug>/`.
- Social profile URLs go in SOCIAL in `_build/build.py`; filled entries appear in the footer. Every page carries Open Graph tags so shared links show a preview card.

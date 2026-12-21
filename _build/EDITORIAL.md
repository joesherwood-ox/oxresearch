# Ox Research editorial desk

Operating manual for scheduled Claude runs. Joe owns the publication; Claude researches, writes, builds and schedules.

## Schedule

Three stories a month. Each story is drafted 8 days before it publishes, giving Joe a one-week review window.

| Draft day (production run) | Publish day (desk run) |
|---|---|
| 1st | 9th |
| 11th | 19th |
| 21st | 29th (28th in February) |

| Scheduled task | When | Job |
|---|---|---|
| Ox Research: produce story | 1st, 11th, 21st, 10:14 PT | Research, build and write the next ready story on branch `story/<slug>`; open the review window; keep the backlog and data requests ahead of schedule |
| Ox Research: daily desk | Daily, 12:37 PT | Apply review feedback; publish stories whose publish day has arrived and are not paused; Mondays: inquiry triage; social queue once Buffer is connected |

## Calendar

| Publish | Slug | Working title | Format | Human story (candidate) | Status | Data Joe must supply |
|---|---|---|---|---|---|---|
| 2026-12-13 | burnout-before-burnout | Burnout before it had a name | Feature | Herbert Freudenberger and the St. Mark's Free Clinic volunteers | Published 2026-12-13 | None (Google Books Ngram, AMA/Stanford, WHO, histories) |
| 2026-12-13 | dangerous-work | Who does the dangerous work | Deep dive | Hawk's Nest Tunnel (1930–31), Dewey Flack | Published 2026-12-13 | Built from published BLS/MSHA/CDC pages; the 2024 hours-based rate XLSX would add White and foreign-born rates (optional) |
| 2026-12-13 | night-shift | The night shift | Brief | None | Published 2026-12-13 | None (BLS ATUS 2024–25 table 7, IARC) |
| 2026-12-29 | child-labor | Children at work, then and now | Feature | Addie Card, photographed by Lewis Hine at the North Pownal, Vt., cotton mill (1910) | Drafted (in review) | None (DOL WHD child labor table, census reports, GAO-26-107722, EPI) |
| 2027-01-09 | heat-deaths | Working in the heat | Brief | None | Planned | Likely none (BLS CFOI heat deaths as published by EPA's climate indicators and BLS TED); confirm at research stage |
| 2027-01-19 | workweek | The long decline of the workweek | Deep dive | 1886 Haymarket and the eight-hour movement, or the 1926 Ford five-day week (documented record) | Waiting on data | FRED AWHMAN, AWHNONAG, AWHAETP and OWID annual hours CSVs (requested 2026-12-21) |
| 2027-01-29 | trust-in-expertise | "Getting bleach into the body": the erosion of public trust in science-based expertise | Feature | The April 2020 White House briefing remark about disinfectants and the documented public and professional response | Planned | Likely none (Pew, Gallup and poison-center reports are published online); confirm at research stage |
| 2027-02-09 | sick-leave | Who gets paid sick leave | Brief | None | Planned | Likely none (BLS National Compensation Survey benefits tables, HTML) |
| 2027-02-19 | black-lung | Black lung's return | Feature | A documented miner case from NIOSH or published reporting (named only if already public) | Planned | Likely none (NIOSH Coal Workers' Health Surveillance Program publications); confirm at research stage |
| 2027-02-28 | excluded-workers | Left out: domestic and home care workers and the labor laws | Deep dive | Dorothy Bolden and the National Domestic Workers Union of America (1968) | Planned | Possibly BLS OEWS files for home health and personal care aides; confirm by 2027-02-06 |
| 2027-03-09 | working-from-home | Working from home, five years on | Brief | None | Planned | None (BLS American Time Use Survey published tables) |

Statuses: Idea · Planned · Waiting on data · Drafted (in review) · Paused · Published · Killed.
If the next story's data has not arrived by its draft day, the production run drafts the next ready story instead and shifts the calendar.
Keep at least six Planned stories ahead; file data requests at least two weeks before a story's draft day.

### Notes on planned stories

- trust-in-expertise: Frame through the publication's scope: the work of experts (scientists, physicians, public-health staff) and how public trust in that work has changed over time. Use long-running survey series on trust in scientists, medical professionals and institutions, broken out by group, and pair them with documented consequences. Cover the 2020 remark as one documented moment within a longer trend, present the data evenhandedly across political groups, quote the record exactly, and avoid attributing motives.

- heat-deaths: One chart of U.S. workplace deaths from environmental heat exposure since 1992 (BLS CFOI), with the latest year, industries most affected and the limits of heat-death counting (undercount, CFOI coding). No recommendations.
- workweek: From the 60-plus-hour weeks of the 1800s to today. Historical estimates (EH.Net, Whaples) for 1830–1920, BLS series from 1939, and international comparison from OWID. Health and fatigue research as the human-outcome thread.
- sick-leave: Access to paid sick leave by wage group and industry (BLS NCS, March 2026 release), with one trend line since 2010.
- black-lung: Progressive massive fibrosis among Central Appalachian coal miners since the 1990s low point (NIOSH), with silica exposure as the documented driver and MSHA's 2024 silica rule as context.
- excluded-workers: How the 1935 NLRA and 1938 FLSA left out domestic and farm workers, the 1974 and 2015 FLSA changes, and who does home care today (BLS, PHI). Present the historical record evenhandedly; quote the legislative record exactly.
- working-from-home: Share of employed people who did some or all of their work at home on days worked, ATUS 2019 through the latest release, by occupation group. One chart.

## Data requests

Claude can read web pages and published HTML tables, but cannot download files (XLSX, CSV, ZIP) from most agency sites. When a story needs a file:

1. Claude adds a OxAction action for Joe (Entrepreneurship → Ox Research → Publish Ox Research), titled `Download data: <story>`, with exact links and file names in the note.
2. Joe downloads the files and uploads them to this repo at `_data/<slug>/` (GitHub → Add file → Upload files → commit to main).
3. The next run reads them from the repo.

### workweek (requested 2026-12-21; OxAction "Download data: The long decline of the workweek", due 2026-12-28)
Upload to `_data/workweek/`:
- AWHMAN.csv from https://fred.stlouisfed.org/graph/fredgraph.csv?id=AWHMAN
- AWHNONAG.csv from https://fred.stlouisfed.org/graph/fredgraph.csv?id=AWHNONAG
- AWHAETP.csv from https://fred.stlouisfed.org/graph/fredgraph.csv?id=AWHAETP
- annual-working-hours-per-worker.csv from https://ourworldindata.org/grapher/annual-working-hours-per-worker.csv

### dangerous-work (requested 2026-12-12)
Source page: https://www.bls.gov/iif/fatal-injuries-tables.htm
- fatal-occupational-injuries-hours-based-rates-2024.xlsx
- fatal-occupational-injuries-hours-based-rates-2023.xlsx
- fatal-occupational-injuries-table-a-5-2024.xlsx (occupation by event)
- fatal-occupational-injuries-table-a-7-2024.xlsx (worker characteristics)
- From https://www.bls.gov/iif/fatal-injuries-tables/archive.htm: the hours-based rate files for 2011–2022 (one per year), for the trend line

## Story formats

Vary the mix. Each month should usually include at least one Brief and at least one Feature or Deep dive.

| Format | Length | Shape | Visualization |
|---|---|---|---|
| Brief | 150–400 words | One finding, stated in the headline, with context and source | One focused chart or map |
| Feature | 800–1,500 words | A question answered with data, a narrative arc, 3–5 findings | One interactive centerpiece plus supporting charts |
| Deep dive | 2,000–4,000 words | Long-form investigation across time, sections with headings | An explorable centerpiece (animated map, scrolling story, timeline) plus several charts |

Every format opens with bite-size key findings (3 short statements with numbers) so readers can take the point in seconds, and social posts can reuse them.

## Human stories

Where it strengthens a story, tie the data to one real person or event, told in a short narrative section or woven through the piece. Not every story needs one; Features and Deep dives benefit most.

- Use documented, public history: historical events, people named in the historical record, published case studies, court records, oral-history archives, journalism.
- Cite the sources for every detail of the human story, the same as for the data. Never invent, embellish or composite a person, quote or scene; if the record is thin, say so.
- Keep anonymized case studies anonymous. Do not identify private living individuals unless they are already named in reputable public reporting in that role.
- Tell the story with dignity: the person is the point, not a device. Avoid graphic detail beyond what the finding requires.
- Connect the person to the data explicitly: show where their experience sits in the larger pattern.

## Story standards

- Scope: human labor over time — who did the work, working conditions, psychological and health inputs and outcomes.
- Every figure traceable to a cited source; estimates labeled; methods and limits stated on the page.
- Before review, a separate check verifies every number and quote against its source.
- Story pages are assembled from `_build/stories/src/<slug>.src.html` by `python3 _build/assemble.py` (shared CSS and chart helpers in `_build/stories/_shared.*`); run it before `build.py`.
- Each story centers on a compelling interactive data visualization (animated map, scrollytelling chart, explorable timeline or similar), with a clear headline finding, short narrative text, sources and methods. One visualization per story, built as a standalone page in `_build/stories/<slug>.html`, plus `research/<slug>/thumb.jpg` and a STORIES entry in `_build/build.py`. Move the story out of UPCOMING when it publishes.
- Voice: "we", anonymous, no recommendations.

## Review and publishing

Every story gets a one-week review window. Silence means it publishes on schedule.

- The production run builds the story on branch `story/<slug>` (Vercel builds a preview automatically) and creates an OxAction action for Joe: `Review story: <title> (publishes YYYY-MM-DD)`, due on the publish date, with the preview link and GitHub compare link in the note.
- Joe controls the story from that action in OxAction:

| What Joe does to the review action | Result |
|---|---|
| Nothing | Publishes on the publish date |
| Adds feedback to the note | The next desk run applies it to the branch, appends `[Applied YYYY-MM-DD]`, and the story still publishes on schedule |
| Marks it complete | Approved; publishes on the publish date |
| Sets it to paused | Held. Does not publish until Joe sets it back to active; then publishes at the next desk run on or after the publish date |
| Deletes or archives it | Story killed; branch kept, calendar status Killed |

- On publish, the desk run merges `story/<slug>` into `main`, moves the story into STORIES (newest first; the home feature stays as set by FEATURED in build.py), removes it from UPCOMING, rebuilds, pushes, confirms the production deployment, and marks the review action completed.

## Inquiries

- contact@oxresearch.org forwards to Joe's Gmail; Formspree submissions arrive there too.
- Monday desk check (needs the Gmail connector): summarize new messages, flag organization inquiries as OxAction actions for Joe, add strong reader questions to the calendar as Planned ideas, draft replies. Claude never sends email.

## Social

Each story's social kit is built with the story and reviewed in the same one-week window. Posts go out automatically through Buffer after the story publishes.

| Piece | Spec |
|---|---|
| Carousel | 6–8 slides, 1080×1350: hook figure, key visual frames, finding, source line, "Read the story at oxresearch.org" |
| Single stats | 3 images, 1080×1350, one key finding each |
| Video | 30–60 s, 1080×1920, MP4 (H.264): the visualization animating with captions |
| Captions | One per post per platform: finding, source, link to the story; plain and factual, 3–5 relevant hashtags max |

- Built by the production run into `social/<slug>/` on the story branch, with `social/<slug>/plan.md` listing each post, its channel, caption and planned date. The Vercel preview shows the kit at `/social/<slug>/` so Joe reviews it with the story.
- Joe's feedback in the review action note can cover the social kit too.
- After the story publishes, the daily desk schedules the plan through Buffer using the public media URLs on oxresearch.org: day 0 carousel on all channels, day 2 single stat, day 4 video, day 7 single stat, day 10 single stat. Paused or killed stories get no posts.
- Channels: whatever is connected in Buffer (Instagram, LinkedIn page, Threads first; YouTube Shorts and TikTok for video when added).
- Buffer's free plan allows 3 channels and 10 scheduled posts per channel; at three stories a month this fits until more channels are added.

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
| 2026-12-29 | burnout-before-burnout | Burnout before it had a name | Feature | Herbert Freudenberger and the 1970s free-clinic staff whose exhaustion gave "burnout" its clinical name | Planned | None expected (published literature and history) |
| 2027-01-09 | dangerous-work | Who does the dangerous work | Deep dive | A documented workplace disaster, e.g. the Hawk's Nest Tunnel silicosis deaths (1930s) | Waiting on data | BLS CFOI files (below) |
| 2027-01-19 | night-shift | The night shift | Brief | None | Planned | Decide at research stage; request by 2027-01-04 if needed |

Statuses: Idea · Planned · Waiting on data · Drafted (in review) · Paused · Published · Killed.
If the next story's data has not arrived by its draft day, the production run drafts the next ready story instead and shifts the calendar.
Keep at least six Planned stories ahead; file data requests at least two weeks before a story's draft day.

## Data requests

Claude can read web pages and published HTML tables, but cannot download files (XLSX, CSV, ZIP) from most agency sites. When a story needs a file:

1. Claude adds a OxAction action for Joe (Entrepreneurship → Ox Research → Publish Ox Research), titled `Download data: <story>`, with exact links and file names in the note.
2. Joe downloads the files and uploads them to this repo at `_data/<slug>/` (GitHub → Add file → Upload files → commit to main).
3. The next run reads them from the repo.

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

- On publish, the desk run merges `story/<slug>` into `main`, moves the story into STORIES (newest first, becomes the featured story), removes it from UPCOMING, rebuilds, pushes, confirms the production deployment, and marks the review action completed.

## Inquiries

- contact@oxresearch.org forwards to Joe's Gmail; Formspree submissions arrive there too.
- Monday desk check (needs the Gmail connector): summarize new messages, flag organization inquiries as OxAction actions for Joe, add strong reader questions to the calendar as Planned ideas, draft replies. Claude never sends email.

## Social (after Buffer is connected)

Per story: one carousel (1080×1350, 6–8 slides), three single-stat images, one 30–60 s map video (1080×1920), captions with source and link. Scheduled 2–3 posts per week through Buffer across connected channels.

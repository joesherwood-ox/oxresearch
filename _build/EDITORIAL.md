# Ox Research editorial desk

Operating manual for scheduled Claude runs. Joe owns the publication; Claude researches, writes, builds and schedules.

## Schedule

| Cadence | Task | Output |
|---|---|---|
| Monthly, 1st | Produce the next story in the calendar | Branch `story/<slug>`, Vercel preview, OxAction review action for Joe |
| Daily | Desk check | Publish approved stories; Mondays: inquiry triage; social queue once Buffer is connected |

## Calendar

| Slot | Slug | Working title | Status | Data Joe must supply |
|---|---|---|---|---|
| Jan 2027 | dangerous-work | Who does the dangerous work | Waiting on data | BLS CFOI files (below) |
| Feb 2027 | burnout-before-burnout | Burnout before it had a name | Planned | None expected (published literature and history) |
| Mar 2027 | night-shift | The night shift | Planned | Possibly BLS work-schedule tables; decide at research stage |

Statuses: Planned · Waiting on data · Researching · In review · Published.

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

## Story standards

- Scope: human labor over time — who did the work, working conditions, psychological and health inputs and outcomes.
- Every figure traceable to a cited source; estimates labeled; methods and limits stated on the page.
- Before review, a separate check verifies every number and quote against its source.
- One interactive visualization per story, built as a standalone page in `_build/stories/<slug>.html`, plus `research/<slug>/thumb.jpg` and a STORIES entry in `_build/build.py`. Move the story out of UPCOMING when it publishes.
- Voice: "we", anonymous, no recommendations.

## Review and publishing

- Each story goes to branch `story/<slug>`; Vercel builds a preview automatically.
- Claude creates an OxAction action `Review story: <title>` with the preview link and the GitHub compare link in the note, due 3 days out.
- Joe approves by marking that action complete in OxAction, or by merging the branch himself. The daily desk check merges approved branches into `main`, which publishes.
- Changes requested: Joe writes them in the action note and leaves it open; the next desk check applies them to the branch.

## Inquiries

- contact@oxresearch.org forwards to Joe's Gmail; Formspree submissions arrive there too.
- Monday desk check (needs the Gmail connector): summarize new messages, flag organization inquiries as OxAction actions for Joe, add strong reader questions to the calendar as Planned ideas, draft replies. Claude never sends email.

## Social (after Buffer is connected)

Per story: one carousel (1080×1350, 6–8 slides), three single-stat images, one 30–60 s map video (1080×1920), captions with source and link. Scheduled 2–3 posts per week through Buffer across connected channels.

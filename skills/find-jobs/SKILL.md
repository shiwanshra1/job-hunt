---
name: find-jobs
description: "Searches Indian job boards (LinkedIn, Naukri, Instahyre, foundit, Wellfound, Cutshort, Hirist, IIMJobs, Unstop), company career portals (Workday, Greenhouse, Lever, Ashby, Darwinbox, Keka, Zoho Recruit), and remote-global boards for recent openings matching a candidate profile, verifies live status and freshness, filters company types, scores fit, and saves a ranked shortlist."
argument-hint: "optional keywords, city, 'remote', 'fresher', or specific source name"
---

# Find Fresh Jobs

Load first: `shared/references/ground-rules.md`, `shared/references/data-directory.md`, `shared/references/india-context.md`, `shared/references/company-filter.md`, `shared/references/fit-scoring.md`, plus `skills/find-jobs/references/search-playbook.md`, `rate-limits.md`, and `instahyre-hirist.md`.

## Step 1 — Load Profile & Overrides
Resolve `DATA_DIR` and load `profile.md` and `preferences.md` (if absent, prompt the user to run `setup`; if they pasted a resume directly, derive a temporary profile and continue).
Apply run-only overrides from arguments (extra role titles, keywords, city, `remote`, `fresher`, or a single source).
Confirm scope in one line: `"Searching <titles> in <cities> (+remote), <band> yrs, last <freshness_hours>h, sources: <tiers>."`
Check `DATA_DIR/cooldown.md` and skip any rate-limited site whose cooldown has not expired.

## Step 2 — Search Sources in Parallel
Select source tiers per `search-playbook.md`: A + B + C always; D if `remote: global` or `remote` requested; E if `career_stage` is `fresher`/`early`; F if an email connector is available.
- **When subagents are supported** (Antigravity `invoke_subagent` with `source-scout` or `research`, or Claude Code Agent tool with `source-scout`): launch parallel scouts by source group: (1) LinkedIn, (2) Naukri + foundit + Indeed, (3) Instahyre, (4) Hirist + IIMJobs, (5) Wellfound + Cutshort + YC + Uplers, (6) company ATS portals (Tier C), (7) remote boards (Tier D, if enabled), (8) fresher/freelance boards (Tier E/E2, if enabled). Pass source group, profile summary, dealbreakers, current timestamp, `freshness_hours`, and `<plugin root>`. Check alert emails (Tier F) in parallel in the main session.
- **Without subagents:** run web search queries across groups, then inspect candidate pages round-robin (at most one fetch per site per round) following `rate-limits.md`.
Merge all returned candidates into a unified list.

## Step 3 — Verify Freshness, Filter & Score
For every candidate:
1. **Verify live status and age:** Search snippets frequently advertise closed or weeks-old postings as "posted today". Always inspect the destination page (except **Naukri**, whose pages must never be fetched — mark Naukri snippet-only matches `unverified`). Follow mirror/aggregator links through to the employer's own ATS page. Drop 404s, inactive boards, and "no longer accepting applications" postings. Mark **Verified** only when a concrete date/age within `freshness_hours` is observed on the live page, connector payload, tied snippet, or alert email timestamp. Display exact age (`5h`, `1d`). Candidates lacking a verifiable date become **Leads** (apply Instahyre/Hirist stale-ID cutoffs and keep at most 5 newest leads).
2. **Company classification:** Apply `company-filter.md` (`keep` / `fallback` / `drop`) and allow/block lists.
3. **Dealbreakers & scoring:** Score 0–100 using `fit-scoring.md`. Add `+5` network bonus when `linkedin-contacts.csv` contains a contact at that company.
4. **Deduplicate:** Collapse cross-board duplicates of the same role, keeping the direct employer/ATS link as primary and board links as alternates. Record any visible **Job ID / Requisition ID**.

## Step 4 — Present & Persist
Start with a single-line per-source funnel summary showing `found → kept` counts for every searched source (including zeros).

- **Fresh jobs (verified ≤ `<freshness_hours>`h):** sorted by fit descending, then newest. Columns: `#`, `Role`, `Company`, `Type`, `Location/Mode`, `Exp Asked`, `Posted`, `Source`, `Fit`, `Contact`, `Link`. Show top 15 unless asked for more. Never pad with unverified leads.
- **Fallback options** (`consulting`/`services` set to `fallback`): up to 5 rows.
- **Leads (posting date unknown):** up to 5 rows, clearly labelled `"verify posted date before applying"`.

Add a brief note on recurring skill gaps spotted across postings and the count of filtered services/staffing/closed listings.

Save full job snapshots (including JD text, job IDs, links, and scores) to `DATA_DIR/jobs-YYYY-MM-DD.md` (append a `## HH:MM run` section if today's file exists). Register all High/Medium jobs in the tracker:
```bash
python <plugin root>/skills/tracker/scripts/tracker.py add DATA_DIR/tracker.csv --company "<C>" --role "<R>" --url "<U>" --source "<S>" --fit <score> --job-id "<ID>"
```
Close by inviting the user to pick job numbers for `apply` or ask for referral messages where contacts exist.

## Rules
- Never fabricate a posting, company, date, contact, or URL. Every URL must come directly from a tool result.
- Never log in to job boards or automate user accounts.
- Process pasted JDs or URLs from the user through Steps 3–4 identically.

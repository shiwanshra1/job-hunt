---
name: find-jobs
description: "This skill should be used when the user asks to \"find jobs\", \"find me fresh openings\", \"any new jobs for me\", \"jobs posted today / in the last 2 days\", \"search Naukri / LinkedIn / Instahyre / foundit / Wellfound / Cutshort / Hirist\", \"find remote jobs\", \"find off-campus / fresher jobs\", or runs /find-jobs with optional keywords. It searches Indian job boards, startup boards, company career portals and remote-global boards for recent postings that match the candidate's profile, verifies freshness, filters by company type, scores fit and saves a ranked shortlist."
argument-hint: "optional keywords or title, e.g. 'GenAI engineer Bengaluru' or 'remote'"
---

# Find Fresh Jobs

Read first: `shared/references/ground-rules.md`, `data-directory.md`, `india-context.md`, `company-filter.md`, `fit-scoring.md` (plugin root = two folders above this skill's base directory). Then this skill's `references/search-playbook.md`, `references/rate-limits.md`, `references/instahyre-hirist.md`.

## Step 1 — Load profile
Resolve `DATA_DIR`. Read `profile.md` and `preferences.md` (missing → tell the user to run setup; if they pasted a resume, derive a temporary profile and continue).
`$ARGUMENTS` overrides for this run only: extra keywords/titles, a city, `remote`, `fresher`, or a source name ("only Wellfound").
Confirm in one line: "Searching <titles> in <cities> (+remote), <band> yrs, last <freshness_hours>h, sources: <tiers>."
Read `cooldown.md` and skip sites still blocked.

## Step 2 — Search sources in parallel
Pick tiers from the playbook: A + B + C always; D if `remote: global` (or the run asks for remote); E if career_stage is fresher/early; F if an email connector is connected (check connected tools; don't ask).
- **Subagents available** (Claude Code / chat with the Agent tool): in ONE message launch one `source-scout` agent per source group: (1) LinkedIn, (2) Naukri + foundit + Indeed, (3) Instahyre, (4) Hirist + IIMJobs, (5) Wellfound + Cutshort + YC + Uplers, (6) company portals (tier C), (7) remote boards (tier D, if used), (8) freshers (tier E, if used). Pass: source group, profile summary, preferences dealbreakers, current date/time, freshness_hours, plugin root path. Run alert-email reading (tier F) in the main session meanwhile.
- **No subagents** (e.g. Cowork): run all search queries for all sources in parallel, then fetch pages in rounds of at most one page per site per round, all sites in parallel within a round, per `rate-limits.md`.
Merge results into one candidate list.

## Step 3 — Verify, filter, score
For each candidate:
1. **Freshness.** Search snippets lie: in field use, 3 of 5 "posted an hour/a day ago" snippets (foundit, aggregators) were already **closed**, and a Wellfound "2 days ago" was a month old. So a snippet age alone never verifies anything except for Naukri (whose pages can't be fetched; mark those "unverified"). Open the page; if it says "no longer accepting applications", 404s, or the board is inactive, drop it. Aggregator/mirror sites (bayt, aijobs.net, getmereferred, jobera, builtin "reposted") only point to a job: follow through to the employer's own page or ATS before keeping it. Verified = a date or relative age within `freshness_hours`, read from the fetched page, connector data, a search snippet that clearly belongs to that job, or an alert email's send time. Never infer freshness from ranking, fit or "Apply now". Show exact age ("5h", "1d"). No verifiable date → **Lead**: apply stale-ID rules for Instahyre/Hirist, drop "likely older" ones, keep max 5 leads, newest first.
2. **Company type** per `company-filter.md` → keep / fallback / drop. Apply allow/block lists.
3. **Dealbreakers and experience** per `fit-scoring.md`.
4. **Dedupe** the same role across boards. Keep the direct employer/ATS link as the primary apply link, list board links as alternates. Capture the **job ID / requisition ID** when visible (needed for referrals).
5. **Score** 0–100 per `fit-scoring.md`. If `linkedin-contacts.csv` exists, add the network bonus and note the contact's name and position.

## Step 4 — Present and save
Above the table, one per-source summary line covering every source searched, with found → kept counts, even for zero ("LinkedIn 14→3 · Naukri 9→2 (snippets only) · Instahyre 6→2 · … · Workday 5→1").

**Fresh jobs (verified ≤ <freshness_hours>h)**: sorted by fit then newest. Columns: #, Role, Company, Type, Location/mode, Exp asked, Posted, Source, Fit, Contact, Link. Top 15 unless asked for more. If empty, say so plainly; never fill it with unverified jobs.

**Fallback options** (company types set to fallback): max 5, same columns.

**Leads (posting date unknown)**: max 5, labelled "check the posted date before applying".

Below: one line on patterns worth acting on (e.g. "4 roles want LangGraph, which isn't on your resume"), and how many services/staffing/stale posts were filtered.

Save `DATA_DIR/jobs-YYYY-MM-DD.md` (append a `## HH:MM run` section if the file exists) with every kept job, its JD text, job ID, links and score, so tailoring and apply can reuse it without refetching. Add every High/Medium job to the tracker with status `found`:
`python3 <plugin root>/skills/tracker/scripts/tracker.py add DATA_DIR/tracker.csv --company "<C>" --role "<R>" --url "<U>" --source "<S>" --fit <score> --job-id "<ID>"` (it skips duplicates by URL).

End with: "Pick job numbers and I'll tailor + prepare the application (`/job-hunt-india:apply 1 3 5`), or ask for referral messages for the ones with contacts."

## Rules
- Never fabricate a job, company, link, date or contact. Every row's URL came from a tool result.
- Never log in to any job site or automate a user account. Respect `rate-limits.md`.
- If the user pastes links or JD text, process them through Steps 3–4 the same way.

---
name: referral-scan
description: "Scans a candidate's exported LinkedIn connections CSV, resolves each company's official careers page or ATS board, searches for matching open Indian or remote roles with job IDs, scores fit, and drafts tailored referral requests."
argument-hint: "number of recent contacts (default 50), 'all', or a company name"
---

# Referral Scan

Load first: `shared/references/ground-rules.md`, `shared/references/data-directory.md`, `shared/references/india-context.md`, `shared/references/company-filter.md`, `shared/references/fit-scoring.md`, `shared/references/browser.md`.
Requires `DATA_DIR/linkedin-contacts.csv`, `profile.md`, and `preferences.md`. If `linkedin-contacts.csv` is missing, display the export instructions from `setup` Step 5 and stop.

## Step 1 — Group Recent Contacts by Company
Parse arguments: count `N` (default `50`), `all` (warn if > 300 contacts), or a single company name.
Parse `linkedin-contacts.csv` (skipping LinkedIn's header disclaimer lines until `First Name,Last Name,URL,...`). Sort by `Connected On` descending and take the top `N`. Normalize employer names (strip `"Pvt Ltd"`, `"Private Limited"`, `"Limited"`, `"Technologies"`, `"India"`). Exclude blank employers, the user's current employer, and obvious `drop` company types. Report `"<C> companies from <N> contacts. Checking careers pages..."`.

## Step 2 — Resolve Careers Pages (7-Day Cache)
Load `DATA_DIR/company-careers.json` (`{"Company": {"careers_url", "ats", "type", "last_checked", "last_found_roles"}}`). Reuse entries checked within 7 days. For uncached companies, search `"<Company>" careers jobs India` (batching parallel subagents where supported), identify the official careers page or ATS host, classify company type, and save the updated cache.

## Step 3 — Scan for Open Roles
For each company with a valid careers URL (obeying `skills/find-jobs/references/rate-limits.md`):
- Search scoped to the ATS host (e.g. `site:jobs.lever.co/<company> "<TITLE>"` or `site:<tenant>.myworkdayjobs.com "<TITLE>" India`) and fetch promising postings; use the browser runtime when a board relies on JS search boxes.
- Capture title, location, **Job ID / Requisition ID**, URL, and posted date if visible.
- Score per `fit-scoring.md` (including the `+5` network bonus) and retain High and Medium matches.

## Step 4 — Present & Track
Show a table: `Company · Contact (name, role, connected date) · Role · Job ID · Location · Fit · Link`, plus a one-line list of checked companies with zero current matches.
Save to `DATA_DIR/referral-scan-YYYY-MM-DD.md`, refresh `company-careers.json`, and register matches:
```bash
python <plugin root>/skills/tracker/scripts/tracker.py add DATA_DIR/tracker.csv --company "<C>" --role "<R>" --url "<U>" --source referral-scan --fit <score> --job-id "<ID>" --contact "<Name>"
```

## Step 5 — Draft Referral Requests
For user-selected matches, ask once how well they know each contact (`close` / `acquaintance` / `never spoke`). Generate referral drafts via `cover-letter` format (including Job ID + link, 2 lines of proof, easy ask, easy out) into each job's `outreach.md` (one ask per company, prioritizing the strongest relationship). Advise requesting the referral before applying directly, and once sent update:
```bash
python <plugin root>/skills/tracker/scripts/tracker.py update DATA_DIR/tracker.csv --url "<U>" --status referral_requested --followup-days 4
```

## Rules
- Never send LinkedIn DMs or connection requests automatically.
- Never fabricate contacts, titles, relationships, or Job IDs.
- Keep contact email/URL data private outside the summary table.

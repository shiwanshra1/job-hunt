---
name: referral-scan
description: "This skill should be used when the user asks to \"find referrals\", \"who can refer me\", \"scan my LinkedIn network for jobs\", \"which of my connections' companies are hiring\", \"check my contacts' companies\", \"draft referral requests\", or runs /referral-scan. It reads the user's LinkedIn Connections export, finds open roles matching the profile at companies where they know someone, and drafts referral requests with job IDs."
argument-hint: "number of recent contacts (default 50), 'all', or a company name"
---

# Referral Scan

Read first: `shared/references/ground-rules.md`, `data-directory.md`, `india-context.md`, `company-filter.md`, `fit-scoring.md`, `browser.md` (plugin root = two folders above this skill's base directory).
Needs: `linkedin-contacts.csv`, `profile.md`, `preferences.md`. No contacts file → give the export steps from the setup skill (Step 5) and stop.

## Step 1 — Contacts → companies
`$ARGUMENTS`: a number N (default 50), `all` (warn if > 300 contacts: slow), or a company name (scan just that one).
Parse the CSV (skip LinkedIn's note lines before the header `First Name,Last Name,URL,...`). Sort by "Connected On" newest first, take N. Group by company, normalising names ("Razorpay Software Private Limited" = "Razorpay"; drop "Pvt Ltd", "Limited", "Technologies", "India"). Drop blank companies, the user's own current employer, and company types set to `drop` (when obvious from the name; otherwise classify later).
Report: "<C> companies from <N> contacts. Checking careers pages…"

## Step 2 — Careers pages (cached)
Load `DATA_DIR/company-careers.json` (`{"Company": {"careers_url", "ats", "type", "last_checked", "last_found_roles"}}`). Reuse entries checked within 7 days. For the rest, web-search `"<Company>" careers jobs India` and pick the official careers page or its ATS board (Workday, Greenhouse, Lever, Ashby, Darwinbox, Keka, Zoho Recruit, SuccessFactors…; patterns in `india-context.md`). None found → `ats: not_found`. Classify company type while you're there. With subagents available, resolve in parallel batches of 10 (web search only). Save the cache.

## Step 3 — Scan for matching roles
For each company with a careers URL (respect `skills/find-jobs/references/rate-limits.md`):
- Prefer a web search scoped to the board (`site:jobs.lever.co/<company> "<TITLE>"`, `site:<tenant>.myworkdayjobs.com "<TITLE>" India`) and fetch only promising postings.
- If a browser is available and the board has a search box, use it for the target titles/skills, India locations and remote.
- Extract title, location, job ID/requisition ID, URL, posted date if shown. Score per `fit-scoring.md` (network bonus applies). Keep High and Medium.
With subagents available, scan in parallel batches of 5 companies (max 5 concurrent; one browser tab each).

## Step 4 — Results
Table: Company · Contact (name, position, connected since) · Role · Job ID · Location · Fit · Link. Then "No matching roles right now: <companies>" in one line.
Save to `DATA_DIR/referral-scan-YYYY-MM-DD.md`; update the cache's `last_checked`/`last_found_roles`; add each match to the tracker (`tracker.py add … --contact "<name>" --source referral-scan`).

## Step 5 — Referral requests
For the matches the user picks: ask once how well they know each contact (close / acquaintance / never spoke). Write each request using the cover-letter skill's **referral request** format (role, job ID, link, two lines of fit, easy ask, easy out) and save into that job's `outreach.md`. Prefer the strongest relationship per company; one ask per company at a time.
Suggest the order: send the referral request first, apply after the contact replies (most referral portals submit the application for you). When the user says they've sent one: `tracker.py update --url <u> --status referral_requested --followup-days 4`.

## Rules
- Never message contacts or send connection requests yourself; never automate LinkedIn.
- Never invent a contact, title, job ID or relationship.
- Treat the contacts file as private; don't print more contact details than the table needs.

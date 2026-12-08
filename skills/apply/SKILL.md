---
name: apply
description: "Prepares complete job application packs (tailored resume, match report, cover letter when needed, and outreach/referral drafts) and assists with filling company career-portal forms (Workday, Greenhouse, Lever, Ashby, Darwinbox, Keka, Zoho Recruit, SuccessFactors) after user approval. Never submits without an explicit yes; keeps LinkedIn Easy Apply and Naukri copilot-only."
argument-hint: "job numbers ('1 3 5'), a job URL, 'last', or 'current' (open browser form)"
---

# Apply

Load first: `shared/references/ground-rules.md`, `shared/references/data-directory.md`, `shared/references/india-context.md`, `shared/references/browser.md`, plus `skills/apply/references/india-portals.md` and `ats-patterns.md`.

## Step 1 — Resolve Target Jobs
- **Job numbers:** look up rows in the latest `DATA_DIR/jobs-*.md`.
- **URL:** match an existing `DATA_DIR/output/*/posting.md` or fetch and create a new job folder.
- **`last`:** most recently modified folder in `DATA_DIR/output/`.
- **`current`:** active form open in the browser session.
- **No arguments:** list up to 5 un-applied High/Medium rows from `tracker.csv` and ask which to prepare.
Announce: `"Preparing <n> application(s): <Role @ Company>, ..."`

## Step 1.5 — Confirm Posting Is Still Open
Check each target URL before tailoring. If it returns 404 or "no longer accepting applications", mark the tracker row `withdrawn` (`--note "posting closed"`), check the company's career board for a reposted Job ID, and skip closed roles.

## Step 2 — Build Apply Pack per Job
For multiple jobs, batch any missing-skill questions into a single prompt:
1. **Tailored resume:** reuse if already built in the job folder; otherwise run `skills/tailor-resume/SKILL.md`.
2. **Low-fit gate:** if must-have match < 50%, present the match report and confirm before proceeding.
3. **Cover letter:** generate via `skills/cover-letter/SKILL.md` only when the portal requests one or the user asks.
4. **Outreach:** always generate `outreach.md` (recruiter message + referral draft if a contact exists). When a referral contact exists and the company uses a referral portal, advise sending the referral ask **before** applying directly.

## Step 3 — Load Application Answers
Read `DATA_DIR/application-data.md` (if absent, seed from `shared/templates/application-data.md` and ask for missing essentials once).

## Step 4 — Route by Portal
Classify using `india-portals.md` and `ats-patterns.md`:
- **Copilot-only** (LinkedIn Easy Apply, Naukri, Wellfound, one-click job boards) or **no browser available:** write `copilot-sheet.md` (apply link, file path, screening answers for CTC, notice, experience, location, relocation) and display copy-ready answers inline. The user submits manually, then log in Step 8. For batch self-applying (e.g., 20–40 roles/day), run `python <plugin root>/skills/tracker/scripts/daily_sheet.py DATA_DIR` to compile all tailored resume PDFs, screening Q&As, and apply links into a day-wise Excel workbook (`DATA_DIR/daily/Job_Hunt_Daily.xlsx`).
- **Company ATS / career portal:** open via the active browser runtime (`browser` subagent in Antigravity, or Chrome/desktop browser in Claude). Pause immediately if sign-in, OTP, account registration, or CAPTCHA appears and let the user complete it. Scout every field (scroll viewport-only portals, unwrap Greenhouse/Zoho iframes).

## Step 5 — Scan, Propose & Approve Once
Read all visible form fields without filling yet. Map each field from `application-data.md`, `india-portals.md`, cached `Custom answers`, or JD/resume context. Present **one consolidated fill plan** listing auto-filled values, proposed screening answers, fields left for the user (DOB/OTP/sensitive IDs), and file uploads (`<First>_<Last>_<Company>_<Role>.pdf`). Wait for approval and save newly approved answers under `Custom answers`.

## Step 6 — Fill Approved Fields
Work on **one portal tab at a time** top-to-bottom.
- For Antigravity's `browser` subagent, stage resume/cover-letter files in `<Artifact Directory Path>/browser_sandbox/uploads/<filename>` and instruct the subagent using the bare `<filename>`.
- For location autocompletes that fail to load suggestions (Lever, Greenhouse), enter `"City, State, Country"` and note if the user needs to pick a dropdown suggestion.
- For multi-page wizards (Workday, Darwinbox, SuccessFactors), fill → Save and Continue → resolve validation errors → scan the next page (ask only for genuinely new required questions).
- After any resume auto-parse, verify every parsed field against `application-data.md`.

## Step 7 — Review & Explicit Submit Confirmation
On the review state (or after filling a single-page form), verify all field values and confirm the attached file input shows the tailored resume filename (`files[0].name`). Ignore hidden DOM error placeholders (e.g. Lever's hidden 100MB notice). Report any differences from the approved plan and ask: `"Submit the application to <Company>?"` Click Submit **only** after an explicit yes for that specific application. Never accept service bonds or legal agreements silently.

## Step 8 — Record Outcome
Write `DATA_DIR/output/<folder>/applied.md` (date, portal, status, referral used, notes) and update the tracker:
```bash
python <plugin root>/skills/tracker/scripts/tracker.py update DATA_DIR/tracker.csv --url "<url>" --status applied --followup-days 7
```
(Use `--status referral_requested` when holding for a referral.) Summarize submitted/prepared applications, output paths, and next follow-up date.

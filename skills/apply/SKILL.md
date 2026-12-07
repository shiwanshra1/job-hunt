---
name: apply
description: "This skill should be used when the user says \"apply to this job\", \"apply to jobs 1, 3 and 5\", \"prepare my application\", \"do everything for job 2\", \"build an apply pack\", \"fill this application form\", \"fill the form in my open tab\", or runs /apply with job numbers, a URL, 'last' or 'current'. It prepares a complete apply pack per job (tailored resume, match report, cover letter if needed, outreach and referral messages), then fills company career-portal forms (Workday, Greenhouse, Lever, Ashby, Darwinbox, Keka, Zoho Recruit, SuccessFactors and others) after the user approves, and never submits without an explicit yes. LinkedIn Easy Apply and Naukri are copilot-only."
argument-hint: "job numbers ('1 3 5'), a job URL, 'last', or 'current' (form open in the browser)"
---

# Apply

Read first: `shared/references/ground-rules.md`, `data-directory.md`, `india-context.md`, `browser.md` (plugin root = two folders above this skill's base directory), then this skill's `references/india-portals.md` and `references/ats-patterns.md`.

## Step 1 — Which jobs
- Numbers → rows from the latest `DATA_DIR/jobs-*.md`.
- URL → find a matching `DATA_DIR/output/*/posting.md` by URL; else fetch it and create the folder.
- `last` → most recently modified job folder. `current` → the form open in the active browser tab (match its URL to a folder if possible).
- Nothing given → show the top 5 un-applied High/Medium jobs from the tracker and ask which.
Say: "Preparing <n> application(s): <Role @ Company>, …"

## Step 1.5 — Re-check the posting is live
Postings close fast (two of five in one afternoon of field use). Before tailoring anything, open each job's apply page: 404, "board no longer active" or "no longer accepting applications" → mark the tracker row `withdrawn` with note "posting closed", tell the user, and skip it. Check the company's board for a reposted version under a new ID before giving up.

## Step 2 — Apply pack per job
For each job (several jobs: ask ONE combined gap question, not one per job):
1. **Resume**: tailored resume exists in the folder? Use it. Else run `skills/tailor-resume/SKILL.md` end to end.
2. **Low fit**: must-have match still < 50% → show the match report and ask before going further.
3. **Cover letter**: only if the portal asks for one or the user wants it (you'll know after scouting the form in Step 4; for copilot-only portals, skip unless asked) → run `skills/cover-letter/SKILL.md` letter section.
4. **Outreach**: always write `outreach.md` (recruiter email/DM; referral request if a contact exists at the company) via the cover-letter skill's outreach section. Recommend asking for the referral **before** applying when a contact exists and the company has a referral portal: the referrer usually submits the application.

## Step 3 — Application data
Load `DATA_DIR/application-data.md` (missing → build it from the template in `shared/templates/` with what's known and ask for blanks once).

## Step 4 — Route by portal
Identify the portal from the URL/page (`india-portals.md`, `ats-patterns.md`).
- **Copilot-only** (LinkedIn Easy Apply, Naukri, Wellfound, one-click board applies): produce a **copilot sheet** (`copilot-sheet.md` in the job folder, and the note text inline in chat so the user can copy it): the apply link, file to upload, and an answer for every likely screening question (CTC, notice, experience in <skill>, location, relocation). Send the resume file. The user applies; then go to Step 8.
- **Company ATS / career portal** (assist mode): open it in the browser per `browser.md`. Sign-in/OTP/account creation/CAPTCHA → ask the user to do it and say "continue". Scout the form: resume field? cover-letter field? unusual required fields? Then Step 5.
- **No browser available**: produce the copilot sheet instead.

## Step 5 — Scan, propose, approve (ask once)
Scan every field on the page without filling (scroll for viewport-only portals). Propose an answer for each: application-data → India field rules in `india-portals.md` → cached Custom Answers → a reasonable answer from the resume/JD. Leave genuinely unknowable fields to the user.
Present ONE plan:
```
<Company> – <Role> (<portal>)
Auto-fill: name, email, phone, city, LinkedIn, total exp 1y 1m → "1.1", current CTC X LPA, expected Y LPA, notice: Immediate …
Proposed (check these): screening answers, "how did you hear", relocation …
You fill: DOB / OTP / anything sensitive
Uploads: <resume pdf> (+ cover letter)
Approve, or tell me what to change.
```
Cache newly approved answers under "Custom answers" in application-data.md.

## Step 6 — Fill
Fill all approved fields top to bottom. Open and fill one portal tab at a time: some browser panes reuse a tab id when a new page is opened, which silently replaces an unfinished form. Location autocompletes (Lever, Greenhouse) may never load their suggestion list in an automated pane: type the full "City, State, Country" text and tell the user to pick a suggestion if one appears. Multi-page wizards: fill → Save and Continue → fix any validation errors → scan the next page → fill from the approved answers (ask only about genuinely new required questions, batched). Upload files with a file-upload tool if available; otherwise give the path and let the user upload. After a resume auto-parse, re-check every parsed field against application-data.

## Step 7 — Review and submit (explicit yes required)
On the review page (or after a single-page form is filled): read every field back with a script, confirm the attached resume's **file name** is the tailored one (the file input's `files[0].name`), ignore error elements that aren't visible (Lever keeps a hidden "file exceeds 100MB" message in the DOM), list anything that differs from the plan, and ask: "Submit the application to <Company>?" Click Submit only after a clear yes for this application. Never accept a service bond or legal terms without showing them to the user.

## Step 8 — Log
- `DATA_DIR/output/<folder>/applied.md`: date, portal, status (Submitted / Draft — not submitted / Applied by user via copilot), referral used, notes.
- Tracker: `python3 <plugin root>/skills/tracker/scripts/tracker.py update DATA_DIR/tracker.csv --url "<url>" --status applied --followup-days 7` (status `referral_requested` instead if waiting on a referral).
- Close with: what was submitted/prepared per job, files in the folder, and the next step (send referral/recruiter message — the user sends it; follow-up date).

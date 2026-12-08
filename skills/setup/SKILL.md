---
name: setup
description: "One-time onboarding for the Indian job market: imports your master resume, runs an ATS parseability audit, captures target roles, cities, CTC in LPA, notice period, company-type filters, optional LinkedIn contacts, and a structured work-history interview. Re-running fills only missing pieces or updates preferences."
argument-hint: "'interview' for work-history interview only, 'prefs' to edit preferences"
---

# Setup

Load first: `shared/references/ground-rules.md`, `shared/references/data-directory.md`, `shared/references/india-context.md` (relative to the plugin root, two directories above this skill). Templates live in `shared/templates/`.

## Step 0 — Audit Existing State
Resolve `DATA_DIR` (create it if missing). Check which files already contain real data: `resume/`, `profile.md`, `preferences.md`, `application-data.md`, `linkedin-contacts.csv`, `work-history.md`, and `tracker.csv`.
- If invoked with `interview`: jump to Step 6 (requires a master resume).
- If invoked with `prefs`: display current profile and preferences concisely, apply requested edits, and stop.
- If all items exist: confirm readiness, list the available skills, and stop.
Otherwise, execute only the incomplete steps in order and tell the user upfront how many short steps remain.

## Step 1 — Master Resume & ATS Check
Accept an uploaded/attached file, a workspace path, or pasted markdown text (save pasted text as `resume/resume.md`). Copy the original file into `DATA_DIR/resume/` and never modify that copy.
Run **Step 0** of `skills/tailor-resume/SKILL.md` (`ats_check.py`) immediately. If the ATS parser scrambles reading order or drops bullets, show a short sample of the extracted output and offer to generate an ATS-clean master rebuild (preserving wording verbatim). Summarize the candidate in two lines: name, current title, total experience, and number of roles.

## Step 2 — Search Profile
Seed `DATA_DIR/profile.md` from `shared/templates/profile.md` using the master resume: 2–5 target titles, role families, exact experience (`Xy Ym`), experience band, career stage, core skills (JD spelling), and domain.
Ask in one concise batch (using `ask_question` or structured prompts where available):
1. Confirm or adjust target job titles.
2. Priority cities, relocation openness, remote preference (`no` / `india` / `global`), and work mode.
3. Company-type filter defaults (`product`, `startup`, `gcc`, `ai_lab` = `keep`; `consulting`, `services` = `fallback`; `staffing` = `drop`).
4. Any companies to always allow or always block.
5. Experience display preference: exact figure or an outward range (e.g. `"1-2 years"`) if early roles were remote/part-time alongside college (`experience_display` + `remote_roles` so resume dates/titles stay exact while those roles display `"Remote"`).
Save to `DATA_DIR/profile.md`.

## Step 3 — Compensation, Notice Period & Dealbreakers
Ask in one natural message: current CTC (total and fixed in LPA), expected CTC policy (`market` per-role inside posted band, or `fixed` number), private minimum acceptable CTC (never written into messages), notice period or Last Working Day (LWD) if serving notice, buyout availability, must-haves, nice-to-haves, and dealbreakers (e.g., service bond, night shifts, C2H, sales roles). Save `DATA_DIR/preferences.md`.

## Step 4 — Application Form Data
Seed `DATA_DIR/application-data.md` with known resume and preference values. Present only remaining optional blanks once (pincode, default "how did you hear", shift willingness, bond stance). Never store Aadhaar, PAN, passport, bank details, or DOB.

## Step 4.5 — Email Account Verification
If an email connector or plugin (e.g., Gmail/Outlook) is active, check the connected sender address. Warn the user if it differs from the resume email so cold-email drafts and job-alert parsing never use the wrong inbox. Never send mail from a mismatched address without explicit approval.

## Step 5 — LinkedIn Connections (Optional)
Explain briefly that referrals are one of the highest-converting channels in India and `referral-scan` uses this export:
1. LinkedIn → Settings & Privacy → Data privacy → Get a copy of your data
2. Select "Connections" only → Request archive
3. Download, extract `Connections.csv`, and provide it here
Save untouched as `DATA_DIR/linkedin-contacts.csv` (readers skip LinkedIn's top note lines automatically). Report contact and company counts. Allow skipping.

## Step 6 — Work-History Interview
Gather concrete stories and metrics beyond the terse resume so tailoring never fabricates details. Cover each role (most recent first) plus 2–3 key projects (especially for freshers/early-career candidates):
1. What the company/project did and what your core ownership was.
2. Measurable wins (users, latency, accuracy, ₹ saved, hours saved, team size).
3. Hardest technical/product challenge, decisions made, and reason for moving on.
Follow up lightly once on vague metrics; never interrogate. Record verbatim phrasing under "Notable Quotes" and compile a **Metrics Bank** in `DATA_DIR/work-history.md`. If paused partway, save progress and note remaining roles so `setup interview` can resume.

## Step 7 — Initialize Tracker & Wrap Up
Run:
```bash
python <plugin root>/skills/tracker/scripts/tracker.py init DATA_DIR/tracker.csv
```
(Use `python3` on POSIX systems if `python` is unavailable.)
Summarize setup status and suggest next actions: `job-alerts` (scheduled phone/chat alerts), `find-jobs` → `apply`, `referral-scan` (if contacts imported), and `tracker`. Remind the user to enable saved-search email alerts on LinkedIn, Naukri, Instahyre, and Hirist pointing to their resume email.

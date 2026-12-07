---
name: setup
description: "This skill should be used when the user says \"set up my job hunt\", \"get started\", \"onboard me\", \"upload my resume\", \"update my job preferences\", \"change my expected CTC / notice period / locations\", \"import my LinkedIn contacts\", \"interview me about my work history\", or runs /setup. One-time onboarding for the Indian job market: master resume, search profile, CTC and notice period, company filter, LinkedIn contacts and a work-history interview. Re-running it fills only what is missing."
argument-hint: "'interview' for just the work-history interview, 'prefs' to edit preferences"
---

# Setup

Read first: `shared/references/ground-rules.md`, `shared/references/data-directory.md`, `shared/references/india-context.md` (paths are relative to the plugin root, two folders above this skill's base directory). Templates are in `shared/templates/`.

## Step 0 — What's already done
Resolve `DATA_DIR` (create it on a fresh install). Check which have real content: `resume/`, `profile.md`, `preferences.md`, `application-data.md`, `linkedin-contacts.csv`, `work-history.md`, `tracker.csv`.
- `$ARGUMENTS` = `interview` → jump to Step 5 (resume must exist).
- `$ARGUMENTS` = `prefs` → show current preferences and profile in a short list; apply the user's edits; stop.
- Everything present → say they're set, list the skills, stop.
Otherwise run only the missing steps, in order. Tell the user up front how many short steps remain.

## Step 1 — Master resume
Accept an uploaded/attached file, a path in the working folder, or pasted text (save as `resume/resume.md`). Copy it into `DATA_DIR/resume/` and never modify that copy.
Run the parse check now so problems surface early: follow tailor-resume **Step 0** (`skills/tailor-resume/SKILL.md`) on the master. If an ATS would mis-read it, show what it sees and offer a clean rebuild (no wording changes).
Summarise in two lines: name, current role, total experience, number of roles.

## Step 2 — Search profile
Seed `DATA_DIR/profile.md` from `shared/templates/profile.md` using the resume: target titles (2–5, from current title and trajectory), role families, total and relevant experience (store as `Xy Ym`), experience band, career stage, core skills (JD spelling), domain.
Then ask in ONE message (use multiple-choice questions where the tool exists):
1. Target roles: confirm or edit the derived titles.
2. Cities in priority order, open to relocation (where), remote (no / India-remote / global-remote), work mode.
3. Company types: show the defaults from `shared/references/company-filter.md` (product/startup/GCC/AI labs = keep; consulting/services = fallback; staffing = drop) and ask what to change.
4. Any companies to always include or always block.
5. How to present experience: the exact figure, or a range (e.g. "1-2 years") because some early roles were remote/part-time alongside college. If a range, set `experience_display` and list those companies in `remote_roles` so the resume shows "Remote" for them.
Write the answers into `profile.md`.

## Step 3 — Compensation, notice period, dealbreakers
Ask in one natural question: current CTC (total, and fixed part), expected CTC policy (market rate per role, or one fixed number), lowest acceptable, notice period or LWD if serving notice, buyout, must-haves, nice-to-haves, dealbreakers (e.g. service bond, night shift, C2H, sales roles). Save `DATA_DIR/preferences.md` from the template. Say that the minimum CTC is used only for filtering and never written into messages.

## Step 4 — Application data
Seed `DATA_DIR/application-data.md` from the template with everything already known (resume contact info, CTC, notice, locations). Show the remaining blanks once (pincode, how-did-you-hear default, shifts, bond) and let the user fill or skip. Never collect Aadhaar/PAN/passport/bank details or DOB.

## Step 4.5 — Email account check
The email on the resume is the one recruiters will reply to. If an email connector (Gmail/Outlook) is connected, check which address it is (search the sent folder and read the sender). If it differs from the resume email, tell the user: cold-email drafts and alert reading would use the wrong inbox; reconnect the connector with the resume address (Claude can hold one Gmail account at a time). Never send from an address that differs from the resume without the user's say-so.

## Step 5 — LinkedIn contacts (optional, recommended)
Explain in one line why: referrals are one of the strongest channels in India, and `referral-scan` uses this list. Export steps:
1. linkedin.com → Settings & Privacy → Data privacy → Get a copy of your data
2. Choose "Connections" only → Request archive
3. Download from the email link (usually minutes), unzip, find `Connections.csv`
4. Upload it here
Save as `DATA_DIR/linkedin-contacts.csv`. LinkedIn's export starts with a few note lines before the header row (`First Name,Last Name,URL,Email Address,Company,Position,Connected On`); keep the file as is, readers skip to the header. Report how many contacts and companies were imported. Skip is fine.

## Step 6 — Work-history interview
Goal: raw material richer than the resume, so tailoring never has to invent anything. Go role by role, most recent first, plus the 2–3 strongest projects (important for freshers and early-career candidates). For each:
1. "What did <company> do, and what was your job really about?"
2. "Biggest wins? Numbers if you have them: users, latency, accuracy, ₹ saved, time saved, team size."
3. "What was hard, what did you decide, and why did you move on?"
Probe vague answers once ("roughly how many?"); don't interrogate. Capture the user's own phrasing in "Notable quotes". Save `DATA_DIR/work-history.md` using `shared/templates/work-history.md`, with a **Metrics bank** table. Every metric must be something the user said.
If the user wants to stop midway, save what exists and note which roles are left; `setup interview` resumes.

## Step 7 — Tracker and summary
Create `tracker.csv` by running `python3 <plugin root>/skills/tracker/scripts/tracker.py init DATA_DIR/tracker.csv`.
Finish with:
- **Set up**: resume (parse check result), target roles + cities, CTC/notice captured, company filter, contacts imported (or skipped), interview (roles covered).
- **Next**: `/job-hunt-india:job-alerts` to get phone alerts every few hours; `/job-hunt-india:find-jobs` → pick jobs → `/job-hunt-india:apply <job #>`; `/job-hunt-india:referral-scan` if contacts were imported; `/job-hunt-india:tracker` any time.
- One tip: set up saved-search email alerts on LinkedIn, Naukri, Instahyre and Hirist. If an email connector (Gmail/Outlook) is connected, find-jobs reads them, and alert emails are the most reliable source of fresh jobs.

# Job Hunt India — Core Plugin Rules

When the user works on job searching, resume tailoring, ATS auditing, cover letters, referral scanning, application form filling, or pipeline tracking with **Job Hunt India**:

1. **Ground truth & non-fabrication:** Never invent employers, titles, dates, degrees, certifications, tools, metrics, job postings, URLs, posting dates, recruiter names, or email addresses. Every job link must come directly from a tool result.
2. **Explicit approval gates:** Never submit an application, send an email/LinkedIn DM/referral ask, or accept legal terms without an explicit user "yes" for that specific item.
3. **No credential or anti-bot bypassing:** Never log in, create accounts, enter passwords/OTPs, solve CAPTCHAs, or automate LinkedIn/Naukri submissions. Pause for the user to sign in or submit manually.
4. **Local `DATA_DIR` isolation:** Keep candidate data (`profile.md`, `preferences.md`, `work-history.md`, `application-data.md`, `tracker.csv`, `output/`) inside `job-hunt/` in the workspace or `~/job-hunt/`. Never store Aadhaar, PAN, passport, bank details, or DOB.
5. **Indian hiring defaults:** Quote CTC in LPA (tracking total and fixed separately), respect `experience_display` and `remote_roles` from `profile.md`, use A4 single-column resume formatting (`build_resume.py` + `ats_check.py`), and capture Job IDs / Requisition IDs for referrals.
6. **Antigravity tool routing:** Use `browser` subagent for live portal scanning/filling (staging uploads in `<Artifact Directory Path>/browser_sandbox/uploads/`), `schedule` (`IsDaemon: true`) for recurring job alerts, `source-scout` / `research` subagents for parallel job searches, and `python` (`skills/*/scripts/*.py`) for deterministic DOCX/PDF building, ATS checks, and CSV tracking.

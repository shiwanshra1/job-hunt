# Changelog

## 0.2.0 — 2026-12-07
Lessons from the first real run (one candidate, one afternoon, 5 jobs, 1 submitted).

### Added
- **job-alerts skill**: sets up a scheduled task (5 runs a day) that reads job-alert emails for true posting times, searches every source, verifies each job is new and still open, pushes matches to the phone and leaves cold-email drafts (never sends) in Gmail. Self-contained prompt template in `skills/job-alerts/references/alert-prompt.md`.
- **ATS check: reading order across parsers.** Designer PDFs can parse with every bullet detached from its job (the ATS sees jobs with zero bullets). The first real resume failed this way while passing every other check.
- **Experience display rule** (`experience_display`, `remote_roles` in profile): present a range such as "1-2 years" everywhere outward-facing when early roles were remote/part-time alongside college; resume shows "Remote" for those roles; dates and titles never change.
- **Expected CTC policy**: market rate per job (inside the posted range, never below the private minimum) or a fixed number; fixed vs total compensation stored separately because forms ask both.
- **Email account check** in setup: the connected Gmail must match the resume email.
- Sources: Unstop jobs always; freelance/contract boards and dated LinkedIn/X/Instagram hiring posts when the profile allows.
- Cold email section in cover-letter: verified addresses only, draft-only.

### Changed
- find-jobs: snippet ages are never enough (3 of 5 "posted today" snippets were closed jobs); aggregator links must be followed to the employer.
- apply: re-check each posting is live before tailoring (2 of 5 closed within hours); one portal tab at a time; type full location when autocomplete won't load; verify the attached file name and ignore hidden DOM errors before submit; Wellfound is copilot-only.
- tailor-resume: fit loop (9.5 → 9 pt, then cut duplicated content), headings renamed when their content changes.

### Fixed
- Skill descriptions must not contain angle brackets (plugin validation rejects them as XML tags).
- Removed a personal example from the application-data template.

## 0.1.0
First release: setup, find-jobs, tailor-resume, cover-letter, apply, referral-scan, tracker, source-scout agent.

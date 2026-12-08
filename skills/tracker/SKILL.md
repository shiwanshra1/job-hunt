---
name: tracker
description: "Manages your CSV application pipeline: logs status transitions, lists follow-ups due and applications silent for 21+ days, drafts concise follow-up messages, and calculates response and interview conversion rates by source and referral status."
argument-hint: "'due', 'stats', 'list', or a status update like 'Razorpay interview'"
---

# Pipeline Tracker

Load first: `shared/references/ground-rules.md`, `shared/references/data-directory.md`.
Script: `skills/tracker/scripts/tracker.py` (`python <skill dir>/scripts/tracker.py --help`).
Data file: `DATA_DIR/tracker.csv` (initialize with `init` if absent).

Valid statuses: `found` → `tailored` → `referral_requested` → `referred` → `applied` → `screening` → `interview` → `assignment` → `offer` → `accepted`, plus terminal states `rejected`, `withdrawn`, `ghosted`.

## Route by Request
- **Status update** (e.g., `"got screening call at Groww"`, `"Swiggy rejected"`, `"applied to job 4"`): run `list` to match the row (ask if ambiguous), then `update --status <s> --note "<detail>"`. Set sensible follow-up windows (`applied` → 7 days, `referral_requested` → 4 days, `interview` → 3 days). If the role isn't tracked yet, `add` it first.
  - On `interview` / `assignment`: offer targeted prep questions from the JD and `work-history.md`.
  - On `offer`: offer a comparison against `preferences.md` (fixed vs variable, notice buyout, relocation) without giving financial advice.
  - On `rejected`: log matter-of-factly and note any key gap from `match-report.md` for future tailoring.
- **`due` / `"what should I follow up on"`** (default when invoked without arguments): run `due`. Draft a ≤ 60-word follow-up (one fresh proof/value detail, polite nudge) for each due item so the user can send it manually. Once confirmed sent, run `update --note "followed up" --followup-days 7`. For rows silent 21+ days, offer one final nudge or `--status ghosted`.
- **`list` / `"pipeline"`:** run `list --active` and summarize grouped by status.
- **`stats` / `"weekly report"`:** run `stats` and `due`. Summarize weekly volume, response/interview percentages, source conversion (referrals vs cold applies), and one actionable next step.
- **`daily` / `"daily sheet"` / `"excel"`:** run `python <skill dir>/scripts/daily_sheet.py DATA_DIR --date <YYYY-MM-DD> --export-json DATA_DIR/daily/sheet.json` to generate a day-wise Excel workbook (`DATA_DIR/daily/Job_Hunt_Daily.xlsx`) with clickable links to each job's tailored PDF resume, pre-filled screening Q&As, and outreach drafts, plus a daily digest (`DATA_DIR/daily/digest-YYYY-MM-DD.md`) ready for Gmail draft creation or Google Sheets (`gsheets`) sync.

## Rules
- Never infer rejections or mark `ghosted` without user confirmation.
- Never send follow-ups autonomously.
- If the user wants recurring follow-up nudges, offer to set up a weekday morning schedule (e.g. `30 9 * * 1-5`) using the active assistant's scheduling tool (`schedule` in Antigravity or scheduled tasks in Claude).

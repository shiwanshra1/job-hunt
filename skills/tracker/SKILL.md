---
name: tracker
description: "This skill should be used when the user asks \"where are my applications\", \"show my pipeline\", \"what should I follow up on\", \"any follow-ups due\", \"I got an interview at X\", \"X rejected me\", \"mark job 3 as applied\", \"how is my job search going\", \"weekly job hunt report\", or runs /tracker. It keeps the application pipeline in a CSV, records status changes, lists due follow-ups and silent applications, drafts follow-up messages, and reports response rates by source."
argument-hint: "'due', 'stats', 'list', or a status update like 'Razorpay interview'"
---

# Tracker

Read first: `shared/references/ground-rules.md`, `data-directory.md` (plugin root = two folders above this skill's base directory). Script: `scripts/tracker.py` in this skill's folder (run `python3 <base>/scripts/tracker.py --help` for usage). File: `DATA_DIR/tracker.csv` (create with `init` if missing).

Statuses: found → tailored → referral_requested → referred → applied → screening → interview → assignment → offer → accepted, plus rejected, withdrawn, ghosted.

## Route by what the user said
- **Status news** ("got a call from Groww", "Swiggy rejected me", "applied to job 4 myself"): find the row (`list` and match company/role; ask if two rows match), then `update --status <s> --note "<detail>"`. Set a follow-up where it helps: applied → 7 days; referral_requested → 4 days; interview done → 3 days (thank-you/next-steps nudge). New job not in the tracker → `add` it first.
  - On **interview/assignment**: offer next help in one line: prep questions from the JD and the user's work-history stories, or a company brief.
  - On **offer**: offer to compare against expected CTC/preferences; remind them that numbers are theirs to negotiate (no financial advice).
  - On **rejected**: record it, no pep talk; if the job folder has a match report, note the main gap for future tailoring.
- **"due" / "what should I follow up on"** (also the default with no arguments): run `due`. For each due row, draft the follow-up (cover-letter skill's follow-up format, ≤ 60 words, one new piece of value) and show them all; the user sends them. After they confirm sending, `update --note "followed up" --followup-days 7`. For rows silent 21+ days, suggest one final nudge or `--status ghosted`.
- **"list" / "pipeline"**: `list --active`, grouped by status in the reply.
- **"stats" / "how is it going" / weekly report**: run `stats` and `due`; give 3–4 lines: applications this week, response/interview rate, which sources and whether referrals are converting, one concrete adjustment (e.g. "Referrals: 2 of 3 got responses; cold applies: 0 of 11 — ask for referrals before applying").

## Rules
- Only the user's statements change statuses; never infer a rejection from silence (use ghosted only when the user agrees).
- Never send follow-ups yourself.
- If the user wants reminders, offer to set up a scheduled task (e.g. weekdays 9:30 AM IST) that runs this skill's `due` flow, using the session's scheduling tools if present.

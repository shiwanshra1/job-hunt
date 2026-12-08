---
name: job-alerts
description: "Configures a recurring scheduled check every ~3 hours that scans job-alert emails and Indian/remote job sources, verifies each opening is fresh and live, notifies you with top matches, and prepares verified cold-email drafts without ever sending or auto-applying."
argument-hint: "'setup', 'change', 'pause', or 'stop'"
---

# Job Alerts (Scheduled)

Load first: `shared/references/ground-rules.md`, `shared/references/data-directory.md`, `shared/references/india-context.md`. Prompt template: `skills/job-alerts/references/alert-prompt.md`.

## Capabilities & Boundaries (Explain Clearly Upfront)
- **Does:** runs on a recurring schedule (e.g., every 3 hours during waking hours IST), reads job-alert emails for true send timestamps, verifies postings are live and fresh, surfaces top matches via notification/report, builds tailored 1-page ATS resumes + screening Q&As into a day-wise Excel sheet (`DATA_DIR/daily/Job_Hunt_Daily.xlsx`, and Google Sheets/Drive when connected), and creates **draft-only** cold emails + a daily digest draft in connected Gmail.
- **Does not:** auto-apply on LinkedIn or Naukri, send emails or WhatsApp messages automatically, or beat job boards' own instant mobile alerts. Recommend turning on native app/email alerts on LinkedIn, Naukri, and Unstop using the resume email so they feed this check.

## Step 1 — Gather Candidate Inputs
Resolve `DATA_DIR` and read `profile.md`, `preferences.md`, `application-data.md`, and the master resume: target role families, `experience_display`, locations/remote/freelance flags, company filter, private minimum CTC (used for filtering only — never placed in drafts), availability, 3–5 verified proof points with numbers, confirmed skills, LinkedIn/GitHub URLs, and resume email.

## Step 2 — Email Connector Check
If an email connector/plugin (Gmail/Outlook) is connected, verify the active sender matches the resume email (warn and ask the user to switch accounts if mismatched). If none is connected, note that scheduled web-search alerts still run, minus inbox alert-reading and Gmail drafts.

## Step 3 — Register the Recurring Schedule
Fill `skills/job-alerts/references/alert-prompt.md` with all candidate details so each scheduled run is completely self-contained (fresh background runs do not assume chat memory):
- **In Antigravity:** create a recurring background cron job using the `schedule` tool (`CronExpression: "35 8,11,14,17,20 * * *"`, `IsDaemon: true`, `Prompt: <filled alert-prompt>`). Note that `manage_task` can inspect or cancel active schedules.
- **In Claude:** create a recurring scheduled task with the session's scheduling tool (5 runs/day in the user's time zone, e.g. `08:35, 11:35, 14:35, 17:35, 20:35`, notifications enabled, auto-email off), named `"Job alerts every 3 hours"`.

## Step 4 — Confirm Configuration
Report in 3–4 lines: active schedule times, notification threshold (silent when zero roles qualify), guarantee that drafts are never sent automatically, and reminder to enable native board email alerts on the resume address.

## Managing Existing Alerts
- **`change`:** update the scheduled task prompt cleanly for updated roles, CTC, experience display, or sources.
- **`pause` / `stop`:** cancel or disable the schedule (`manage_task` `kill` in Antigravity, or delete/disable in Claude) only when requested by the user.

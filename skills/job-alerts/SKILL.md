---
name: job-alerts
description: "This skill should be used when the user asks to \"send me job alerts\", \"notify me when new jobs are posted\", \"check for jobs every few hours\", \"alert me on my phone\", \"automate my job search\", \"be the first to apply\", \"draft cold emails for new jobs\", or wants to change or stop their recurring job alerts. It sets up a scheduled task that searches all job sources and alert emails several times a day, verifies each posting is new and open, pushes the best matches to the user's phone, and leaves cold-email drafts in their Gmail."
argument-hint: "'setup', 'change', 'pause' or 'stop'"
---

# Job Alerts (recurring)

Read first: `shared/references/ground-rules.md`, `data-directory.md`, `india-context.md` (plugin root = two folders above this skill's base directory). Prompt template: this skill's `references/alert-prompt.md`.

## What it can and can't do (say this plainly when setting up)
- **Can:** search every few hours, read job-alert emails (true posting times), open each page to confirm it's new and still open, push a phone notification with apply links, and leave cold-email **drafts** in Gmail when a real recruiter/careers address is printed somewhere.
- **Can't:** apply on LinkedIn/Naukri (their terms forbid automation), send emails or WhatsApp messages (WhatsApp needs a paid Business setup; the Claude app push notification is the channel), post into a Claude Project chat, or beat the job sites' own instant alerts. Tell the user to turn on LinkedIn/Naukri/Unstop app alerts too, on the resume email address: they're faster, and their emails feed this task.

## Step 1 — Inputs
Resolve `DATA_DIR`; read `profile.md`, `preferences.md`, `application-data.md`, the master resume. Need: target role families, `experience_display`, locations/remote/freelance, company-type filter, minimum CTC, availability, 3-5 proof points with numbers (from resume/work-history, verbatim facts only), confirmed skills, LinkedIn/GitHub, resume email. Anything sensitive or private (current CTC, minimum CTC) stays out of emails.

## Step 2 — Email connector check
If an email connector is connected, check the connected address (sent folder sender). It must match the resume email, or drafts go out from the wrong address: ask the user to reconnect with the resume address before continuing (they must do the sign-in themselves). If none is connected, suggest connecting Gmail (search the connector registry and show it); the task still works without it, minus alert-email reading and drafts.

## Step 3 — Create the scheduled task
Fill `references/alert-prompt.md` with the inputs: the run starts in a fresh session with no access to `DATA_DIR`, so the prompt must be fully self-contained. Create it with the session's scheduling tool: default 5 runs a day in the user's time zone (e.g. 08:35, 11:35, 14:35, 17:35, 20:35), push notifications on, email off. Name it "Job alerts every 3 hours". Never use session-local cron tools.
Connectors are attached when the task is created: if the user connects or swaps an email account later, create a new task with the same prompt and delete the old one (it loses no history if it never ran).

## Step 4 — Confirm
Tell the user in 3-4 lines: schedule and next run time, what triggers a notification (nothing when nothing fits), that drafts are never sent, the approval setting the task got, and to set up the job sites' own email alerts on the resume address.

## Changes
- `change`: update the task's prompt in place (keep history) for new roles, experience wording, CTC, sources.
- `pause` / `stop`: disable or delete only when the user asks.

# Job Hunt India

An end-to-end job-search plugin for Claude, built for the Indian market: fresh roles from Indian boards, startup boards, company career portals and remote-global boards; an ATS-safe resume tailored per job; cover letters, recruiter and **referral** messages; help filling application forms; and a pipeline tracker with follow-ups.

It never invents experience, never logs in for you, never automates LinkedIn or Naukri, and never submits or sends anything without your explicit OK.

## Install
- **Claude desktop app**: open the `.plugin` file and press install, or Plugins → + → Upload plugin.
- **Claude Code** (after pushing this folder to a GitHub repo):
  ```
  /plugin marketplace add shiwanshra1/job-hunt-india
  /plugin install job-hunt-india@job-hunt-india
  ```
Then run `/job-hunt-india:setup`.

## Skills
| Skill | Command | What it does |
|---|---|---|
| Setup | `/job-hunt-india:setup` | Resume (with ATS parse check), target roles, cities, remote, company-type filter, CTC (LPA), notice period/LWD, LinkedIn contacts, work-history interview |
| Find jobs | `/job-hunt-india:find-jobs [keywords]` | Searches LinkedIn, Naukri, Instahyre, foundit, Indeed, Wellfound, Cutshort, Hirist, IIMJobs, Uplers, YC, company portals (Workday, Greenhouse, Lever, Ashby, Darwinbox, Keka, Zoho Recruit, SuccessFactors), remote boards, fresher boards and job-alert emails. Verifies posting dates, filters services/staffing, scores fit, flags where you know someone |
| Tailor resume | `/job-hunt-india:tailor-resume <job>` | JD keyword mapping, honest rewrite, A4 DOCX + PDF, ATS check, match score before → after, gap report |
| Cover letter & outreach | `/job-hunt-india:cover-letter <job>` | One-page letter + LinkedIn note, DM, recruiter email, referral request, follow-up |
| Apply | `/job-hunt-india:apply 1 3 5` | Builds the full apply pack per job, fills company career-portal forms after you approve one plan, asks before submit. LinkedIn Easy Apply / Naukri: a copilot answer sheet; you click |
| Referral scan | `/job-hunt-india:referral-scan` | Finds openings at your LinkedIn connections' companies and drafts referral asks with job IDs |
| Job alerts | `/job-hunt-india:job-alerts` | Scheduled check every ~3 hours: reads job-alert emails, searches every board incl. Unstop, freelance and hiring posts, verifies each job is new and open, pushes matches to your phone, leaves cold-email drafts in Gmail |
| Tracker | `/job-hunt-india:tracker` | Pipeline in `tracker.csv`, follow-ups due, silent applications, response rates by source and referral vs cold |

Plain requests work too: "find me GenAI roles in Bengaluru", "apply to 2 and 4", "what should I follow up on?".

## Typical flow
1. `setup` once.
2. `find-jobs` → pick numbers.
3. Contact at the company? `referral-scan` / ask for the referral first.
4. `apply <numbers>` → review the plan → approve → confirm submit.
5. `tracker` every couple of days.
6. `job-alerts` once, so new matches reach your phone.

## Data
Everything lives in a `job-hunt/` folder in your working folder (or `~/job-hunt/`): resume, profile, preferences, application answers, contacts, `tracker.csv`, and one folder per job under `output/` with the posting, tailored resume, match report, cover letter and outreach. In the Claude desktop app, work in a folder so this is kept between sessions.

## Works best with
- **Claude in Chrome** or the desktop app's **built-in browser** (for filling career-portal forms).
- An **email connector** (Gmail/Outlook) + saved-search alerts on LinkedIn, Naukri, Instahyre, Hirist: alert emails are the most reliable source of fresh jobs.
- An **Indeed** connector, if available.
- **Gmail connected with the same address as your resume**, so cold-email drafts come from the right inbox.
- Python 3 + LibreOffice for DOCX/PDF builds (python-docx/pypdf install themselves).

## Honest limits
- Search engines index with a delay, and LinkedIn/Naukri/Hirist block page fetching, so without alert emails expect fewer verified-fresh jobs from them. Paste any link and it's processed the same way.
- Portals that need sign-in, OTP or account creation (Workday, SuccessFactors, Darwinbox, Oracle) wait for you to sign in.
- Portal layouts change; the plugin scans each form before filling and stops to ask when something looks off.

## What changed in 0.2.0
See [CHANGELOG.md](CHANGELOG.md). Highlights: phone job alerts with Gmail drafts, a reading-order ATS check that catches resumes whose bullets get detached from their jobs, stricter "is this job really open" checks, experience shown as a range, and market-rate expected CTC.

## Credits
MIT licensed. Adapted from [job-hunt-copilot](https://github.com/chavan-omkar/job-hunt-copilot) by Omkar Chavan (MIT) and [proficiently-claude-skills](https://github.com/proficientlyjobs/proficiently-claude-skills) by Proficiently (MIT).

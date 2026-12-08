# Job Hunt India

**An open-source AI job-hunting copilot for the Indian market — built to run natively in both Antigravity and Claude.**

It discovers fresh roles across Indian job boards and company career portals, checks how ATS parsers read your resume and rebuilds it cleanly, tailors one-page A4 resumes per job without inventing experience, drafts cover letters, recruiter outreach, and referral messages, assists with career-portal application forms for your explicit approval, and schedules recurring fresh-job checks.

It never fabricates experience, never logs in as you, never automates LinkedIn or Naukri, and never submits or sends anything without your explicit yes.

---

## 45-Second Teaser

<p align="center">
  <a href="assets/job-hunt-india-teaser.mp4">
    <img src="assets/teaser-poster.png" alt="Watch the 45-second Job Hunt India teaser" width="320" />
  </a>
</p>

> **[Watch the 45-second teaser video (`assets/job-hunt-india-teaser.mp4`)](assets/job-hunt-india-teaser.mp4)** — 1080×1920 vertical walkthrough with storytelling voiceover & backing track ([script](docs/teaser-reel-script.md)).

---

## Why this exists

Job hunting in India is a volume game played with broken tools:

- **Most designer resumes break in ATS parsers.** Canva/Figma or multi-column PDFs often extract every bullet point detached from its job title. The recruiter's ATS sees your roles with *zero* achievements.
- **"Posted today" is frequently stale.** Aggregators and search snippets show closed listings as fresh. Job Hunt India opens employer pages directly to verify they are live and genuinely new.
- **Manual tailoring takes 30–45 minutes per role**, pushing applicants to spam one generic PDF everywhere.
- **Indian hiring has its own conventions** that global tools ignore: CTC in LPA (fixed vs total), notice periods and last working days, experience bands (`1–2 years`), referrals with Job IDs, Naukri and Instahyre, Darwinbox and Keka portals.

Job Hunt India handles all of that honestly.

## What it does

| Skill | Command / Prompt | What happens |
|---|---|---|
| **Start (Mode Picker)** | `/job-hunt-india:start` | Choose modularly: optimize your resume for a single pasted LinkedIn/job URL (`tailor-resume`), run the full automated search + daily sheet, schedule alerts, or apply with guidance. |
| **Setup** | `/job-hunt-india:setup` | Audits your resume with `ats_check.py` (and rebuilds cleanly if reading order fails). Captures target roles, cities, remote preferences, company filters, CTC in LPA, notice period, and a work-history interview. |
| **Find jobs** | `/job-hunt-india:find-jobs` | Searches LinkedIn, Naukri, Instahyre, foundit, Wellfound, Cutshort, Hirist, IIMJobs, Unstop, company ATS portals (Workday, Greenhouse, Lever, Ashby, Darwinbox, Keka, Zoho Recruit), and remote boards. Verifies live postings, filters IT services/staffing agencies, and scores fit out of 100. |
| **Tailor resume** | `/job-hunt-india:tailor-resume` | Works standalone from a single pasted LinkedIn/job URL or JD text, or from search results. Maps JD requirements strictly to your verified history, fits one A4 page (DOCX + PDF), runs multi-parser ATS checks, and reports before → after keyword match plus honest gaps. |
| **Cover letter & outreach** | `/job-hunt-india:cover-letter` | One-page A4 cover letter (DOCX + PDF), LinkedIn note and DM, recruiter email, referral request with Job ID, cold email draft, and 7-day follow-up. |
| **Apply** | `/job-hunt-india:apply 1 3 5` | Builds a full apply pack per job, fills company career-portal forms using Antigravity's `browser` subagent or Claude's browser tools after you approve one plan, and asks before submitting. Prepares copilot sheets for LinkedIn and Naukri. |
| **Referral scan** | `/job-hunt-india:referral-scan` | Scans your LinkedIn Connections export for open roles at connections' companies and drafts referral requests with Job IDs. |
| **Job alerts** | `/job-hunt-india:job-alerts` | Schedules recurring checks every ~3 hours (`schedule` cron in Antigravity or scheduled tasks in Claude), verifies live openings, delivers top matches, and prepares draft-only cold emails. |
| **Tracker & Daily Sheet** | `/job-hunt-india:tracker` | CSV pipeline tracking (`tracker.py`) plus `daily_sheet.py` day-wise Excel workbooks (`Job_Hunt_Daily.xlsx`) & Gmail digests linking each row's tailored PDF resume and screening Q&As. |

Plain English works directly in both Antigravity and Claude: *"find me GenAI roles in Bengaluru"*, *"tailor my resume for this JD"*, *"apply to 2 and 4"*, *"what should I follow up on?"*

## How it works

```mermaid
flowchart LR
    A[Your resume] --> B[Setup<br/>ATS check + profile]
    B --> C[Find jobs<br/>boards, portals, alert emails]
    C --> D{Really open?<br/>Really new?}
    D -- no --> X[Dropped]
    D -- yes --> E[Fit score<br/>+ company filter]
    E --> F[Tailored resume<br/>+ match report]
    F --> G[Outreach<br/>letter, recruiter, referral]
    G --> H[Apply<br/>you approve, then submit]
    H --> I[Tracker<br/>follow-ups]
    C -. every 3 hours .-> J[Alerts<br/>+ email drafts]
```

## Install

### Antigravity
1. **Global plugin (all workspaces):** clone or copy this repository to `~/.gemini/config/plugins/job-hunt-india` (Windows: `%USERPROFILE%\.gemini\config\plugins\job-hunt-india`).
   ```bash
   git clone https://github.com/shiwanshra1/job-hunt ~/.gemini/config/plugins/job-hunt-india
   ```
2. **Workspace-only plugin:** place it inside `.agents/plugins/job-hunt-india/` in your project root.
3. Antigravity automatically discovers `plugin.json`, `rules/AGENTS.md`, `agents/source-scout.md`, and all 8 `skills/*/SKILL.md` modules.

### Claude Code & Claude Desktop
**Claude Code**
```bash
/plugin marketplace add shiwanshra1/job-hunt
/plugin install job-hunt-india@job-hunt-india
```

**Claude Desktop**
Download this repository as a ZIP, rename it to `job-hunt-india.plugin`, and upload/open it under Plugins.

Then start with:
```text
Set up my Job Hunt India profile (or /job-hunt-india:setup)
```

## Quick start (10 minutes)

1. **Setup:** share your resume. If the multi-parser ATS check fails, accept the clean A4 rebuild.
2. **Find:** run `find-jobs` and pick the job numbers you want.
3. **Apply:** run `apply 1 3 5`, review the fill plan, approve, and confirm each submission.
4. **Automate:** run `job-alerts` once to schedule recurring checks.
5. **Follow up:** run `tracker` every couple of days.

## Works best with

- **Antigravity built-in `browser` subagent** (or **Claude in Chrome** / desktop browser) for scanning and filling company ATS forms.
- **Antigravity `schedule` daemon** (or **Claude scheduled tasks**) for recurring 3-hour job alerts.
- **Email integration (Gmail/Outlook)** matching your resume email, for reading job-alert emails and saving cold-email drafts.
- **Python 3** (`python-docx`, `pypdf`, `reportlab`) and optionally **LibreOffice** (`soffice`) for DOCX + PDF generation.

## Testing

The repository includes an automated `pytest` suite covering resume generation, ATS reading-order failure detection, cover letters, CSV pipeline tracking, and plugin/skill validation:

```bash
pytest
```

## Honest limits

- **No LinkedIn or Naukri auto-submission:** their terms prohibit automation. You get tailored answers and files and click submit yourself.
- **Rate limits apply:** aggressive scraping triggers `429` blocks. The plugin backs off automatically.
- **Search indexing lags:** native job-alert emails give the freshest timestamps; pasted job links work anytime.
- **Login/OTP portals** (Workday, SuccessFactors, Darwinbox) pause for you to sign in directly.
- **Quality over spam:** designed for 20–30 targeted applications per day, not blind mass-applying.

## Safety rules (built in, not optional)

- Never fabricates employers, titles, dates, skills, metrics, jobs, links, or email addresses.
- Never logs in, creates accounts, enters passwords or OTPs, or solves CAPTCHAs.
- Never submits an application or sends a message without an explicit yes for that item.
- Never stores Aadhaar, PAN, passport, or bank details.
- Cold emails go only to verified addresses printed on the posting or official site, and only as drafts.

## Your data

All personal data lives in `job-hunt/` in your active working folder (or `~/job-hunt/`): master resume, profile, preferences, standard form answers, tracker CSV, and per-job output folders. Nothing personal is stored inside the plugin itself.

## What changed

See [CHANGELOG.md](CHANGELOG.md).

## License & Author

Built by [Shiwansh Rai](https://github.com/shiwanshra1). Licensed under the [MIT License](LICENSE).

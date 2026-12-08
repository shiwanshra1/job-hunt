# Job Hunt India

**An open-source AI job-hunting copilot for the Indian market, built as a Claude plugin.**

It finds fresh roles across Indian job boards and company career pages, rebuilds your resume for each job so ATS software can actually read it, writes your cover letters, recruiter and referral messages, fills application forms for you to approve, and sends new matches to your phone every few hours.

It never invents experience, never logs in as you, never automates LinkedIn or Naukri, and never submits or sends anything without your yes.

---

## Why this exists

Job hunting in India is a volume game played with bad tools:

- **Most resumes are partly invisible to ATS.** Designer PDFs (Canva, Figma, fancy fonts) often parse with every bullet point detached from its job. The recruiter's system sees your jobs with *zero* achievements. You never find out.
- **"Posted today" is often a lie.** Aggregators and search results show stale dates. In our first real run, 3 of 5 jobs labelled "posted an hour ago" were already closed.
- **Tailoring takes 30–45 minutes per job**, so people send one generic resume everywhere and wonder why nobody replies.
- **Indian hiring has its own rules** that global tools ignore: CTC in LPA, notice periods and last working days, "1–2 years" experience bands, referrals with job IDs, Naukri and Instahyre, Darwinbox and Keka portals.

Job Hunt India handles all of that, honestly.

## What it does

| Skill | Command | What happens |
|---|---|---|
| **Setup** | `/job-hunt-india:setup` | Reads your resume and checks how an ATS sees it (and rebuilds it cleanly if it's broken). Saves target roles, cities, remote preference, company types to skip, CTC, notice period, and how you want your experience shown. |
| **Find jobs** | `/job-hunt-india:find-jobs` | Searches LinkedIn, Naukri, Instahyre, foundit, Wellfound, Cutshort, Hirist, IIMJobs, Unstop, company portals (Workday, Greenhouse, Lever, Ashby, Darwinbox, Keka, Zoho Recruit) and remote boards. Opens every job page to confirm it's really open and really new. Filters IT services and staffing agencies. Scores fit out of 100. |
| **Tailor resume** | `/job-hunt-india:tailor-resume` | Maps the job description to your real experience, rewrites in the JD's wording, keeps it to one A4 page, runs a 17-point ATS check, and reports your keyword match before → after plus honest gaps. |
| **Cover letter & outreach** | `/job-hunt-india:cover-letter` | One-page letter, LinkedIn note and DM, recruiter email, referral request with job ID, follow-up message. |
| **Apply** | `/job-hunt-india:apply 1 3 5` | Builds a full apply pack per job, fills company career forms after you approve one plan, and asks before submitting. For LinkedIn and Naukri it prepares a copilot sheet and you click. |
| **Referral scan** | `/job-hunt-india:referral-scan` | Finds openings at your LinkedIn connections' companies and drafts referral asks. |
| **Job alerts** | `/job-hunt-india:job-alerts` | A scheduled check every ~3 hours: reads your job-alert emails for true posting times, searches every source, verifies each job, pushes matches to your phone and leaves cold-email drafts in Gmail. |
| **Tracker** | `/job-hunt-india:tracker` | Your pipeline in a CSV: follow-ups due, silent applications, response rates by source, referrals vs cold applies. |

Plain English works too: *"find me GenAI roles in Bengaluru"*, *"tailor my resume for this JD"*, *"apply to 2 and 4"*, *"what should I follow up on?"*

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
    C -. every 3 hours .-> J[Phone alert<br/>+ Gmail drafts]
```

## Install

**Claude Code**
```
/plugin marketplace add shiwanshra1/job-hunt
/plugin install job-hunt-india@job-hunt-india
```

**Claude desktop app**
Download this repo as a ZIP, rename it to `job-hunt-india.plugin`, and open it (or upload it under Plugins).

Then run:
```
/job-hunt-india:setup
```

## Quick start (10 minutes)

1. **Setup:** upload your resume. If the ATS check fails, accept the clean rebuild.
2. **Find:** run `find-jobs` and pick the job numbers you like.
3. **Apply:** run `apply 1 3 5`, review the plan, approve, and confirm each submit.
4. **Automate:** run `job-alerts` once, so new matches reach your phone.
5. **Follow up:** run `tracker` every couple of days.

## Works best with

- **Claude in Chrome** or the desktop app's **built-in browser**, for filling career-portal forms and reading job boards the way you see them.
- **Gmail connected with the same address as your resume**, so cold-email drafts come from the right inbox and job-alert emails can be read.
- **Saved job alerts** on LinkedIn, Naukri and Unstop, sent to that email. They're the most reliable source of fresh jobs.
- Python 3 and LibreOffice for building the DOCX and PDF files (python-docx and pypdf install themselves).

## Honest limits

- **It won't apply on LinkedIn or Naukri for you.** Their terms ban automation, and flagged accounts lose visibility with recruiters. You get everything prepared and click once.
- **Job boards rate-limit.** Search too fast and LinkedIn returns "too many requests". The plugin backs off rather than risk your network.
- **Search engines lag.** Without alert emails, expect fewer verified-fresh jobs. Paste any job link and it's processed the same way.
- **Portals that need sign-in or OTP** (Workday, SuccessFactors, Darwinbox) wait for you to sign in.
- **Mass applying hurts.** The plugin is built for 20–30 well-targeted applications a day, not 150 copy-paste ones.

## Safety rules (built in, not optional)

- Never fabricates employers, titles, dates, skills, metrics, jobs, links or email addresses.
- Never logs in, creates accounts, enters passwords or OTPs, or solves CAPTCHAs.
- Never submits an application or sends a message without an explicit yes for that item.
- Never stores Aadhaar, PAN, passport or bank details.
- Cold emails go only to addresses printed on the posting or the company's own site, and only as drafts.

## Your data

Everything stays in a `job-hunt/` folder in your working folder: resume, profile, preferences, standard form answers, tracker, and one folder per job with the posting, tailored resume, match report and messages. Nothing about you is stored in the plugin itself.

## Roadmap

- [ ] Connector version, usable from any Claude chat without installing a plugin
- [ ] Teaser video and demo walkthrough (script: [docs/teaser-reel-script.md](docs/teaser-reel-script.md))
- [ ] Naukri and Unstop profile optimiser
- [ ] Interview prep from the job description and your work-history stories
- [ ] Offer comparison (fixed vs variable, notice buyout, relocation)

## Contributing

Issues and pull requests are welcome, especially:
- ATS portal patterns that have changed (Darwinbox, Keka, SuccessFactors, Zoho Recruit)
- New Indian job sources
- Better fit-scoring for non-engineering roles

## What changed

See [CHANGELOG.md](CHANGELOG.md).

## Credits

Built by [Shiwansh Rai](https://github.com/shiwanshra1) with Claude. MIT licensed.
Adapted from [job-hunt-copilot](https://github.com/chavan-omkar/job-hunt-copilot) by Omkar Chavan (MIT) and [proficiently-claude-skills](https://github.com/proficientlyjobs/proficiently-claude-skills) by Proficiently (MIT).

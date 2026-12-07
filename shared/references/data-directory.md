# Data Directory

All of the candidate's data lives in one folder called `job-hunt/`. Resolve it the same way in every skill:

1. `job-hunt/` inside the current working folder → use it.
2. `~/job-hunt/` → use it.
3. Neither exists:
   - **setup**: fresh install. Create `job-hunt/` in the working folder (or `~/job-hunt/` if the working folder looks temporary).
   - **every other skill**: say "Run setup first: `/job-hunt-india:setup`" and stop. Exception: if the user pasted a resume or JD and only wants one quick task (e.g. "tailor this for this job"), do it in a temporary `job-hunt/` and suggest setup at the end.

If the working folder looks like a throwaway session path (e.g. `/sessions/...`, `/tmp/...`) and the user is in the Cowork desktop app, tell them once: "Pick a folder (Work in a folder) so your job-hunt data is kept between sessions." Then continue.

`DATA_DIR` in all skill instructions means the resolved folder.

```
DATA_DIR/
  resume/                  master resume (PDF/DOCX/MD). Never edit it in place.
  profile.md               search profile: titles, experience band, skills, locations, company filter
  preferences.md           CTC, notice period, must-haves, dealbreakers, nice-to-haves
  work-history.md          deep work history from the setup interview (STAR stories, metrics bank)
  application-data.md      standard form answers (contact, CTC, notice, relocation, custom answers)
  linkedin-contacts.csv    LinkedIn Connections export (optional)
  company-careers.json     cache of company careers URLs (referral-scan)
  tracker.csv              application pipeline (tracker skill owns this file)
  jobs-YYYY-MM-DD.md       results from each find-jobs run (JD text included)
  cooldown.md              sites blocked this session and until when
  instahyre-max-id.txt / hirist-max-id.txt   stale-ID tracking
  output/<Company>_<Role>/ one folder per job:
      posting.md, <Name>_<Company>_<Role>.docx/.pdf, match-report.md,
      cover-letter.docx/.pdf, outreach.md, applied.md
```

Naming: company and role slugs use letters, digits and `_` only (e.g. `Razorpay_AI_Engineer`).

# Data Directory (`DATA_DIR`)

All candidate files live inside a single `job-hunt/` directory outside the plugin itself. Resolve `DATA_DIR` consistently across every skill:

1. If `job-hunt/` exists inside the active workspace or working directory, use it.
2. Otherwise, if `~/job-hunt/` exists, use it.
3. If neither exists:
   - **`setup`:** Create `job-hunt/` in the active workspace (or `~/job-hunt/` if running in a temporary folder).
   - **All other skills:** Prompt the user to run setup first (`setup` skill or `/job-hunt-india:setup`) and stop — unless the user pasted a resume or JD for a single quick task, in which case use a temporary `job-hunt/` folder and recommend running setup afterward.

## Layout

```text
DATA_DIR/
  resume/                   Master resume (PDF/DOCX/MD). Keep immutable.
  profile.md                Target roles, experience band, skills, cities, company filter
  preferences.md            CTC, notice period, must-haves, dealbreakers, nice-to-haves
  work-history.md           Interview notes, STAR stories, and verified metrics bank
  application-data.md       Reusable portal form answers and cached custom answers
  linkedin-contacts.csv     Optional LinkedIn Connections export
  company-careers.json      7-day cache of company careers/ATS URLs
  tracker.csv               Application pipeline managed by skills/tracker/scripts/tracker.py
  jobs-YYYY-MM-DD.md        Shortlisted search runs with full JD snapshots
  cooldown.md               Rate-limited sites and cooldown expiry timestamps
  instahyre-max-id.txt      Latest seen Instahyre ID for stale-listing filtering
  hirist-max-id.txt         Latest seen Hirist ID for stale-listing filtering
  output/<Company>_<Role>/  Per-job apply pack:
      posting.md, <First>_<Last>_<Company>_<Role>.docx/.pdf,
      match-report.md, cover-letter.docx/.pdf, outreach.md, applied.md
```

Use alphanumeric characters and underscores only in `<Company>_<Role>` directory names (e.g. `Razorpay_Applied_AI_Engineer`).

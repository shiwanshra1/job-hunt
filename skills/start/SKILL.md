---
name: start
description: "Interactive modular entry point for Job Hunt India: choose between single-JD resume optimization (paste any LinkedIn or job link), full automated job search & daily sheet generation, recurring alerts, guided applying, or outreach."
argument-hint: "optional mode ('tailor <url>', 'search', 'daily', 'apply', 'alerts')"
---

# Job Hunt India — Choose Your Mode

Present these modular options upfront whenever the user wants to pick a single workflow instead of running the full pipeline:

1. **Single-JD Resume Optimize (`tailor-resume`):** Paste any LinkedIn, Naukri, or company career-page URL (or raw JD text). Runs standalone: extracts keywords, tailors your 1-page A4 resume without fabrication, passes the 10-point `ats_check.py` audit, and outputs DOCX + PDF + gap report — without running job search, tracker, or auto-apply.
2. **Full Automated Search & Daily Sheet (`find-jobs` + `daily_sheet.py`):** Searches Indian & global remote boards (configurable up to 40–100 roles/day across AI, Product, Automation, and portfolio tracks), scores fit, builds tailored resumes, exports a day-wise Excel workbook (`DATA_DIR/daily/Job_Hunt_Daily.xlsx`, plus Google Sheets/Drive when connected), and prepares a daily Gmail digest draft.
3. **Recurring Job Alerts (`job-alerts`):** Schedules automatic 3-hour scans of Gmail alerts + job boards and saves draft-only cold emails for verified contacts.
4. **Guided Apply (`apply`):** Opens company ATS forms for your approval or prepares copy-ready LinkedIn/Naukri copilot sheets.
5. **Outreach, Referrals & Pipeline (`cover-letter`, `referral-scan`, `tracker`):** Drafts cover letters, referral asks with Job IDs, and tracks 7-day follow-ups.

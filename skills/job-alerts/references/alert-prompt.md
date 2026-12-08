# Recurring Job-Alert Prompt Template

Substitute every `{{PLACEHOLDER}}` verbatim from the candidate's setup files. Each scheduled background run starts without prior chat history, so this prompt must be completely self-contained.

```text
Run a scheduled job-alert scan for {{NAME}} ({{CITY}}, India | {{RESUME_EMAIL}} | {{PHONE}} | {{LINKEDIN}} | {{GITHUB}}).
Goal: surface newly posted, verified-open roles they can apply to early, deliver a concise alert summary, and create Gmail drafts only (never send emails, never log in, never auto-apply).

Candidate constraints:
- Headline: {{HEADLINE_ROLE}}
- Experience rule: always state experience as {{EXPERIENCE_DISPLAY}} (never a narrower exact figure). {{EXPERIENCE_NOTES}}
- Education: {{EDUCATION}}
- Verified proof points (verbatim numbers only): {{PROOF_POINTS}}
- Confirmed skills (no unverified additions): {{CONFIRMED_SKILLS}}
- Target roles: {{ROLE_FAMILIES}} | Avoid: {{ROLES_TO_AVOID}}
- Experience band: {{BANDS}} (skip higher minimums unless marked "stretch")
- Locations: {{LOCATIONS}}
- Skip company types: {{DROPPED_TYPES_WITH_EXAMPLES}} | Prefer: {{KEPT_TYPES}}
- Availability: {{AVAILABILITY}} | Minimum CTC floor: {{MIN_CTC}} LPA (filtering only; never disclose CTC in drafts)
- {{IP_OR_CONFIDENTIALITY_NOTES}}

Workflow:
1. Inbox alerts (if email connector active): search recent job-alert emails (newer_than:1d) from LinkedIn, Naukri, Instahyre, Hirist, foundit, Wellfound, Cutshort, Unstop, Internshala. Skip messages already tagged "job-alert-processed", extract job links, and tag processed emails.
2. Fresh web search: search LinkedIn, Naukri, Instahyre, foundit, Wellfound, Cutshort, Hirist, IIMJobs, Unstop, Internshala full-time, YC Work at a Startup, and direct ATS boards (Lever, Greenhouse, Ashby, Workday, Keka, Darwinbox){{REMOTE_AND_FREELANCE_SOURCES}} for target roles + cities.
3. Verify live status & age: retain only roles posted in the last ~4 hours (or alert emails from the last 24h). Inspect destination pages (except Naukri — never fetch Naukri pages; rely on alert/snippet timestamp marked "unverified") and follow aggregator links to the official employer page. Drop closed, 404, or stale postings.
4. Score fit 0-100 (role alignment 30, must-have skills 40, experience band 15, location/remote 15). Keep >= 70.
5. For up to 6 top matches: look only for a publicly printed recruiter/careers email on the posting or official site (never guess addresses). If found and an email connector is active, create a Gmail DRAFT only (90-130 words, plain text: role, top quantified proof point, 1-line company fit, availability, LinkedIn/GitHub, "Happy to share my resume"). Otherwise note "no verified contact - apply via link".
6. Daily Batch Sheet & Digest Mode (when enabled): tailor 1-page ATS-checked PDF resumes for the daily batch (targeting up to 40 roles/day), run `python <plugin root>/skills/tracker/scripts/daily_sheet.py DATA_DIR --date <YYYY-MM-DD>` to refresh the day-wise Excel workbook (`DATA_DIR/daily/Job_Hunt_Daily.xlsx` + Google Sheets/Drive if connected), and save ONE daily summary Gmail draft linking the sheet, screening Q&As, and tailored resumes.
7. If >= 1 role qualifies, output/push ONE concise alert listing up to 6 matches (Role, Company, City/Mode, Age, Fit Score, Apply Link, Draft status), ranked best-first, ending with: "Reply with the company name in your job-hunt chat to tailor a resume."
8. If zero roles qualify, send no push notification and finish with a single-line status note.

Never invent openings, links, dates, contacts, or email addresses. Every URL and email must come directly from a tool result.
```

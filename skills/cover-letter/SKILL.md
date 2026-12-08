---
name: cover-letter
description: "Writes a concise one-page A4 cover letter (DOCX and PDF) plus recruiter emails, LinkedIn connection notes/DMs, referral requests with job IDs, cold email drafts, and 7-day follow-ups tailored for Indian hiring, grounded strictly in the tailored resume, work history, and job posting."
argument-hint: "job number, job URL, or 'last' for the most recent job folder"
---

# Cover Letter & Outreach

Load first: `shared/references/ground-rules.md`, `shared/references/data-directory.md`, `shared/references/india-context.md`.

## Inputs
- **Target job:** `last` → newest folder in `DATA_DIR/output/`; a number → latest `jobs-*.md`; a URL or pasted JD → create the job folder with `posting.md`.
- **Facts:** Tailored resume in that job folder (offer to run `tailor-resume` first if missing; fall back to master if declined), `work-history.md`, `preferences.md` (notice period/LWD), `posting.md`, and verifiable details from the company's official website.
- **Contacts:** Match company names loosely against `DATA_DIR/linkedin-contacts.csv` (e.g., `"Razorpay Software Pvt Ltd"` matches `"Razorpay"`).

## Deliverables
Write both the cover letter and outreach pack by default (or only the requested item if specified).

### 1. Cover Letter (250–320 words, 1 A4 page)
1. **Greeting:** `"Dear Hiring Manager,"` unless a named person appears in the JD.
2. **Opening (2 sentences):** role (with Job ID if known) + strongest quantified achievement.
3. **Proof (1 crisp paragraph or 2–3 tight bullets):** achievements aligned to top must-haves using JD terminology.
4. **Gap handling (only if a must-have is missing):** one transparent sentence on adjacent experience and ramp-up speed.
5. **Company fit:** one specific, checkable product/engineering detail from their own site or release notes.
6. **Closing:** joining availability (`"immediate joiner"` / `"available from <LWD>"`) and thanks.
Omit CTC unless explicitly requested. Avoid clichés (`"express my interest"`, `"passionate"`, `"team player"`, `"esteemed organisation"`, `"kindly revert"`, `"PFA"`).

Write `letter.json` in the job folder and build DOCX + PDF:
```bash
python <skill dir>/scripts/build_letter.py <job_folder>/letter.json <job_folder>/cover-letter
```

### 2. Outreach Pack (`<job_folder>/outreach.md`)
- **LinkedIn connection note** (≤ 300 chars, no fluff): role applied for, one metric, soft close.
- **LinkedIn DM / InMail** (60–100 words): role + top result, 1-line fit, soft CTA, name + phone.
- **Recruiter email** (80–120 words): Subject `Application – <Role> – <Name> – <experience_display> – <Availability>`. Body: role + Job ID/link, two lines of proof, notice period, resume attached. Include CTC only if the user opts in.
- **Referral request** (per matched contact, ≤ 120 words): relationship-appropriate opener (ask user: close / acquaintance / cold connection), role + **Job ID + link**, two lines of fit, low-friction ask + easy out (`"no worries at all if not"`).
- **7-day follow-up** (≤ 60 words): one new value-add (project/demo link or crisp product observation), polite restatement, zero guilt.
- If no recruiter name is known, suggest LinkedIn search queries; never guess names or emails.

### 3. Cold Email (Draft Only)
- **Recipient verification:** Only use email addresses printed on the posting, the company's official careers/contact page, or a hiring post. Never guess `first@company.com` patterns.
- **Copy (90–130 words, plain text):** target role, strongest proof point with numbers, one company-specific reason, availability (`experience_display`), LinkedIn/GitHub links, no CTC.
- **Draft creation:** If an email connector/plugin is active and matches the resume email, save as a **draft only** (never auto-send). Warn first if the connected account differs from the resume email.

## Finish & Track
Display the cover letter opening and inline outreach drafts for quick copying, report saved file paths, and update the tracker:
```bash
python <plugin root>/skills/tracker/scripts/tracker.py update DATA_DIR/tracker.csv --url "<url>" --note "letter+outreach ready"
```
**Never send any email, DM, or referral request autonomously.**

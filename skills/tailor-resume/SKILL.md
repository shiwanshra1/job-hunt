---
name: tailor-resume
description: "This skill should be used when the user asks to \"tailor my resume\", \"customize my CV for this job\", \"make my resume ATS friendly\", \"check my ATS score\", \"add keywords from this JD\", \"optimize my resume for this role\", or runs /tailor-resume with a job number, job link or pasted JD. It rewrites the master resume for one job without inventing anything and produces an ATS-safe A4 DOCX + PDF and a keyword match report."
argument-hint: "job number from the last search, job URL, or pasted JD"
---

# Tailor Resume

Read first: `shared/references/ground-rules.md`, `data-directory.md`, `india-context.md` (plugin root = two folders above this skill's base directory), and this skill's `references/ats-rules.md` and `references/keyword-extraction.md`. Scripts are in this skill's `scripts/` folder.

## Inputs
1. **Job**: a number from the latest `DATA_DIR/jobs-*.md`, a URL (fetch it; for Naukri/LinkedIn ask the user to paste the JD if the fetch is blocked), or pasted JD text. Create `DATA_DIR/output/<Company>_<Role>/posting.md` with title, company, location, job ID, link, date found and the full JD.
2. **Sources of truth**: the master resume in `DATA_DIR/resume/` plus `DATA_DIR/work-history.md` (interview material: more accomplishments and metrics than the resume). Anything in either is usable. Nothing else is. Never edit the master file.

## Step 0 — Parse check (first run, and whenever the master changes)
1. Extract text in stream order (`pdftotext file.pdf -` without `-layout`) and with pypdf. ATS parsers read stream order, not visual order. For DOCX, convert to PDF first with LibreOffice.
2. Flag: sentences cut mid-phrase, empty bullets, fragments collected at the end, empty skill lines, text in headers/footers/text boxes/tables, multi-column order scrambles, keywords split at line wraps ("eventdriven", "event- driven"), private-use bullet glyphs (U+F0B7), icons for contact details.
3. Run `python3 scripts/ats_check.py <pdf> --pages <n>`. Its "reading order consistent across parsers" check catches the most damaging real-world failure: designer PDFs (Canva/Figma/Inter-font exports) whose bullets parse in a block at the end, so the ATS sees every job with zero bullets. Treat that FAIL as "rebuild the master".
4. If problems exist, show what an ATS currently sees (a few lines), and offer a clean rebuild of the master with the builder, no wording changes. If accepted, save it as `DATA_DIR/resume/<Name>_master_clean.docx/.pdf` and record it as `master_resume` in `profile.md`.

## Step 0.5 — Learn the master's style
Record in `profile.md` under `resume_style`: section names and order, headline format, bullet pattern, page count, how metrics are written. Keep all of it when tailoring. Bullets follow **action verb + what was built/led + key tech → outcome → measurable impact**. When rewording, change keyword phrasing and order; never drop or weaken a metric.

## Step 1 — Analyse the JD
Extract three buckets per `keyword-extraction.md`: **must-have**, **nice-to-have**, **context terms**. Keep the JD's exact spelling ("Node.js", "CI/CD", "LangChain", "Power BI"). Note seniority signals and the JD's own title.

## Step 2 — Map honestly
For each keyword:
- **Present**: same wording already in resume/work-history.
- **Present, different wording**: evidence exists under another name → rephrase to the JD term.
- **Adjacent**: related but not the same (JD wants GCP, candidate has AWS) → don't claim it; mention in the gap report with an honest phrasing the user can confirm.
- **Missing**: no evidence → gap report only.
If any Adjacent/Missing item is a must-have, ask the user ONCE, in one message listing all of them, whether they have that experience. Add only what they confirm, and note it in `work-history.md` so it's reusable.
When running for several jobs at once (from apply), ask one combined question for all jobs.

## Step 3 — Rewrite
Follow `ats-rules.md`:
1. **Headline + summary** (3–4 lines): mirror the JD title if truthful; total experience as stored (`1y 1m` → "1+ year"); 4–6 must-haves; one quantified result; "Immediate joiner" or "Available from <LWD>" when it's a selling point.
2. **Skills**: grouped lines (e.g. Languages · AI/ML · GenAI & LLMOps · Data · Cloud & DevOps · Tools; adapt to domain), JD must-haves first, JD spelling, no ratings/bars.
3. **Experience**: every role, company and date exactly as in the master. Most JD-relevant bullets first. 4–6 bullets for the current/most recent role, 2–4 for older ones. May pull a stronger true bullet from `work-history.md`.
4. **Projects / achievements / certifications / education**: keep all items; reorder projects by JD relevance (projects carry more weight for freshers and early-career). Keep the master's section names if they're standard.
5. **Length**: keep the master's page count (A4). Fit loop: `"compact": true` with `body_pt` 9.5 → 9 (no smaller); still over → cut content that repeats elsewhere (the same project described under a job and again under Projects is the usual culprit), then the weakest older bullets. Never cut metrics from kept bullets. Tell the user what was cut.
6. **Experience & locations**: if `experience_display` is set, the summary uses that range ("1-2 years") or no figure at all. For companies in `remote_roles`, set the job's `location` to "Remote". Keep titles and dates exactly as in the master.
7. **Headings follow content**: if a section's content changes (e.g. the regulatory line is dropped from "Technical Skills & Regulatory Compliance"), rename the heading to match.

## Step 4 — Build
Write the content as JSON per `scripts/resume_schema.md` to `DATA_DIR/output/<Company>_<Role>/content.json`, then:
```bash
python3 <this skill's base directory>/scripts/build_resume.py DATA_DIR/output/<Company>_<Role>/content.json DATA_DIR/output/<Company>_<Role>/<First>_<Last>_<Company>_<Role>
```
Produces an A4, single-column DOCX (Calibri, no tables/text boxes/headers/footers/images) and a PDF via LibreOffice. Missing python-docx → it installs itself. PDF conversion fails → use the environment's docx/pdf skills and say so.

## Step 5 — Verify and report
1. `python3 <base>/scripts/ats_check.py <pdf> --pages <master page count> --keywords "<must-haves the resume truthfully contains>"`. Fix every FAIL and rebuild before delivering.
2. Match score = (matched must-haves × 2 + matched nice-to-haves) ÷ max, before → after.
3. Write `match-report.md` (format in `keyword-extraction.md`): score, keywords added and where, gaps with honest fixes (course, small project, interview framing), recommendation: Apply / Apply with referral or cover letter addressing gaps / Low fit — skip (must-have match < 50%).
4. Deliver DOCX + PDF (send the files to the user) and show the match report summary in 4–6 lines.
5. Tracker: `python3 <plugin root>/skills/tracker/scripts/tracker.py update DATA_DIR/tracker.csv --url "<job url>" --status tailored --note "match <after>%"` (add the job first with `add` if it isn't there).
6. Remind once per role family: "Update your Naukri resume headline and Key Skills and your LinkedIn headline to match this role family — recruiters search those fields."

## Hard rules
- Never fabricate employers, titles, dates, degrees, certifications, tools or metrics.
- No hidden keywords (white text, tiny fonts, keyword dumps). Same keyword max 3–4 times.
- Never add photo, DOB, marital status, father's name, religion, declaration or signature (except for government/PSU formats the user asks for).

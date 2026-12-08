---
name: tailor-resume
description: "Rewrites a candidate's master resume for a specific job description without inventing experience, produces an ATS-safe single-column A4 DOCX and PDF, runs a multi-parser ATS verification suite, and reports keyword match improvement plus honest skill gaps."
argument-hint: "job number from latest search, job URL, or pasted job description"
---

# Tailor Resume

Load first: `shared/references/ground-rules.md`, `shared/references/data-directory.md`, `shared/references/india-context.md`, plus `skills/tailor-resume/references/ats-rules.md` and `keyword-extraction.md`. Scripts live in `skills/tailor-resume/scripts/`.

## Inputs
1. **Standalone Single-JD Mode:** When the user pastes a single LinkedIn/Naukri/ATS URL or raw JD just to optimize their resume, run Steps 1–5 standalone and stop cleanly with the tailored DOCX/PDF and match report (do not trigger `find-jobs`, `apply`, or `daily_sheet` unless requested). If LinkedIn/Naukri blocks direct fetching, read via web search / active browser session or ask the user to paste the JD text.
2. **Target posting:** Resolve a job number from the newest `DATA_DIR/jobs-*.md`, fetch a provided URL, or accept pasted JD text. Save `DATA_DIR/output/<Company>_<Role>/posting.md` with title, company, location, job ID, URL, date found, and full JD.
3. **Ground truth:** Only the master resume in `DATA_DIR/resume/` and `DATA_DIR/work-history.md` are valid sources of candidate claims. Never edit the original master resume.

## Step 0 — ATS Parse Audit (First Run or Master Change)
1. Run:
   ```bash
   python <skill dir>/scripts/ats_check.py <master_pdf> --pages <n>
   ```
   (Convert DOCX masters to PDF first via LibreOffice or `build_resume.py`.)
2. `ats_check.py` compares stream extraction (`pypdf`) against visual/layout order (`pdftotext` or `pypdf` layout mode) to catch designer PDFs (Canva/Figma exports) whose bullets detach into an orphan block at the bottom, plus private-use bullet glyphs (`U+F0B7`), split compound hyphens, dangling line wraps, missing standard headings, and unparseable phone/email lines.
3. If checks fail, show a short snippet of the broken ATS extraction and offer a clean single-column rebuild via `build_resume.py` without changing any wording. Save accepted rebuilds as `DATA_DIR/resume/<Name>_master_clean.docx/.pdf` and record `master_resume` in `profile.md`.

## Step 0.5 — Capture Master Style
Record `resume_style` in `profile.md` (section order, heading names, bullet structure, page count, metric style) so tailored versions keep the candidate's authentic structure. Keep the action-verb + build/ownership + tech + measurable-impact pattern; never weaken or drop real metrics.

## Step 1 — Extract JD Keywords
Group keywords per `keyword-extraction.md` into **must-have**, **nice-to-have**, and **context terms**, preserving exact JD spelling (`Node.js`, `CI/CD`, `FastAPI`, `LangGraph`).

## Step 2 — Honest Mapping & Gap Check
Classify each JD requirement:
- **Present:** verbatim match already in master/work-history.
- **Present (rephrase):** equivalent evidence exists under a different label → align wording to JD.
- **Adjacent:** related skill only (e.g., AWS vs GCP) → do not claim; note honest framing in gap report.
- **Missing:** no evidence → gap report only.
If any **must-have** is Adjacent or Missing, ask the user once in a single batched question whether they actually have hands-on experience with those items. Include only confirmed items and log them into `work-history.md`.

## Step 3 — Rewrite (`ats-rules.md`)
1. **Headline & Summary (3–4 lines):** align title truthfully, state experience per `experience_display` (or exact `Xy Ym`), weave 4–6 must-haves, include one strong metric, and note immediate/short LWD availability when advantageous.
2. **Skills:** group logically (`Languages`, `AI & LLMs`, `Backend & APIs`, `Cloud & DevOps`, etc.), put JD must-haves first, no visual skill bars.
3. **Experience:** preserve every employer, title, and date verbatim. Use `"Remote"` as location for companies listed in `profile.md` `remote_roles`. Put highest-relevance bullets first (4–6 for recent role, 2–4 for earlier roles), drawing verified depth from `work-history.md`.
4. **Projects / Education / Certifications / Achievements:** keep all valid entries; reorder projects by JD relevance (vital for freshers/early-career). Rename headings if section scope changes.
5. **One-Page A4 Fit Loop:** match master page count. If content spills over, set `"compact": true` (`body_pt` `9.5` → `9.0` minimum), then trim duplicate descriptions between Experience and Projects, then weakest older bullets — never strip metrics from retained bullets, and disclose any cuts.

## Step 4 — Build DOCX & PDF
Write `DATA_DIR/output/<Company>_<Role>/content.json` matching `scripts/resume_schema.md`, then run:
```bash
python <skill dir>/scripts/build_resume.py DATA_DIR/output/<Company>_<Role>/content.json DATA_DIR/output/<Company>_<Role>/<First>_<Last>_<Company>_<Role>
```
`build_resume.py` generates the A4 single-column DOCX and converts to PDF via LibreOffice (with a built-in pure-Python ReportLab A4 fallback when LibreOffice is absent).

## Step 5 — Verify & Deliver
1. Audit the generated PDF:
   ```bash
   python <skill dir>/scripts/ats_check.py <output_pdf> --pages <master_pages> --keywords "<truthfully matched must-haves>"
   ```
   Resolve every `FAIL` before sharing files.
2. Calculate before → after keyword match percentage (`(matched_must * 2 + matched_nice) / max_score`), write `match-report.md`, and label fit (`Apply` / `Apply with referral or cover letter` / `Low fit — skip` when must-have match < 50%).
3. Deliver DOCX + PDF paths and a concise 4–6 line match summary.
4. Update tracker:
   ```bash
   python <plugin root>/skills/tracker/scripts/tracker.py update DATA_DIR/tracker.csv --url "<job url>" --status tailored --note "match <after>%"
   ```
5. Remind once per role family to mirror the updated headline and Key Skills on Naukri and LinkedIn.

## Hard Rules
- Never fabricate employers, titles, dates, degrees, tools, certifications, or metrics.
- Never insert hidden white text, tiny font dumps, photos, DOB, marital status, religion, or signature blocks (except government/PSU formats).

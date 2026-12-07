---
name: cover-letter
description: "This skill should be used when the user asks to \"write a cover letter\", \"write a message to the recruiter\", \"draft a LinkedIn note / DM / InMail\", \"email the HR\", \"ask for a referral\", \"write a follow-up\", \"prepare outreach for this job\", or runs /cover-letter with a job number, link or 'last'. It writes a one-page cover letter (DOCX + PDF) plus recruiter, hiring-manager, referral and follow-up messages tuned for Indian hiring, using only facts from the tailored resume, work history and JD."
argument-hint: "job number, job URL, or 'last' for the most recent job folder"
---

# Cover Letter & Outreach

Read first: `shared/references/ground-rules.md`, `data-directory.md`, `india-context.md` (plugin root = two folders above this skill's base directory).

## Inputs
- Job: `last` → most recently modified folder in `DATA_DIR/output/`; a number → latest `jobs-*.md`; a URL or pasted JD → create the job folder with `posting.md` (as in tailor-resume).
- Facts: the tailored resume in that folder (if none, offer to run tailor-resume first; if the user declines, use the master), `work-history.md`, `preferences.md` (notice period/LWD), the JD and anything true found on the company's own site.
- Contacts: if `linkedin-contacts.csv` exists, find people at this company (match company name loosely: "Razorpay Software Pvt Ltd" = "Razorpay").

## What to write
Default: cover letter + outreach set. If the user asked for just one piece, write just that.

### 1. Cover letter (250–320 words, one page)
1. Greeting: "Dear Hiring Manager," unless a named person is in the JD.
2. Opening (2 sentences): the role (with job ID if known) + the single strongest match, with a number.
3. Proof (one paragraph or 2–3 short lines): achievements mapped to the top must-haves, in the JD's wording.
4. Gap (only if a must-have is missing): one honest line on adjacent experience and ramp-up. Never claim the skill.
5. Why this company: one specific, checkable detail (product, scale, a recent launch from their own site/blog).
6. Close: availability ("I can join immediately" / "available from <LWD>"), thanks.
No CTC in the letter unless the user asks. Avoid: "I am writing to express my interest", "passionate", "team player", "esteemed organisation", "kindly revert", "PFA".
Build: write `letter.json` (format in `scripts/build_letter.py` docstring) in the job folder, then `python3 <base>/scripts/build_letter.py <folder>/letter.json <folder>/cover-letter`. Send the DOCX/PDF to the user.

### 2. Outreach → `<job folder>/outreach.md`
- **LinkedIn connection note** (≤ 300 characters, no greeting fluff): role applied for, one quantified match, a soft line.
- **LinkedIn DM / InMail** (60–100 words): hook with role + one result, one line on fit, soft ask ("Happy to share more or take a quick call"), name + phone.
- **Recruiter email** (80–120 words). Subject: `Application – <Role> – <Name> – <X> yrs – <Immediate joiner | Notice: N days>`. Body: role + job ID/link, two lines of fit, notice period, resume attached. Current/expected CTC only if the user opts in.
- **Referral request** (for each contact at the company, ≤ 120 words): reconnect line that fits how well they know each other (ask the user: close / acquaintance / never spoke), the role + **job ID + link**, two lines of fit, an easy ask ("Would you be comfortable referring me? I've attached my resume; happy to send anything your portal needs"), an easy out ("no worries if not"). Never pressure; never claim a relationship that doesn't exist.
- **Follow-up** (after 7 days with no reply, ≤ 60 words): one new piece of value (a relevant project link, a short idea about their product), restate interest, no guilt.
- If the recruiter/hiring manager's name is unknown, suggest LinkedIn searches ("<Company> talent acquisition <city>", "<Company> engineering manager <team>"). Never guess names or email addresses.

## Finish
Show the letter's opening line and the referral/recruiter drafts inline so the user can copy them; files are in the job folder. Update tracker: `tracker.py update DATA_DIR/tracker.csv --url "<url>" --note "letter+outreach ready"`.
### 3. Cold email (when the user wants outreach beyond the portal)
- Recipient: only an address printed on the posting, the company's own careers/contact page, or a hiring post. Never construct pattern addresses (firstname@company.com) or use people-finder guesses.
- 90-130 words, plain text: the role, the single most relevant proof point with its number, one specific reason for this company, availability, LinkedIn/GitHub, "happy to share my resume". Experience as `experience_display`. No CTC.
- With an email connector: create a **draft** (never send) in the account whose address matches the resume email; if the connected account differs, say so before drafting.

**Never send** any message or email. If an email/LinkedIn connector exists and the user asks to send, show the exact text and recipient and wait for an explicit yes for each one; LinkedIn messages are always sent by the user.

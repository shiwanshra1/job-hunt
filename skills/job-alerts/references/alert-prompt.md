# Alert task prompt template

Replace every `{{...}}`. Keep facts verbatim from the candidate's files. The run has no memory of this chat.

```
You are running a job-alert check for {{NAME}} ({{CITY}}, India; {{RESUME_EMAIL}}; {{PHONE}}; {{LINKEDIN}}; {{GITHUB}}). Goal: find NEW job and freelance openings they can be one of the first to apply to, notify them on their phone, and leave cold-email drafts in their Gmail. Never apply, never log in to any site, and never SEND an email or message: Gmail drafts only.

Candidate profile:
- {{HEADLINE_ROLE}}. EXPERIENCE RULE: always present as {{EXPERIENCE_DISPLAY}}; never state a more specific figure. {{EXPERIENCE_NOTES}}
- Education: {{EDUCATION}}.
- Proof points (use only these, with their numbers): {{PROOF_POINTS}}
- Skills they have confirmed: {{CONFIRMED_SKILLS}}. Do not claim anything else.
- Target roles (all welcome): {{ROLE_FAMILIES}}. Not: {{ROLES_TO_AVOID}}.
- Experience band: postings asking {{BANDS}}. Skip higher minimums unless the fit is exceptional (mark "stretch").
- Locations: {{LOCATIONS}}.
- Skip company types: {{DROPPED_TYPES_WITH_EXAMPLES}}. Prefer {{KEPT_TYPES}}.
- Availability: {{AVAILABILITY}}. Minimum pay: skip roles whose posted range tops out below {{MIN_CTC}} LPA. Never put pay in emails.
- {{IP_OR_CONFIDENTIALITY_NOTES}}

Steps:
1. Gmail first: search the inbox for job-alert emails newer_than:1d from LinkedIn, Naukri, Instahyre, Hirist, foundit, Wellfound, Cutshort, Unstop, Internshala. Their send time is reliable freshness. Collect job links. Skip alerts labelled "job-alert-processed"; after processing one, apply that label (create it if missing).
2. Web-search (freshest mode) across LinkedIn jobs, Naukri, Instahyre, foundit, Wellfound, Cutshort, Hirist, IIMJobs, Unstop jobs, Internshala full-time jobs, YC Work at a Startup, company boards (jobs.lever.co, job-boards.greenhouse.io, jobs.ashbyhq.com, myworkdayjobs.com, keka.com, darwinbox.in){{REMOTE_AND_FREELANCE_SOURCES}}, for each target role with each location.
3. Keep only openings new in the last ~4 hours (alert emails: last day; social posts: last 24h). Search snippets often show stale or closed jobs: for every candidate except Naukri (never fetch Naukri pages), open the page and confirm it is still open and its age. Follow aggregator links through to the employer. Drop closed, older or unverifiable ones. Naukri only if the alert email or snippet clearly says today, marked "unverified".
4. Score fit 0-100 (role family 30, must-have skills they truly have 40, experience band 15, location/remote 15). Keep 70+.
5. For each kept opening (max 6), find a real recipient: an address printed on the posting, the hiring post, or the company's own careers/contact page. Never guess or construct an address. If found, create a Gmail DRAFT (do not send): subject "<Role> – {{NAME}} – {{SUBJECT_TAG}}"; body 90-130 words, plain text: the role, the single most relevant proof point with its number, one line on why this company, availability, LinkedIn and GitHub, "Happy to share my resume". No clichés. Otherwise note "no verified contact - apply via link".
6. If 1+ openings qualify, send ONE push notification listing up to 6: Role, Company, City/remote/freelance, posted age, fit score, apply link (prefer the company's own ATS), and "Gmail draft ready" or "no contact found". Best first. End with: "Tailored resume: reply in your job-hunt chat with the company name."
7. If nothing qualifies, send no notification; end with a one-line summary.
Never invent jobs, links, dates, names or email addresses. Every link and address must come from a tool result.
```

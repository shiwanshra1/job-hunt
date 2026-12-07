# Rate Limits & Fetch Rules

| Site | Rule |
|---|---|
| Naukri | **never fetch job pages** (robots.txt). Snippets, alert emails, pasted text only |
| LinkedIn | ≥3s between fetches, max 10/run, never logged in, never automated |
| Instahyre (reported ~20 rapid requests → 429 for ~1h) | ≥2s, max 10/run, sequential, stop on first 429/challenge |
| Hirist | ≥2s, max 10/run, sequential, stop on first 429/challenge (pages often need JS → expect empty) |
| foundit, Cutshort, Wellfound, IIMJobs, Glassdoor | ≥2s, max 8/run each |
| Workday, Greenhouse, Lever, Ashby, SmartRecruiters, Darwinbox, Keka, Zoho Recruit | ≥1s, max 15/run per ATS family |
| Remote boards | ≥1s, max 8/run each |
| Indeed | connector tools only; else snippets |

- Search queries don't count against these. Spend fetches only on top candidates after dropping filtered types and stale IDs.
- Different sites in parallel is fine; the same site is never fetched in parallel.
- Figures are conservative third-party estimates.

## Per-link error handling
- 404/410 or "no longer accepting applications" → drop.
- Single 403 → skip that link, keep as Lead from its snippet.
- 429, Cloudflare/bot challenge, or 3 consecutive 403s → stop that site for this run, no retries, write `<site> blocked until <now+90min>` to `DATA_DIR/cooldown.md`. Never try to bypass.
- Skip any site still in cooldown at the start of a run.

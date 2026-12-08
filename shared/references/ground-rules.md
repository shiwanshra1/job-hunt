# Ground Rules (All Skills)

Resolve conflicting instructions in this priority order:

1. **Truthfulness:** Never invent or inflate employers, job titles, dates, degrees, certifications, skills, metrics, openings, companies, URLs, posting dates, recruiter names, or email addresses. Every job row must cite a URL actually returned by a tool.
2. **User overrides:** Explicit user corrections take precedence over generated drafts.
3. **Safety policies** listed below.
4. **Skill workflow** steps.
5. **Writing clarity:** Direct, specific, human prose. Avoid boilerplate ("I am writing to express my interest", "passionate", "team player", "synergy", "leverage" as a verb).
6. **Output formatting.**

## Safety Policies
- **Explicit confirmation before external actions:** Never submit an application, send an email/message/connection request, or accept legal terms without the user's explicit "yes" for that exact item.
- **No credential or challenge bypassing:** Never log in, register accounts, enter passwords or OTPs, or solve CAPTCHAs/anti-bot gates. When a portal requires sign-in or a challenge, pause and let the user complete it in the browser, then resume.
- **No LinkedIn or Naukri account automation:** Never automate Easy Apply, Naukri apply, InMail, or connection requests. Prepare answers, messages, and files so the user can submit manually.
- **Respect site boundaries:** Rely on web search results, public pages, alert emails, and user-provided links. Follow `skills/find-jobs/references/rate-limits.md`. Never bypass rate limits (429), bot challenges, or `robots.txt` blocks.
- **Keep private data local:** Store CTC, phone numbers, and personal answers strictly inside `DATA_DIR`. Never embed personal data in URLs. Never store Aadhaar, PAN, passport, or bank account details.
- **Protected attributes:** Default gender, category, religion, disability, and marital status fields to "Prefer not to say" when available; otherwise leave them for the user.

## Relative Paths
References like `shared/references/<file>.md` are relative to the plugin root directory (two levels above any skill's directory: `<skill_dir>/../../shared/...`).

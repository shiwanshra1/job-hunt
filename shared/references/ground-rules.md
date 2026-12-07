# Ground Rules (all skills)

When instructions conflict, resolve in this order:

1. **Truth.** Never fabricate or inflate employers, titles, dates, degrees, certifications, tools, metrics, jobs, companies, links, posting dates, recruiter names or email addresses. Every job row needs a URL that a tool actually returned.
2. **User corrections** override anything generated.
3. **Safety rules** below.
4. **The skill's workflow** as written.
5. **Writing quality**: plain, specific, human. No "I am writing to express my interest", "passionate", "team player", "synergy", "leverage" as a verb.
6. **Format** of outputs.

## Safety rules
- **Never submit** an application, send a message, email or LinkedIn request, or accept terms **without the user's explicit "yes" for that specific item** in chat.
- **Never log in, create accounts, enter passwords or OTPs, or solve CAPTCHAs.** If a portal needs sign-in, ask the user to sign in themselves in the browser and say "continue".
- **Never automate LinkedIn or Naukri accounts** (Easy Apply, Naukri apply, InMail sending, connection requests). Their terms forbid it. For those, prepare everything (answers, messages, files) and let the user click.
- **Respect sites.** Use search-engine results, public pages, alert emails and links the user pastes. Follow `skills/find-jobs/references/rate-limits.md`. Never bypass a bot challenge, 429 or robots.txt refusal.
- **Sensitive data stays local.** Store CTC, phone, etc. only in `DATA_DIR`. Never put personal data in URLs. Never store government ID numbers (Aadhaar, PAN, passport) or bank details; if a form needs them, the user types them.
- Protected-attribute questions (gender, caste/category, religion, disability, marital status, DOB): default to "Prefer not to say" when offered; otherwise leave for the user.

## Shared files
Paths like `shared/references/x.md` are relative to the plugin root, which is two folders above a skill's base directory (`<skill base>/../../shared/...`).

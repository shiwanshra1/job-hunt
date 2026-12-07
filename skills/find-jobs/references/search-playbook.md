# Search Playbook

Substitute `<TITLE>` (each target title + 1–2 variants), `<CITY>` (each location, both spellings, see `shared/references/india-context.md`), `<SKILL>` (top 1–2 core skills), `<EXP>` (band, e.g. `0-2`, `2-5`).
Run one query per title × source first; add cities/variants only if a source is thin. All `site:` patterns are starting points — if one returns nothing, retry once as a plain web search (`<board> "<TITLE>" <CITY> jobs`). Prefer the freshest web search mode available.

## Source tiers
| Tier | Sources | Notes |
|---|---|---|
| **A: big boards** | LinkedIn, Naukri, Instahyre, foundit (ex-Monster India), Indeed (connector if present) | Highest volume |
| **B: tech & startup** | Wellfound, Cutshort, Hirist, IIMJobs (product/management/analytics), Uplers, YC Work at a Startup, Glassdoor India | Startup and product heavy |
| **C: company portals** | Workday, Greenhouse, Lever, Ashby, SmartRecruiters, Darwinbox, Keka, Zoho Recruit, SuccessFactors, Oracle | Direct employer links, best for applying |
| **D: remote-global** | Wellfound remote, Remote OK, We Work Remotely, Himalayas, Remotive, Arc.dev, Turing, YC remote | Only when profile `remote: global` (or india for India-remote filter) |
| **E: freshers** | Unstop, Internshala jobs, LinkedIn "entry level", off-campus drives | When career_stage is fresher/early (≤ 2 yrs); Unstop jobs always |
| **E2: freelance & social** | Contra, contract roles, LinkedIn/X/Instagram hiring posts | When profile allows freelance/remote |
| **F: alert emails** | LinkedIn, Naukri, Instahyre, Hirist, foundit, Wellfound, Cutshort alerts | Only with an email connector. Most reliable fresh source |

## Tier A
**LinkedIn** (never logged in, never automated)
- `site:linkedin.com/jobs/view "<TITLE>" <CITY>`
- `site:in.linkedin.com/jobs "<TITLE>" <CITY> "hours ago"` and `... "1 day ago"`
- "X hours ago" on a crawled page is relative to the crawl, not now → web results are Unverified unless the fetched page or an alert email gives a real date.

**Naukri** (robots disallow fetching job pages: use snippets, alerts, pasted links only)
- `site:naukri.com/job-listings "<TITLE>" <CITY>`
- `site:naukri.com/job-listings "<TITLE>" "<EXP> Yrs"`
- Snippets may show "Posted: Today / 1 day ago". No snippet date → Lead.

**Instahyre** and **Hirist**: see `instahyre-hirist.md` (URL patterns, listing pages, stale-ID rules).

**foundit**
- `site:foundit.in/job "<TITLE>" <CITY>`
- Pages often show "Posted X days ago". Many staffing posts: filter strictly.

**Indeed**
- If an Indeed connector exists, use its search (location `<CITY>, India`, newest first) and read the posted date from results. Run ≥ 4 query variants per city; results are mixed-age.
- Otherwise `site:in.indeed.com/viewjob "<TITLE>" <CITY>` → Leads unless a date is visible.

## Tier B
- **Wellfound**: `site:wellfound.com/jobs "<TITLE>" India` (also `... remote`). Shows salary + equity bands; note them.
- **Cutshort**: `site:cutshort.io/job "<TITLE>" <CITY>`
- **IIMJobs** (product, strategy, analytics, management roles): `site:iimjobs.com/j "<TITLE>" <CITY>`
- **Uplers** (remote roles with global companies, India-based talent): `site:uplers.com "<TITLE>"` — classify by the end company; unnamed end client → Staffing.
- **YC Work at a Startup**: `site:workatastartup.com/jobs "<TITLE>" India` (also `remote`).
- **Glassdoor India**: `site:glassdoor.co.in/job-listing "<TITLE>" <CITY>` (use mostly for salary/company context).

## Tier C: company portals (best links to apply on)
- Workday: `site:myworkdayjobs.com "<TITLE>" India` + `"Posted Today"` / `"Posted Yesterday"` variants. Keep Today/Yesterday; "2 Days Ago" only if within freshness window.
- Greenhouse: `site:boards.greenhouse.io "<TITLE>" (Bengaluru OR Bangalore OR India)` and `site:job-boards.greenhouse.io ...`
- Lever: `site:jobs.lever.co "<TITLE>" India`
- Ashby: `site:jobs.ashbyhq.com "<TITLE>" India`
- SmartRecruiters: `site:jobs.smartrecruiters.com "<TITLE>" India`
- Darwinbox: `site:darwinbox.in "<TITLE>"` · Keka: `site:keka.com "careers" "<TITLE>"` · Zoho Recruit: `site:zohorecruit.in "<TITLE>"` OR `site:zohorecruit.com "<TITLE>" India`
- SuccessFactors / Oracle: `"<TITLE>" <CITY> (site:successfactors.com OR site:oraclecloud.com)`
Greenhouse/Lever/Ashby pages rarely show a date; Lever and Ashby sometimes do in page data. No date → Lead (but keep the direct link as the apply link if the same role is Verified elsewhere).

## Tier D: remote-global (only if profile says so)
- `site:remoteok.com "<TITLE>"`, `site:weworkremotely.com "<TITLE>"`, `site:himalayas.app/jobs "<TITLE>"`, `site:remotive.com "<TITLE>"`, `site:arc.dev "<TITLE>" remote`, `site:turing.com/jobs "<TITLE>"`
- Keep only roles open to candidates in India: drop "US only", "EU work permit", "must reside in …", and US-hours overlap > 4h unless the user accepts. Location column: "Remote (global)". Salary in USD → show approx. INR with the rate.
- EOR/contractor marketplaces (Turing, Arc, Uplers) count as Staffing unless the end company is named.

## Tier E: freshers (career_stage fresher/early)
- `site:unstop.com/jobs "<TITLE>"`, `site:internshala.com/job "<TITLE>"`
- `"<TITLE>" "off campus" 2026 OR 2027 India` (company careers pages only; ignore aggregator blogs)
- Add titles: "Graduate Engineer Trainee", "Associate <role>", "SDE 1", "<role> Intern" (only if the user wants internships).

## Tier E2: freelance, contract and social posts (only if profile allows freelance/remote)
- Freelance/contract: `site:contra.com "<SKILL>"`, Wellfound "contract", `"contract" "<TITLE>" remote India`.
- Hiring posts: `"hiring" "<TITLE>" (Noida OR Bengaluru OR remote) site:linkedin.com/posts`, `site:x.com "we're hiring" "<TITLE>" India`, `site:instagram.com "hiring" "<TITLE>"`. Keep a post only if it names the company, shows a date within the window, and gives an apply link or contact. Never DM from these; draft only.
- Unstop also lists full-time jobs (not only competitions): `site:unstop.com/jobs "<TITLE>"`. Internshala: full-time jobs only unless the user wants internships.

## Tier F: alert emails (email connector)
Search the inbox for the last `freshness_hours`: `from:(linkedin.com OR naukri.com OR instahyre.com OR hirist OR foundit.in OR wellfound.com OR cutshort.io) newer_than:2d` (adapt to the connector's syntax). Extract job links; the email's send time is a verified freshness bound. If no email connector, suggest once that the user connect one and set up saved searches.

## Experience bands
| Candidate | Search band | Keep postings whose minimum is |
|---|---|---|
| 0–1 yr | 0–2 | ≤ 2 yrs |
| 1–2 yrs | 0–3 / 1–3 | ≤ 3 yrs |
| 2–4 yrs | 2–5 | ≤ 4 yrs |
| 4–6 yrs | 3–6 / 4–7 | ≤ 6 yrs |
| 6–9 yrs | 5–9 | ≤ 8 yrs |
| 9+ yrs | 8–15 | ≤ candidate + 2 |

## Bias toward kept company types
When results are flooded with services/staffing posts, add product wording (`("product" OR "SaaS" OR "startup")`) and exclusions (`-TCS -Infosys -Wipro -Cognizant -Accenture -Capgemini -"Tech Mahindra" -HCL`). Query exclusions are a first pass only; classify every result with `shared/references/company-filter.md`.

## Honest expectations (tell the user, don't pad)
Search engines index with delay; many genuinely new jobs won't appear. Without alert emails, expect few Verified jobs from LinkedIn/Naukri/Hirist. The user can paste any link and it gets processed the same way.

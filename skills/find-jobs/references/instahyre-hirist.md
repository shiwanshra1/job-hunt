# Instahyre & Hirist — dedicated handling

Both are India-focused and lean towards product companies and startups, so treat them as primary
sources, not extras. Neither has a public API; use web search, page fetches, user-pasted links and
their job-alert emails only. Never log in or automate the user's account.

## Instahyre (instahyre.com)

**URL patterns**
- Job page: `instahyre.com/job-<numeric-id>-<title>-at-<company>-<city>/`
  (e.g. `/job-194012-software-engineer-at-abb-bangalore/`)
- Listing page: `instahyre.com/<skill-or-title>-jobs-in-<city>/` (e.g. `/java-jobs-in-bangalore/`)

**Queries** (run each per target title)
- `site:instahyre.com/job- "<TITLE>" <CITY>`
- `site:instahyre.com "<TITLE>" "<COMPANY-TYPE-WORD>" <CITY>` where the word is `startup` or `product`
- `instahyre "<TITLE>" <CITY> job` (plain web search, catches pages the site: filter misses)
- Also fetch the listing page `instahyre.com/<title-slug>-jobs-in-<city>/` and collect job links from it.

**Reading a job page**
- Title, company, city and experience range are in the page title/description
  ("<Company> is looking for a <Title> in <City> with X-Y years of experience in ...").
- Skip pages that say "This job is no longer accepting applications".
- Many pages redirect applications to the company website ("apply on company website") — record the
  company careers link too.

**Freshness (important)**
- Instahyre pages are rendered by JavaScript, so the posting date is often missing in fetched HTML.
- Job IDs are sequential. Among the Instahyre results in one run, higher IDs are newer, which helps with
  ranking but does not prove a job is ≤ 48h old.
- If no date is visible, treat it as a Lead, not a Fresh job (see find-jobs SKILL.md Step 3).
- Best source of truly fresh Instahyre jobs: Instahyre job-alert emails (see "Job alerts" below).
- Instahyre pages usually fetch fine; some return 403/404; handle per link (see `rate-limits.md`),
  not by abandoning the whole site.

**Stale-ID rule (Instahyre)**
- Track the highest Instahyre job ID seen in `DATA_DIR/instahyre-max-id.txt` (seed: 434965, late
  Sep 2026). Update the file whenever a higher ID appears.
- An ID more than ~5,000 below the tracked max is "likely older" — drop it as a Lead entirely, don't
  even list it. Example: with max 434965, IDs like 352032, 420047 and 428137 are dropped.
- Only compare IDs within Instahyre; never compare against Hirist IDs.

## Hirist (hirist.tech — older links use hirist.com)

**URL patterns**
- Job page: `hirist.tech/j/<title-slug>-<numeric-id>` (sometimes ending `.html`)
- Listing pages: `hirist.tech/<skill>-jobs-in-<city>` and category pages `hirist.tech/c/<category>-jobs`

**Queries**
- `site:hirist.tech/j "<TITLE>" <CITY>`
- `site:hirist.tech/j "<PRIMARY SKILL>" <CITY> "<EXP>"`   (e.g. "3-6 years" / "4-8")
- `hirist "<TITLE>" <CITY>` (plain web search fallback)
- Fetch the relevant listing page (e.g. `hirist.tech/backend-developer-jobs-in-bangalore`) and collect
  `/j/` links from it.

**Reading a job page**
- The meta description follows: "Job Description for <Title> in <Company> in <Cities> for (<min>-<max>)
  years of experience." Use it to fill Company, Location and Exp asked.
- Look for a posted date / "Posted on" on the page; if absent, treat it as a Lead, not a Fresh job
  (see find-jobs SKILL.md Step 3). Higher numeric IDs are newer.
- Hirist hosts many consultancy and staffing posts (often "for our client" or a generic company name).
  Apply `shared/references/company-filter.md` strictly.
- Hirist often shows salary ranges; include salary in notes when present.

**Stale-ID rule (Hirist)**
- Track the highest Hirist job ID seen in `DATA_DIR/hirist-max-id.txt` (seed: 1613619). Update the
  file whenever a higher ID appears.
- An ID more than ~3,000 below the tracked max is "likely older" — drop it as a Lead entirely. Example:
  with max 1613619, an ID like 1597908 is dropped.
- Only compare IDs within Hirist; never compare against Instahyre IDs.

## Job alerts (strongest method for both)
Both platforms send email alerts for saved searches. If the user has an email connector (Gmail or
Outlook) enabled, search the inbox for alert emails from the last 48 hours
(`from:instahyre` / `from:hirist` and alert subjects), extract every job link, then fetch and process
them like any other result. Alert emails carry their own send time, so they give verified freshness.
If no email connector exists, suggest once that the user set up saved-search alerts on both sites.

## Reporting
Always report Instahyre and Hirist results separately in the per-source summary, even when zero:
"Instahyre: 6 found → 2 fresh, 1 lead (3 stale-ID/services removed) · Hirist: 9 found → 3 fresh, 1 lead
(5 stale-ID/services/agency removed)".

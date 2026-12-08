# Indian Hiring Conventions

Apply these standards across job searches, resumes, application forms, and outreach.

## Compensation (CTC)
- Quote annual Cost To Company in **LPA** (lakhs per annum; 1 LPA = ₹1,00,000/yr).
- Track **total CTC** and **fixed CTC** separately because Indian portals frequently require both.
- **Expected CTC policy** (set during setup):
  - `market`: select a figure inside the role's posted band (lower end for stretch roles, midpoint otherwise) or typical market band for role/city/experience, never below the candidate's private minimum.
  - `fixed`: always use the stored target figure.
  - Use "Open to discussion, as per market standards" in free-text fields if the user prefers.
- Convert units accurately when portals ask for annual ₹, monthly ₹, or LPA. Never derive monthly in-hand pay from CTC/12 — ask the user.
- For global remote roles quoted in USD/EUR, display INR only as an approximation alongside the exchange rate used.
- Keep CTC out of cover letters and cold emails unless the user explicitly asks to include it.

## Notice Period & Availability
- Common options: Immediate, 15 days, 30 days, 60 days, 90 days.
- When "Serving notice", track the **Last Working Day (LWD)** and note whether **notice buyout** is available.
- Immediate joiners or LWDs under 30 days are strong differentiators — highlight them in recruiter email subjects and cover-letter closings.

## Experience Reporting
- **Outward-facing display (`experience_display`):** If early roles were part-time or remote alongside college, `profile.md` can specify an outward range such as `"1-2 years"`. Use that exact range in forms, emails, and summaries rather than an unrounded month count. Keep exact dates and titles unchanged on the resume, and set `location: "Remote"` for entries listed in `remote_roles`.
- **Decimal convention:** Indian ATS dropdowns/inputs often expect `4.11` for **4 years 11 months**. Store raw experience as `Xy Ym` and convert to each form's format.
- Track **relevant experience** separately from total experience.
- For 0–1 yr candidates, search `0-2` bands alongside "entry level", "graduate", "SDE 1", "associate", plus fresher boards (Unstop, Internshala).

## Cities & Work Modes
- Handle city spelling variants interchangeably: Bengaluru/Bangalore, Gurugram/Gurgaon, Mumbai/Bombay, Navi Mumbai, Noida/Greater Noida, Delhi NCR (Delhi, Noida, Gurugram, Ghaziabad, Faridabad), Hyderabad, Pune, Chennai, Kolkata, Ahmedabad, Kochi, Chandigarh/Mohali, Jaipur, Indore, Coimbatore, Thiruvananthapuram.
- Work modes: On-site, Hybrid (note days/week if stated), Remote (India), Remote (global).

## Resume Formatting Norms
- Use **A4** paper size: 1 page up to ~5 years of experience, max 2 pages above.
- Include: full name, `+91` phone, email, city, LinkedIn, and GitHub/portfolio for engineering roles.
- Exclude: photograph, DOB, marital status, father's name, religion, full street address, declaration block, or signature (unless required for government/PSU forms).
- Include CGPA if ≥ 7.0 or requested; include 10th/12th scores only for freshers or mandatory portal fields.

## Referrals & Common Indian Portals
- Internal referral portals almost always require the **Job ID / Requisition ID** alongside the resume — always capture it.
- Common ATS hostnames: Darwinbox (`*.darwinbox.in`), Keka (`*.keka.com/careers`), Zoho Recruit (`*.zohorecruit.in` / `.com`), SAP SuccessFactors (`*.successfactors.com`), Workday (`*.myworkdayjobs.com`), Oracle (`*.taleo.net`, `*.oraclecloud.com/hcmUI`), Greenhouse (`boards.greenhouse.io`, `job-boards.greenhouse.io`), Lever (`jobs.lever.co`), Ashby (`jobs.ashbyhq.com`), SmartRecruiters (`jobs.smartrecruiters.com`), iCIMS (`*.icims.com`).

# Indian Hiring Context

Use these conventions everywhere: forms, resumes, messages, filters.

## Money
- CTC = annual Cost To Company, quoted in **LPA** (lakhs per annum). 1 LPA = ₹1,00,000/year. 12.5 LPA = ₹12,50,000.
- Always ask/record **current CTC**, **expected CTC**, and whether current CTC includes variable pay / ESOPs. Fixed vs variable matters in negotiations. Many forms ask **total** and **fixed** compensation as separate required fields: store both.
- **Expected CTC policy** (set in setup): `market` = for each job, put a figure inside the posted range (low end of the band if it's a stretch role, middle otherwise), or the typical band for that role/city/experience if no range is posted; never below the candidate's private minimum. `fixed` = always the stored number. Free-text fields may say "Open to discussion, as per market standards" when the candidate prefers.
- Forms ask in different units: LPA, ₹ per annum, ₹ per month, or ranges. Convert exactly; never round silently. Monthly in-hand ≠ CTC/12, so never fill an "in-hand" field from CTC — ask.
- Remote-global roles quote USD/EUR. Show the INR equivalent only as "approx." and state the rate used.
- Salary questions are optional to disclose in messages; ask the user before putting CTC into any cover letter or recruiter email.

## Notice period
- Standard values: Immediate / 15 days / 30 days / 60 days / 90 days. "Serving notice" means already resigned: record the **Last Working Day (LWD)**.
- An immediate joiner or someone serving notice with an LWD inside 30 days is a strong selling point. Put it in the recruiter email subject line and in the cover-letter close.
- "Notice buyout": if the user says the employer allows buyout, record it; forms sometimes ask.

## Experience
- **Presentation rule.** Some candidates' early roles were remote/part-time alongside college, which many recruiters don't count. `profile.md` holds `experience_display` (e.g. "1-2 years"). When it is set, use exactly that range on every form, email and summary; never compute or state a precise figure (no "2y 7m", no "2.5 yrs"). Dropdowns: pick the option containing the range. Resume dates stay true and unchanged.
- Roles the candidate marks as remote show "Remote" as their location on the resume (set `location` in the build JSON); never relabel a title (e.g. never add "Intern" or drop "Part-Time") unless the candidate asks.
- Indian forms often write experience as `4.11` meaning **4 years 11 months**, not 4.11 years. Store as `Xy Ym` and convert per form ("Total experience (years)": 4.11 or 4 / dropdown "4-5 years").
- "Relevant experience" is asked separately from total; compute it from roles that match the target role family and confirm once with the user.
- Search bands: 0–1 yr → fresher/0–2 band; also search "entry level", "graduate", "SDE 1", "associate". Freshers additionally get Unstop, Internshala and campus/off-campus drives (see find-jobs search playbook).

## Locations
- Spellings vary: Bengaluru/Bangalore, Gurugram/Gurgaon, Mumbai/Bombay, Navi Mumbai, Noida/Greater Noida, Delhi NCR (= Delhi + Noida + Gurugram + Ghaziabad + Faridabad), Chennai, Hyderabad, Pune, Kolkata, Ahmedabad, Kochi, Chandigarh/Mohali, Jaipur, Indore, Coimbatore, Thiruvananthapuram.
- Search both spellings. Treat "Delhi NCR" as matching any NCR city.
- Work modes: On-site / Hybrid (record days per week if stated) / Remote (India) / Remote (global).

## Resume norms (India)
- A4 page size. 1 page up to ~5 years of experience, 2 pages above.
- Include: name, +91 phone, email, city, LinkedIn, GitHub/portfolio for tech roles.
- Exclude: photo, date of birth, marital status, father's name, religion, full postal address, "Declaration" paragraph, signature. These are old conventions and add nothing for product companies. Government/PSU applications are the exception; follow their format.
- Education: degree, college, years, CGPA (if ≥ 7.0 or user wants it). 10th/12th marks only for freshers or if a form demands them.

## Referrals
- Referrals are among the strongest channels in Indian tech hiring. Most product companies run internal referral portals that need the **job ID / requisition ID** and the candidate's resume. Always capture the job ID when saving a posting.

## Common Indian ATS / career portals
Darwinbox (`*.darwinbox.in`), Keka (`*.keka.com/careers`), Zoho Recruit (`*.zohorecruit.in` / `.com`), SAP SuccessFactors (`*.successfactors.com`, `jobs.sap.com` style), Workday (`*.myworkdayjobs.com`), Oracle (Taleo `*.taleo.net`, Oracle Cloud `*.oraclecloud.com/hcmUI`), Greenhouse (`boards.greenhouse.io`, `job-boards.greenhouse.io`), Lever (`jobs.lever.co`), Ashby (`jobs.ashbyhq.com`), SmartRecruiters (`jobs.smartrecruiters.com`), iCIMS (`*.icims.com`), Freshteam / Recruitee / Breezy / Turbohire / others: treat as unknown ATS.
URL patterns change. If a pattern doesn't match, identify the ATS from the page itself.

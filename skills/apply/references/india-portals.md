# Indian Portals & Field Mapping Notes

Portal layouts evolve frequently. Always detect the underlying ATS from the live page, scan every field before typing, and pause to ask the user whenever behavior diverges.

## Copilot-Only Boards (Never Automate Submission)
| Portal | Assistant Role |
|---|---|
| **LinkedIn Easy Apply** | Output screening answers (CTC, notice, skills, location), phone/email check, and resume file path; user submits. |
| **Naukri Apply** | Prepare answers for Naukri's chatbot questionnaire (experience in X, CTC, notice, city) and remind user to keep Naukri Headline & Key Skills aligned to the role family. |
| **Instahyre / Hirist / foundit / Cutshort / Wellfound / IIMJobs** | Prepare short recruiter notes where available; if the link redirects to an employer's own ATS portal, switch to assist mode below. |

## Company ATS Portals (Assist Mode: Fill After Approval, Confirm Before Submit)
- **Darwinbox (`*.darwinbox.in`):** Typically requires candidate account/OTP sign-in (user completes auth). Long single-page or multi-tab forms covering personal info, education, experience, CTC, notice, years+months dropdowns, and pincode. Always re-verify auto-parsed fields after resume upload.
- **Keka (`*.keka.com/careers`):** Usually no sign-in required; straightforward single-page form with resume upload, CTC, notice, and custom screening questions.
- **Zoho Recruit (`*.zohorecruit.in` / `.com`):** Select manual application over third-party OAuth buttons; unwrap iframe `src` if embedded on a company website.
- **SAP SuccessFactors (`*.successfactors.com`):** Account creation/login required (user completes). Multi-section forms render dynamically in viewport and use custom click dropdowns; verify parsed resume fields carefully.
- **Oracle Taleo / Cloud HCM (`*.taleo.net`, `*.oraclecloud.com/hcmUI`):** Email OTP or account sign-in required (user completes).
- **Workday / Greenhouse / Lever / Ashby / SmartRecruiters:** See `ats-patterns.md`. Ashby and SmartRecruiters normally render top-level single-page forms without login.
- **Unrecognized ATS:** Inspect page snapshot, fill standard inputs systematically, and ask the user if custom widgets block progress.

## Indian Form Field Mapping Rules
| Field Pattern | Source / Handling Rule |
|---|---|
| Current CTC / Present Package | `application-data.md` Current CTC; convert LPA ↔ ₹/year ↔ monthly only when explicitly monthly CTC. |
| Expected CTC / Expected Salary | `application-data.md` Expected CTC (or `"Negotiable"` if free-text and preferred). |
| In-hand / Take-home salary | **Ask the user** — never estimate from CTC. |
| Notice period | Map to nearest dropdown option not shorter than reality. |
| LWD / Earliest joining date | From `application-data.md` / `preferences.md`. |
| Total / Relevant experience | Convert `Xy Ym` to the portal's format (e.g., `4.11`, integer years/months, or band). |
| Current / Preferred city & relocation | `application-data.md` (type full `"City, State, Country"` if autocomplete lags). |
| Degree, passing year, CGPA/% | `application-data.md`; convert CGPA to % only when the portal states the conversion formula. |
| 10th / 12th marks | Ask the user on demand unless already saved. |
| PAN, Aadhaar, passport, bank details | **User types directly** — never stored or entered by the assistant. |
| Gender, category, religion, disability | `"Prefer not to say"` if available; otherwise leave for user. |
| Date of birth | Leave for the user to enter directly. |
| Service bond / legal terms | Surface explicitly to the user; never accept automatically. |
| How did you hear about us | Match job source (`LinkedIn`, `Naukri`, `Referral`, `Company website`). |
| Referred by / Referrer ID | Fill only if an actual referral is recorded in `tracker.csv`. |

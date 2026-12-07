# Indian Portals & ATS — Field Notes

These are working patterns, not guarantees. Portals change; identify the ATS from the page itself, scan before filling, and stop to ask when a page behaves unexpectedly.

## Copilot-only (never automate; the user clicks)
| Portal | What to do |
|---|---|
| **LinkedIn Easy Apply** | Prepare: answers for each screening question (from application-data), the resume file, the phone/email to confirm. Show them as a checklist. The user fills and submits. |
| **Naukri Apply** | Same. Naukri often asks a chatbot-style questionnaire (experience in X, CTC, notice, current location) — prepare answers to the common ones and the "Key Skills" match. Remind the user to update the Naukri resume headline/Key Skills for the role family. |
| **Instahyre / Hirist / foundit / Cutshort / Wellfound / IIMJobs** | Usually one-click apply from a logged-in profile. Prepare a short note where a "message to recruiter" box exists; the user clicks. If the job redirects to a company portal, continue with that portal below. |

## Company ATS (assist mode: fill after approval, user confirms submit)
**Darwinbox** (`*.darwinbox.in`): candidate portal; usually requires the candidate to sign up/sign in with email OTP → user does that. Long single page or tabbed sections (Personal, Education, Experience, Additional). Expect: current/expected CTC, notice period, total experience in years+months dropdowns, current location, pincode, resume upload that may auto-parse. After a resume auto-parse, **review parsed fields** — parsers often misplace dates and companies. Scroll to discover all fields.

**Keka** (`*.keka.com/careers`): typically no account needed. Single form: name, email, phone, resume upload, sometimes LinkedIn, current CTC, expected CTC, notice period, custom screening questions. `form_input` usually works.

**Zoho Recruit** (`*.zohorecruit.in` / `.com`): "Apply" may offer "apply with LinkedIn/Indeed" — choose the manual form. Fields: personal info, current employer, experience (years), current/expected salary, skill set, resume. Some careers pages embed it in an iframe; open the iframe src directly.

**SAP SuccessFactors** (`*.successfactors.com`, many big Indian employers and GCCs): account creation + sign-in required → user does it. Multi-section profile + application; viewport-only rendering; dropdowns are custom widgets (click → choose). Upload resume, then verify each auto-filled field.

**Oracle (Taleo / Oracle Cloud HCM)**: Taleo needs an account (user). Oracle Cloud HCM (`*.oraclecloud.com/hcmUI/CandidateExperience`) usually uses email + OTP verification → user. Multi-step.

**Workday / Greenhouse / Lever / Ashby / SmartRecruiters**: see `ats-patterns.md`. Ashby and SmartRecruiters render forms top-level with no account; standard fields + custom questions.

**Unknown ATS**: screenshot/read the page, find the form, try `form_input`, fall back to click + type. If the form is unrecognisable, ask the user.

## Common Indian form fields → application-data
| Label pattern | Answer source / rule |
|---|---|
| current CTC, present salary, current package | Current CTC; convert units exactly (LPA ↔ ₹/annum ↔ monthly only if the form says monthly CTC) |
| expected CTC, expected salary | Expected CTC (or "negotiable" if the user prefers and the field accepts text) |
| in-hand, take-home | **Ask** — never derive from CTC |
| notice period | Notice period; dropdowns: pick the nearest option not shorter than the truth |
| last working day, LWD, date of joining | LWD / earliest joining date |
| total experience, relevant experience | Convert `Xy Ym` per form (years.months, years dropdown, months) |
| current location, preferred location | application-data |
| willing to relocate | application-data |
| highest qualification, year of passing, CGPA/percentage | application-data; convert CGPA to % only if the form demands it and states the formula; otherwise ask |
| 10th / 12th marks | Ask the user (don't store unless they want) |
| PAN, Aadhaar, passport, bank | User types it. Never stored or entered by Claude |
| gender, category, religion, marital status, disability | "Prefer not to say" if offered; else user |
| date of birth | User enters it |
| service bond / agreement acceptance | Flag to the user, never auto-accept |
| how did you hear | Source of the job (LinkedIn / Naukri / Referral / Company website) |
| referred by / employee ID of referrer | Only if a real referral was given (tracker shows it) |

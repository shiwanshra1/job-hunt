# Prompt: build the Job Hunt India teaser video (paste everything below into your coding agent)

---

Build a **45-second vertical teaser video (1080×1920, 30 fps, 1350 frames)** for an open-source project called **Job Hunt India**, then render it to `out/job-hunt-india-teaser.mp4`.

## Tech
- Use **Remotion** (React + TypeScript). Scaffold with `npx create-video@latest`, pick the blank template.
- One composition `Teaser`, 1080×1920, 30 fps, 1350 frames, built from 9 `<Sequence>` scenes (timings below).
- All visuals are **mock UI built in React/CSS**: no screenshots, no real personal data, no third-party logos. Draw generic interfaces (a chat window, a job board list, a resume page, a form, a phone notification, an email drafts list).
- Render with `npx remotion render Teaser out/job-hunt-india-teaser.mp4 --codec=h264`.
- Add an `npm run render` script. Make sure it renders without errors before you finish.

## Look and feel
- Background: near-black `#0B0D12`. Surfaces: `#151922`. Text: `#F5F7FA`. Muted text: `#8A93A6`.
- Accent: saffron `#FF9933`; success green `#22C55E`; error red `#EF4444`.
- Font: Inter (load with `@remotion/google-fonts/Inter`). Captions in 800 weight, 64–72 px, max 2 lines, centred in the top third, with a subtle dark pill behind them.
- Motion: snappy spring animations (`spring()` with damping 14–18). Every scene starts with an element sliding or scaling in within 8 frames. Use quick 6-frame cross-fades between scenes. No slow fades.
- A thin saffron progress bar runs along the top edge for the full 45 seconds.

## Scenes (frames at 30 fps)

**1. Hook (0–90, 0–3s)**
A phone-shaped frame shows a job feed scrolling fast. A counter in the corner ticks "Applications sent: 1… 47… 100". Then a big red "0 replies" stamps in.
Caption: **"Applied to 100 jobs. 0 replies."**

**2. The hidden problem (90–240, 3–8s)**
Two panels side by side. Left: a clean resume page with 3 jobs, each with bullet points. Right: an "ATS view" in monospace that shows the 3 job titles with **no bullets under them**, then all the bullet lines tumbling into a pile at the bottom (animate them falling). A red tag pops in: "Reading order: FAIL".
Caption: **"The ATS couldn't even read my resume."**

**3. The fix (240–390, 8–13s)**
A chat window. A user message types in: `/job-hunt-india:setup`. An assistant reply appears line by line: "ATS check: reading order FAIL → rebuilding…". Then a fresh one-page resume slides in with a green badge: "17/17 ATS checks passed".
Caption: **"So I built an AI that fixes it."**

**4. Fresh jobs (390–570, 13–19s)**
A results table fills row by row (6 visible rows): role, company type, city, posted age, fit score. Use fictional companies only, e.g.:
- Applied AI Engineer · Product startup · Bengaluru · 6h · 88
- AI Engineer · EdTech · Delhi · 20h · 85
- Junior AI Engineer · HealthTech · Bengaluru · 20h · 82
- GenAI Engineer · SaaS · Bengaluru · 23h · 80
- ML Engineer · Product · Noida · just now · 78
- Forward Deployed Engineer · AI startup · Bengaluru · 1d · 84

Three greyed rows labelled "CLOSED" get struck through and slide away. A counter animates "60 found → 17 fit".
Caption: **"60 fresh jobs → 17 that actually fit."**

**5. Tailoring (570–750, 19–25s)**
Left: a job description with keywords highlighted in saffron (RAG, LLMs, Python, FastAPI, Evaluation). Right: resume bullets rewriting themselves, with the same keywords lighting up. A circular gauge animates from **42% to 86%**. A small line underneath: "No fake experience. Ever."
Caption: **"A new resume for every job. Zero fake experience."**

**6. Apply (750–930, 25–31s)**
A generic application form. Fields fill one by one with a typing effect: Name, Email, Experience "1–2 years", Notice period "Serving notice", Expected CTC "10–12 LPA". A modal appears: "Submit application?" with a cursor clicking **Yes**. Then a green full-screen check: "Application submitted!"
Caption: **"It fills the form. I just say yes."**

**7. Alerts (930–1110, 31–37s)**
A phone lock screen. A notification slides down: "3 new jobs match you · AI Engineer, Noida · 2h ago". Then cut to an email drafts list with one draft highlighted: "Subject: Applied AI Engineer – joining Jan 2027".
Caption: **"New jobs on my phone every 3 hours."**

**8. Built for India (1110–1260, 37–42s)**
Four chips pop in one after another in a 2×2 grid: "CTC in LPA", "Notice period", "Naukri & Instahyre", "Referrals with job IDs". A small Indian-flag-coloured underline sweeps under them.
Caption: **"Built for how India hires."**

**9. CTA (1260–1350, 42–45s)**
A large "Job Hunt India" wordmark scales in, with "Open source · Free · MIT" under it and the URL `github.com/shiwanshra1/job-hunt` in monospace. A star icon pulses.
Caption: **"Open source. Link in bio."**

## Audio (optional, keep it simple)
- If a file `public/music.mp3` exists, play it at volume 0.25 under the whole video, fading out over the last 15 frames. If it doesn't exist, render silent; don't fail.
- If a file `public/voiceover.mp3` exists, play it at volume 1.0 from frame 0.
- Voiceover script (for recording or TTS later, one line per scene):
  1. "I applied everywhere and heard nothing back."
  2. "Turns out recruiter software saw my jobs with zero bullet points."
  3. "So I built a tool that checks how an ATS reads you, and fixes it."
  4. "It finds jobs posted today, checks they're really open, and scores your fit."
  5. "For every job it rewrites your resume in the recruiter's words, without inventing anything."
  6. "It fills the application, and nothing goes out until I approve."
  7. "New matches hit my phone every three hours, with cold emails drafted."
  8. "Built for how hiring works in India."
  9. "It's open source. Go break it."

## Rules
- Fictional companies and people only. No real names, emails, phone numbers or salaries of real people.
- No third-party logos or brand marks (no LinkedIn, Gmail, Naukri logos), only text names inside generic UI.
- Keep every caption to 7 words or fewer, high contrast and readable on a phone.
- Put each scene in its own component under `src/scenes/` and shared styles in `src/theme.ts`.
- When done, render the MP4, report its path, length and file size, and list any scene you simplified.

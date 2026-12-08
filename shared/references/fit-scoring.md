# Fit Scoring Rubric

Used consistently by `find-jobs`, `referral-scan`, and `tracker`.

## 1. Hard Dealbreakers → `Skip`
Discard immediately if any `preferences.md` dealbreaker triggers:
- Company type marked `drop` or company on `block_companies`.
- Unacceptable city/work mode.
- Posted CTC ceiling clearly below private minimum.
- Disallowed service bond or mandatory night shift.
- Required experience clearly outside candidate band.
- Foreign work authorization requirement (e.g. "US citizenship/GC required") for an India-based search.

## 2. Weighted 0–100 Score

| Dimension | Max Points | Rubric |
|---|---|---|
| Role / title alignment | 30 | Exact or direct synonym = 30; adjacent role family = 15–20 |
| Must-have skills overlap | 40 | Proportion of JD must-haves truthfully backed by candidate profile |
| Experience band match | 15 | Minimum asked ≤ candidate band = 15; 1 year above = 7; higher = 0 |
| Location / work mode | 15 | Top preferred city or desired remote = 15; acceptable relocation = 10 |

Optional bonuses (total capped at 100):
- `+5` Known LinkedIn connection at company
- `+3` Verified posting age ≤ 24 hours
- `+2` Posted CTC range meets or exceeds expected target

## 3. Tier Labels
- **High:** ≥ 75
- **Medium:** 55–74
- **Low:** < 55 (surface only if primary results have fewer than 5 rows)
- **Skip:** Any hard dealbreaker triggered

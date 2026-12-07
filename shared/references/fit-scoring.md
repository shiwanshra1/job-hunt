# Fit Scoring (used by find-jobs, referral-scan, tracker)

## 1. Dealbreakers first → **Skip**
Any dealbreaker from `preferences.md` (company type set to drop, location/work mode not acceptable, CTC range clearly below the floor, bond/service agreement if the user said no, night shift if the user said no, required experience clearly outside the band, "US work authorization required" for an India-based candidate).

## 2. Score 0–100
| Part | Points | How |
|---|---|---|
| Title / role family match | 30 | exact or synonym = 30, adjacent family (e.g. ML Engineer for an AI Engineer) = 15–20 |
| Must-have skill overlap | 40 | share of the JD's must-haves the candidate truthfully has |
| Experience band | 15 | min required ≤ candidate's band = 15; one year over = 7; more = 0 |
| Location / work mode | 15 | preferred city or acceptable remote = 15; relocation city the user accepts = 10 |

Bonuses (cap total at 100): network contact at the company +5; posted ≤ 24h +3; stated CTC range meets expected +2.

## 3. Label
- **High** ≥ 75 · **Medium** 55–74 · **Low** < 55 · **Skip** = any dealbreaker.
- Low-fit roles are shown only if the main table would otherwise have fewer than 5 rows.

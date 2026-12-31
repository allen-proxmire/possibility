# 57 · Describing a route more finely; adding over all successions

Supports RESULTS 336–343. Rules: R82, R84 (on trial). Candidates G22, G23. Even scatter: test arrangement.

## 1. GPT's break

The same longest succession, cut into more and more segments.

| segments | by number | by steps |
|---|---|---|
| 1 | 1.000 | 1.000 |
| 10 | 0.989 | 1.000 |
| 100 | 1.001 | 1.000 |
| 400 | 1.067 | 1.000 |
| every step | 0.000 | 1.000 |

Between the ends of a direct step there is nothing to count. My result 335 had it the wrong way round.

## 2. Independence of description

**Picture.** A journey's length shouldn't depend on how many towns the itinerary names.

- Finest description = a succession of direct steps. So duration = a sum over steps.
- Number between segment ends: a coarse stand-in.
- Coarse description needs a rule for which succession.

| rule | exact under refinement along its own succession? | grows with duration? |
|---|---|---|
| greatest | yes (73 = 27 + 46) | yes |
| least | yes (4 = 1 + 3) | no (4.5 → 4.8) |
| mean | no (45.19 vs 46.33) | yes |

Greatest is singled out only by comparison with the budget. A fit.

## 3. Adding over all successions (separate)

- All successions alike, a small turn per step: the sum follows the mean. Those near the greatest are 1 in 10⁵ to 10¹⁰.
- Borrowed weights (½ per step, −m²/density per place passed; from memory): the sum is ½J₀(mτ) within the scatter. Turning at the budget's rate; no succession singled out; a single succession has no turning.

## 4. The disagreement

Section 2 makes a route's duration basic and needs a rule to choose the route. Section 3 makes the sum basic and has no use for a route's duration. The earlier three-figure agreement lies where both work: coarse routes with many successions in each leg.

## 5. Taken for granted

The even scatter into a flat space and time, throughout.

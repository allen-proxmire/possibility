# 57 · Describing a route more finely; adding over all successions

> **Later corrections.** Some statements in this note were corrected, withdrawn or qualified in later exchanges. The account directly below was written at the time and may still state them. Each is marked in place in the full record further down, and the marked correction is the current position. Affected: result 338 → [result 344](58-borrowed-rule-and-interference.md); result 342 (exchange 61).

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

---

## Full record: results 336–343

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

---

## Describing a route more finely; adding over all successions (exchange 60)

**336. GPT's break of result 335, verified.** *(Calculation; correction)*
- One web, 199,771 places between O and P; a longest succession of 883 direct steps. The same succession described in k segments, cut at places on it:

| segments | by number (sum of square roots, relative) | by steps (relative) |
|---|---|---|
| 1 | 1.000 | 1.000 |
| 10 | 0.989 | 1.000 |
| 100 | 1.001 | 1.000 |
| 400 | 1.067 | 1.000 |
| 883 (every step) | 0.000 | 1.000 |

- GPT's figures on its web: 1.000, 0.990, 0.993, 1.049, 0. Same behaviour.
- Why: between the two ends of a direct step there are no places, by definition. The square root of nothing is nothing. And for short segments the square root of a small count over- or under-shoots.
- **Result 335's claim is withdrawn.** The number measure is not independent of description. Counting steps is, exactly.
- Result 333's ratios stand (GPT reproduced them). They were for routes described by one turning place, where both measures work.

**337. What independence of description establishes.** *(Deduction, given R84)*
- Require: the duration of a given route is the same however finely it is described. With R84 (duration adds over the parts):
  1. The finest description of a route is a succession of direct steps. Nothing lies between the ends of a direct step. So the route's duration is a **sum of contributions, one per direct step**.
  2. Any measure that is a curved function of the number of places between the ends of each segment fails: it cannot survive to the finest description (result 336).
  3. If order is all there is, nothing distinguishes one direct step from another, and the duration of a fully specified route is its **number of steps**. If steps can differ, something beyond order must say how. Not assumed either way.
- So number of places is not the fundamental measure of a route's duration. It is a coarse stand-in that works when segments are long. This revises how G22 enters: number may still give volume; along a route, steps do the work.

**338. Does it favour greatest?** *(Calculation + Deduction)*
- A coarse description, "from O to P" with nothing said between, does not say which succession. A rule is needed. The description test asks: when the rule's own succession is described more finely, does the answer stay the same?

| rule | whole | refined at a place on a greatest succession | refined at a place on a least succession |
|---|---|---|---|
| greatest | 73 | 27 + 46 = **73** | 1 + 62 = 63 |
| least | 4 | 4 + 4 = 8 | 1 + 3 = **4** |
| mean over all successions | 45.19 | 17.55 + 28.78 = 46.33 | 1.00 + 38.85 = 39.85 |

- **Greatest and least both pass exactly**, each along its own succession: part of a greatest succession is a greatest succession, and likewise for least. **Mean does not pass**: no place refines it exactly.
- So independence of description does **not** favour greatest over least. It removes averages.
  *The last sentence and the verdict on the mean are wrong. Corrected in exchange 61 (results 344–345), on GPT's finding: naming a place B kept only the 8.58% of successions that pass through it. That is a different set of successions, not the same ones described more finely.*
- What separates greatest from least is only the check against the budget:

| duration | density | least | mean | greatest |
|---|---|---|---|---|
| 1 | 750 | 4.5 | 22.8 | 35.7 |
| 2 | 750 | 4.8 | 45.3 | 74.3 |
| 1 | 3000 | 5.5 | 45.0 | 72.7 |
| 2 | 187.5 | 5.0 | 21.9 | 34.8 |

- Least barely moves when the duration doubles. Greatest doubles. (Mean doubles too, at about 0.61 of greatest.)
- **So "greatest" is chosen by agreement with the answer, not by a principle we hold.** That is a fit, and is recorded as one.

**339. Under greatest, saying more can only shorten.** *(Deduction)*
- With greatest, naming a further place the route passes never lengthens it, and leaves it unchanged exactly when the place is on a greatest succession. With least, naming a place never shortens it.
- The budget has the first property: the direct route is longest. This restates the choice. It does not justify it.

**340. Adding over all successions, with every succession alike.** *(Calculation; kept separate from 337–339)*
- Let every succession of direct steps from O to P contribute with equal weight and a small fixed turn per step. The net turn of the sum, expressed as a number of steps: 22.42 and 45.19 for durations 1 and 2. These are the **means** (22.42, 45.19), as they must be for small turns.
- Share of successions within two steps of the greatest: 1 in 100,000 at duration 1; 7 in 100 billion at duration 2.
- So nothing like stationary travel time operates here. For light, routes near the stationary one agree with it and add up. Here the greatest successions are a vanishing few among 10¹⁰ to 10²¹, and the many in the middle decide.
- **No reason for greatest from this.**

**341. Adding over all successions, with borrowed weights.** *(Calculation; borrowed, from memory)*
- Weights from the causal-set literature (Johnston, from memory; one space dimension): every succession of places, direct steps or not, contributes ½ per step and −m²/density per place passed.
- Sum from O to a place at rest a duration τ later, m = 4:

| τ | sum over successions | ½ J₀(mτ) |
|---|---|---|
| 0.30 | 0.341 ± 0.007 | 0.336 |
| 0.60 | 0.015 ± 0.006 | 0.001 |
| 0.90 | −0.193 ± 0.003 | −0.196 |
| 1.20 | −0.138 ± 0.009 | −0.120 |
| 1.38 | −0.009 ± 0.009 | 0.000 |
| 1.60 | 0.126 ± 0.009 | 0.122 |
| 2.00 | 0.090 ± 0.005 | 0.086 |

- The sum swings through zero and back at the rate m per unit of the budget's duration. That is the known spreading of a pattern of rest rate m from a point: standard physics by another route.
- **No succession is singled out.** The turning comes from how many successions there are of each length, and that is fixed by the number of places between. The successions that matter have about mτ/2 steps, whatever the density: far fewer than the greatest.
- Each succession contributes a plain positive or negative number. **A single succession carries no turning at all.** The turning exists only in the sum.

**342. What the two investigations say, kept apart.** *(Deduction)*
- *Description (337–339):* duration of a specified route is a sum over its steps. Greatest and least survive; averages do not. Greatest is then a fit.
- *All successions (340–341):* gives no reason for greatest. With suitable weights it gives the budget's turning with no route's duration used at all.
- **They pull in different directions about what is basic.** The first makes a route's duration basic and needs a rule to pick the route. The second makes the sum basic and has no use for a route's duration.
  *Allen, exchange 61: "I don't accept the choice between a route's duration and the sum over all successions. Keep both available." Both kept. The question of which is basic is not pressed.*
- A tension with R84 worth stating: under result 341, "turning along a given route" is not defined for a single succession. R84 would then be about coarse routes only, where many successions lie within each leg. Result 333's three-figure agreement was in that regime.
- The weights of result 341 are borrowed, contain the rest rate m by hand, and are for one space dimension. Nothing in CO supplies them yet.

**343. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Used: R82, R84, even scatter as test arrangement, possible events.
- **Is the description test fair to number?** Number could be kept by forbidding descriptions finer than some grain. That is a rule made to save it. Not adopted.
- **Does "mean" fail by much?** 46.33 against 45.19 (2.5%) at a place on a greatest succession. Small, but not exact, and exactness is what the requirement asks.
- **Could least be right and the budget recovered otherwise?** Least does not grow with duration. No.
- **Is result 341 an accident of one dimension?** Not checked. From memory the three-dimensional version uses direct steps only and different weights.
- **Space and time are taken for granted** in every scatter here.

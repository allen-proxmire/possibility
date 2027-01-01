# 59 · Value and rate of change

Supports RESULTS 352–358. Rules: R65, R85 (borrowed), R86 (identified).

## 1. GPT's construction

One sharp emission. For each spatial frequency keep the response and its rate of change. With w = √(k² + m²), the pair (w × value, rate) has length exactly 1 and angle wt. Verified for k = 0, 3, 7. No persisting source needed.

## 2. Same values now, different later

**Picture.** A photograph of a wave on a string doesn't say which way it is travelling. Two strings can look identical in the photograph and do different things next.

| rates now | mean place at time 4 |
|---|---|
| as for rightward | +3.32 |
| as for leftward | −3.32 |
| zero | 0 |

In a web: values at one moment's places are not enough because successions step over them.

## 3. What history-independence requires

Everything the past can still influence is carried by the present (R65). So the present is not the values alone. It includes how they are changing, or what is in passage.

- CO: the present must be complete.
- Borrowed rule: values are not complete; value and rate are.

## 4. What conservation fixes

For one frequency, the only total made from squares and products of value and rate that stays constant is (w × value)² + rate². So the two are components of one arrow turning at w. It turns one way for every frequency, because rate is the rate of change of value.

Not fixed: how frequencies are weighted against each other (factor 1 and factor 1/w both conserved).

## 5. What needed adding

A present across all places; splitting into frequencies; that the conserved total is made of squares and products; the rest rate; a direction of time.

---

## Full record: results 352–358

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

---

## Value and rate of change (exchange 62)

**352. GPT's construction, verified.** *(Calculation; from the borrowed rule's smooth limit; corrects result 350)*
- One sharp emission. For a spatial frequency k, add the response over places with that frequency to get a value V, and take its rate of change R. With w = √(k² + m²):

| k | time | wV | R | (wV)² + R² | angle of the pair, against wt |
|---|---|---|---|---|---|
| 0 | 0.4 | 0.9996 | −0.0292 | 1.0000 | 1.6000, 1.6000 |
| 0 | 1.2 | −0.9962 | 0.0875 | 1.0000 | 4.8000, 4.8000 |
| 3 | 0.8 | −0.7568 | −0.6536 | 1.0000 | 4.0000, 4.0000 |
| 3 | 2.0 | −0.5440 | −0.8391 | 1.0000 | 3.7168, 3.7168 |
| 7 | 1.2 | −0.2473 | −0.9689 | 1.0000 | 3.3915, 3.3915 |

- The pair has constant length and turns at the rate w, from the instant of emission. **No persisting source.** Computed independently, by summing the smooth response over places and differencing in time.
- So result 350's "a source that persists and turns" was sufficient but not necessary. What supplies the second component is the response's own rate of change.
- This used the smooth limit of the borrowed rule, not a web.

**353. Identical present values, different futures.** *(Calculation; borrowed rule)*
- Three patterns with exactly the same value at every place now, and nothing feeding them. They differ only in present rates of change.

| rates of change now | mean place at time 0, 2, 4 | value at place +3 at time 4 |
|---|---|---|
| as for a pattern going right | 0, 1.66, 3.32 | −0.174 |
| as for a pattern going left | 0, −1.66, −3.32 | −0.006 |
| all zero | 0, 0, 0 | −0.090 |

- **Yes.** Identical present values everywhere, sources gone, different later behaviour.
- In a web the same thing appears without any rate of change: values at the places of one moment do not determine what follows, because successions step over those places (result 323: 63–81% of direct relationships jump over). What is missing from "the values now" is what is in passage across now.

**354. What history-independence then requires.** *(Deduction: R65 with result 353)*
- R65 (Allen): "everything the past can still influence is carried by the present." Two patterns that will behave differently are therefore different now.
- So under the borrowed rule the present pattern is not the values alone. It includes whatever further distinguishes those three: in the smooth description, **how the values are changing**; in a web, the contributions in passage.
- **What follows from CO:** that the present must be complete (R65). CO alone does not say the values are incomplete. With arrows (exchanges 30–35) the present arrows already determine what follows.
- **What follows from the borrowed rule:** that one number per place is not complete, and that value with rate of change is.
- **Together:** at each place the present pattern has two quantities. That is the two-ness the earliest results needed (one angle), reached by a second way. Exchange 34 reached it from a device acting the same whenever used. Not counted twice: one explanation is enough, and which is basic is open.
- *A caution.* "How it is changing" presupposes time. The web's version, what is in passage, does not. If time is to come from becoming, the second wording is the safer.

**355. Does conservation fix how the two combine?** *(Deduction + Calculation)*
- For one frequency, value V and rate R evolve freely. Take any total built from squares and products: aV² + 2bVR + cR².

| a, b, c | at times 0, 0.3, 0.6, 0.9 |
|---|---|
| w², 0, 1 | 29.000, 29.000, 29.000, 29.000 |
| 1, 0, 1 | 5.000, 23.704, 8.084, 20.308 |
| w², 1, 1 | 33.000, 24.447, 34.014, 23.625 |
| w², 0, 2 | 33.000, 52.484, 36.212, 48.946 |

- Requiring the total not to change forces b = 0 and a = w²c. **The only conserved combination is (wV)² + R², up to an overall factor.** (The rate of change of the general total is 2(a − cw²)VR + 2b(R² − w²V²), which vanishes for all V, R only then.)
- So, for each frequency: **yes.** Conservation determines that value and rate combine as the two components of one arrow, (wV, R), with the value weighted by the turning rate. The arrow has constant length and turns at rate w.
- Values alone are not conserved in general:

| pattern with rates all zero | times 0, 0.1, 0.2, 0.3, 0.4 |
|---|---|
| total of value squared | 1.77, 1.00, 0.03, 0.56, 1.64 |
| total of rate squared | 0, 40.5, 90.7, 62.6, 6.6 |
| each frequency's (wV)² + R², summed | 92.389 throughout |

**356. One sense of turning.** *(Deduction)*
- The pair (wV, R) turns the same way for every frequency, because R is the rate of change of V. Reversing the sense would mean R is minus the rate of change.
- So the common sense of turning, left open in exchange 34, comes here from what "rate of change" means. It is tied to the direction of time. Whether that is an explanation or a relabelling depends on where the direction of time comes from. Open.

**357. What conservation does not fix.** *(Deduction + Calculation)*
- **The weighting between frequencies.** Any factor depending on the frequency may multiply each (wV)² + R², and the total is still conserved. Two examples, both constant in the check: the factor 1 (92.389, the energy) and the factor 1/w (12.786).
- Which of these is "the odds" is not settled by conservation. Believed, from memory: only the 1/w weighting gives a total that every observer agrees on, so R80 would select it. Not checked.
- **The arrow at a place.** The pair at a place is (value, rate), local. The arrow whose square is the odds weights each frequency differently, so at a place it is not simply (value, rate) there. For slow patterns, where every w is close to m, it is: (m × value, rate), turning at the rest rate. That is R71's surviving part.
- **The splitting into frequencies** itself needs a present and places all alike (R86 a, b).

**358. Kept separate, as asked; and attempts to break.** *(Accounting + Deduction)*

| | follows from CO | follows from the borrowed rule | needs adding |
|---|---|---|---|
| the present must determine what follows | R65 | | |
| values alone do not | | result 353 | |
| value and rate together do | | result 352 | a present; "rate" (time) |
| they form one arrow per frequency | adding and squares (R19, the square rule); conservation (on trial) | free evolution of each frequency | splitting into frequencies |
| one sense of turning | | from rate of change | a direction of time |
| weighting between frequencies | perhaps R80 | | not fixed by conservation |
| the rest rate | | | by hand |

- **Is result 353 only a feature of this rule?** Yes. A rule giving arrows directly would not have it. It is the borrowed rule's own gap, and R65 says how to fill it.
- **Could a third quantity be needed too?** Not under this rule: value and rate at one moment fix everything after (result 352, and the free evolution used in 353).
- **Is "conserved quadratic" assumed?** Yes (R86 c). A conserved total not built from squares and products is not excluded by anything here.
- **Does a sharp emission remain available?** Yes (Allen). It supplies the pair.
- The weights are not derived, and the stopping of possibility is not taken up, as directed.

# 38 · Two connected places

Supports RESULTS 205–211. Rules used: R7, R13, R30, R33, R48, R62, R68, R70, R71. No rule is added.

## The picture

A thing can be at place 1 or place 2 and can pass between them. Its two steady patterns are "both places alike" (agreeing, slower) and "both places opposed" (opposing, faster). Either way, the odds of each place are even.

An interaction settles where the thing is.

Allen's supposition would have the faster pattern commit more often.

## 1. Three attempts (result 206)

**Attempt 1: keep the chance in the form of odds.**

| pattern | found at 1 | found at 2 |
|---|---|---|
| agreeing | 0.0450 | 0.0450 |
| opposing | 0.0550 | 0.0550 |
| wholly at 1 | 0.0997 | 0.00025 |
| wholly at 2 | 0.00025 | 0.0997 |

The faster commits more. But a thing wholly at one place is sometimes found at the other.

**Attempt 2: forbid that.**

Then each outcome's rate is a fixed number times the odds of that place. Agreeing and opposing commit equally often.

**Attempt 3: rate from the pattern's turning, place from its location odds.**

Outcomes fine. But a distant partner who leaves the thing as "agreeing or opposing" or as "at 1 or at 2" changes what the thing later shows: 0.5050 against 0.5000.

| | no signalling | no empty place | faster commits more |
|---|---|---|---|
| attempt 1 | yes | **no** | yes |
| attempt 2 | yes | yes | **no** |
| attempt 3 | **no** | yes | yes |

## 2. Where it breaks (result 207)

A place has no turning rate. A thing at place 1 is the slower and the faster pattern added together. The rate is a property of patterns; the outcome is a place. A rate that differs between patterns cannot be pinned to places.

It works only when each alternative has a rate of its own.

## 3. The energy cost (result 208)

| start | found at either place | energy change |
|---|---|---|
| agreeing (lowest) | every time | + half the difference |
| opposing | every time | − half the difference |

For the lowest pattern there is no averaging out. Every settlement costs.

In open space, placing a proton to within 10⁻⁷ m costs at least 5 × 10⁻¹⁰ eV.

After being found at one place, the thing starts passing to the other again.

## 4. Whose turning (result 209)

| candidate | compatible |
|---|---|
| the settled pattern's own differences of turning | no |
| the thing's turning at rest (its mass) | yes |
| the responder's turning | yes |
| the interaction's energy at each place | yes |

The interaction's energy is the only one that is a property of the alternatives themselves.

## 5. Trying to break the break (result 211)

- Fuzzy places do not help: the admixture is fixed by the thing's energies, not by the interaction.
- Disconnected places give nothing to test.
- The effect is minute. It is still a thing found where it could not be.

---

## Full record: results 205–211

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**205. Two connected places: the test.** *(Setup, as Allen specified in exchange 41)*
- Two places a thing can pass between. The agreeing pattern (both places alike) and the opposing pattern (both places opposed) each have even odds for the two places. They turn at different rates, the agreeing one slower: 9 and 11 in the computation.
- An interaction settles location: the outcome is "found at place 1" or "found at place 2."
- Question: can the faster pattern commit more often, with no signalling and never finding the thing at an empty place?

**206. No. Three ways of trying, each failing differently.** *(Calculation + Deduction)*
- **Version 1: the chance has the form of odds, and the total rate is proportional to the pattern's turning.** No signalling, by result 198. The form then forces what each outcome responds to: "found at place 1" must respond mostly to place 1 and slightly, in the opposite sense, to place 2.

| pattern | found at 1 | found at 2 | total |
|---|---|---|---|
| agreeing (rate 9) | 0.0450 | 0.0450 | 0.090 |
| opposing (rate 11) | 0.0550 | 0.0550 | 0.110 |
| wholly at place 1 | 0.0997 | **0.00025** | 0.100 |
| wholly at place 2 | **0.00025** | 0.0997 | 0.100 |

  The totals and the individual outcomes for the two spread patterns are as wanted. But **a thing wholly at one place is sometimes found at the other, where it had no odds of being.** The rate of that is the chance constant × (difference of rates)² ÷ (16 × mean rate). It breaks the oldest rule: no total, no odds (R7, R13).
- **Version 2: never find the thing at an empty place.** Then each outcome's rate must be a fixed number times the odds of that place, and nothing else. The agreeing and opposing patterns have the same location odds, so they **commit equally often.** Turning has no say.
- **Version 3: the rate is the pattern's own turning rate, and the place is chosen by the pattern's location odds.** Individual outcomes are right and no empty place is chosen. But the chance is no longer the odds of anything, and **a distant partner can signal:** leaving the thing as (agreeing or opposing), or as (at 1 or at 2), gives odds of then finding "agreeing" of 0.5050 against 0.5000. The signal is chance constant × difference of rates × time ÷ 4.
- So: no signalling, no empty place, and faster-commits-more cannot all hold. Any two can.

**207. Exactly where it breaks.** *(Deduction)*
- The supposition worked in result 201 because there the alternatives committed to were the single-rate components themselves. Each alternative had its own rate, and the rate could be attached to it.
- Here the alternatives are places, and a place has no turning rate of its own: a thing at one place is a sum of the slower and the faster pattern. The rate belongs to the pattern and the outcome belongs to the place, and the two do not fit together.
- General statement: **turning and the interaction can independently fix the rate and the alternatives only when each alternative has a definite turning rate.** Otherwise a rate that differs between patterns cannot be attached to outcomes without one of the three failures.
- Result 202 said turning cannot set the alternatives. This is stronger: when the interaction sets alternatives that are not single-rate, the pattern's turning cannot set the rate either.

**208. The energy cost of settling location.** *(Calculation)*
- Start with the lowest-energy pattern, the agreeing one. Settle its location. Found at place 1 or at place 2, its energy has risen by **half the difference** between the two rates, every time.
- For the opposing pattern the energy falls by the same amount, every time.
- So this is not a matter of conservation holding on average (result 204). For the lowest pattern every single settlement costs energy, and there is no run in which it is repaid. If energy is locally conserved (R48), something must supply it: the responder, or the interaction.
- The same in open space: a thing placed to within a spread s gains at least ħ² ÷ (8 m s²), because less room forces more travel (result 103).

| thing | placed to 10⁻⁷ m | placed to 10⁻⁹ m |
|---|---|---|
| electron | 10⁻⁶ eV | 0.0095 eV |
| proton | 5 × 10⁻¹⁰ eV | 5 × 10⁻⁶ eV |

- Small, never zero, and always the same sign for a thing at its lowest. A rule of commitment that settles location must say where this comes from.
- A second consequence: once settled at one place, the thing is no longer in a single-rate pattern. It begins to pass to the other place and back. The fact that it was found there stands (R26); its being there does not last.

**209. Whose turning should count?** *(Calculation + Deduction)*
- Tested against the requirement of result 206, version 2 (outcomes are places; never an empty place):

| whose turning sets the rate | compatible | agreeing and opposing commit |
|---|---|---|
| the pattern's own (differences between patterns) | **no** | at different rates |
| the thing's turning at rest, its mass, the same for every pattern | yes | equally |
| the responder's | yes | equally |
| the interaction's own energy at each place | yes | equally |

- **The pattern being settled:** only the part of its turning that is common to all its patterns can count. That is its mass. Differences of turning between patterns cannot. Speed is such a difference (a moving and a resting pattern turn differently, R30), so "moving things get fewer chances" is withdrawn for commitments to a place.
- **The responder:** its turning is a fixed number as far as the settled thing is concerned, so it is compatible. The same restriction then applies on its side: only what is common to the alternatives of the responder that are settled.
- **Something belonging to their interaction:** the interaction's energy is a function of the alternatives themselves (which place, which condition of the responder). It is attached to the outcomes by construction. It can differ from place to place without harm. It is not steerable from a distance. And it is where the energy of result 208 could come from.
- Not chosen among. All three compatible candidates are recorded. Nothing has been added to save the supposition.

**210. From existing rules, and what is assumed.** *(Accounting)*
- From existing rules: no total, no odds (R7, R13); the form a chance may take (R68); no signalling (R62); local conservation (R48); R30, R33.
- Assumed for the test: the outcomes are places; the settled thing is left at the place found (kept as it is); a distant partner is available (R66 a).
- Nothing new.

**211. Trying to break the break.** *(Deduction)*
- **Outcomes that are not sharp places.** If "found at 1" meant "mostly at 1," version 1's small admixture might be read as that. But the admixture has the opposite sense, and it is fixed by the thing's rates, not by the interaction. It would make what counts as a place depend on the pattern's energies. Not pursued.
- **Disconnected places.** If nothing passes between the places, the two patterns turn at the same rate and there is nothing to test. The break needs the connection.
- **A tiny effect.** The empty-place rate goes as the square of the rate difference over the mean rate. With rest turning in the mean it is minute. It is still a thing found where it could not be.
- **Could version 3's signal be undetectable?** It is proportional to the chance constant. Any non-zero constant gives a signal.
- **Is the mass version empty?** It makes the rate the same for every pattern of a thing, which is what version 2 requires. It still distinguishes things: heavier ones commit more readily. That much of result 201 survives.
- Verdict: the supposition breaks as stated, at a definite point. What survives is narrower.

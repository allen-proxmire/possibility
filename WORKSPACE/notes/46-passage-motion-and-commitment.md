# 46 · Passage, motion and commitment

Supports RESULTS 261–267. Rules used: R8, R10, R22, R27b, R61, R75. Candidate G19. The two questions are kept apart.

## Question 1: reversible processes

### The counterexample (result 261)

Three places in a ring. Going once round adds an angle, +1.2 in one arrangement and −1.2 in the other.

Rates of turning: identical.

| time | odds of places 1, 2, 3 with +1.2 | with −1.2 |
|---|---|---|
| 0.4 | 0.716, 0.195, 0.089 | 0.716, 0.089, 0.195 |
| 1.2 | 0.021, 0.956, 0.023 | 0.021, 0.023, 0.956 |

**Picture.** A roundabout with the same road lengths and the same speeds, driven clockwise or anticlockwise. Every journey takes the same time. Which exit you reach first differs.

Rates of turning do not fix which alternative passes to which.

### Adjusting each alternative (result 262)

| change to the arrangement | exposed by adjusting energies | changes passage |
|---|---|---|
| each alternative turned by its own angle | no | no |
| alternatives mixed | yes | yes |
| the mirror | no | yes |

### The conditional proof (result 263)

1. Every arrangement obeys the budget in every state of motion, adjusted or not.
2. Then the arrangement in motion can differ from the one at rest only by a relabelling of angles, or by a mirror.
3. A mirror cannot be reached without passing through arrangements that differ.
4. Motion changes continuously.
5. So only a relabelling. Passage odds unchanged.

### Is the condition justified? (result 264)

| needed | supplied by |
|---|---|
| each alternative can be adjusted alone | R8: a delay on one route; R22: an alternative can be responded to alone |
| by a fixed amount | R75, with the other alternatives closed off |
| continuity | R10 |

Not a numbered rule: that an alternative can be closed off. And R8 was fitted to one experiment.

## Question 2: commitment

### Could its frequency reveal absolute motion? (result 265)

Yes. The budget is about turning. It says nothing of how often something becomes actual.

| speed | commitments per own turn: rate reckoned in own time | in an outside time |
|---|---|---|
| 0 | 0.001000 | 0.001000 |
| 0.6 | 0.001000 | 0.001250 |
| 0.9 | 0.001000 | 0.002294 |

A rate per unit of a time that belongs to no pattern would show.

A rate per turn of something involved would not. Every candidate so far is of that kind: the thing's mass, the responder's turning, the interaction's energy.

No rule requires it. G19 states it as a candidate.

## The two side by side (result 266)

| | reversible processes | commitment |
|---|---|---|
| excluded by | R75 with R8, R22, R10 | nothing on trial |
| loophole | the mirror | the chance is open |

---

## Full record: results 261–267

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**261. Identical turning rates, opposite passage.** *(Calculation; confirms the counterexample Allen reported from GPT)*
- Three places in a ring. Going once round adds an angle to a contribution: +1.2 in one arrangement, −1.2 in the other. (Rebuilt by Claude from Allen's description.)
- Rates of turning: −1.8421, 0.2466, 1.5956 in both. Identical.
- Started at place 1, odds of places (1, 2, 3):

| time | with +1.2 | with −1.2 |
|---|---|---|
| 0.4 | 0.716, 0.195, 0.089 | 0.716, 0.089, 0.195 |
| 0.8 | 0.211, 0.682, 0.107 | 0.211, 0.107, 0.682 |
| 1.2 | 0.021, 0.956, 0.023 | 0.021, 0.023, 0.956 |

- One goes round one way, the other the other way. Opposite observable passage with the same rates of turning.
- So Claude's general claim in result 259 (what changes no rate of turning cannot be observed) is false as stated. Rates of turning do not fix which alternatives pass to which.

**262. What separately adjustable energies can and cannot detect.** *(Calculation)*
- Suppose each alternative's energy can be raised or lowered by its own fixed amount, and the budget (R75) is required of every arrangement so adjusted. Four places, a random arrangement, three altered versions:

| altered version | same energies | same energies after adjusting | same passage odds |
|---|---|---|---|
| each alternative's contribution turned by its own angle | yes | yes | yes |
| alternatives mixed together | yes | **no** | no |
| every round trip reversed (the mirror arrangement) | yes | yes | **no** |

- Adjusting exposes any mixing of the alternatives: the adjusted energies come out different. It leaves two things undetected: turning each alternative's contribution by its own angle, which changes no passage odds and is a relabelling; and the mirror arrangement, which changes them.
- The three-place counterexample is the mirror case. With adjustments (0.3, −0.5, 0.9) its two versions still have identical energies.

**263. Continuous change cannot alter passage odds.** *(Deduction, borrowed theorem; confirms the conditional proof Allen reported)*
- Given: every arrangement obeys the budget in every state of motion (R75), including with each alternative's energy separately adjusted. Then every quantity built from the arrangement's energy table that those spectra can see is the same in every state of motion.
- Borrowed mathematics: two energy tables that agree in all of those are related either by turning each alternative's contribution by its own angle, or by that together with reversing every round trip. *From memory for the general case; evident for three places, where the tables' sizes and the cosine of the round-trip angle are fixed and only its sign is free.*
- The mirror arrangement cannot be reached continuously without passing through arrangements that differ. From +1.2 to −1.2 through 0.6, 0, −0.6 the adjusted energies change on the way (0.453, 0.756, 0.900, 0.756, 0.453 for the middle one).
- Motion changes continuously (R10). So the arrangement in any state of motion is the original with each alternative's contribution turned by its own angle. Passage odds between alternatives are unchanged.
- **So: no reversible process reveals absolute motion,** given the condition. What is left possible is a mirror difference, which continuous change of motion cannot produce.

**264. Can our existing rules justify the condition?** *(Deduction)*
- The condition: every alternative's energy can be independently adjusted by a fixed amount.
- **R8** (exchange 2): a delay can be put on one route. A delay on one route is an added turning on that alternative alone. It is the oldest device in the record, and every interference result since has used it.
- **R22:** the alternatives are those something is capable of responding to differently. An alternative that nothing could respond to by itself would not be one. A response to one alternative alone is an energy belonging to it alone.
- **"By a fixed amount":** the adjustment must itself be the same in every state of motion, or the argument is circular. Close off the other alternatives (as one closes a slit). The thing held at one alternative, with and without the adjustment, is a pair of arrangements whose rates of turning at rest differ by the adjustment. By R75 that difference does not depend on motion.
- So: **yes, conditionally.** R8 and R22 supply independent adjustment; R75 makes the amount fixed; R10 supplies continuity. One thing is used that is not a numbered rule: that an alternative can be closed off from the others.
- A gap: R8 was *fitted* to the two-slit experiment, and R22 says "capable." Neither proves that for every alternative of every arrangement a suitable adjustment exists in practice.

**265. Commitment: a separate question.** *(Deduction + Calculation)*
- Allen: "Could the frequency of commitment reveal absolute motion even if every reversible process obeys the budget? Keep those two questions distinct."
- **Yes, it could.** The budget, for free and composite patterns, is about turning. Turning is reversible. Nothing in it speaks of how often something becomes actual. R27b puts the opportunity in the interaction and leaves the chance open.
- Illustration. A thing that commits once per thousand of its own turns when at rest:

| speed | commitments per own turn, if the rate is reckoned in its own time | if reckoned in an outside time |
|---|---|---|
| 0 | 0.001000 | 0.001000 |
| 0.6 | 0.001000 | 0.001250 |
| 0.9 | 0.001000 | 0.002294 |
| 0.99 | 0.001000 | 0.007089 |

- If the rate is so many per unit of a time belonging to no pattern, a moving thing commits more often per turn of its own than a resting one. Counting commitments against one's own turns would reveal the motion. Every reversible process could obey the budget perfectly and this would still show.
- **What prevents it:** the frequency being a number per turn of something involved (G19). Then it slows with motion as everything else does.
- **No existing rule requires that.** But every candidate we have for what sets the rate is of that kind: the thing's mass, the responder's turning, the interaction's energy (result 209), each a rate of turning. So is Allen's "Perhaps turning determines how frequently something can commit." A rate tied to turning cannot reveal absolute motion. That is a reason for such candidates that was not used in proposing them.
- The **alternatives** committed to are a different matter from the frequency. Whether a preferred time ordering of distant commitments could show is already covered: joint odds do not depend on which is counted first (R61).

**266. The two questions kept apart.** *(Summary)*

| | reversible processes | commitment |
|---|---|---|
| what could reveal absolute motion | rates of turning; which alternative passes to which | how often commitments occur |
| excluded by | R75, with R8, R22, R10 (result 263) | nothing on trial |
| what would exclude it | — | the frequency reckoned in own turning (G19) |
| remaining loophole | a mirror difference, not reachable continuously | the chance itself is still open |

**267. Trying to break it.** *(Deduction)*
- **The borrowed theorem** in result 263 has exceptions for special tables, for instance where some alternatives do not pass to each other at all. Then more than a relabelling or a mirror may be hidden. Not examined. The three-place case is safe.
- **A mirror difference tied to motion.** Could reversing the direction of motion reverse every round trip? Passing through rest it would have to pass through arrangements with no sense of going round, whose adjusted energies differ. So only if the arrangement at rest has none.
- **Devices.** Passage odds are between alternatives. Odds at a device's exits depend on the device too. The device is an interaction and part of a larger arrangement, to which the same argument applies. Asserted, not checked.
- **Commitment costs energy** (result 208). Could the cost depend on motion? It is a difference of rates of turning of arrangements, so R75 covers it.
- **G19 with a rate per own turn is still a new constant.** It does not reveal motion. It is still unexplained.
- Verdict: for reversible processes, the conditional proof stands and its condition is supplied by existing rules, with gaps noted. For commitment, absolute motion could be revealed unless the frequency is tied to turning.

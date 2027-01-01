> **Historical archive.** State of this document before the reorganisation of 1 January 2027 (commit `7ce8c7f`). It may contain superseded conclusions; corrections are marked where they were made. Current position: [STATUS.md](../../STATUS.md). Links inside are as originally written, relative to the repository root.

---

## 10. Locality on trial; three propositions; plate, detector and a third case

**Allen:**

> Take locality on trial. I want to distinguish between a fact being irreversible, a fact being independent of future events, and a fact being determined entirely by local conditions. Those are three separate propositions.
>
> Also, something being capable of consequences doesn't necessarily exclude previous interactions contributing to its commitment.
>
> Go ahead with the plate and detector. But consider that a single photon could potentially determine something enormous. What physically distinguishes its capacity for consequences at the plate from its capacity at the detector?
>
> Once you've proposed a quantity, hold it fixed and test it against a third case that wasn't used to choose it.

**Recorded decisions**

- Locality is on trial (R24, formerly G2).
- Three propositions kept apart: irreversible (F1), independent of future events (F2), determined entirely by local conditions (F3). Only F3 is on trial.
- Capability does not exclude previous interactions contributing. Claude's condition "not on traces already made" was too strong and is corrected to "not on what happens afterwards."

**Claude**

- **The three propositions (result 26).** Entirely local implies independent of the future. The reverse fails. Irreversible follows from neither. Flagged a tension: if previous interactions contribute and what they affected has moved away, the commitment is independent of the future without being entirely local (Q18).
- **Plate and detector (result 27).** Allen's point stands: eventual consequences cannot be what differs. A photon at the plate may be headed for a detector wired to anything, and that depends on what lies ahead, so it is not local. What differs locally:
  - at the plate, the plate comes out the same either way and the difference stays in one carrier, the photon;
  - at the detector, the difference is copied into a very large number of charges, each alone telling the alternatives apart, powered by stored energy that earlier interactions put there.
  The capacity belongs to the photon together with its immediate surroundings.
- **The quantity (R25).** Multiplicity: the number of separate carriers present there and then, each of which alone tells the alternatives apart. Commitment past a threshold. Chosen to separate plate from detector, so those two earn it nothing.
- **Third case (result 28).** Cat states in a quantum processor: every qubit alone tells "all 0" from "all 1." 120 qubits, coherence certified. So a multiplicity of about 120 does not commit.
  - A bound: the threshold is above about 120.
  - No credit: a free threshold could have absorbed either outcome.
  - What it shows: a count may be the wrong quantity. In the processor the carriers are held still; in a detector each makes more.
- **Not adopted:** replacing the count by "multiplication that keeps going," which echoes Allen's "a consequence that can itself have consequences." That would be changing the rule after the test (Q19).

**Asked of Allen:** keep the count with an unknown threshold, or test the "keeps going" version against a fourth case; and whether "entirely local" or "independent of the future" is what he wants on trial, given that previous interactions may contribute.

---

## 11. The 120 qubits checked; a self-multiplying chain; the fourth case

**Allen:**

> Keep the plain count as a competing candidate. Test multiplication that keeps going against a fourth case, chosen in advance.
>
> Check how IBM actually prepared those 120 qubits. Wasn't the distinction multiplying during preparation?
>
> Also consider a chain that multiplies a distinction through its own internal interactions, without further external intervention. Would that necessarily commit?
>
> Take independence from the future as a working requirement. Keep entirely local determination on trial separately.

**Recorded decisions**

- The plain count (R25) is kept as a competing candidate.
- Independence from the future is a working requirement (R26).
- Entirely local determination (R24) stays on trial, separately.

**Claude**

- **The 120 qubits: Allen is right.** Checked against the paper. One root qubit is put in superposition and gates pass the distinction outward, breadth-first, through 18 layers. The distinction was multiplying during preparation. Claude's "the carriers are held still" was wrong about preparation. Also found: the root qubit was disentangled early and re-entangled at the end; only 28% of runs were kept; fidelity 0.56 means the relationship survived in part. So the experiment rules out a threshold below about 120 that commits every time, not a rule that commits by chance (results 28, 29).
- **The chain: no, not necessarily (result 30).** Calculation: a seed and N others with one fixed interaction, never switched. At time T all N carry the distinction, each alone telling. At 2T the same interaction has undone it and cancellation on the seed is complete. A nearest-neighbour chain of 4 returns to 93% unaided. Under the rules so far, self-multiplying can self-undo. A rule that makes it commit is an addition and predicts the return fails.
- **"Keeps going" split in two.** The future-tense form ("will keep going") is excluded by Allen's new requirement before any test (X13). The present-tense form ("is multiplying by its own interactions, whatever the count") was fixed as the candidate (X12).
- **Fourth case (result 31).** Fixed by structure: many separate carriers whose mutual interactions create the alternatives, then a check. Candidate predicts the relationship is gone; the plain count predicts it is intact. Outcome, 20 Rydberg atoms: intact. The candidate fails. Caveats: a uniform outside drive acted throughout; Claude knew of the experiment, so "in advance" means the prediction was fixed before the paper was checked.
- **What is left (result 32).** With independence from the future, a rule can use only what is present: a threshold or a chance on a present amount. The plain count is the one candidate standing, and it needs a number nothing in the picture supplies. That is the first addition not already in standard physics.

**Asked of Allen:** where the number should come from (Q22).

---

## 12. Three or more alternatives

**Allen:**

> Option 3. Leave the number open. But before moving on, test whether the count is mathematically consistent when there are three or more alternatives instead of two. Can different pairs of alternatives reach the commitment threshold independently while maintaining a consistent whole pattern? Can you test that without knowing the threshold?
>
> Also, independence from the future doesn't necessarily imply a threshold or a chance based on some present amount. Keep other possibilities open.

**Recorded decisions**

- The number is left open.
- Independence from the future is not to be read as selecting a kind of rule. Claude's conclusion in exchange 11 is corrected (result 32).

**Claude**

- **Yes, it can be tested without the threshold, and the sharp count fails.**
- The test (result 33): a rule that keeps some relationships in full and cuts others is consistent exactly when "kept" is transitive. It is consistent at every threshold exactly when the counts are tree-like: among any three alternatives, the two largest counts are equal.
- The failure (result 34): two detectors each responding weakly with n carriers. A: left fired. B: right fired. C: neither. A–B differ in 2n carriers, each differs from C in n. For any threshold above n and up to 2n the rule cuts A–B and keeps both links to C. One way of reading the arrangement then has odds of −14%. Such an arrangement exists for every threshold of 2 or more.
- So pairs do reach the threshold independently, and that is exactly what breaks the whole pattern.
- **What survives (result 35):**
  - commitment carrier by carrier, by chance (R27): consistent for any number of alternatives; the count becomes the number of chances;
  - commitment between blocks (R28): consistent, but an unlikely in-between alternative holds well-separated ones together.
- A repair tried and rejected: remove one of the pair, leave the third. It changes the third's odds.
- The plain count as stated is retired (X14), although Allen had asked to keep it as a competing candidate. Its two consistent descendants are recorded as Claude's, not ruled on.
- On the correction: R28 depends on the structure of the alternatives and not on an amount, which is one of the other possibilities Allen asked to keep open.
- Noted a possible link between carrier-by-carrier commitment and Allen's persistence lead (Q24). A maybe.

**Asked of Allen:** whether to keep R27 or R28; which lead to take up next.

---

## 13. Persistence of an isolated electron

**Allen:**

> Yes, take up persistence next. Leave the carrier-by-carrier candidate open without choosing a rate.
>
> Consider an isolated electron pattern between preparation and detection. Does its continued existence require repeated commitments? If so, what alternative is settled each time? If nothing is settled, what exactly persists?
>
> Also keep open the possibility that committing to existence doesn't necessarily mean committing to a particular location.

**Recorded decisions**

- R27 stays open with no rate chosen.
- "Committing to existence need not mean committing to a location" is kept open (G3).

**Claude**

- **Does continued existence require repeated commitments? No**, and under the trial rule R22 it cannot consist of them: an isolated pattern has no surroundings responding, so no alternative is on offer (result 37).
- **What would be settled each time?** Two candidates were tested.
  - *Location.* Ruled out by long-lived interference: atoms with routes up to 54 cm apart for about a second still interfered (result 36). Caveat recorded: that reading has been challenged and defended.
  - *Existence.* For a stable electron "it exists" has no rival, so settling it again changes nothing. Allowed, idle, undetectable (result 38).
- **Allen's possibility holds up.** The preparation is a fact. Given it, "there is an electron" must be true. No location must be. So existence is settled once, at preparation, without location. This comes straight from Allen's wording of R20.
- **A third case, where existence is open (result 40).** Things that can change or decay. If "still there?" were settled without pause they would never change: 64 settlings during a change leave 96% unchanged. Frequent checking does hold transitions back in experiment, and ordinary decay proceeds otherwise. So settling existence is a real act, and nature is not doing it continually.
- **What persists (result 39).** Settled: the preparation fact and what must be true given it. Open: the pattern. Conserved: the total, one electron's worth. This is Allen's conservation hunch (R14) doing a second job with nothing adjusted. Borrowed: that an electron's pattern never mixes into "no electron" (R29). Standard physics by our route.
- **A flag (Q27).** "Between preparation and detection" uses laboratory time. If time comes from becoming and nothing becomes for the isolated electron, it has no "between" of its own. Persistence may be a relationship between two facts and not a lasting through time. A maybe.
- **A neighbouring question (Q28).** The pattern's angle keeps turning though nothing commits. Is that what Allen means by becoming, in the shared-budget lead?

**Asked of Allen:** whether to take up time and the shared budget next.

---

## 14. Change without becoming; three conservations; the shared budget

**Allen:**

> Yes, take up time and the shared budget. But I don't yet equate turning with becoming. Becoming is possibility becoming actual.
>
> Can a pattern change without anything becoming actual? If so, what does it mean for a pattern to change when it has no time of its own?
>
> Also distinguish conservation of total probability from conservation of possibility and persistence of a particular pattern. We haven't established that they're the same thing.

**Recorded**

- "Becoming is possibility becoming actual." Becoming means commitment.
- Turning is not equated with becoming (G4).
- Conservation of total probability, conservation of possibility, and persistence of a particular pattern are kept as three things. Claude's phrase in exchange 13, "your conservation hunch does a second job," is corrected: the job belongs to conservation of total probability (R14).

**Claude**

- **Can a pattern change without anything becoming actual? Yes (result 42).** We already rely on it: lengthen a delay and the odds at the spot slide from high to zero with nothing committing. What changes is only the relationships among the possibilities. If the whole pattern turns together nothing observable changes.
- **What that change means with no time of its own (result 43).** Three readings with identical odds:
  1. borrowed time: the pattern as a function of laboratory time;
  2. a relation between two facts: the pattern does not change; a commitment further off has different odds;
  3. a relationship inside a larger unchanging pattern: tie the electron to a clock. Calculation: the whole pattern is exactly unchanged, yet given the clock's reading the electron's odds run 100%, 85%, 50%, 15%, 0%.
  In 2 and 3 a time is fixed only when something becomes actual. That fits Allen's hunch without equating turning with becoming. None adopted.
- **The three conservations (result 41).** Total probability is R14. A particular pattern's persistence needs more: gradual linear mixing and isolation; and a commitment keeps the total while narrowing the pattern. One deduction: linear mixing that conserves every pattern's total also conserves how different any two patterns are. A commitment does not: two different patterns can become one. Three candidate meanings of "possibility is conserved" listed; none adopted; Allen's own remains undefined.
- **The shared budget (results 44, 45).** In known physics the budget is between travel and *turning*: at rest all turning, at light speed none. Since Allen does not equate turning with becoming, this is not yet his picture. Becoming follows the budget only in clocks, where ticks are facts paced by turning.
- **A definite rule, held fixed and tested (R30).** Turning along a route = (mass × c² ÷ ħ) × √(time² − distance² ÷ c²). Chosen from slow-running moving clocks and from mass turning at rest. Test not used to choose it: matter's wavelength. Predicted 1.67 ångström for an electron given 54 volts; Davisson and Germer measured 1.65. Honest weight: de Broglie's own argument, borrowed from relativity, with three measured numbers. The first measured inputs in the investigation.

**Asked of Allen:** what he means by possibility being conserved; whether becoming itself shares the budget; whether to take R30 on trial.

---

## 15. Conservation of possibility defined; lifetime against speed

**Allen:**

> By conservation I mean that becoming actual doesn't consume underlying possibility. Possibility returns. History accumulates. Whether there is a measurable quantity of possibility is open.
>
> Yes, take the turning rule on trial. Keep becoming in the shared-budget investigation. Perhaps turning determines how frequently something can commit, without every turn being a commitment.
>
> I'd like to investigate whether the same rule that governs turning can govern the timing of actual events. Try an unstable particle travelling at different speeds. Can we account for its changing lifetime without independently specifying that its decay follows proper time?

**Recorded**

- Conservation of possibility, in Allen's words, as above. Recorded under R14 as C2. Not yet a rule.
- The turning rule R30 is on trial.
- "Perhaps turning determines how frequently something can commit, without every turn being a commitment." Kept as a *perhaps* (G5).

**Claude**

- **Yes: the changing lifetime follows from the turning rule, with nothing said about decay and speed.**
- **Step 1 (result 46).** Any steady mixing of a pattern is the same as its components each turning at its own rate (borrowed mathematics, R31). If they all turn at one rate nothing observable changes. So all change without becoming is unequal turning.
- **Step 2 (result 47).** A stable thing has one turning rate. An unstable thing has a spread. Its components drift out of step and the odds of finding it as it was fall away. The lifetime at rest is 1 ÷ spread. That lifetime is a measured input.
- **Step 3 (result 48).** Apply R30 to each component along the same route. Every component is slowed by the same factor, so the drift is slowed by that factor, and the lifetime grows by 1 ÷ √(1 − v²/c²). Calculated at five speeds; identical each time.
- **Test, not used to choose the rule.** Muons circling at 0.9994 of light speed: predicted 64.44 microseconds, measured 64.419 ± 0.058 (Bailey et al. 1977).
- **Limits (result 49).** Not circular provided the clocks used to choose R30 were ones that count turning, not decays. Components were given the same route, which was a choice; the alternative differs by an unmeasurably small amount. The ring needed "turning adds up along a bending route." The lifetime at rest and the moment of any one decay are not explained. Standard physics by our route.
- **On Allen's perhaps (result 50).** Supported in a specific form: unequal turning sets the odds of when a change can become actual. Not every turn is a commitment; equal turning never leads to one. So the timing of actual events inherits the budget wherever a pattern changes by itself. Extreme case: no mass, no turning along its own route, so nothing about it can become actual in flight. Neutrinos changing type in flight is taken to show they have mass, as this requires.
- **A possible link (Q33).** "Possibility returns" may be the reason the odds total one again after each commitment, which Claude had called bookkeeping. A maybe.

**Asked of Allen:** whether to take the three additions (R31–R33) on trial; whether to work backward next from light bending near a mass.

---

## 16. Light bending, worked backward; the extra travel time

**Allen:**

> Yes, take the additions on trial. Keep the distinction between changing, decaying and becoming actual explicit. Unequal turning alone can also produce a stable oscillating pattern.
>
> Go ahead with light bending. If light has no turning along its route, what determines its route? Work backward from the observed bending and identify what additional qualities possibility or space must possess.
>
> Once you've established a rule, hold it fixed and see whether it also accounts for the additional travel time of light passing near a mass.
>
> I'm particularly interested in whether clean Claude encounters the same difficulties we did with the relationship between clocks, space and gravity.

**Recorded**

- R31, R32 and R33 are on trial.
- Changing, decaying and becoming actual are kept as three things. Claude's "an unstable thing is a spread of turning rates" is corrected: two rates oscillate for ever; decay needs a continuous spread; neither is a becoming (result 51).

**Claude**

- **What fixes light's route (result 52).** The turning rule is silent: with no mass it gives zero along every route. What does the work: light carries its source's angle unchanged, routes of different travel time deliver that angle from different moments, and neighbouring routes reinforce only where the travel time does not change from one to the next. Light takes the route of stationary travel time. Added: R34.
- **Matter first (result 53).** Matter takes the route of stationary turning. If turning is slower nearer a mass by GM ÷ (r c²), things fall as observed. That was chosen to match falling (R36). Not used to choose it: clocks at different heights run at different rates, as observed.
- **The bending, backward (result 54).** 1.75 seconds of arc needs light slowed by 2GM ÷ (r c²). Slowed turning supplies exactly half, 0.875, Einstein's 1911 value. Space must supply the rest: more distance near a mass, by the same fraction (R37). Qualities needed: slower turning near a mass; more distance near a mass; the two equal.
- **Held fixed: the travel time (result 55).** Predicted 262 microseconds there and back for the Cassini geometry; 131 with slowed turning only. Measured: agreement with the full value to about 2 parts in 100,000. Limit on the credit: bending and delay both read the same slowing of light.
- **Difficulties met (result 56).** The turning rule is silent for light. Slowed turning alone gives exactly half. The space quality is invisible to slow matter, so it had to be chosen from the bending itself. Nothing makes the two qualities equal. "Slower near a mass" needs a far-off standard, and it is unclear whose time that is if time comes from becoming. Why a mass does this is untouched. The rules stop at first order.
- Claude said it cannot tell whether these match the difficulties Allen met before, having not seen that work.
- Offered a guess for the equality, marked as shaped by the answer and not adopted: a mass shifts the budget from turning to travel.

**Asked of Allen:** whether to take R34, R36, R37 on trial; whether to pursue why the two qualities are equal.

---

## 17. The budget idea pursued and tested to breaking; what distance is

**Allen:**

> Yes, take the three additions on trial. Keep the equality of slowing and stretching marked as fitted to observation.
>
> Pursue your budget idea. I'm particularly interested in whether the relationship between travel and turning in motion and the relationship between distance and turning in gravity could have the same underlying cause.
>
> Try to break it. Could the earlier rules accommodate space gaining twice what turning loses, or half as much? What independently motivated assumption would exclude those possibilities?
>
> Also, what actually constitutes distance in this picture?

**Recorded**

- R34, R36 and R37 are on trial.
- The equality of slowing and stretching stays marked as fitted to observation (G6).

**Claude**

- **Could the earlier rules accommodate twice, or half? Yes (result 57).** Falling and clocks depend only on the time quality. Bending would be 2.63″ or 1.31″, the delay 393 or 196 microseconds. Only observation picks "equal."
- **Something that was not put in (result 58).** A clock held still near a mass is slowed by exactly the factor of a clock moving at the speed with which a free faller passes it. This holds for any form of the time quality. So motion's budget and gravity's time quality already share a cause.
- **The idea made definite (R38, result 59).** A thing held still near a mass is like a thing in motion at the fall speed, relative to the freely falling. Then its rods shorten by the same factor that slows its clocks, so space gains exactly what turning loses. The equality would come from the budget of motion itself.
- **Broken as a derivation (result 60).** In a uniform pull with no mass, clocks at different heights differ and result 58 holds, but space is not stretched. The reasoning gives the wrong answer there. It needs a further clause: the frames that see plain space are those falling from rest far from all masses. That is an assumption. The idea is the known Lenz–Schiff argument and this is Rindler's known counterexample. So no independently forced exclusion was found. The equality stays fitted.
- **Yet as a postulate it passes a test (result 61).** R38 fixes the exact form of the slowing, which the first-order rules could not. Mercury's orbit depends on it: predicted 42.98 seconds of arc a century, observed 42.98. Two other forms that agree for falling and clocks give 35.82 and 28.65. Caveats: it needs the fall speed to be exactly Newton's, and Claude knew the established answer.
- **What constitutes distance (result 62).** In the rules so far, nothing. It was taken for granted. The one definition the rules can supply: light travels without turning, so distance is light's there-and-back time counted in turns of a clock kept here. That puts distance in the same currency as time, and gives "more distance near a mass" a meaning without a far-off ruler: the distance between two rings around a mass exceeds what their circumferences imply. It presupposes that there are places. Candidate G7, not adopted.

**Asked of Allen:** whether to keep R38 as a postulate on trial; whether to take "distance is light time" on trial; what picks out the fallers that see plain space.

*(Allen's next message repeated exchange 17's by mistake. Claude pointed that out and summarized. Allen: "my bad.")*

---

## 18. Natural passage; which fallers; why exactly Newton's

**Allen:**

> Yes, keep one cause on trial. Take distance as light time on trial, being explicit about whose clock is used.
>
> My picture of space is that it may consist of the relationships through which possibility can pass. Perhaps free fall is the natural passage of a pattern through those relationships, and being held still is interference with that passage.
>
> Investigate whether that supplies any reason to select the particular fallers who see plain space. Also, what could independently require their fall speed to be exactly Newtonian? Keep those two questions separate.

**Recorded**

- "One cause" (R38) is on trial, as a postulate.
- Distance as light time is on trial (R39), with the clock named.
- Allen's picture of space and of free fall is recorded as his, with its *may* and *perhaps* (G8).
- The two questions are kept separate: results 63–65 and result 66.

**Claude**

*Whose clock (result 67).* Three clocks give three descriptions. A clock held still: light at c, space stretched. A clock in free fall from rest far away: light at c, space plain. A far-off clock: light appears slowed. At the Sun's edge two rings whose circumferences differ by 2π km are 1 km plus 2.1 mm apart by the first, 1 km by the second.

*Question one: which fallers.*

- **Free against held is not the dividing line (result 63).** A ball at the top of its flight is free and, for that moment, is no different from a thing held beside it. Free things at one place differ among themselves. So the picture as stated does not select.
- **But the family can be picked out far away (result 64).** Among round families of free fallers, only the one at mutual rest far away sees plain space, and the others are not plain even far away, because things converging from all sides are not at rest with one another. So: take the family that forms plain space far away. This does not use the answer near the mass. (R40.)
- **What the picture supplies and does not (result 65).** It says where to look: among natural passers. It does not say why natural passage keeps the space plain all the way in; that is still assumed. It gives no standard where there is no far plain region. And for a spinning mass no such family exists at all.
- A pointer from our own work: result 58, which was derived, is an identity about exactly this family.

*Question two: why exactly Newton's (result 66).*

- "Exactly Newton's escape speed" is the same as "the inverse-square law is exact in the faller's own time." (R41.)
- Exact in a held thing's terms gives a different form of slowing, and Mercury 35.82 or 28.65 against 42.98 observed.
- A candidate requirement: the mass's influence spreads evenly over spheres with nothing gained or lost in empty space, and the reckoning in which that is exact is free fall's own.
- This is a separate assumption from the first. Either can be held without the other.

*Common thread, noted and not relied on.* Both answers give priority to natural passage: plain space belongs to a family of free fallers, and the exact law belongs to free fall's own reckoning. That matches Allen's picture. It organizes the two results and derives neither. Claude knew the established answers in both cases.

**Asked of Allen:** whether to take R40 and R41 on trial, separately; and that the remaining assumption is why natural passage would keep space plain.

---

## 19. Speed independence

**Allen:**

> Yes, take both on trial. But before trying to explain why space stays plain, consider two radial free fallers with different initial speeds.
>
> Suppose the mass's influence on natural passage is independent of how fast a pattern was already travelling. Require the radial acceleration, using circumference radius and each faller's own clock, to be the same at the same radius for both fallers.
>
> Does that make the assumption of plain falling space unnecessary? Can you derive anything from speed independence alone, before requiring the inverse-square law?
>
> Try to break it.

**Recorded**

- R40 and R41 are on trial, separately.
- Speed independence of the pull is recorded in Allen's words as R42, a supposition for investigation.

**Claude**

- **Does it make the assumption of plain falling space unnecessary? Yes (result 70).**
- **What follows from speed independence alone (results 69–71):**
  1. Space gains *exactly* what turning loses, at every depth. The pull on a faller has one part common to all and one part that grows with the faller's speed; the second vanishes exactly when stretching is the reciprocal of slowing. Twice and half make the pull depend on speed. Checked: with "equal" the pull is −0.010000 from rest, at 0.6 c and at 0.9 c; with "half" it runs −0.0126, −0.0165, −0.0424; with "twice," −0.0060, −0.0004, +0.0366.
  2. The fallers from rest far away then see plain space, whatever the form of the slowing. Derived, no longer assumed.
  3. Held-still rods shorten by the factor that slows held-still clocks. The rod half of "one cause," derived.
  Not obtained: how strong the pull is. That needs the inverse-square law (R41), kept separate.
- **What gives the supposition content (result 68).** A radial label for which the pull is speed-independent can always be invented. Allen's supposition is that the label is the circumference radius, with each faller's own clock.
- **Trying to break it (result 72).**
  - The rocket: no rings, so it cannot be stated there. Outside its scope. Not a counterexample, not support.
  - A far-off clock, or held-still rods, in place of what Allen specified: the pull then depends on speed even in the correct case. His wording is essential.
  - Inside matter it fails: a faster faller is pulled harder. So it is a statement about empty space around a mass.
  - A spinning mass is out of scope.
  - The evidence for it is the same bending of light it explains, since light is the fastest faller.
  - Known in established physics (Jacobson 2007).
  Verdict: not broken within its scope, which is narrower than "gravity."
- **Where the gravity rules stand (result 73).** Two assumptions, speed independence and the inverse-square law exact in a faller's own terms, replace four. The bending of light becomes a prediction and not a fit.
- The equality of slowing and stretching is left marked "fitted to observation," as Allen set it, with a note that R42 derives it.

**Asked of Allen:** whether to put R42 on trial; whether to change the marking of the equality; why the pull would not depend on speed, and why only in empty space.


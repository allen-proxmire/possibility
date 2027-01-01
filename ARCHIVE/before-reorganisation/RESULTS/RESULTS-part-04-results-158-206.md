> **Historical archive.** State of this document before the reorganisation of 1 January 2027 (commit `7ce8c7f`). It may contain superseded conclusions; corrections are marked where they were made. Current position: [STATUS.md](../../../STATUS.md). Links inside are as originally written, relative to the repository root.

**158. What protects the surviving relationship.** *(Deduction)*
- The relationship between 00 and 11 is kept when, and to the extent that, **nothing responds differently to route 0 and route 1.**
- By R22 the alternatives a commitment picks from are those the surroundings would respond to differently. The device responds differently to "2" and "not 2." If it responds identically to 0 and 1, no distinction between them exists anywhere, and there is nothing to act on their relationship.
- The three devices are three degrees of responding differently:
  - no difference: relationship untouched;
  - a difference of delay only, leaving no trace: the relationship is altered in a known way and A can undo it with a delay. Nothing is lost;
  - a difference that leaves a trace: a record. The relationship is no longer in the pair. It is in the pair together with the record (the faint record, result 21).
- Note that B already holds a full record of A's route, and the relationship between 00 and 11 survives all the same. A record held by a member of the relationship is part of it. A record held by something outside removes it from the pair.

**159. What the commitment itself must preserve.** *(Deduction + Calculation)*
- Separate the device's action (delays, records) from the bare settling of "2 or not 2." What must the bare settling preserve?
- Two tests, with unequal contributions (0.5, 0.3, 0.2) so that sizes can be seen:

| rule | B's unconditioned odds unchanged (R62) | same as settling A's exit directly (R63) |
|---|---|---|
| untouched | yes | yes |
| half-turn in one | yes | **no** |
| secret record | yes | **no** |
| sizes evened out | **no** | no |

- **Relative sizes** of the survivors are protected by Allen's requirement: evening them out changes B's route odds, with nothing done to B.
- **The relationship** between the survivors (their relative angle) is not protected by Allen's requirement: a half-turn or a hidden record passes it. It is protected by settling-in-stages (R63).
- So the bare commitment preserves, among the alternatives it leaves open: their relative sizes, their relationship to each other, and their relationships to other things. It removes the alternatives excluded by the fact and nothing else.
- Any half-turn or record is the device's doing and can be accounted for separately.

**160. When the other member is unrelated.** *(Calculation)*
- With B unrelated to A, B can test nothing, and only A's own later fringe tells: A's exit odds are (1, 0) untouched, (0, 1) with a half-turn, (½, ½) with a secret record.
- So the protection of the relationship does not depend on there being a partner. R63 does the work alone.

**161. What follows from existing rules, and what was added.** *(Accounting)*
- Existing: R20 ("What remains possible stays open"), R22, zero total zero odds, the square rule, R59, R61, the faint record.
- Added: R63 (settling in stages). R62 (Allen's requirement) used.
- R20 said the remaining possibilities stay open. It did not say in what form. R62 and R63 fix the form.

**162. Trying to break it.** *(Deduction)*
- **Can the pair tell a hidden record that has committed from one that has not?** No. Both give agreement half the time. Only an examination that includes the record could tell, and that is the question of where commitment happens, which remains the central gap.
- **Is "bare commitment" ever realised?** Every device does something. The claim is only that what a device does beyond settling can be stated separately, as delays and records, and that what is then left preserves the survivors. If some device's action could not be so separated, this would fail. Not shown impossible.
- **R63 may be too strong.** It forbids the commitment from doing anything not required. That is Allen's R20 made sharp, but it is an assumption about commitment, and commitment has no accepted rule (X6–X14). It should be read as: *if* commitment does only what R20 says.
- **Equal contributions hide the size test.** With equal sizes, "evening out" passes both tests. The unequal case is needed.
- **Three joint alternatives of one special form.** Not general.
- Verdict: not broken, conditional on R63.

**163. What the order rule permits, exactly.** *(Accounting)*
- R61 as on trial: for separated local operations that cannot influence one another, the joint odds are the same whichever is reckoned first, and for one commitment on each side they come from the joint totals.
- It permits: reckoning B's commitment first; and then describing A, given B's answer, as one pattern of its own (result 154), when B's commitment is complete.
- It does not, by itself, say anything about two commitments in succession on the same side. For those the "total" is not defined until one knows what the first leaves behind. That is the thing in question.

**164. B's exit first, then stages for A alone: the whole joint result is recovered.** *(Calculation)*
- Pair with contributions √0.5, √0.3, √0.2 on 00, 11, 22. A settles "2 or not 2," then its exit. B makes one complete commitment.
- Reckon B first. Given B's answer, A is one pattern. Apply settling in stages (R63) to A alone: its coarse commitment followed by its exit has the odds of the exit directly.
- Three devices for B; joint odds of (B's answer; A not on 2 and A's exit):

| B's device | B first, then stages for A alone | from the joint totals |
|---|---|---|
| recombine 0,1 | 0.3936 0.0064 0.0064 0.3936 0 0 | the same |
| recombine 1,2 | 0.25 0.25 0.075 0.075 0.075 0.075 | the same |
| recombine all three | 0.2624 0.0042 0.0064 0.3936 0.1312 0.0021 | the same |

- **Yes.** The entire joint result comes out, for every device of B's tried.
- By the order rule these are also the odds when A's coarse commitment is reckoned first. A pattern is fixed by its odds for every device. So what A's coarse commitment leaves of the pair is the part consistent with the fact, every relationship intact.
- So settling in stages need be assumed only for **one pattern alone.** For a linked pair it follows.

**165. Rival rules against it.** *(Calculation)*
- Reckoning A first with a proposed rule for what the coarse commitment leaves, compared with result 164:

| rule | B recombines 0,1 | B recombines 1,2 | B recombines all three |
|---|---|---|---|
| kept as it is | agrees | agrees | agrees |
| half-turn in one survivor | **differs** | agrees | **differs** |
| secret record | **differs** | agrees | **differs** |
| half-turn only if the answer was uncertain | **differs** | agrees | **differs** |

- B recombining 1 and 2 cannot see the relation between 0 and 1 at all, so every rule passes it. A device has to probe the relationship to test its protection.

**166. The two cases Allen asked for, and the weaker rule.** *(Calculation + Deduction)*
- **B's answer makes A's first answer certain.** B recombines 0 and 1: every answer of B's does so. Then the weaker rule R64 is enough: given B's answer, A's coarse question has a certain answer, so asking it changes nothing. The joint odds come out complete (0.3936 0.0064 0.0064 0.3936 0 0).
- **B's answer leaves A's first answer uncertain.** B recombines all three: two of its three answers leave A's coarse answer uncertain (odds 0.8 and 0.5). The weaker rule gives nothing for those. Settling in stages does.
- **Yet for this pair the weaker rule suffices after all.** B's devices of the first kind (all ways of recombining 0 and 1, with route 2 apart) already fix every joint odds given "not 2," and they show B is then never on route 2. A pattern is fixed by its odds for a complete set of devices, so the answers for B's other devices follow. *Deduction; uses that a pattern with no odds on an alternative has no relationships involving it.*
- The reason it works: B holds a complete record of A's coarse answer. So there is always a way of asking B first that makes A's question idle.
- Notably, the fourth rival (half-turn only if uncertain) obeys the weaker rule by construction, and is still excluded here: reckoned B first it does nothing, reckoned A first it adds a half-turn, and the order rule forbids the difference. **The order rule turns the certain case into a constraint on the uncertain one.**

**167. Where the weaker rule fails.** *(Calculation + Deduction)*
- A pattern with no partner holding a record: A alone on routes 0, 1, 2. Exit settled directly: 0.7873, 0.0127. Coarse commitment first, kept as it is: the same. With "half-turn only if the answer was uncertain": 0.0127, 0.7873.
- That rival obeys the weaker rule and the order rule (no answer of anyone's makes A's question idle, so neither ever applies). Only settling in stages excludes it.
- A repair: if what the commitment leaves is the same action on every pattern and preserves adding, the weaker rule suffices everywhere. A fixed action that leaves unchanged every pattern lying within routes 0 and 1 is, on those routes, no action at all (a half-turn in one fails at once: likeness 0 where 1 is required). But "preserves adding" for commitment itself is an assumption: R15 and R19 are about devices.
- So: **weaker rule + order rule** suffice when a partner holds a complete record. **Weaker rule + adding preserved** suffice always. **Settling in stages** suffices always and assumes most.

**168. Trying to break the argument.** *(Deduction)*
- **"Given B's answer, A is one pattern."** True only if B's commitment is complete. If B's is itself coarse, A is still linked, and the argument must be repeated. Not shown to terminate in general.
- **B is hypothetical.** The argument reckons B's commitment first whether or not B is ever examined. The order rule is about odds of things that do occur. If B is never examined, the argument still fixes the pair's pattern, because the pattern is defined by what would be found. This leans on "a pattern is fixed by its odds for every device."
- **Operations that can influence one another.** The order rule is on trial only where they cannot. A's two commitments can influence each other; B's is separate from both, which is all that is used.
- **The ideal commitment.** Everything is for the bare settling, with the device's delays and records accounted separately (Q80).
- **One pattern, one form.** Three joint alternatives in perfect correspondence. A pair with a partial record lies between results 166 and 167 and was not tried.
- Verdict: not broken. Settling in stages can be confined to single patterns; the weaker rule replaces it exactly when a complete record exists elsewhere.

**169. A distant partner can prepare the counterexample pattern exactly.** *(Calculation)*
- The rival of result 167: after the coarse commitment, a half-turn in one survivor, only when the answer was uncertain. It survived for a pattern with no partner.
- Allen asked (exchange 36) whether a distant partner, by choosing whether to read its route or recombine its routes, can conditionally prepare that same uncertain pattern.
- **Yes.** Split A's pattern into its part within routes 0 and 1 and its part on route 2. Link the first part to B's route 0 and the second to B's route 1.
  - **B reads its route:** A is left either wholly within routes 0, 1 (odds 0.8) or wholly on route 2 (odds 0.2). A's coarse answer is certain either way.
  - **B recombines its routes:** A is left, with odds ½, in exactly the pattern of the counterexample (0.7071, 0.5477, 0.4472), and with odds ½ in the same with route 2 reversed. A's coarse answer is uncertain either way.
- For 2,000 random patterns the conditionally prepared pattern equals the solitary one to 10⁻¹⁶. So this works for an arbitrary definite pattern.

**170. The rival then lets B signal.** *(Calculation)*
- A makes its coarse commitment and then observes its exits. A's odds, not sorted by B's answer:

| rule | B reads its route | B recombines | B can signal |
|---|---|---|---|
| kept as it is | 0.7873, 0.0127 | 0.7873, 0.0127 | no |
| half-turn if uncertain | 0.7873, 0.0127 | 0.0127, 0.7873 | **yes** |
| half-turn if uncertain *and prepared alone* | 0.7873, 0.0127 | 0.7873, 0.0127 | no |

- Under the rival, B's distant choice reverses what A sees. A can tell which choice B made without hearing B's answer. Excluded by no-signalling (R62).
- A family of rivals, altering one survivor by a degree t: the largest difference B can cause in A's later odds is 0 at t = 0, 0.0024 at 0.1, 0.064 at 0.5, 0.96 at a half-turn (2,000 random patterns and later devices each). Only "kept as it is" gives none.
- **The third row is the point.** A rule that adds the half-turn only for a pattern "prepared alone" cannot be caught: when B is involved it behaves, and when B is not there is no one to signal. It differs from the second rule only in treating one and the same present pattern differently according to its history.

**171. The argument, and what it requires.** *(Deduction)*
- For any definite pattern a of A, and the coarse question with answers "within" and "outside":
  1. a partner could have prepared a as in result 169 (R66 a);
  2. if B reads its route, A's answer is certain, so the commitment changes nothing (R64), and A's later odds are those of the "within" part of a;
  3. if B recombines, A is a or its mirror, with odds ½ each. Let the commitment leave whatever it leaves;
  4. B's choice must not alter A's unsorted odds (R62). So the average of what is left from a and from its mirror must be the "within" part of a, a definite pattern;
  5. a definite pattern is not an average of two different ones (R66 b). So what is left from a is exactly its "within" part: **kept as it is**;
  6. the same present pattern behaves the same however it arose (R65). So this holds for a prepared alone.
- **Does the argument require that identical present patterns behave identically regardless of preparation history? Yes.** Step 6 is that requirement, and result 170's third row shows nothing else supplies it.
- Also used: that A's pattern after B's complete commitment is the conditional one (R61, result 154), and the square rule for the odds of the coarse answer.

**172. Settling in stages can be retired as an independent assumption.** *(Deduction)*
- If the ideal commitment leaves the "within" part exactly, then settling the coarse answer and afterwards anything finer has the odds of the finer one directly. That is settling in stages (R63).
- So R63 follows from: the weaker rule (R64), no-signalling (R62), the order rule (R61), history-independence (R65), and R66.
- Count of what is assumed: R63 is replaced by R65 and R66, with R62 now used as a requirement in its own right and not only as a consequence. Whether that is a saving depends on R65. If R65 is part of what a pattern is, it is a saving. If R65 is a further physical assumption, one assumption about commitment has been traded for one about patterns.

**173. Is history-independence already implied by what a pattern is?** *(Deduction)*
- For devices it is on trial already: R15 says a device responds only to the total. Two different sets of routes with the same total are treated alike. The total carries no history.
- For odds it is on trial too: R13, a spot's odds depend on its own total.
- For what a commitment leaves, nothing so far says it. R20 says what a commitment settles, not that it acts on the present pattern alone.
- Two ways to regard it:
  - **as meaning:** a pattern is everything about present possibility that bears on what can happen. Then two things alike in every present respect that later behaved differently were not the same pattern, and R65 is true by the meaning of the word. The history rival is then a claim that patterns have a hidden part no device reveals;
  - **as physics:** history is facts ("History accumulates"), and facts can have consequences. A fact that a pattern was once linked could in principle bear on what happens to it. R65 says it does not, except through the present pattern.
- Claude's reading: the first, with the second as what would have to be true for it to fail. Not Claude's to settle.

**174. Trying to break it.** *(Deduction)*
- **The partner is imaginary.** For a pattern prepared alone, no B exists. The argument reasons about how the same pattern would behave had B prepared it, and carries the result over by R65. Without R65 it proves nothing about solitary patterns. With it, it does.
- **Availability (R66 a).** If some pattern could not be prepared at a distance even in principle, the argument would not reach it.
- **"Definite pattern" only.** A pattern that is itself still linked to something is handled by result 164, not here.
- **No-signalling as a requirement.** Allen's instruction is to count it as a consequence where it follows. Here it does not follow from anything else; it is doing independent work. Counted as a requirement.
- **Only one split of A's routes, three routes.** The construction does not depend on the number, but only this case was computed.
- **Preserving adding** was not assumed, as Allen directed. It comes out: "kept as it is" preserves adding. So Q82 is answered conditionally: yes, as a consequence.
- Verdict: not broken. Settling in stages is derivable. The price is R65.

**175. What binding means.** *(Definition, R67)*
- Bound: with no outside confinement, the separation stays confined for all time, while the whole is free to travel and spread.
- Related (result 142): the pair's pattern is not a product; odds do not multiply for every choice of local devices.
- These are defined independently. The questions are whether either implies the other.

**176. For independent patterns the centre and the separation are tied.** *(Deduction + Calculation)*
- If two patterns are independent, the spreads of their positions add. Then the spread of the centre and the spread of the separation are both made of the same two numbers, and
  (smaller mass share)² × spread of separation ≤ spread of centre ≤ (larger mass share)² × spread of separation.
  ("Spread" here is the variance.)
- Equal masses: the centre's spread must be **exactly a quarter** of the separation's. Masses 1 : 3: between 0.0625 and 0.5625. Masses 1 : 1836: up to 0.9989.
- In every case: an independent pair's centre is placed more sharply than its separation.
- Uses only: independence (R60) and that spreads of independent things add.

**177. Bound and completely independent: only for an instant.** *(Calculation)*
- A bound pair, equal masses, no outside confinement. The centre is free, so it spreads (R30, R52). The separation is held. Centre started with exactly the quarter that independence needs:

| time | spread of centre | spread of separation | relationship |
|---|---|---|---|
| 0 | 0.25 | 1.00 | 0.000 |
| 1 | 0.50 | 1.00 | 0.106 |
| 2 | 1.25 | 1.00 | 0.293 |
| 4 | 4.25 | 1.00 | 0.553 |
| 8 | 16.25 | 1.00 | 0.758 |

- Started with any other spread of the centre, the pair is related from the start: 0.255 (centre sharper), 0.200, 0.529 (broader).
- **Answer to Allen's first question: no,** not for any length of time. A separation that stays confined while the whole is free to spread forces a relationship: wherever one is found, the other is near. Independence holds at most at one instant, for one particular spread of the centre.
- Why, in a sentence: the attraction acts on the separation, the separation belongs to neither member, and the centre is free. The only way for both members to spread while their separation does not is for their positions to go together.
- The attraction's energy has a cross part (it depends on the separation, not on each position singly), so result 145 already says it creates a relationship. This is that result for positions.

**178. With outside confinement, independence is possible.** *(Deduction)*
- Two patterns held in one outside trap, not acting on each other, are each confined, so their separation is confined, and they are a product. Bound-looking and independent.
- That is why Allen excluded outside confinement. The confinement there belongs to each member separately. It is not binding in the sense of R67.

**179. Related and entirely unbound.** *(Calculation)*
- Two free independent packets: separation spreads (1, 5, 65); relationship 0 throughout. Unbound and unrelated.
- The bound pair of result 177 at time 4, with the attraction then removed. Each member moves freely by itself:

| time after removal | spread of separation | relationship |
|---|---|---|
| 0 | 1 | 0.5528 |
| 1 | 2 | 0.5528 |
| 2 | 5 | 0.5528 |
| 4 | 17 | 0.5528 |

- **Answer to Allen's second question: yes.** The separation grows without limit and the relationship does not change at all. Free motion of each member is a local device, and local devices neither make nor unmake a relationship (result 143).
- So a relationship outlives the binding that made it. This is history-independence at work (R65): the past interaction is over, and what it can still influence is carried in the present pattern.

**180. What distinguishes a relationship that merely exists from one that holds.** *(Deduction + Calculation)*
- **Not the amount of relationship.** A bound pair can have none at an instant (result 177, time 0); an unbound pair can have a great deal (result 179).
- **The energy's answer to stretching** (R51). Stretch every separation by a factor k:

| k | bound: energy | bound: pull part of stress | after removal: energy | pull part |
|---|---|---|---|---|
| 0.8 | 0.551 | −0.32 | 0.391 | 0 |
| 1.0 | 0.500 | −0.50 | 0.250 | 0 |
| 1.25 | 0.551 | −0.78 | 0.160 | 0 |

- Bound: the energy is least at the pair's own size and rises either way. There is a pull, balanced by the push of the members' motion (result 103). Stretching costs energy, and energy is conserved (R48), so the pair cannot come apart unaided.
- After removal: the energy only falls as the pair spreads. Nothing pulls. Nothing resists.
- **So the existing rules supply the distinction:** a relationship that holds is one accompanied by a present energy that depends on the separation and rises when it is stretched. A relationship that merely exists is carried by the pattern alone, with no energy answering to it.
- In Allen's terms (exchange 25): binding is a quality of the relationships between patterns. Here: the *relationship* is in the pattern of possibility; the *holding* is in how energy answers when that relationship is stretched. They are two things, and they can come apart.
- A third mark, from the turning rules: the separation part of a bound pair turns at one rate and does not change (R31). The separation part of an unbound pair holds many rates and spreads.

**181. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Assumptions: R60 (independence), R67 (binding); spreads of independent things add (mathematics); a free pattern spreads (R30, R52); the attraction depends only on the separation; R48; R51; R65; space taken for granted; one dimension, equal masses, one form of attraction in the computations.
- **Heavy bodies.** The centre of a heavy pair spreads extremely slowly (the rate goes inversely as the mass). Two orbiting stars are bound and, for all practical purposes, not related in this sense for an immense time. The claim is about the pattern left alone for long enough. In practice the surroundings keep settling where a heavy pair is.
- **A commitment that places the centre.** If something settles the pair's position more sharply than the quarter, the members become related the other way (result 177, first row of the second table). So settling the centre does not restore independence either, except at the one value.
- **Ignorance is not relationship.** Not knowing where a bound pair is gives positions that go together, without any relationship in the present sense. The measure used here is nil for that case. Kept distinct.
- **Unequal masses.** Result 176 loosens: a heavy member with a light one can be independent over a range of centre spreads. A freely spreading centre still leaves the range in time.
- **Identical patterns** excluded by Allen's statement of the case.
- **More than two.** Not tried.
- Verdict: not broken. Binding without outside confinement implies relationship over time; relationship does not imply binding; what distinguishes holding is the energy's response to stretching.

**182. An energy valley is not sufficient for binding.** *(Calculation; a correction to result 180)*
- Allen asked (exchange 38): with a finite-depth attraction, can a pattern whose average energy is at a minimum under stretching still contain possibilities that escape? **Yes.**

| attraction, pattern | valley | average energy there | part held | odds of separation beyond 12, later |
|---|---|---|---|---|
| depth 2, plain hump | at k = 0.85 | −1.179 | 0.9957 | 0.0042 |
| depth 0.6, plain hump | at k = 1.45 | −0.222 | 0.9862 | 0.0119 |
| depth 2, two-lobed | at k = 1.35 | −0.011 | 0.8846 | 0.1188 |

- Each pattern sits at a true minimum of its average energy under stretching, with the average below the energy of being apart. Each still has a part that leaves: 0.4%, 1.2%, 12%.
- Why: the valley concerns the **average** energy of one family of shapes. A pattern is a sum of parts turning at different rates (R31). Each part keeps its own energy. Parts with more energy than it takes to be apart leave, whatever the average.
- So result 180 gave a necessary mark of holding, not a sufficient condition for being bound. What is sufficient: **every part** of the separation's pattern has less energy than being apart requires. A single-rate pattern below that energy is the clean case.
- Binding then comes in degrees: a pattern is held to the extent of its held part.

**183. Deliberate stretching and free spreading.** *(Deduction)*
- **Stretching** (R51) is done to a pattern: every separation is changed in proportion, slowly, with the pattern's counts kept, and the energy that must be supplied or is given up is the stress. It is a question put to the pattern.
- **Free spreading** is what a pattern does when left: its parts turn at their different rates and it changes shape. No energy is supplied or released. Each part keeps its energy.
- A pattern can sit at the bottom of the valley for stretching and still spread freely (result 182). A free centre spreads with no energy change at all. Conversely a single-rate bound pattern does not spread and still answers to stretching.
- Result 180's table was about stretching. Result 177's growth of the centre was free spreading. They should not have been set side by side without saying so.

**184. What "confined over time" requires.** *(Deduction)*
- With Allen's proviso (the separation itself remains confined over time): R67 is met exactly only by a pattern all of whose parts are held. For others, part of the possibility is of a bound pair and part is of two things apart, and nothing is settled between them unless something commits.

**185. How slowly a free centre spreads.** *(Calculation)*
- Time for the centre's spread to double: 2 × mass × spread² ÷ ħ.

| thing, placed to within | time to double |
|---|---|
| electron, 1 nm | 1.7 × 10⁻¹⁴ s |
| large molecule, 1 nm | 1.9 × 10⁻⁸ s |
| dust grain of 10⁻¹⁵ kg, 1 nm | 19 s |
| the same grain, 1 micron | 1.9 × 10⁷ s (seven months) |
| one gram, 1 micron | 1.9 × 10¹⁹ s (600 billion years) |

- From the budget rule alone. A heavy thing that is once narrowly placed stays so. That is not being located by a fact. It is slowness.

**186. The whole on two routes: internal relationships identical on both.** *(Deduction)*
- The pattern is (route L + route R) × (the internal pattern). A product. The internal activity, however vigorous, does nothing to the routes. Recombine them and the fringe is whole, at all times.
- By R22 the alternatives a commitment picks from are those something would respond to differently. Here nothing responds differently to the two routes. So the routes are not even alternatives for a commitment. **No commitment between them is possible from within.**

**187. Some internal relationship responds differently on the two routes.** *(Calculation)*
- One internal relationship turning at a different rate on each route: the fringe of the centre goes 1.000, 0.878, 0.540, 0.000, 0.416, 1.000. It vanishes and comes back. The odds of the two routes are ½ and ½ throughout.
- Many internal relationships, each with its own difference:

| number | fringe at time 1 | at time 3 | largest return later |
|---|---|---|---|
| 3 | 0.486 | 0.018 | 0.997 |
| 10 | 0.224 | 6 × 10⁻⁸ | 0.52 |
| 30 | 0.006 | 4 × 10⁻¹⁹ | 3 × 10⁻⁴ |
| 100 | 0.000 | 10⁻⁵⁹ | 2 × 10⁻¹⁸ |

- The thing's own insides become a record of which route it took (the faint record, held inside). With many internal relationships the fringe goes and, for practical purposes, never returns.
- A physical instance from our own rules: turning is slower nearer a mass (R36). A thing on two routes at different heights has every internal rate slightly different on the two. Its own internal activity then removes its centre's fringe. *This has been proposed in the literature; from memory, not checked.*

**188. Can either produce commitment without anything external responding?** *(Deduction)*
- **Identical on both routes:** no. Not even the alternatives exist.
- **Responding differently:** the alternatives now exist (R22), and a complete record exists inside the thing. But no rule on trial makes a record a fact. "A record is what commits" was retired (X6). "Commits once the distinction multiplies by its own interactions" was retired (X12), on the evidence of a chain whose fringe returned. So by the existing rules: **no.** Everything short of commitment happens; commitment does not follow.
- It is not shown impossible either. R27 (commitment carrier by carrier, by chance) is left open with no rate. If it held, internal carriers could commit, and an isolated thing could locate itself. Nothing in the record decides this.
- "External" is relative. The internal relationships are internal to the thing and external to its location. Result 158 found that a record held within a relationship does not disturb it; here the record is within the thing and outside the relationship between its two routes.
- A test in principle: if nothing has committed, the fringe can be brought back by undoing the internal differences, or by examining centre and insides together (result 146). If something has committed, it cannot. For three internal relationships that is a feasible distinction; for 10²³ it is not.

**189. Three things kept distinct; and attempts to break.** *(Deduction)*
- **Spreading very slowly** (result 185): the pattern is narrow and stays narrow. Nothing lost, nothing settled. Both routes were never present.
- **Losing observable interference** (result 187): both routes are present with even odds. The centre alone shows no fringe. Centre and insides together would. Reversible in principle. Nothing is a fact.
- **Becoming located:** one route became actual. The other is no longer possible. A fact (R18, R20), independent of what happens later (R26).
- The second is indistinguishable from the third by looking at the centre alone, and for large things by any practicable means. By the rules it is still not the third.
- **Break: does the second become the third "for all practical purposes"?** If no examination that could tell them apart is ever possible, is the difference physical? R65 says everything the past can influence is carried by the present; in the second case the present still holds both routes. So in this picture the difference is real even when untestable. That is a commitment of the picture, and a cost.
- **Break: result 186 assumes perfect identity** of internal evolution on the two routes. Any real pair of routes differs slightly (result 187's instance), so the first situation is an idealisation.
- **Break: a thing is never isolated.** True, and outside Allen's question. With surroundings, the second case happens faster and the same gap remains.
- Verdict: the existing rules do not let an isolated bound thing make its own location a fact. They let it lose its own interference. Where commitment happens is still open, and this is the plainest form of the question so far.

**190. The arrangement.** *(Setup, as Allen specified in exchange 39)*
- An object on two routes, with one internal marker. The marker is linked to a distant partner.
- The partner reads its own member in one of several ways. Read one way, the marker is left as "0" or "1." Read another way, as "both alike" or "both opposed." Read in between, in between. The marker's own odds, not sorted by the partner's answer, are identical in every case.
- Interaction: if the object is on route R, the marker is flipped. For a marker left as 0 or 1 this makes a **complete record** of the route. For a marker left as alike or opposed it makes **none** (a flip leaves those as they are, up to a reversal that the undoing removes). In between: a partial record (0.707 at the half-way reading).
- The interaction is then undone and the object's routes recombined.
- With no commitment the interference returns in full, whatever the partner did.

**191. A chance based on whether the marker holds a record allows signalling.** *(Calculation)*
- Let the route have a chance p of becoming a fact while the interaction is on. Object's exit odds afterwards, not sorted by the partner's answer (p = 0.3 for illustration):

| rule for the chance | partner reads so that the record is complete | partial | none | partner can signal |
|---|---|---|---|---|
| no commitment | 1, 0 | 1, 0 | 1, 0 | no |
| p if the record is complete | 0.85, 0.15 | 1, 0 | 1, 0 | **yes** |
| p × degree of record | 0.85, 0.15 | 0.894, 0.106 | 1, 0 | **yes** |
| p × (degree of record)² | 0.85, 0.15 | 0.925, 0.075 | 1, 0 | **yes** |
| p whenever the interaction occurs | 0.85, 0.15 | 0.85, 0.15 | 0.85, 0.15 | no |

- **Yes.** The distant partner, by choosing how to read its own member, changes what the object shows, with no answer sent.

**192. Exactly which versions survive.** *(Deduction + Calculation)*
- With the chance written as p × g(degree of record), the object's returning interference is 1 − p × g. The partner can set the degree of record anywhere from 0 to 1. So the signal is p × (largest g − smallest g).
- For every g that depends on the record at all, that is the full p (computed: 1.000 per unit p for "complete only," "in proportion," "squared," and "any record"). For constant g it is 0.
- So, with p unspecified:
  - **fail, for every p above zero:** any chance that depends on whether, or how far, the marker holds a record;
  - **survive:** p = 0; and a chance that is the same whatever record results.
- **Judging the record on the whole present pattern** (marker and partner together) does not rescue it. Before the partner reads, the route is fully recorded in the marker and partner *together* (likeness 0.0) and in neither alone. After the partner reads, the record is in the marker or nowhere, by the partner's choice. So such a rule gives different results according to whether the partner has read yet, against the order rule (R61).
- **Judging it on the marker's unsorted odds, ignoring the partner's fact,** gives no signal. But it treats a marker left as "0" by the partner differently from a marker simply prepared as "0." That is against history-independence (R65).
- Uses: R61, R62, R65; the conditional pattern of result 154; the kept-as-it-is rule for what a commitment leaves (results 154, 171).

**193. Two kinds of opportunity.** *(Deduction)*
- Allen asked to distinguish an opportunity to commit supplied by a physical interaction from one supplied by the existence of distinguishable alternatives.
- **Supplied by the interaction:** there is a coupling between the route and the marker: an energy with a cross part between them (result 145). It is there whatever pattern the marker happens to have. It is a fact about the arrangement at that place. A distant partner cannot alter it.
- **Supplied by distinguishable alternatives:** the marker actually stands differently for the two routes. That depends on the marker's pattern, and the marker's pattern can be prepared conditionally from far away.
- The first is local and fixed. The second can be steered. A chance of commitment may depend on the first and not on the second.
- In the terms of R22: the first is what the responder is **capable** of (R22a); the second is what it **already has** done (R22b). Exchange 8 distinguished them at Allen's request; this is the first test that tells between them.

**194. The surviving version and its cost.** *(Deduction; partly from memory)*
- R27b: a chance of commitment whenever the route-and-marker interaction occurs, regardless of the marker's pattern.
- It does not disturb the partner: the marker-and-partner pair is unchanged after commitment and undoing (checked).
- **Cost 1.** It commits the route even when nothing records it. When the marker is "alike," the interaction leaves no trace of the route anywhere, and still the route has become a fact with chance p. The object carries the fact (its later exits show it), so it is a consequence with consequences (R18). But it is a fact that nothing else responded to.
- **Cost 2.** Every interaction of this kind, including those that only delay or deflect without recording, must then spoil interference a little. Light keeps its interference through great thicknesses of glass, and neutrons through slabs of matter. So the chance per elementary interaction must be extremely small. *From memory; no figure checked.* To account for large things being located, an extremely small chance must be multiplied by an enormous number of interactions. That is the shape of the known spontaneous-collapse proposals. Standard by another route, and not established.
- **Cost 3.** It needs a rate, a new measured constant.

**195. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Assumptions: R61 (order), R62 (no signalling), R65 (history-independence), the kept-as-it-is rule; that the marker can be linked to a distant partner (R66 a); that the commitment, when it happens, settles the route.
- **Could the commitment settle something other than the route?** If it settled the marker's own condition in whatever way the marker distinguishes the routes, then with a complete record that is the route (same result), and with no record there is nothing to settle (same as "no chance"). So this is R27a again and fails alike.
- **Could p itself depend on something the partner cannot alter, other than the interaction?** The object's mass, the strength of the coupling, the place: yes, all allowed. Only dependence on the marker's steerable pattern is excluded.
- *Corrected in exchange 40 (result 198).* The last sentence is too strong. Dependence on the pattern is allowed when it has the form of odds: the chance may be the odds, for the present pattern, of a fixed alternative. What is excluded is dependence on features that are not odds of anything.
- **A marker that cannot be linked to anything distant.** Then the argument has no purchase. R66 (a) says there is no such thing in principle. If some carriers cannot be linked, R27a survives for them.
- **Is the signal real if p is tiny?** A signal of size p repeated many times is still a signal. Any p above zero fails.
- **Does the interaction-based version sneak the record back?** No: by construction the chance does not look at the marker's pattern.
- Verdict: the record-based chance is refuted, cleanly, for every non-zero chance. The interaction-based chance survives with three costs. No rule for commitment is adopted.

**196. Where this leaves the commitment question.** *(Summary)*
- Retired so far: a record commits (X6); escape beyond recall (X10); multiplying by own interactions (X12, X13); a sharp count (X14); a chance tied to a record (X16).
- A pattern in these failures: each tied commitment to a feature of the **pattern** (a record, a count, a spread). Features of the pattern can be undone, bridged, or steered from a distance.
- What has survived each test is what does not depend on the pattern's steerable features: the capable form of R22, and now a chance tied to the interaction.
- Suggestion only, not adopted: whatever commits, its occasion is fixed by what is physically present at a place (an interaction, an energy with a cross part), not by what the pattern there happens to be.
- *Amended in exchange 40 at Allen's objection (result 198).* The pattern may enter, in the way it enters all odds. The interaction fixes which alternatives and at what rate; the pattern fixes their odds.

**197. If an opportunity passes without commitment, must the pattern remain unchanged?** *(Calculation + Deduction)*
- Allen's question (exchange 40). **No. It must change,** whenever the components had different chances.
- A pattern with two turning rates, 1 and 3, each component linked to a distant partner's alternative. Under Allen's supposition the faster component commits three times as readily. The partner's odds, not sorted:

| time the interaction is present | if the pattern is left unchanged | if the faster component is made less likely |
|---|---|---|
| 0 | 0.5, 0.5 | 0.5, 0.5 |
| 2 | 0.459, 0.541 | 0.5, 0.5 |
| 6 | 0.416, 0.584 | 0.5, 0.5 |

- Left unchanged, the faster component gets extra chances every time nothing happens, and its total odds grow. The partner's odds shift with how long the interaction was present at the object. The object's side could signal by switching the interaction on.
- **So: yes, the faster component becoming less likely to survive an unsuccessful opportunity is exactly what prevents signalling.** Nothing happening is itself informative: the readier component would more probably have committed by now.
- From existing rules: conserved total odds for each alternative (R14) and no signalling (R62).

**198. Has every dependence on the pattern been excluded? No.** *(Calculation + Deduction; a correction)*
- Allen: "You've excluded dependence on how distinguishable the record is under the tested rules. Have you excluded every dependence on the pattern?"
- Test: a distant partner leaves a marker in one of several pairs of patterns, all with the same unsorted odds. A chance that depends on the pattern is safe only if its average over the partner's two answers is the same for every reading.

| the chance depends on | averages for three readings | signal |
|---|---|---|
| the odds that the marker is "0" | 0.5, 0.5, 0.5 | none |
| the odds of "alike" | 0.5, 0.5, 0.5 | none |
| the average turning rate | 2, 2, 2 | none |
| the degree of record under a flip | 1, 0, 0.70 | **yes** |
| the square of the odds of "0" | 0.5, 0.25, 0.37 | **yes** |
| how definite the marker is | 1, 0, 0.70 | **yes** |

- **What survives:** a chance that is itself the odds of some fixed alternative (or a fixed combination of such odds, like an average rate). **What fails:** anything that is not the odds of an alternative.
- Why: the partner can produce the same unsorted description from different pairs of patterns. Odds average the same way whatever the pair. Other features do not.
- So the pattern may determine the chance, in just the way it determines every other odds in the picture (R13, R16). Exchange 39's conclusion was too broad and is corrected. What the interaction supplies is the alternative and the rate; what the pattern supplies is the odds.

**199. Dividing one opportunity into two.** *(Calculation)*
- Allen's requirement: one opportunity of length t and two of length t/2 give the same predictions.
- For the chance that a component has committed:

| law | one interval | two halves | same |
|---|---|---|---|
| proportional to the time | 0.20, 0.60 | 0.19, 0.51 | **no** |
| a waiting law, 1 − exp(−rate × t) | 0.181, 0.451 | 0.181, 0.451 | yes |

- **Forced:** the waiting law. "Proportional to turning rate per unit time" has to mean a rate, with the chance of having committed rising as 1 − exp(−rate × time). The rate cannot depend on how much of the pattern the component is, or the halves would not compose.

**200. What an unsuccessful opportunity does to the relationship between components.** *(Calculation + Deduction)*
- Three candidates, with the relationship left between the two components in the unsorted description, for one, two and eight intervals:

| rule | 1 | 2 | 8 | component odds kept |
|---|---|---|---|---|
| survivors re-weighted, relationship kept | 0.6703 | 0.6703 | 0.6703 | yes |
| survivors re-weighted, relationship scrambled | 0 | 0 | 0 | yes |
| pattern left unchanged | 0.684 | 0.672 | 0.661 | **no** |

- "Left unchanged" fails twice: odds not conserved, and it depends on how the interval is divided.
- "Scrambled" keeps the odds and is the same however divided, but an opportunity of no length at all destroys the relationship. That contradicts smooth change (R10): doing nothing for no time must change nothing. It amounts to a hidden record, which is a device's doing, not the bare opportunity's (result 158).
- "Re-weighted, relationship kept" passes all three. The relationship between two components then fades in the unsorted description as exp(−(rate₁ + rate₂) × t ÷ 2): 0.6703 computed and expected.
- Note this fading occurs even for equal rates. It is not the unsuccessful opportunities that cause it but the successful ones.

**201. Allen's turning supposition, tested.** *(Deduction)*
- "Each component has a chance of commitment proportional to its turning rate per unit time, while an interaction is present."
- **Signalling:** passes. The chance of some commitment is then the pattern's average turning rate times a constant, which is of the allowed form (result 198, third row).
- **With result 197:** the faster-turning component is the readier to commit, and fades from the surviving pattern when nothing happens.
- **With result 199:** the rate is constant × turning rate, the law a waiting law.
- **Consequences, none adjusted:**
  - turning at rest is mass (R33), so heavier things have proportionally more chances. A proton turns 1.4 × 10²⁴ times a second, an electron 7.8 × 10²⁰, a 10⁻¹⁵ kg grain 8.5 × 10³⁵;
  - a moving thing turns more slowly by its speed (R30), so it has fewer chances per second, by the same factor that lengthens a fast particle's life (result 47); *(Withdrawn in exchange 41 for commitments to a place: result 209. Speed is not a property of a place, so it cannot set the rate of settling one.)*
  - light does not turn along its route (R34), so it has no chance of its own. It would commit only where something that turns meets it.
- These are consequences of the supposition, not confirmations. The first has the right direction for large things being located. The constant is unknown and must be extremely small (result 194).

**202. What the supposition leaves undetermined.** *(Deduction)*
- "Each component" means each single-rate part. When two parts turn at the same rate (an object on two routes of equal energy), the division into components is not unique: the two routes, or "both alike" and "both opposed," are equally good divisions. The supposition does not say which is committed to. The predictions differ: commitment to a route spoils the fringe; commitment to alike-or-opposed does not.
- So turning can set the **rate.** It cannot set the **alternatives.** Those have to come from the interaction, as R22 already says.
- A combined form, offered and not adopted: while an interaction capable of telling certain alternatives apart is present, the pattern commits to one of them at a rate proportional to its turning.

**203. From existing rules, and every addition.** *(Accounting)*
- From existing rules: no signalling (R62), order (R61), history-independence (R65), conserved odds (R14), smooth change (R10), what a commitment leaves (results 154, 171), the turning rules (R30, R33, R34).
- Results that follow: a chance may depend on the pattern only as odds do (R68); an unsuccessful opportunity re-weights the survivors (R69).
- Additions:
  1. an interaction supplies the opportunity (R27b, on trial);
  2. dividing an opportunity changes nothing (R70, Allen's requirement);
  3. the chance is proportional to turning (R71, Allen's supposition);
  4. the bare opportunity does nothing beyond what its chances require (in R69);
  5. a distant partner is available in principle (R66 a);
  6. an unknown constant of proportion.

**204. Trying to break it.** *(Deduction; partly from memory)*
- **Does re-weighting let the partner signal the other way?** No. The object's unsorted description changes in a way that does not depend on what the partner does.
- **Energy.** Each component's total odds are conserved, so the average energy is. But a given run that ends in commitment to the faster component has more energy than the pattern's average, and one that ends in the slower has less. Conservation holds on average, not run by run. Whether that is acceptable under R48 is not examined.
- **"While an interaction is present."** What counts as present, and whether the constant depends on the interaction's strength, is open.
- **Rates this large.** With turning rates of 10²⁰ to 10³⁵ per second, the constant must be tiny for interference to be seen at all. Known proposals of this general kind use about one event per 10¹⁶ seconds per heavy particle. *From memory; not checked.* That would make the constant of order 10⁻⁴⁰.
- **A pattern of one rate.** It commits to itself, which changes nothing (R64). So a single-rate thing alone has nothing to lose. Consistent.
- **Is result 198 the whole truth?** It was shown for one marker and three readings, and argued in general. The general argument needs the partner to be able to realise every pair of patterns with the same unsorted description. Assumed.
- Verdict: not broken. Allen's objection stands: the pattern is not excluded. His turning supposition survives the tests applied and fixes the rate but not the alternatives.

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


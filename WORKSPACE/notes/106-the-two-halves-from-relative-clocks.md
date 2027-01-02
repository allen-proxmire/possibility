# 106 · The two halves from relative clocks

> **Later corrections.** Exchange 119, [result 803](107-can-passage-reveal-its-own-clocks.md): the access premise of point 5 is narrowed. Given a push that ignores the inner state, passage itself links the branches. Marked in place.

Continues [note 105](105-a-common-turning-law-through-fourth-order.md). Result 802. Exchange 118 (2 January 2027).
Check: [relative_clocks.py](../checks/relative_clocks.py), [output](../checks/relative_clocks_output.txt). My own implementation.
Rules used: R7, R8, R22, R30, R33, R36, R58, R80, G33, G34, G37. No rule is changed. First-order passing is a working assumption here, to be explained later.

**Audited.** GPT's proposed theorem "The two halves from relative clocks" (2 January 2027; supplied by Allen as a file, not stored here), written in response to the clock argument of note 105.

## The answers, in order

**1. Did my clock argument need an individual turning rate? Yes.** It compared "relative turns per own turn", 1 − m_B′f_B′/(m_Bf_B). The denominator is one pattern's own absolute turning. Results 792 to 796 say that is exactly what has no consequence: a rate added to everything changes nothing, and only relative orientation can be examined. GPT's objection stands, and it was our own earlier finding turned on my argument. Corrected in place in note 105.

**2. What R80 does give.** A beat between two patterns carried together can be compared with another beat carried with them. That ratio is a pure number, so R80 makes it the same at every common speed:

L_i(v) − L_j(v) = (m_i − m_j) F(v),

with L = E − kv the turning along the route, and one unknown F for all. The conditions: the patterns can be prepared at a common velocity; their relative turning can be examined, which needs an interaction that brings them together; and the comparisons link every branch to every other, directly or through chains. R80 does not say what the devices are.

**3. The theorem. Valid as stated.** Every step was derived independently.

- *Additive freedom.* Fixing one reference branch gives L_i = m_iF + G with a common unknown G, G(0) = 0. Since each branch is at rest at k = 0 and L′ = −k, F′(0) = G′(0) = 0. Since L″ = −1/E″, −1/E_i″(0) = m_iF″(0) + G″(0).
- *F″(0) is not zero.* Otherwise all curvatures are equal and non-zero, but they sum to zero because tr H is affine. Then κ = −1/F″(0), μ = −G″(0)/F″(0), r_i = m_i − μ, and E_i″(0) = κ/r_i with every r_i ≠ 0. So Σ1/r_i = 0, and tr A² = Nκ makes κ positive.
- *Cubic terms.* With corrections (cr_i + d)v³, the k³ coefficient of each branch is κ³(c/r_i² + d/r_i³) (confirmed symbolically). tr H and tr H² have no cubic term, giving cS₂ + dS₃ = 0 and cS₁ + dS₂ = 0 with S_j = Σr_i^{−j}. Since S₁ = 0 and S₂ > 0: d = 0, then c = 0. No reflection symmetry is assumed.
- *The third trace.* With corrections (br_i + h)v⁴, the k⁴ coefficient is κ⁴(b/r_i³ + h/r_i⁴). tr (D + kA)³ has no quartic term, and its quartic coefficient is 3(κ⁴b + κ²/4)S₁ + 3κ⁴hS₂. So h = 0. This is the new step: it removes the common offset through fourth order.
- *The rest.* As in note 105: the quartic term of tr H² gives b = −1/(8κ²); tr A⁴ = Nκ² gives A² = κ; the quadratic term of tr H⁴ gives DA + AD = 0 with D = M − μ.
- *The centre emerges.* A/√κ carries each eigenspace of D onto its opposite, so tr D = 0 and μ = tr M/N. It was not assumed.

The trace facts were also confirmed on 200 generic pencils.

**4. Does it require less than the fourth-order theorem? Yes, strictly.** Note 105's premise is the case G = 0 with F even. The new premise allows any common offset, allows cubic terms, and does not need rest energies non-zero or of both signs. The conclusion is correspondingly weaker in one respect only: pairing is about a centre μ, not about zero. With G = 0 the centre is zero and note 105's theorem is recovered. GPT's example shows the difference is real: rest energies 11, 9, 12, 8, all positive, paired about 10. Every beat ratio is unchanged by motion (0.5 at rest and at v = 3/5); the ratio of a beat to an absolute rate is not (2/11 against 4/27). Note 105's premise fails there and the new one holds.

**5. Can the comparisons be had without assuming pairing or negative-energy clocks?**

- *Not assumed: pairing, a zero, negative energies.* The premise speaks of branches and their beats. "Lower half" means below a centre that the theorem finds. In the example nothing is negative.
- *Assumed: access to every branch.* A subset is not enough. With the rates 3, 1.5, −1 the two upper branches give one beat, which defines F and tests nothing; bringing in the third shows the premise failing at fourth order (the two values of F differ by 1.5 × 10⁻⁴ at v = 0.1 and grow as v⁴). So the theorem needs the beats of the lower branches with the upper.
- *Existing interactions.* Our rules allow the relative angle of two alternatives of one thing to be examined where a device brings them together (R8, R22, R58). A beat between two inner states of one travelling thing is of that kind: it is a clock the thing carries. That such a device exists for every pair of inner states, including pairs across the centre, is **not** supplied by the rules. It is a physical premise.

  *(Narrowed. Exchange 119, GPT, [result 803](107-can-passage-reveal-its-own-clocks.md): no separate device for each pair is needed. A push that acts alike on every inner state, followed by passage and a return push, gives a resting packet a share on every branch it is linked to, so beats across the centre become readable at rest. The premise that remains is the push that ignores the inner state.)*

**6. What makes the centre physically meaningful?**

- *Within the free wave: nothing.* Adding a constant to every rest energy turns everything alike. By result 796 and G37 that has no consequence. Only the deviations r_i = m_i − μ enter the curvature, so what is observable as inertia is r_i/κ, not m_i/κ.
- *It becomes meaningful only if something reads an absolute rate.* Two candidates. (a) Another sector with a different centre, if beats across sectors can be examined. (b) Gravity, if the slowing near a mass scales the whole turning. Then the force on a branch goes by m_i = μ + r_i and its inertia by r_i, so the fall is 1 + μ/r_i times the common rate, and falling alike requires μ = 0.
- *So:* "inertia equals rest energy", the papers' premise, is the statement that the centre is the zero of whatever the dent scales. The free-fall argument of the papers is what supplies it, given a premise about how a dent couples. R33 (mass is the rate of turning at rest) asserts the same zero by identification. Neither is derived here. The centre is **not assumed zero**.
- *A consistency point.* If an absolute rate were readable by any experiment, R80 applied to that experiment would force G = 0, hence μ = 0. So either absolute rates are unreadable and the centre is conventional, or they are readable and the centre is zero.

**7. Bearing on identity through contrast and the relational picture. Yes, directly.**

- The premise uses only relationships between turnings. This is G37 applied: no absolute reference, relative orientation alone significant.
- The conclusion is relational too: each branch is what it is by its signed deviation from a centre that belongs to the whole wave. The two halves are each other's opposites about that centre. That is identity through contrast, and opposites (R7), appearing in the rest energies.
- It answers, for this case, one of Allen's three queued questions: *why does relative orientation change?* Here it changes because branches differ in rate, and the theorem says how those differences must be arranged.
- At least two distinct rates are needed for the premise to say anything. Noted beside "one is none"; the number is not made to work. *Maybe* R80 is the motion form of "no absolute reference". Not examined.

## Result 802

**802. If motion changes every beat between the branches of a first-order wave by one common factor, through fourth order, then the rest energies pair about a common centre, the speed relation holds, and the factor is the square root. No individual rate is used. The centre is fixed by the wave, and is physically meaningful only if something reads an absolute rate.** *(Deduction; GPT's theorem audited; corrects the clock argument of result 801)*

## Prior art (dedicated search, 2 January 2027)

Six queries on the fourth-order theorem and this extension. Abstracts and search extracts only. No mathematical-reviews database.

| Precedent | Relation |
|---|---|
| Müller, "Quantum mechanics, matter waves, and moving clocks", [arXiv:1312.6449](https://arxiv.org/abs/1312.6449) | **The nearest physical precedent.** Treats a matter wave as a clock whose phase is the proper time, and reaches the Dirac equation from that. It assumes the full relativistic time dilation. Ours assumes an unknown common factor through fourth order and a finite first-order wave, and derives the square root and the pairing. Overlapping idea; different statement |
| The "Compton clock" debate: Lan et al. (2013); Hohensee and Müller, [arXiv:1107.1830](https://arxiv.org/abs/1107.1830); criticisms in [arXiv:1402.6621](https://arxiv.org/abs/1402.6621) and [arXiv:1102.2587](https://arxiv.org/pdf/1102.2587v1) | **GPT's objection is a known one.** Whether a single particle's rest oscillation is a clock, or only phase differences are observable, has been argued in print. Familiar ingredient for point 1 |
| Quantum-clock interferometry: a two-level atom in superposition as a carried clock, e.g. [arXiv:1905.09102](https://arxiv.org/abs/1905.09102), [arXiv:2010.11156](https://arxiv.org/abs/2010.11156) | The beat between two inner states as a clock that records proper time is standard. Familiar ingredient for point 5 |
| Relativity without the light postulate (Ignatowski 1910 and successors), e.g. [arXiv:2212.03706](https://arxiv.org/abs/2212.03706) | A relativity principle fixes the kinematics up to one constant. Familiar; it is the all-orders version of what R80 supplies |
| Numerical ranges: matrices whose Kippenhahn curves consist of ellipses, e.g. [arXiv:2105.12664](https://arxiv.org/abs/2105.12664), [arXiv:2104.07893](https://arxiv.org/abs/2104.07893) | **The nearest mathematics.** The eigenvalue curves of M + kA generate the numerical range of M + iA, and our conclusion is that they are concentric ellipses with the matrix reducing to two-by-two blocks. That literature gives criteria for elliptical components in particular classes of matrices. A criterion from fourth-order data at one point for all branches was not found. Overlapping field; statement not located |

**Assessment.** The physical idea, matter waves as clocks leading to Dirac's equation, is published. The unobservability of an individual rate is a published debate. What was not found: that a common factor of *unknown* form, agreed only through fourth order, forces pairing, the speed relation and the square root for a finite first-order wave; and its version using differences alone, with an emergent centre. Both may be known in the numerical-range literature in other words. A specialist in that field should be asked before any claim is made.

## Kept separate

- **Mathematical validity.** The theorem is correct. It strictly extends note 105's.
- **Physical interpretation.** Not an antiparticle interpretation. The conclusion concerns signed deviations from a centre. Whether the branches below the centre are things whose beats can be read is open.
- **Originality.** As above: ingredients published, the two theorems not found.
- **Consilience.** The relational findings of notes 97 to 101 and the inertia investigation now meet: the same "only relative turning is significant" that isolated the angle's one assumption is the premise from which the paired structure follows. One premise doing two jobs, if R80 and access to all branches are granted. Nothing follows from the ontology itself.

## What remains assumed

1. First-order passing in a finite wave (working assumption; to be explained).
2. Every branch at rest at zero momentum with non-zero response.
3. R80, and that the beat of every pair of inner states, across the centre too, can be examined by something carried along.
4. For the centre to be zero: something that reads absolute rates, such as a dent that scales the whole turning.

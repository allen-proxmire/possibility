# 108 · When a limit on signals forces first-order passing

Continues [note 107](107-can-passage-reveal-its-own-clocks.md). Results 804, 805. Exchange 120 (2 January 2027).
Check: [first_order_passage.py](../checks/first_order_passage.py), [output](../checks/first_order_passage_output.txt). My own implementation.
Rules used: R19, R23, R58, R62, R78, R79, R80, G37. No rule is changed. Gravity stays on hold. Space and time are taken for granted throughout, as continuous.

**Audited.** GPT's note "When a limit on signals forces first-order passage" (2 January 2027; supplied by Allen as a file, not stored here). The chain as a whole is taken stock of in [note 109](109-the-chain-from-the-signal-limit-to-the-square-root-budget.md).

## Verdicts

| Point | Verdict |
|---|---|
| 1. Signal limit to strict reach | The algebra is **right**. It does **not** follow from our rules alone. A simpler arrangement than GPT's does the same job |
| 2. Strict reach to first-order passing, and the speed bound | **Right.** I could not break the proof |
| 3. The 2015 theorem | Same statement. It shares our assumptions for this step; the Dirac algebra there comes from established relativity |
| 4. Which assumptions are necessary | Continuous time and continuous space are. Translation symmetry and reversibility are not, for first order |
| 5. One requirement behind the push and the reversal | **Yes:** that place can be answered to on its own |
| 6. GPT's objection to my rest-clock argument | **Valid.** The local alternative repairs it and removes my simultaneity worry |
| 7. Counterexamples | Each connection breaks exactly where an assumption is dropped; none breaks as stated |

## 1. From the signal limit to strict reach

**Strict reach** means: what starts wholly inside a region S contributes nothing, exactly, to any region B farther away than the limiting speed allows. In symbols P_B U_t P_S = 0.

**GPT's arrangement.** Two routes, a sign reversal within S on one of them, a mixer at B. The odds in the difference output change by exactly ‖P_B U_t P_S ψ‖². Confirmed (200 random cases, error 10⁻¹⁶).

**A simpler one.** Choose whether to release the thing in S or not. The odds of a response in B are ‖P_B U_t ψ‖² against zero. That is a controllable influence in the plain sense of R79, and it needs no second route, mixer or mask. GPT says the comparison route is essential. That is true for sign masks: on one route, masks cannot reveal a wholesale transport from S to B (check: the block has norm 1 and the odds change by 10⁻¹⁶). It is not true of the conclusion.

**What our rules supply, and what is added.** R79 (provisional; it rests on R80) forbids controllable influence beyond the limit. R62 says local action does not change distant unconditioned observations. Neither speaks of amplitudes. To reach strict reach one must add:

1. **Place can be answered to on its own.** The odds of a response in B are the squares summed over all inner components there, and a thing can be released wholly inside S. R23 (borrowed) says things respond to where other things are; it does not say "irrespective of inner state", nor "exactly within a boundary".
2. **The wave is complete.** What is released and what responds is the whole wave, every component, with nothing projected out.
3. **At every scale.** Such releases span every start within S, for arbitrarily small regions and arbitrarily short times.
4. **Exactly.** R79 is read as forbidding any influence, however faint.

**Where this is under pressure.** Established physics does not grant item 1 for a thing with one sign of energy: its wave, once bounded, has faint tails everywhere at once (*recalled*: Hegerfeldt). The check shows it: the upper half alone puts 4 × 10⁻⁶ beyond the reach where the complete wave puts 10⁻¹⁸. Established physics keeps the signal limit by denying that such a thing can be exactly bounded. So the premise amounts to this: **the complete wave, both halves, is the thing whose local square gives odds.** That is a substantial assumption, and it is where "lower branches" enter physically, whatever they are.

If access is limited to regions above some size and times above some step, only the tested blocks are zero. A stepped wave passes every such test and is not first order (section 4).

## 2. From strict reach to first order

**Plain picture.** A push changes a thing's momentum. In a first-order wave it does not change how fast the thing is passing: that is settled by the inner state alone. The passing changes only afterwards, as the inner state turns. Formally the speed A = i[H, X] commutes with position.

**GPT's proof, checked line by line.** Cut space into strips as wide as the reach in time t. Strict reach leaves only neighbouring strips connected. Pushing by q and by −q changes each block by at most 9(ct)²q², so the whole by at most 27(ct)²q². In momentum this reads ‖U_t(k+q) + U_t(k−q) − 2U_t(k)‖ ≤ 27c²t²q². Divide by t and let t go to zero: H(k+q) + H(k−q) − 2H(k) = 0. With continuity, H is affine: H = M + kA.

- The block arithmetic (2R and R, squared to 9R²), the three diagonals, the edge trimming and the passage from operator bound to pointwise bound are all correct.
- Numerically the bound holds with room (ratio 0.037) and the second difference falls as t² for first-order waves, and only as t for the upper half alone, for cos k and for k²/2.
- **Speed bound.** The mean position cannot move faster than the reach, and its rate is the expectation of A. So ‖A‖ ≤ c. Correct. Check: the three-rate wave has ‖A‖ = 1.2247, puts 4.5% beyond reach 1 and 10⁻¹⁸ beyond reach 1.2247.
- **Both signs.** With A not zero the energy is unbounded both ways. Correct, and elementary.

## 3. The 2015 theorem

I could not open the 2015 paper itself. I read its statement as reported in Castrigiano's later review, [*Dirac and Weyl Fermions: the Only Causal Systems*](https://arxiv.org/abs/1711.06556), section 21.

- **Shared with us:** a wave on space with finitely many components; position as a sharp yes-or-no for each region (our "place answered to on its own"); translation symmetry; the same causality condition. Conclusion: h(p) = ΣA_k p_k + M with ‖ΣA_k p_k‖ = γ|p|, γ ≤ 1.
- **Taken from established relativity there:** a representation of the full symmetry group of relativity, including rotations. From it H² − P² is a non-negative mass operator, which gives A_kA_j + A_jA_k = 2δ, A_kM + MA_k = 0 and γ = 1: the Dirac algebra.
- **Ours instead:** beats and the principle that no experiment distinguishes states of motion (result 802). Weaker input, weaker output: pairing about a centre not shown to be zero, and a top speed not shown to equal the signal limit.
- GPT's statement that the paper remarks on dropping rotational invariance is **not verified by me**. GPT's proof does not use rotations, and I confirm that.

## 4. What is necessary

| Assumption | Needed for first order? | Evidence |
|---|---|---|
| Linear wave, local squared odds | Yes, to state strict reach at all | — |
| **Continuous time** | **Yes** | A wave advancing in steps, each an exact shift, has strict reach and is not first order. Its inertia is tan(m·step)/step, not m: off by 3% at m·step = 0.3 |
| **Continuous space** | **Yes**, given continuous time | On separate places, strict reach at short times forbids all passage (GPT; correct) |
| Translation symmetry | **No** | The strips bound never uses it. Without it the passing is still first order, with M and A varying from place to place. It is needed for constant M and A |
| Reversible, norm kept | **No** | A damped wave has strict reach and affine H (check). It is needed for M and A to be Hermitian and for the speed bound as proved |
| Finite components | Used; not shown necessary | Needed later, for the pairing theorems |
| Sameness in all directions | Not used | With one component it would forbid passing altogether (*reported in the review as a general fact*) |

Separate places with continuous time were already excluded on other grounds (results 281, 283, from the exact budget). The two exclusions are not independent: both rest on the motion principle.

## 5. One requirement behind the push and the reversal

The push multiplies by e^{iqx}. The reversal multiplies by −1 inside S. The local odds use the yes-or-no "in B". All three are functions of position alone, acting as the identity on the inner state. So one requirement covers the push of note 107, the reversal here and the local odds: **an arrangement can answer to where a thing is without answering to its inner state, and can do so without keeping a record.** The simpler release-or-not arrangement needs only the first half.

*Maybe:* if a pair in passage has no independent reference (G37), and that holds place by place, then resetting the reference differently at different places is no physical change, and a position-only phase is what such resetting looks like. That is the standard route to electromagnetism. A lead only.

## 6. The rest-clock argument

**GPT's objection holds.** In note 107 I wrote that the carried clock's beats are L_i(v) − L_j(v). I asserted it. Counts being facts does not show what a moving instrument reads.

**The repair.** Follow the wave along the route x = vt. Its evolution there is generated by H(k) − vk. For any fixed, coherent, local readout the long-run signal is a sum of pure tones at the stationary values of E_i(k) − vk, which are L_i(v). This is standard (stationary phase). Checked:

- GPT's table reproduced to every digit.
- Frequencies fitted from the signal alone, with a different readout channel, match to 2 × 10⁻⁷, against a motion effect of 2 × 10⁻⁴. The three-rate rival's beat ratio moves (2.666667 to 2.666424); the paired wave's beat is 2√(1 − v²).
- **A readout taken on a tilted "at once" gives the same frequencies.** Only the weights change. So the simultaneity worry of note 107 does not touch the local version.

Conditions: the readout is the same at each use (R58), so it adds no phase growing with the wait; each branch has one stationary point with weight; the cross terms survive. The signal's odds fall as 1/t, so the counts needed grow with the precision wanted.

**A detector blind to the inner state.** At rest it sees no beats at all: the branches are orthogonal. In motion the wave-frame sum shows cross terms of size v. But the sum a carried detector takes is ψ†(1 − vA/κ)ψ, and for the paired wave its cross terms vanish exactly, as at rest; for the three-rate rival they do not (check). So "blind to the inner state" is not the same inner sum in every state of motion. Frequencies do not depend on this. The push "alike on every inner state" and the local odds do, and that is unexamined.

**Span and preparation** (GPT's point 3). An accessible span is not the power to prepare any state. Only non-zero shares are needed, and one excursion gives them: from each rest level of the three-rate wave, shares on all three.

## Results

**804. For a complete linear wave on continuous space in continuous time, strict reach forces first-order passing with speed at most the limit, and both signs of energy. Continuous time and space are necessary; translation symmetry and reversibility are not. Strict reach follows from the signal limit only if place can be answered to on its own, exactly, at every scale.** *(Standard mathematics, Castrigiano and Leiseifer 2015; GPT's proof audited; the necessity findings are additions)*

**805. Any fixed local readout carried along a route shows beats at the differences of route turnings, whatever its channel and whatever its "at once". This supplies the step missing from result 803.** *(Calculation; GPT's proposal audited)*

## Kept separate

- **Validity.** GPT's three sections are correct. Additions: the simpler arrangement, the necessity table, the tilted readout, the carried detector.
- **Physical motivation.** First-order passing is no longer a bare assumption. It is traded for exact answerability of place for the complete wave, which is a strong premise.
- **Originality.** None. The theorem is published. Stepped waves with strict reach that become first order in the limit are a known subject (*recalled, not searched*: quantum walks).
- **Consilience.** The signal limit was introduced to bound influence. Here it also fixes the form of passing and bounds the speed matrix, which the inertia papers had to assume. But it rests on the motion principle, so this is not a second independent support.

# 107 · Can passage reveal its own clocks?

> **Later corrections.** Exchange 120, [results 804 and 805](108-when-a-limit-on-signals-forces-first-order-passing.md): step 3 of the rest-clock argument asserted what a moving clock reads; a local carried readout supplies it, and the simultaneity objection does not touch that version. Marked in place.

Continues [note 106](106-the-two-halves-from-relative-clocks.md). Result 803. Exchange 119 (2 January 2027).
Check: [passage_reveals_clocks.py](../checks/passage_reveals_clocks.py), [output](../checks/passage_reveals_clocks_output.txt). My own implementation, including finite packets.
Rules used: R8, R19, R22, R23, R29, R58, R72, R80, G37. No rule is changed. Gravity stays on hold. Lower branches are not assumed readable, nor antiparticles, nor the centre zero. First-order passing is the working model.

**Audited.** GPT's construction "Can passage reveal its own clocks?" (2 January 2027; supplied by Allen as a file, not stored here): a two-route device with a scalar momentum kick, free passage and a return kick, and a general condition for which branches can be reached.

## Verdicts

| Point | Verdict |
|---|---|
| 1. Overlap formula; relative turning from stationary frequencies | **Right** |
| 2. The three-rate example | **Reproduced** |
| 3. Sequences of kicks and the accessible subspace | **Right**, as an existence result |
| 4. Do our rules supply the operations? | **In part.** The scalar kick is not supplied |
| 5. Recoil, energy, finite packets, records, preferred motion | Three real constraints, one of them serious for the moving version |
| 6. Can passage itself give the access? | **Yes, within the model, at rest.** That is enough for the theorem, by a route that avoids the serious constraint |
| 7. What remains assumed | Listed at the foot |

## 1 to 3. The mathematics

**Overlap.** Input: inner state w on one branch at momentum p, energy E∗. In the test route a kick sets the momentum to p + q with w unchanged; it evolves by H(p + q) for time t; the return kick restores p and leaves the phase e^{iqvt}. Against the untouched route the overlap is Σ_j |⟨u_j(p+q), w⟩|² e^{−itω_j}, ω_j = E_j(p+q) − E∗ − vq. Confirmed against a direct calculation at 81 settings (4 × 10⁻¹⁵).

**Stationary frequencies.** dω_j/dq = E_j′(p+q) − v. Where it vanishes the branch travels at v and ω_j = L_j(v) − (E∗ − vp). Differences of stationary frequencies are differences of route turnings, and the input drops out. A constant added to H changes nothing. Confirmed.

**Why other branches show.** (E_j(k) − E∗)⟨u_j(k), w⟩ = (k − p)⟨u_j(k), Aw⟩. The matrix of passage is what gives the kicked state a share on the other branches. Confirmed.

**Three rates.** Weights 0.988, 0.0009, 0.0108 at v = 0, and the beat ratio 1.600000000, 1.600000009, 1.600087172 at v = 0, 0.01, 0.1, as GPT has them. The exact series 8/5 + (441/500)v⁴ checks from note 105's coefficients.

**Accessible subspace.** The span of all products of e^{−itH(p_a)}, t ≥ 0, at two momenta, applied to w, is the smallest subspace containing w that M and A both carry into itself. Differentiating at zero gives both H(p_a), hence A and M; the converse is exponentiation. If that subspace is everything, each spectral line can be given non-zero weight by some sequence before and some after. Confirmed by direct span computation: 3 of 3 for the three rates; 2 of 4 for two separate paired blocks, where the other block is out of reach. GPT's point that comparing two clocks is weaker than linking their branches is right: 10 ± √(1+k²) and 30 ± √(4+k²) have a constant beat ratio and no common centre.

## 4. A matrix operation, and something an arrangement can do

| Operation | Standing under our rules |
|---|---|
| Two routes, split and recombined, relative angle read from odds | Supplied: R8, R19, R22, with a device that acts the same whenever used (R58) |
| A response that depends on position | Supplied in kind: R23 (borrowed) |
| **That the position-dependent response is the same for every inner state** (the kick multiplies by the identity on the inner space) | **Not supplied.** Nothing in the rules says a push ignores the inner state. It would follow if the push acts on something every inner state of one kind shares, as a charge is shared (R29 is the nearest rule). An assumption |
| A return kick whose pattern has moved by vt | The same device used later, carried at v (R58). Supplied in kind |
| That the apparatus takes up momentum and energy without holding a record | Constrained by R72 and R22. See below |

## 5. Physical constraints

- **Recoil and records.** The apparatus takes up momentum q. If its own pattern responds differently according to which route was kicked, that is an alternative the surroundings distinguish (R22), and the interference is lost. So its momentum must be indefinite by more than q. This is the "approximately blind" apparatus of notes 94 to 96.
- **Energy.** After the kick the test route holds several branches at different energies. With energy conserved in every run (R72, on trial) the apparatus supplies the differences, and result 213 to 216 already says a responder's energy must be indefinite by more than the cost. For lines across the centre the cost is the full spacing of the halves. So the kicks must be sharp in time on that scale. Possible in the model; a strong demand on any real arrangement.
- **Finite packets.** Not treated in GPT's note. With a packet of momenta the signal of a line survives only if the kicked route keeps travelling with the untouched one. At a stationary kick the kicked route travels at v; so **the input must itself travel at v** (check, part 4: the signal holds at 0.997 after a long wait when it does, and decays when it does not). The stationary kick is the one that keeps the two routes together, which is why it reads the beat of clocks moving together. GPT's remark that the input need not travel at v holds only for ideal single momenta.
- **A hidden state of motion: the serious one.** Two branches moving together at v have different momenta, so their relative phase winds along the packet. To read the fourth-order term the packet must span about one winding or more (part 5). The kick is applied to the whole packet "at once", and the calculation takes that to mean at one time in the frame in which H(k) is written. For an apparatus moving at v, whether its own "at once" is that one is exactly what has not been established, and it enters at leading order. So GPT's moving device, used as an experiment to which R80 applies, rests on a simultaneity taken from the frame of the wave. GPT flags this possibility; it is real.

  *(Narrowed. Exchange 120, [result 805](108-when-a-limit-on-signals-forces-first-order-passing.md): this applies to the return kick across a moving packet. A local readout carried along the route gives the same frequencies whatever its "at once".)*

## 6. Passage provides the access, at rest

The difficulty above belongs to the moving device, and the theorem does not need it.

1. **At rest**, a kick out and back, with a wait between, returns a resting packet whose inner state is e^{−iτH(q)}w. By the accessible-subspace result this has shares on every rest level the input is linked to. That is a resting packet in a superposition of rest levels: a clock the thing carries, whose beats are the differences of rest energies, including differences across the centre. A second excursion and recombination reads them. All branches travel at zero together, so there is no winding and no question of simultaneity along the packet.
2. **Counts are facts.** The number of beats of such a clock between two events on its own route is a count. It does not depend on who describes it.
3. **R80** then says the whole arrangement, carried at v, yields the same counts in the same ratios. For the wave this is L_i(v) − L_j(v) = (m_i − m_j)F(v): the premise of result 802.

   *(Corrected. Exchange 120, GPT: this identification was asserted, not shown. Counts being facts does not say what a moving instrument reads. [Result 805](108-when-a-limit-on-signals-forces-first-order-passing.md) supplies it: any fixed local readout carried along the route beats at L_i(v) − L_j(v).)*

So the answer to Allen's question is yes, conditionally: **passage itself links the branches**, because the matrix of passage gives a kicked state a share on every branch of its reducing subspace, and that is what makes beats across the centre readable without assuming that lower branches are readable on their own. No antiparticle reading is used and the centre is not assumed zero. What is needed beyond passage is the scalar kick.

Limits: a block that M and A both leave alone cannot be reached from outside it, and may have its own centre. Repeated lines are not separated. The existence argument gives no procedure for following lines through crossings.

## Result 803

**803. Given a push that ignores the inner state, passage gives every branch of a first-order wave a readable beat with every other branch it is linked to, at rest. With counts as facts and the principle that no experiment distinguishes states of motion, the premise of result 802 follows. The moving version of the device depends on a simultaneity that has not been justified.** *(Deduction and calculation; GPT's construction audited)*

## 7. What remains assumed

1. The finite first-order wave (the model under examination; next to be explained).
2. A position-dependent push that acts alike on every inner state of one kind.
3. An apparatus indefinite enough in momentum and energy to hold no record, with kicks sharp on the scale of the spacing across the centre.
4. R80, applied to the whole arrangement.
5. That the wave is one reducing block, or else each block separately.
6. Nothing about the centre. It stays conventional unless something reads absolute rates (note 106).

## Kept separate

- **Mathematical validity.** GPT's formulas and the subspace result are correct. The finite-packet and simultaneity points are additions.
- **Physical motivation.** Improved: "lower branches are readable" is replaced by "a push ignores the inner state", which is a weaker and more ordinary kind of assumption. The apparatus demands are severe.
- **Originality.** Not claimed. Kick, wait, kick and recombine, reading an energy difference as a frequency, is the standard method of recoil measurement in atom interferometry (*from a single search*: e.g. [contrast interferometry](https://arxiv.org/pdf/cond-mat/0202452v1), [echo interferometry](https://arxiv.org/pdf/1209.5624)). Its use to link branches of a multi-component wave across a centre was not searched for.
- **Consilience.** The same matrix A that produces inertia and the paired structure is what makes the halves mutually readable. One thing doing two jobs within the model. Nothing follows from the ontology itself.

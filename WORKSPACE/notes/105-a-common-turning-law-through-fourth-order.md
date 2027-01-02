# 105 · A common turning law through fourth order

> **Later corrections.** Exchange 118, [result 802](106-the-two-halves-from-relative-clocks.md): the clock argument below used one pattern's absolute turning, which cannot be read. What the principle gives is a common factor for *differences* of rates, and the pairing is then about a centre that need not be zero. Marked in place.

Continues [note 104](104-the-origin-of-the-inertia-assumption.md). Result 801. Exchange 117 (2 January 2027).
Check: [turning_law.py](../checks/turning_law.py), [output](../checks/turning_law_output.txt). My own implementation, with exact arithmetic where it matters.
Rules used: R30, R33, R36, R38, R58, R75, R80, G37. No rule is changed.

**Audited.** GPT's proposed theorem "From a common low-speed turning law to the two halves" (2 January 2027; supplied by Allen as a file, not stored here). It pursues the lead left unexamined in note 104.

## The claim

One direction, H(k) = M + kA, finite Hermitian, M invertible. Every branch E_i(k), with m_i = E_i(0) signed and v_i = E_i′(k), is at rest at k = 0 with non-zero curvature, and obeys

(E_i − k v_i)/m_i = 1 − v_i²/(2κ) + b v_i⁴ + o(v_i⁴),

with the same unknown κ > 0 and the same unknown b for every branch of either sense. **Then** b = −1/(8κ²), A² = κ, MA + AM = 0. So every rest energy has its opposite in equal numbers, the limiting speed is √κ, and the turning factor is exactly √(1 − v²/κ). No speed bound and no number of rest energies is assumed.

## Verdicts

| Point | Verdict |
|---|---|
| The theorem | **Valid as stated.** Derived independently; could not be invalidated |
| 1. Conversion to the energy expansion, signed and repeated branches | **Right** |
| 2. The two trace identities | **Right** |
| 3. Does the quartic assumption conceal the conclusion? | **No**, with one qualification below |
| 4. Can non-zero curvature be weakened? | **Not usefully.** The law itself makes any branch of zero curvature flat; flat branches break the conclusion |
| 5. The approximate version and its link to the exact matching bound | **Valid.** The estimate is loose |
| 6. GPT's objection on free fall | **Right. Note 104 overstated**; corrected in place |

## The audit

**1. The conversion.** With E = m + a₂k² + a₃k³ + a₄k⁴, E − kv = m − a₂k² − 2a₃k³ − 3a₄k⁴. Matching orders: at order two a₂(2a₂m − κ) = 0; the non-zero root is a₂ = κ/(2m). At order three a₃ = 0. At order four a₄ = bκ⁴/m³. Then E² = m² + κk² + (u/m²)k⁴ with u = κ²/4 + 2κ⁴b. Confirmed symbolically with m left signed. Repeated levels: the branches of an affine Hermitian family can be labelled analytically through crossings, so the expansion is available branch by branch, and the proof uses only sums over all branches.

**2. The traces.** tr H² has degree two in k, so the k⁴ terms of Σ E_i² must vanish: Σ u_i/m_i² = 0, and tr A² = Nκ. Every weight 1/m_i² is positive, so a common u is zero: b = −1/(8κ²). The k⁴ coefficient of tr H⁴ is tr A⁴, and on each branch it is κ² + 2u_i, so ‖A² − κ‖²_F = 2Σu_i = 0. The k² coefficient of tr H⁴ is tr C² + 2 tr(M²A²) with C = MA + AM, and equals 2κ tr M²; with A² = κ this leaves tr C² = 0. All three reconstructed. For a generator that is not affine, tr H² and tr H⁴ gain further terms at these orders and the argument fails: one branch √(m² + κk²) meets the whole law with no partner.

**3. What the assumption contains.** It does not contain the value of b, the speed relation or the pairing: those are outputs, and second-order agreement alone does not give them. The three rates 3, 3/2, −1 agree at second order and have b_i = 7/16, −7/20, −7/80 (exact; GPT's table confirmed, with Σu_i/m_i² = 0 and ‖A² − 1‖²_F = 3/2 = 2Σu_i). The qualification: the law is imposed with *signed* rest turning on the branches of the other sense. That is where the two halves enter, as it was in the papers. Imposed on positive branches only, nothing follows.

**4. Non-zero curvature.** At order two the law allows a₂ = 0, and then forces a₃ = a₄ = 0: a branch of zero curvature is flat through fourth order. So "non-zero curvature" is the same as "no flat branch". A flat level appended to a Dirac pair (rest energies 1, −1, 0.6) meets the law and has no opposite. With flat branches present the traces give only tr[A²(κ − A²)] = 0, which settles nothing without a speed bound. A small weakening in another place: zero slope at rest nearly follows from the law at order zero, which gives a₁ = 0 unless b > 0.

**5. The approximate version.** If the quartic coefficients differ by at most d, the trace condition places −1/(8κ²) between their extremes, so each |u_i| ≤ 2κ⁴d and ‖A² − κ‖²_F ≤ 4Nκ⁴d. Then ‖A/√κ‖² ≤ 1 + η with η = 2κ√(Nd), the inertia is exact, zero slope gives P_mAP_m = 0, and the exact matching bound of note 103 applies with g = Nη/(1 + η) when g ≤ 1/256. Each step checks. It is loose: the u_i have both signs and largely cancel in Σu_i, so the true ‖A² − κ‖²_F is far below the bound (2 × 10⁻⁷ against 3 × 10⁻³ in one case), and the square root in η means d must be below about 10⁻⁷/N² before the matching theorem can be invoked. The exact theorem does not depend on any of this.

**6. Free fall.** GPT is right. Add m_iλ_iΦ(x) to branch i: the acceleration is −κλ_i∇Φ, so branch-dependent λ_i change the fall and leave the free spectrum untouched. In note 104 I stated the premise for speed and then, under "Falling alike comes with it", used it for "any route". That widened the premise silently. Falling alike needs a second premise: that the slowing near a mass is also common to every pattern. Corrected in place.

## Result 801

**801. Universality of the slowing through fourth order, for every branch of either sense of a first-order wave, is enough for the two halves, the speed relation and the square-root budget. An existing principle on trial gives that universality at every order. What remains assumed is the first-order wave, and that patterns of the other sense are things to which the principle applies.** *(Deduction; GPT's theorem audited; standard physics reached by another route)*

### What the weak budget now supplies

| Level of universality | Supplies | Needs in addition |
|---|---|---|
| Second order | Inertia in one proportion κ; both senses must occur | |
| Second order, exactly two rates | Opposite rates, κ = (top speed)², the square-root budget | That there are exactly two rates |
| **Fourth order** | All of that for **any** number of rates, with no speed bound | Nothing about the number of rates |

So "exactly two rates" is no longer needed. Allen asked that it be kept as something to explain; with fourth-order universality the question does not arise.

### Do existing CO principles give the universality?

**Yes, conditionally: R80 gives it at every order.** R80 (on trial): no experiment whatever distinguishes states of uniform motion.

*Picture.* Two different clocks carried together. If motion slowed one by a different factor from the other, then counting how many ticks of one fall in a tick of the other would tell you how fast the pair was moving.

*(Corrected. Exchange 118, GPT, [result 802](106-the-two-halves-from-relative-clocks.md). The argument below counts relative turns "per own turn", which needs one pattern's absolute turning. By results 792 to 796 that has no consequence and cannot be read. What can be compared is one beat against another. R80 then gives L_i − L_j = (m_i − m_j)F(v), not L_i = m_iF(v): a common offset is left free. The consequences drawn below survive in the form of note 106: pairing about a centre, which is zero only if something reads absolute rates.)*

*Argument.* Two patterns moving together at speed v have own turnings m_B f_B(v) and m_B′ f_B′(v). The number of relative turns per own turn, 1 − m_B′f_B′/(m_Bf_B), is a pure number that an arrangement moving with them can find. By R80 it is what it is at rest, 1 − m_B′/m_B. So f_B = f_B′ at every speed. Nothing is assumed about the form of f, a limiting speed, or the energy law.

Then GPT's theorem takes over: for a first-order wave the common f must be the square root, and the rates must pair. On this route **R30 becomes a consequence** of R80 and first-order passing, where before it was borrowed. And R80 applied across kinds of matter gives one κ for every kind that can be carried together, which is one limiting speed for all matter. That light's speed is the same speed is not obtained here.

*Its limits.*

- R80 is on trial and is itself the relativity principle. It is not derived from possibility and commitment. *Recalled, not checked:* that a relativity principle alone fixes the kinematics up to one constant is standard.
- **Observed clocks against mathematical branches.** R80 speaks of experiments. It gives a common f to patterns that can be prepared moving together and compared. Whether a pattern turning the other way is such a thing is the same question as before: the physical standing of the negative branches. If it is not, R80 covers the positive branches only, and the theorem does not apply.
- The comparison needs the relative turning of two patterns to be examinable, which needs suitable interactions (exchange 112).
- *Maybe* R80 is the motion form of "no absolute reference" (G37). Not examined.

**Nothing in the existing principles picks out fourth order in particular.** R80 gives all orders or none.

**The second premise, for falling.** R38 (on trial) says a thing held still near a mass behaves in every respect like a thing moving at the local fall speed. With a common f that would make the slowing near a mass common too, and supply GPT's missing premise. But its clock part was derived from stationary turning, which already presupposes that everything falls alike, and R36 was fitted to falling. So the existing rules do not supply falling alike independently.

### What remains independently assumed

1. Inner states as components of a finite wave whose passing is first order in k.
2. No rest energy zero and no flat branch.
3. That the principle of no preferred motion applies to patterns of both senses of turning.
4. That the turning a packet accumulates along its route is E − kv, which takes routes, and so space and time, for granted.
5. For gravity: that slowing near a mass is common to all patterns.

## Kept separate

- **Mathematical validity.** GPT's theorem is correct. The R80 argument is elementary.
- **Originality.** No search was made for this theorem. With the full relativistic law assumed, pairing for an affine model is the one-line trace argument already in the first paper; what is new here, if anything, is that fourth order with unknown coefficients suffices.
- **Physical motivation.** Stronger than before: one stated principle, R80, in place of a posit about inertia. It still rests on R80 and on the standing of the negative branches.
- **Consilience.** If adopted, three things previously separate, the budget rule (R30), inertia equal to rest energy, and the paired rest energies, would come from R80 with first-order passing. One credit, not three: they are now one consequence. Nothing follows from the ontology itself.

## Open, for Allen

- Whether R80 is to be applied to patterns turning the other way.
- Whether the first-order wave is to be explained or taken.
- No rule has been changed.

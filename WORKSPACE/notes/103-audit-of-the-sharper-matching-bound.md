# 103 · Audit of the sharper matching bound

Continues [note 102](102-audit-of-the-inertia-papers.md). Result 798. Exchange 115 (2 January 2027). An audit of mathematics. No physical rule is changed.

**Audited.** GPT's proposed improvement of the stability theorem, relayed by Allen: under the hypotheses of Theorem 2, for g ≤ 1/256,

ρ_j = |p_j − q_j|/(p_j + q_j) ≤ g/(1 − 3g/2).

**Check.** [audit_sharper_bound.py](../checks/audit_sharper_bound.py), [output](../checks/audit_sharper_bound_output.txt). My own implementation. GPT's 513 arrangements were not supplied and are not relied on.

Notation as in note 102. p = p_j < q_j = q, P = {|m| ≤ p}, D = PMP/p, B = PaP, J = (1 − P)aP, C = DB + BD on the compressed space.

## Verdicts

| Claim | Verdict |
|---|---|
| ρ ≤ g/(1 − 3g/2) for g ≤ 1/256 | **Valid as stated.** Every step checked by hand; could not be invalidated |
| Leading coefficient 1 as g → 0 is optimal | **Valid**: two levels give ρ = g exactly |
| The exact bound ρ ≤ g | **Unproved.** No counterexample found. Open |
| The relaxed examples with ρ/g > 1 | **Not realisable** by Hermitian contractions. Not counterexamples |

The original 5g proof stays as it is. The new argument depends on it (it uses ρ ≤ 5g and the inertia step) and does not replace it.

## The proof, step by step

1. **Truncated weighted cut.** f = max(0, 1 − m²/p²) is decreasing in |m| with values in [0, 1], so the weighted cut applies. For two levels inside P the weight is (m_i + m_j)²/p²; for a level inside and one outside the term is non-negative and is dropped. Hence ‖C‖²_F ≤ 2g. Right.
2. **Inner crossing.** From |m| ≤ 7p/8 to outside P the crossing factor is at least (1 − ⅞)/(1 + ⅞) = 1/15. So ‖J_inner‖²_F ≤ 15g. Right.
3. **Spectral lower bound.** For a unit vector with inner and outer norms u, w: ⟨D²⟩ ≥ (49/64)w², and ⟨B²⟩ = ⟨Pa²P⟩ − ‖Jv‖² ≥ 1 − g − (√(15g)u + w)². With u² + w² = 1 the sum is the stated two-by-two quadratic form less g. Its least eigenvalue at g = 1/256 is 0.595992, and less g and √(2g) it is 0.503697; over all 0 < g ≤ 1/256 it never falls below that. So (D ± B)² = D² + B² ± C ≥ ½, and ≤ 2 + √(2g). Right.
4. **The vector.** Inertia of D + sB is constant for |s| ≤ 2 by the original proof, so s = ±1 may replace ±2. The dimension count and the constraints on v are unchanged. Right.
5. **Matrix absolute values.** On the positive spectral subspace X v = |X| v, so 2Bv = (|X₊| − |X₋|)v. With U = |X₊|, V = |X₋|, both at least 1/√2: U(U − V) + (U − V)V = U² − V² = 2C, and in the eigenbases each entry of U − V is the entry of 2C divided by a sum of two eigenvalues, at least √2. So ‖U − V‖_F ≤ √2 ‖C‖_F and ‖Bv‖² ≤ ‖C‖²_F/2 ≤ g. Right.
6. **The negative part of v.** Eigenvalues lie in [0.7071, 1.4451] ⊂ [0.70, 1.46], so ‖(X± − 1.08)v‖ ≤ 0.38, and averaging gives ‖(D − 1.08)v‖ ≤ 0.38. On the negative part |D − 1.08| ≥ 1.08, so y² ≤ (0.38/1.08)² = 0.1238 < ⅛. Right.
7. **The crossing deficit, spent once.** The cut identity is exact: Σ_{i∈P}(r_i − D_i) equals the sum of T_ij times positive crossing factors. Write r_i − D_i = (d_i − D_i) − (d_i − r_i). The first sums to at most g. The second sums to Δ = tr[P(1 − a²)P], which is non-negative because r_i ≤ d_i. So crossing + Δ ≤ g. The factors are at least ρ on positive columns to negative rows (those rows have magnitude at least q once the intervening ones are deleted), and at least 1 on same-sign blocks. So ρa₀² + b₀² + c₀² + Δ ≤ g. **Right, and this is the step that makes the improvement possible**: the original proof bounded each block by g separately.
8. **The estimate of ‖Jv‖.** Triangle inequality by blocks, then (a₀x + c₀y)² ≤ (ρa₀² + c₀²)(x²/ρ + y²). And ‖Jv‖² + ‖Bv‖² + ⟨P(1 − a²)P⟩ = 1 with the last term at most Δ. Since x²/ρ + y² ≥ 1 the Δ terms combine to something non-positive. Maximising −(K − x²)b₀² + 2xy b₀ + y² over b₀ gives y²K/(K − x²) ≤ y²/(1 − ρ). So 1 − g ≤ gx²/ρ + (1 + g + ρ/(1 − ρ))y². Right.
9. **Bootstrap.** Rearranged: 1 − g/ρ ≤ [g + (g + ρ/(1 − ρ))y²]/x². With ρ ≤ 5g the right side is at most 2.014g, giving ρ ≤ g/(1 − 3g). Substituting that gives 1.431g, so ρ ≤ g/(1 − 3g/2). Right. The argument in fact gives the coefficient 10/7 in the limit; 3/2 is a safe rounding.

No unstated assumption was found. The check carries out all of this, for every admissible v, on the instances of note 102 and on 600 random ones: 3,652 inequalities, none violated.

## Is ρ ≤ g exactly true?

**The relaxed examples are not counterexamples.** Keeping only the row sums r_i ≤ 1, the least g for a heavy pair with mismatch ρ and a tiny pair beside it is exactly ρ/(1 + ρ): the deficient heavy level borrows a little coupling from both tiny levels, where each unit of coupling is worth 2 to it and costs them 1. That gives ρ/g = 1 + ρ. But three rows of that optimum are saturated. For a Hermitian contraction, a saturated row lies in the space where a² = 1, and a maps that space to itself; the fourth level would then lie in it too, and its row is not saturated. So no contraction has those entries. Numerically the least operator norm over the free phase is 1.030.

**With an actual contraction the borrowing costs far more than it gains.** In the natural family (tiny pair; heavy pair; the heavy surplus level uncoupled from the tiny pair) the contraction forces the tiny pair to fall short by about (1 + 2/θ) times what the heavy level gains, where θ ≤ 1 is the slack left in the heavy row. The least g in the family is ρ, at no coupling.

**Searches over actual contractions.** Local searches started at the two-level extremal, embedded among other pairs, and global searches, with four and six levels and g up to 1/256 and up to 0.03, found nothing above ρ/g = 1.0000. Not stored; limited budgets.

**Why the methods here cannot settle it.** Every inequality built from the cuts alone is satisfied by the relaxed optimum, so none can give better than ρ ≤ g/(1 − g). GPT's proof goes beyond the cuts only through ‖Bv‖² ≤ g and y² < ⅛. An exact bound would need the statement that coupling inside P forces a shortfall Δ at least ρ times ‖Bv‖². The family above satisfies that with a great deal to spare, which is a reason to expect ρ ≤ g to be true. It is not a proof.

**What is established.** For the lowest pair, ρ₁ ≤ g (note 102). For every pair the bound is sharp to first order: 1 ≤ sup ρ/g ≤ 1/(1 − 3g/2). Whether the supremum is exactly 1 is open.

## Standing

The sharper bound survives review and can stand beside the original theorem. Whether ρ ≤ g holds exactly is an open mathematical question, recorded here and nowhere else.

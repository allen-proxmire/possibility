# 102 · Independent audit: the inertia papers and GPT's review of them

Result 797. Exchange 114 (2 January 2027). An audit, not an investigation. The two papers were brought in by Allen for this purpose; they, the rules, the README and the research conclusions are unchanged.

**Audited.** [PAPERS/inertia_and_opposites.md](../../PAPERS/inertia_and_opposites.md), [PAPERS/the_two_halves.md](../../PAPERS/the_two_halves.md) (snapshot commit 2004272), and GPT's twelve-page review "Inertia and the two halves" with its script `inertia_audit_checks.py`, both supplied by Allen and not stored here.
**Check.** [audit_inertia_papers.py](../checks/audit_inertia_papers.py), [output](../checks/audit_inertia_papers_output.txt). Written without GPT's script. GPT's script was also run as supplied and passes.
**Method.** Each result was first derived independently, then GPT's proof was read line by line, then attacked numerically. Where nothing broke, that is said.

Notation: units c = ħ = 1. One direction at a time: H(t) = M + tA + R(t), M and A Hermitian, N components. Distinct signed rest energies m_i with projectors P_i and multiplicities d_i. T_ij = ‖P_iAP_j‖²_F. D_i = 2m_i Σ_{j≠i} T_ij/(m_i − m_j) (the group's summed signed curvature). r_i = tr(P_iA²). C = MA + AM.

## Verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Original exact argument, for the affine generator with ‖A‖ ≤ 1 | **Valid as stated** |
| 2 | The two papers as distinct proofs | **One proof in two variants**; all essential dependencies shared |
| 3 | GPT: gap in passing from ‖R‖ ≤ Bk² to a bound on speeds | **Correctly identified** |
| 4 | Which theorem the gap touches | **The approximate one only** |
| 5 | Deficit identity (1) and equality case (GPT Theorem 1) | **Valid as stated** |
| 6 | Scalar spectral test as a weaker input | **Valid**, with a qualification on "weaker" |
| 7 | Smallest-magnitude proof; one-sided, group-mean condition; repeated levels | **Valid as stated** |
| 8 | Four-component blocks in three dimensions; weights of the two halves | **Valid as stated** |
| 9 | What survives with zero levels; without the speed bound | **Valid as stated** |
| 10 | Stability theorem: equal counts and \|p_j − q_j\|/(p_j + q_j) ≤ 5g for g ≤ 1/256 | **Valid as stated.** Could not be invalidated. The constant is far from sharp *(exchange 115: sharpened to g/(1 − 3g/2); exchange 116: sharpened to g exactly, which is optimal; both in [note 103](103-audit-of-the-sharper-matching-bound.md))* |
| 11 | Finite-scale theorem, bound (6), corollary with orders ε^(2/3) and ε^(1/3) | **Valid as stated** |
| 12 | Two four-state families; speed-capped modification; optimal exponents | **Valid as stated** (an asymptotic proof; the script illustrates it) |
| 13 | Counterexamples to relaxed assumptions (GPT p. 11) | **All verified** |
| 14 | Search table in the_two_halves.md | **Partly verified**: its scripts are not in this repository |

No substantive claim of GPT's review was found false.

## Part 1. The original argument

**Derivation.** With zero slope at rest (P_iAP_i = 0), second-order perturbation gives, for a group, the curvature matrix K_i = Σ_{j≠i} P_iAP_jAP_i/(m_i − m_j). "Inertia is rest energy" is 2m_iK_i = P_i. Its trace is the papers' (∗): D_i = d_i.

- Weight by 1 and sum: the pairs give Σ_i D_i = 2Σ_{i<j}T_ij = tr A². So tr A² = N. With ‖A‖ ≤ 1, N squares none above 1 that sum to N are all 1: A² = 1.
- Weight by m_i² and sum, then subtract Σ m_i²d_i = Σ_{i<j}T_ij(m_i² + m_j²) (which uses A² = 1): Σ_{i<j}T_ij(m_i + m_j)² = 0. Every term is non-negative, so A joins m_i only to −m_i. That is MA = −AM.

Each step checked. **Valid for the exact affine generator.**

**Two papers, one proof.** Both use the same two weighted traces of (∗) and the same speed bound. *The two halves* adds step 0 (Σ d_i/m_i = 0, so both signs must occur, with no speed bound), the two-group rank argument, and a last step by equality in the Cauchy–Schwarz inequality, tr(AMAM) = −tr M² with ‖AMA‖_F = ‖M‖_F. It then gives the first paper's last step as "a shorter last step". These are variants, not independent confirmations.

**The gap.** The papers say that for |m_i| ≪ k ≪ 1/B "the speeds are the eigenvalues of a". A speed is a slope dE/dk, and it contains R′(k). The hypothesis bounds ‖R‖, not ‖R′‖: R(t) = Bt² sin(ωt) obeys the bound for every ω and has unbounded slope. GPT is right. The curvature step ("R adds at most a share of order B|m_i|, dropped") also makes the equalities approximate.

**What it touches.** Not the exact theorem: for H = M + tA on the whole line, sorted energies are 1-Lipschitz exactly when ‖A‖ ≤ 1 (divide by t and let t grow; the converse is Weyl's inequality). It touches the theorem with a remainder, in both its speed step and its exactness. The papers' limiting statement survives once "nothing outruns c" is read as: sorted energies are 1-Lipschitz on a window reaching well beyond the rest scale (Part 4).

## Part 2. The strongest exact theorem

**Deficit identity.** With F(t) = tr[L H² − ½H⁴], L > ‖M‖², W = L − M²: H² = M² + tC + t²A² + o(t²), so the t² coefficient of tr H⁴ is 2 tr(M²A²) + tr C², using cyclicity on the non-commuting products. Hence tr W − [t²]F = tr[W(1 − A²)] + ½‖C‖²_F. Confirmed by exact polynomial fitting on 240 random complex cases with repeated and zero levels (worst error 4e-12).

**Equality.** With ‖A‖ ≤ 1 both terms are non-negative, and W > 0 strictly, so equality holds exactly when A² = 1 and C = 0. No invertibility of M is used. Necessity and sufficiency both hold.

**"Weaker input".** True in form: one inequality on one spectral coefficient replaces N curvature conditions and the zero-slope condition, and is implied by them. The qualification: it is equivalent to the conclusion, so it compresses the hypothesis and gives no new physical reason for it. GPT says this itself.

**Smallest-magnitude proof.** For the group of least |m_i|, 2m_i/(m_i − m_j) ≤ 1 for every other group, with equality only at m_j = −m_i (write x = m_j/m_i, |x| ≥ 1, x ≠ 1). So d_i ≤ D_i ≤ r_i ≤ d_i. Equality forces T_ij = 0 except to the opposite, and (1 − A²)P_i = 0, so A carries the group isometrically into its opposite. The opposite is also of least magnitude, so the same holds back: equal dimensions, a block reducing both M and A. Remove and repeat. Only D_i ≥ d_i and the group mean are used. This is a genuinely different proof from the papers'.

**Repeated levels, zero levels.** Groups handle repeats throughout. With zero levels, Theorem 1 still gives the algebra if the squared-energy condition is imposed at zero too; the curvature form cannot be imposed there, and a zero level left unconstrained breaks pairing (Part 5).

**Four components.** On a block M² = μ², the matrices M/μ, A₁, A₂, A₃ are four mutually anticommuting Hermitian involutions, so the block is a multiple of four. GPT's explicit reduction was followed and is right. Testing the axes suffices because (A_i ± A_j)²/2 = 1 ± {A_i, A_j}/2 ≤ 1 for both signs.

**Weights of the halves.** With β = M/|m| on a block, {β, H} = 2|m|, so an eigenstate of energy E has ⟨β⟩ = |m|/E and weights (1 ± |m|/E)/2. Exact at every momentum for the affine model; confirmed to 6e-14.

**Without the speed bound.** Σ d_i/m_i = 0 and tr A² = N survive. With two groups the full matrix equations force the off-diagonal block to full rank both ways, so equal dimensions and opposite energies, with the common proportion equal to ‖A‖². With three or more the speed bound is needed (3, 1.5, −1).

## Part 3. The stability theorem (GPT pp. 5–7)

Statement: with D_i ≥ (1 − δ)d_i, ‖A‖² ≤ 1 + η, a = A/√(1+η) and g = N(δ+η)/(1+η) (or the smaller Σ(d_i − D_i)₊ for a): if g ≤ 1/256 the positive and negative counts agree, and the separately sorted magnitudes satisfy |p_j − q_j|/(p_j + q_j) ≤ 5g.

Every step was checked by hand.

1. **Normalisation and g.** For a, D_i scales by 1/(1+η), so d_i − D_i ≤ d_i(δ+η)/(1+η). Right.
2. **Cut identity.** Σ_{i∈S}(r_i − D_i) = Σ_{i∈S, j∉S} T_ij (m_j + m_i)/(m_j − m_i): inside S the terms cancel in pairs. With |m_j| > |m_i| both numerator and denominator carry the sign of m_j, so every crossing factor is positive. Upper bound g from r_i ≤ d_i. Right.
3. **Weighted cuts.** Layer-cake integration over the level sets of a decreasing f is legitimate since each level set is a set S. f = 1 − m²/‖M‖² gives ‖Ma + aM‖_F ≤ ‖M‖√(2g); f = u²/(m² + u²) gives the scaled bound (5). Both right.
4. **No eigenvalue crosses zero.** (M + sa)² = M² + sC + s²a² ≥ (1 − √(2g) − g)(M² + s²), using a² ≥ 1 − g and (5) at u = |s|. M and a are both invertible, so the inertia of M + sa is constant and equals that of a and of −a. Counts are N/2. Right.
5. **Compression.** P(M/p + sa)²P = (D + sB)² + s²J†J exactly, because M commutes with P. Right.
6. **Lost couplings.** From the inner part |m| ≤ 3p/4 the crossing factor is at least (1 − ¾)/(1 + ¾) = 1/7, so ‖JP₀‖²_F ≤ 7g. From the outer part ‖JP₁‖ ≤ 1 and s²/(s² + 9/16) ≤ 64/73 for |s| ≤ 2. Right.
7. **Constants.** 1 − √(2g) − 8g − 64/73 = 0.00365 at g = 1/256. Positive, by a small margin. Right.
8. **Dimension argument.** D ± 2B each have as many positive eigenvalues as D. Two subspaces of dimension P₊ in a space of dimension P₊ + n₋ meet in dimension at least P₊ − n₋ = b. Right.
9. **Intervening negatives.** There are at most j − 1 negatives below q_j and at least j positives up to p_j, so the negatives strictly between number fewer than b. Each costs one linear constraint on v, so a unit v remains. Right.
10. **The W inequality.** ‖D ± 2B‖ ≤ 3, and X² ≤ 3X on the positive subspace of X. Averaging the two signs: ⟨D² + 4B²⟩ ≤ 3⟨D⟩, so ⟨W⟩ ≤ 1 − ⟨B²⟩ ≤ ‖Jv‖² + g with W = 1 + (D² − 3D)/4. W ≥ ½ on [−1, 1], and W ≥ 109/64 where D ≤ −¾. Right.
11. **Removing rows.** J′v = Jv. On the outer negative columns ‖J′‖ ≤ 1 with W⁻¹ ≤ 64/109. On the rest, crossing factors are at least 1/7 (small negatives), 1 (positive to positive) or ρ (positive to a negative of magnitude at least q), so the squared Frobenius norm is at most g·max(7, 1/ρ), and W⁻¹ ≤ 2. Right.
12. **The contradiction.** ‖Jv‖² ≤ κ⟨W⟩ and ⟨W⟩ ≤ ‖Jv‖² + g with ⟨W⟩ ≥ ½ give 1 ≤ κ + 2g. If ρ > 5g then κ + 2g < 64/109 + 0.4 + 2/256 = 0.995. Right.
13. **Multiplicities, ties, ratios, close levels.** Nothing in 1–12 uses a gap, a bound on mass ratios, or simplicity of levels. Ties p_j = q_j are trivial. M → −M leaves every D_i unchanged, which handles q_j < p_j.

No unstated assumption of invertibility, gap, orthogonality or dimension was found. The only invertibility used is of M (levels non-zero, a hypothesis) and of a (proved).

**Attack.** The check carries out the whole chain, including an explicit construction of v, on instances chosen to be hard: the two-level case at the edge g = 1/256, mass ratios to 10¹², level spacings to 10⁻¹¹ with strongly mixed partners, degenerate groups, GPT's family B, and 400 random near-paired cases. 16,595 inequalities, none violated. Separately, a linear-programming relaxation that keeps only r_i ≤ d_i (so it contains every true case) was searched: random level sets in the stored check give at most 1.004, and longer runs with optimisation over the levels (not stored) reached 1.005.

**On the constant.** Two levels 1 and −q with full coupling give mismatch/g = 1 exactly, so no constant below 1 is possible. For the lowest pair, 1 is provably enough: the least level has D_i ≤ d_i·2p₁/(p₁ + q₁). The evidence is that the true constant is close to 1, not 5. GPT claims only sufficiency, correctly.

*Limits of the attack.* Double precision. The relaxed search is evidence, not proof. An early search reported a ratio of 21; it was traced to solver tolerance at g ≈ 10⁻⁸ and vanished with tighter tolerances.

## Part 4. Finite scale and sharpness (GPT pp. 8–10)

- **The repair.** Sorted energies of M + tA and H(t) differ by at most Bt² (Weyl), valid through crossings and degeneracies. Curvatures then differ by at most B, so δ = δ₀ + 2ε with ε = B‖M‖. The speed hypothesis enters only as z(2s) − z(s) ≤ s for the top energy z. No derivative of R is used. The gap is repaired without a hidden derivative bound.
- **Bound (6).** Lower bound on z(2s) by the top eigenvector of A; upper bound on z(s) from (M + sA)²; then u ≤ r√(2N(δ + 2u)) + r²/2 + 5Bs and the absorption 2r√(Nu) ≤ u/2 + 2Nr². All checked. The use of bound (2) there needs no smallness of g.
- **Intervals.** The window |t| ≤ 2s is stated, and must reach beyond the rest scale with Bs small. Stated.
- **Orders.** With s = m∗ε^(−1/3): U = O_N(ε^(2/3)), so list mismatch and ‖A² − 1‖ are O_N(ε^(2/3)) and ‖MA + AM‖_F/m∗ is O_N(ε^(1/3)). They follow. Constants depend on N, as stated.
- **The families.** Family A: all four D_i = 1 by substitution, lists match exactly, ‖A² − 1‖ = h²/3 + …, ‖C‖_F = 2h. Family B: row and column sums of w give every D_i = 1, list mismatch ¼h², partners strongly mixed. Confirmed.
- **The speed cap.** For an eigenvector with slope above 1, ‖(A − v)x‖ = O(h) and ⟨M⟩ = O(h), while ‖(M − ⟨M⟩)x‖ ≥ ½, so |t| ≥ c/h. Replacing t by f(t) caps every speed and costs ‖R‖ ≤ (λ − 1)|t| ≤ Kh³t². Every hypothesis of the finite-scale theorem is met. The argument is an asymptotic proof; sampled speeds (peak 0.99999) only illustrate it.
- **Optimality.** With ε = Θ(h³): family B attains list mismatch Θ(ε^(2/3)), family A attains ‖A² − 1‖ = Θ(ε^(2/3)) and ‖C‖ = Θ(ε^(1/3)). Fitted exponents 0.667, 0.667, 0.333. The exponents cannot be improved at fixed N.

## Part 5. Relaxing the assumptions

All six of GPT's counterexamples were verified: inertia asked of the upper branch only (1 with −x); a zero level left unconstrained, and its three-dimensional triplet; no speed bound (3, 1.5, −1, ‖A‖ = √(3/2)); a common proportion only (the same, scaled: all 2/3); the single branch √(m² + t²) with Bm = ½. The lift to three directions by Pauli matrices works.

**Two weakenings beyond GPT's.**

- *Zero slope need not be assumed.* For the least level, D_i ≤ r_i − T_ii ≤ d_i − T_ii. So D_i ≥ d_i with ‖A‖ ≤ 1 forces P_iAP_i = 0, and inductively for all. (The trace of the curvatures of a group is tr K_i whether or not the group splits at first order.)
- *Pairing needs less than the algebra.* The smallest-magnitude argument for the *lists* uses only r_i ≤ d_i, the group mean of the squared speed matrix, not ‖A‖ ≤ 1. With group-mean inertia and group-mean squared speed, energies and multiplicities pair. The algebra A² = 1 needs either ‖A‖ ≤ 1 or the curvature of every branch. Example: levels 1, 1, −1, −1 with unequal couplings is paired, meets both means, and has A² ≠ 1.

**Six things to keep apart.**

| | Status |
|---|---|
| The mathematical inertia condition | D_i ≥ d_i, one-sided, group mean. Enough |
| The physical argument from universal free fall | Gives a common ratio only. Unit value and the coupling law are further assumptions. Not mathematics |
| Extension to negative-energy branches | Indispensable: without it 1 with −x passes for any x in (0, 1). The strongest physical input |
| Speed bound on the linear coefficient | ‖A‖ ≤ 1: the clean hypothesis for the exact theorem |
| Speed bound on the complete dispersion | Implies the former only for the affine model on the whole line, or approximately through bound (6) |
| Exact and approximate linearity | Exact: the algebra. Approximate: pairing to O(ε^(2/3)), algebra to O(ε^(1/3)), and no better |

## Part 6. Literature and originality

Targeted search, ten queries, 2 January 2027. Abstracts and search extracts were read, not full texts, except as noted. Bhabha, Gel'fand–Yaglom and the Russian literature were not opened. No mathematical-reviews database was available.

| Precedent | Assumes | Concludes | Relation |
|---|---|---|---|
| Dirac 1928 | E² = m² + k² at all k | the algebra, by squaring | Familiar ingredient |
| Sartor, [arXiv:0903.3828](https://arxiv.org/abs/0903.3828) | two positive-energy solutions for all momenta, one mass | anticommutation and the need for negative energies | Overlapping. Nearest found. Full law assumed |
| Harish-Chandra 1948, [abstract](https://repository.ias.ac.in/30811) | the second-order equation with a fixed rest mass | first-order matrix equations | Different: the law is assumed |
| Relativistic oscillator-strength sum rules: Goldman and Drake, [Phys. Rev. A 25, 2877](https://dx.doi.org/10.1103/PhysRevA.25.2877); [physics/0403072](https://arxiv.org/pdf/physics/0403072); [arXiv:1301.2644](https://arxiv.org/abs/1301.2644) | a Hamiltonian linear in momentum | the double commutator vanishes, so the sum over all states is zero and positive- and negative-energy contributions cancel | **Step 0 and (∗) summed are this, in other words.** Familiar ingredient |
| Two-band k·p and "semirelativity": Zawadzki, [arXiv:1701.07067](https://arxiv.org/abs/1701.07067) | two bands, a gap, one coupling | the relativistic form, a top speed, mass from the gap | The two-group case, run the other way. Familiar ingredient |
| Lattice automata: Bialynicki-Birula, [hep-th/9304070](https://arxiv.org/abs/hep-th/9304070); D'Ariano and Perinotti, [arXiv:1306.1934](https://arxiv.org/pdf/1306.1934) | locality, unitarity, homogeneity, symmetry, minimal dimension | Weyl and Dirac in the long-wave limit | Different statement. No inertia input, no free mass list |
| Stability of approximate representations: Gowers and Hatami, [arXiv:1510.04085](https://arxiv.org/abs/1510.04085), and the almost-commuting literature | relations holding approximately | nearness to an exact representation, in a normalised norm | Overlapping in spirit with the stability theorem. Does not give relative eigenvalue matching |
| Relative perturbation of indefinite Hermitian matrices: Veselić and Slapničar 1993; Dopico, Moro and Molera, [Linear Algebra Appl. 309 (2000)](https://core.ac.uk/display/82056752) | a perturbation small relative to \|A\| | relative eigenvalue bounds | Familiar tools. I tried to obtain the stability theorem from them and could not: the natural perturbation M(1 − a²) + Ca is not small in the required scaled sense |

**Assessment.**

- **A. The physical route** (normalised inertia at rest, for every branch, with a limiting speed, forcing opposite pairing for any number of masses): not found. Its ingredients are known. The closing step was not located.
- **B. The exact deficit characterisation:** not found. It is two lines of trace algebra and may be known and unstated.
- **C. The stability and relative-matching theorem:** not found, and not implied by the tools above as far as I could see. The most substantial new mathematics here, if it is new.
- **D. The sharpness constructions:** purpose-built. No precedent sought beyond the above.

Nothing identical, and nothing that directly implies these, was found. That is a statement about a short search.

## Part 7. Plain assessment

**Mathematical validity.** The original theorem is right for the exact linear model. Its version with a remainder had a real gap, now repaired. GPT's additions are right as far as I can check: a cleaner exact theorem, a second proof, a stability theorem with no spacing or ratio assumption, a finite-scale theorem, and examples showing its exponents are the best possible.

**What GPT got wrong.** Nothing substantive. Three qualifications: the constant 5 is sufficient and not sharp; its script tests the 5g bound only on cases very near exact pairing, so the script is weak evidence for that theorem; and "weaker input" means a compressed hypothesis, not a new reason.

**Originality.** Not established either way. No precedent found for A, B or C in a short search.

**Physical motivation.** Separate from the mathematics and weaker than it. Free fall gives a common ratio, not unity. The inertia law for negative-energy branches carries half the theorem and rests on treating them as testable things.

**Relevance to CO.** Kept apart from the investigation, as before. If brought in: given wave components with a first-order generator, inertia equal to rest energy on every branch, and a limiting speed, the two rest groups at m and −m with equal numbers of states need not be put in. That would remove one supplied structure at the price of one strong assumption. None of the three inputs follows from the ontology itself; in this repository they correspond to borrowed rules (the budget, mass as rate of turning, the gravity rules). The papers cite folders of the earlier formalisation, which were not consulted.

## Standing

An audit. No rule, paper or conclusion is changed. Whether to bring the result into the investigation is Allen's decision.

*(Exchange 115, Allen: "Yes, bring the two inertia papers into the investigation. Preserve their original text and provenance." They are brought in. Their text is unaltered. **Provenance:** `inertia_and_opposites.md` was supplied by Allen and added in commit d31586f (1 January 2027), with its script in 7909e66; `the_two_halves.md` was uploaded by Allen in commit 2004272 (2 January 2027). Both cite folders and scripts of the earlier formalisation (`../every_state_falls/`, `../why_the_least/`, `the_two_halves.py`, `close_rates.py`) which are not in this repository and have not been consulted. Mathematical validity, physical motivation, originality and relevance to CO remain separately assessed, as above. GPT has since confirmed the two weakenings of Part 5 for the exact model. The sharper matching bound is audited in [note 103](103-audit-of-the-sharper-matching-bound.md). No physical rule has been changed.)*

# Inertia equal to rest energy, and the need for opposites

A statement about any finite set of waves, with its proof, what it leans on, and what was known.

## The statement

A wave with N components, on a line or in space, has for long waves the generator

$$H(\mathbf k)=M+\sum_j k_jA_j+R(\mathbf k),\qquad \|R(\mathbf k)\|\le Bk^2,$$

M and the A_j constant Hermitian N × N matrices, in units where c = ħ = 1. The eigenvalues of M are the rest energies m₁, m₂, …, any number of them, of any size and either sign, the i-th with d_i states.

**Suppose**

1. *No branch has rest energy nought.*
2. *Inertia is rest energy, for every branch, positive or negative:* near k = 0, along every direction,

$$E_i=m_i+\frac{k^2}{2m_i}+\dots$$

(so no branch moves at k = 0).

3. *Nothing outruns c.*
4. *The masses are light:* every |m_i| is small against 1/B. What follows is exact as B|m_i| → 0, with N and the ratios of the masses held. Short of that it can be out by as much as a fractional power, about (B|m|)^⅓ in an example built for the purpose.

**Then** for every unit direction n, with a = Σ_j n_jA_j,

$$\boxed{\,a^2=1,\qquad aM=-Ma\,}$$

So the rest energies come in opposite pairs, m and −m, with as many states in each. And since n is any direction, A_iA_j + A_jA_i = 2δ_ij and H² = M² + k² to this order: the long waves are a stack of Dirac equations, one or more for each mass, each of four components in three directions.

Number of components, spin, opposite energies, relativity's full energy law and turning symmetry are not assumed.

## The proof

Let P_i project on the i-th rest energy, and T_ij = tr(P_i a P_j a) ≥ 0, which is the same both ways. By 2, P_i a P_i = 0. By 4, R adds to the curvature at most a share of order B|m_i|, dropped. Then 2 is second-order perturbation theory:

$$2\sum_{j\ne i}\frac{T_{ij}}{m_i-m_j}=\frac{d_i}{m_i}. \qquad(*)$$

*First,* multiply (∗) by m_i and add over i. The pairs give

$$\mathrm{tr}\,a^2=2\sum_{i<j}T_{ij}=N .$$

For waves with |m_i| ≪ k ≪ 1/B the speeds are the eigenvalues of a. By 3 none exceeds 1 in size. N squares, none over 1, that add to N, are all 1. So **a² = 1,** and Σ_j T_ij = d_i.

*Second,* multiply (∗) by m_i³ and add, then take away Σ_i m_i²d_i = Σ_{i<j}T_ij(m_i² + m_j²):

$$2\sum_{i<j}T_{ij}(m_i^2+m_im_j+m_j^2)-\sum_{i<j}T_{ij}(m_i^2+m_j^2)=\sum_{i<j}T_{ij}(m_i+m_j)^2=0 .$$

No term is below nought. So a joins m_i only to −m_i, which is **aM = −Ma.** Since a² = 1 it does so one to one, and the two have equally many states. ∎

## How much of the answer is in what is assumed

A good deal. Relativity's law is E = ±√(m² + k²). Item 2 is its beginning, for small k. Item 3 is a bound at its far end. The statement is that the two ends fix the middle, the pairing and the algebra.

*For matter with just two rates of turning the value is not needed.* If inertia is rest energy in some one proportion, the two are opposite and the proportion is their own top speed squared (`../opposites_traced/`).

*With the whole law assumed,* pairing takes one line: the energies add up to tr H, which is linear in k, and square roots can add up to something linear only if each cancels against its opposite.

*What each keeps out.*

| drop | what gets through |
|---|---|
| 1 | one state at m and three at nought, joined with strength 1/√2: right inertia, top speed 0.71, **no opposite** |
| 2 for the negative branches | 1 with −½, and T₁₂ = ¾ |
| 3 | 3, 1.5 and −1: right inertia for all three, top speed 1.22 |
| 4 | a single state with E = √(m² + k²): its curvature, 1/m, is put in by hand, and grows without bound as m falls |

(In every row the rest hold. The second and third are for one direction; joined with the three Pauli matrices they hold in space.) The inertia also has to be the rest energy *exactly*. If it were κ⁻¹ times it, with κ < 1 the same for all, lopsided sets come in: 1, 2, −1.2 and −1.5 need a top speed of 1.075 at κ = 1, so they get under c at κ = 0.86.

*The first row matters most.* A spinless field with mass is a real thing. Written as a first-order wave its components are its rate of change, its three slopes and m times itself. The rest energies are then m, −m and three noughts. It obeys E² = m² + k² and nothing outruns c. But a joins ±m to the noughts and never to each other, and aM ≠ −Ma. It has an opposite; the statement is not what gives it one. So **the statement says what matter must be like when all its inner states have rest energy and its inertia comes from passing between them, none of it put in by hand. It does not say that all matter is so.**

## Where item 2 might come from

*From falling alike.* Let every rest energy be slowed in a field by one factor, the clock rate 𝒩(x). The force on a wave at rest is −m∇𝒩, and its acceleration is −(m/m_in)∇𝒩. If all fall alike, m/m_in is one number for all. If they fall at the rate clocks are seen to slow by, −∇𝒩, that number is one. That is item 2.

*For the negative branches* it needs them to be real things that can be tested. If the negative states are filled, an empty one is a positive excitation of energy −E(−k), and the same rule asked of it is item 2 for the branch it left. If they are only a feature of the formulas, item 2 for them is a separate assumption. The positron's inertia, against the energy given off when it meets an electron, tests it without any fall. The only direct test of *falling* is antihydrogen's, right to about a quarter (ALPHA-g, Nature 621, 716, 2023).

## What was known

- *Dirac* (1928) got the algebra from E² = m² + k², by squaring.
- *Sartor* (arXiv:0903.3828) got it, and the need for negative energies, without squaring: from two positive solutions with the full law at all momenta, one mass, up to four components. The nearest found.
- *Farrelly and Short* (arXiv:1312.2852): for massless waves, discrete steps with two inner states give Weyl's equation for long waves, once the axes are renamed or the directions made alike; with three they need not.
- *D'Ariano and Perinotti* (Phys. Rev. A 90, 062106): Dirac's equation from locality, sameness and symmetry of a network.
- (∗) added over i is the solid-state sum rule for effective masses.

*What seems to be left:* any number of masses and components, and only the two ends of the law. Not found stated, in two short searches; the older work on wave equations with many masses (Bhabha, Harish-Chandra, Gel'fand and Yaglom) was not opened. Each step is a line of textbook algebra, and it may be known to those who work with multiband models, or be thought too plain to state.

## On a grid

If the inertias are right to a share δ and speeds are capped at 1 + η/2, the pairing holds with error of order N(δ + η), whatever the ratio of the masses. But masses too close for that cannot be told apart, and a may join each to the other's opposite (GPT's exchange 123). The proof keeps them apart only if they differ by more than about the square root of the error. In the example found, the two shares are alike in size.

Numbers: [`inertia_and_opposites.py`](inertia_and_opposites.py), `_out.txt`.

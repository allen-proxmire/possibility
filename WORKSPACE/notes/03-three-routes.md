# 03 · Three routes

Supports RESULTS 10–11. Rules used: R6, results 7 and 9; R12 for the second rule only.

## The picture

Three routes A, B, C to one spot. Measure the odds with each route alone, each pair, and all three. Seven numbers. The rules so far do not leave them independent.

## Rule 1: pairs fix the triple (result 10)

With contributions a, b, c added and squared:

    P_ABC = |a + b + c|²
          = P_AB + P_BC + P_AC − P_A − P_B − P_C

because the square only ever produces terms involving two contributions at a time.

- Needs: adding (result 7), the square (result 9), independent routes (R6).
- Does **not** need one angle. It holds for any contributions that add and are squared, including the polarization example in note 01.
- Example: singles 1, 1, 1; pairs 2, 2, 0. Then all three = 2 + 2 + 0 − 3 = 1. Simple adding of odds would say 3.

A different power would break it. With odds = size^4, for instance, terms involving three contributions at once appear.

**Experiment.** Sinha et al. (2010) measured all the combinations with three slits and photons and bounded the three-way term to less than one hundredth of the expected two-way term.

**Limitation.** R6 is not exact for real slits: the wave through slit A is slightly different when B is open. An analysis based on solving Maxwell's equations for realistic three-slit devices finds the three-way term generally nonzero for that reason. So the test is of "adding + square + independent routes" together.

**Credit.** This rule was not used to choose any assumption. The square was fixed by conservation under linear mixing (result 9), and the three-route rule then follows.

## Rule 2: two pairs limit the third (result 11)

If each contribution is a size and **one** angle, and all sizes are 1, the pair odds are 2 + 2 cos(angle difference). The three angle differences add to zero. Writing x, y, z for their cosines:

    x² + y² + z² − 2xyz = 1

- Example: AB = 2 and BC = 2 mean two quarter-turn differences. The third difference is then zero or a half turn, so AC is 4 or 0. Never 2.

**Needs exactly one angle.** With polarization (note 01) every pair can be 2. With a three-part direction (quaternions) the relation also fails in general.

**Experiment.** Peres (1979) proposed this relation as a test of one angle against the quaternion alternative. A photon version has been carried out, but Adler argues that within standard quaternionic theory the relevant quantities come out complex anyway, so the photon experiment does not test it. **Open.**

**History.** Stated as a general consequence in exchange 2. Narrowed in exchange 3 when Allen asked whether one angle had been shown necessary.

---

## Full record: results 10–11

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**10. Pairs fix the triple.** *(Deduction + Experiment)*
- Says: with three routes, all-three = (sum of the three pairs) − (sum of the three singles). Example: singles 1 each, pairs 2, 2 and 0, so all three must give 1. Simple adding says 3.
- Rests on: results 7 and 9, R6. **Does not need R12.**
- Experiment: a 2010 three-slit photon experiment bounded any extra three-way effect to under 1% of the two-way effect (Sinha et al.).
- Limits: R6 is not exact for real slits. A published analysis argues the three-way term is generally nonzero for realistic slit devices for that reason (De Raedt et al.). So a small measured deviation would not by itself break results 7 and 9.
- Not put in: this rule was not used to choose anything.

**11. Two pairs limit the third — only when a single angle is all that distinguishes the routes.** *(Deduction)*
- Says: singles 1 each, pairs AB = 2 and BC = 2, then AC must be 0 or 4.
- Rests on: R12 exactly, plus results 7 and 9.
- Limits: fails when routes differ in something else. Counterexample with polarization: A horizontal, B vertical, C horizontal with a quarter-turn delay gives 2 for every pair, AC included.
- Experiment: this is the idea of the Peres test (1979) for one angle against a richer three-part one. What the photon version rules out is disputed (Adler). **Open.**
- History: stated too generally in exchange 2. Narrowed in exchange 3.

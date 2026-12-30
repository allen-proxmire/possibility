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

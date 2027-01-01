# 02 · Adding, linearity and the square

Supports RESULTS 6–9. Rules used: R7, R9, R10, R11, R13–R16, R19.

## 1. Order alone does not give adding (result 6)

"No route is singled out" says the order of combining does not matter. Try

    x ∘ y = x + y + xy(x + y)

- Order: symmetric in x and y.
- Nothing: x ∘ 0 = x.
- Opposites: x ∘ (−x) = 0.
- Grouping: (1 ∘ 1) ∘ (−1) = 4 ∘ (−1) = 3 − 12 = −9, but 1 ∘ (1 ∘ (−1)) = 1 ∘ 0 = 1.

So order, a "nothing" and opposites are not enough. Grouping has to be assumed too.

## 2. Order and grouping give adding (result 7)

Assume the combining rule

- ignores order and grouping (R9),
- is smooth (R10),
- has a "nothing" and no wrap-around (R11),
- has an opposite for every contribution (R7).

Then there is a relabeling of contributions under which combining is ordinary addition.

- For contributions on a line this is the classical result on the associativity equation (Aczél).
- For contributions in a plane, a smooth combining rule with these properties makes the plane a commutative group. Connected commutative groups of this kind are products of lines and circles. Excluding circles (wrap-around) leaves the plane with ordinary addition.

**Status of the mathematics:** quoted from memory. Not yet checked against a source. See REFERENCES.md.

**What it does not give:** opposites. Positive amounts also combine by addition and ignore order and grouping. R9 cannot tell the two cases apart.

## 3. Linearity (result 8) — corrected in exchange 6

Adding is about combining at one place. Linearity is about what a device f does to contributions on the way: f(a + b) = f(a) + f(b).

Two separate assumptions are needed.

- **R15, devices see only the total.** Two routes merging with contributions a and b come out as f(a + b), the same as one route carrying a + b.
- **R19, whole routes add.** Each complete route has its own contribution. Route A through the device contributes f(a), route B contributes f(b), and the spot's total is f(a) + f(b).

Both describe the same arrangement, so f(a + b) = f(a) + f(b). With smoothness (R10), an additive f is linear over ordinary numbers.

**The cubing device, f(x) = x³, against each:**

| Device | Two routes of 1 | R15 | R19 |
|---|---|---|---|
| cubes the total | 8 | holds: one route carrying 2 also gives 8 | broken: each route alone gives 1, and 1 + 1 ≠ 8 |
| cubes each route | 2 | broken: one route carrying 2 gives 8 | holds |

History. In exchange 4 Claude named R15 as the missing assumption. Allen pointed out that cubing the total satisfies it. He was right: the clause as worded is exactly "the device sees only the total." R19 had been implicit since the first exchange and was the half doing the other part of the work.

**Linear over which numbers?** An additive, smooth f on a plane is linear over ordinary numbers: any 2-by-2 table of real numbers. That includes turning (which respects the angle) and mirror-flipping (which does not). Linearity over complex numbers needs one more thing: the device commutes with a quarter turn. Not adopted (G1).

## 4. The square (result 9)

Assume a spot's odds depend only on the size of its own total (R13), and try odds = size^p (R16).

- **With linear mixing.** If the total odds are conserved (R14) while alternatives mix gradually, p must be 2. For every other p the only linear maps that conserve the total are reshuffles of the alternatives combined with sign or angle changes; there is no gradual mixing. This is Aaronson's result.
- **Without linearity.** Any p can be conserved. Replace each weight w by sign(w)·|w|^(p/2), rotate, and undo the replacement. The total of |w|^p is unchanged and the mixing is gradual. So linearity is doing real work. (Checked in checks.py.)

**Dropping the power-rule form, for plus/minus contributions — a sketch, not a proof.**
Let odds = g(w) with g smooth, g(0) = 0, g > 0 otherwise. Suppose g(x) + g(y) is conserved along a gradual linear mixing of two alternatives. The curves g(x) + g(y) = constant are then the paths of a linear flow that stay bounded, and such paths are ellipses. So g(x) + g(y) is a function of a quadratic expression in x and y. Since the left side has no cross term and treats x and y alike, the expression is x² + y² up to scale, and g(w) = k·w².
Gaps: that the flow's paths are closed curves; that "function of a quadratic" must be the quadratic itself. To be written out (OPEN_QUESTIONS Q9). Not attempted for contributions with an angle.

---

## Full record: results 6–9

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**6. Order alone does not give adding.** *(Calculation)*
- Says: the rule x + y + xy(x + y) ignores order, has a "nothing," and has opposites, yet 1, 1, −1 gives −9 or 1 depending on grouping.
- Rules out: X4.

**7. "Add first" follows from order and grouping.** *(Deduction, using borrowed mathematics)*
- Says: if combining ignores order and grouping, is smooth, has a "nothing," has opposites and does not wrap around, then after relabeling the contributions it is ordinary addition.
- Rests on: R7, R9, R10, R11.
- Limits: conditional on R9, which is on trial. The theorem is quoted from memory and not yet checked against a source (WORKSPACE/REFERENCES.md). Opposites are still supplied by observation.
- Supersedes: X3.

**8. Grouping does not give linearity. Two further assumptions together do, over ordinary numbers.** *(Deduction + Calculation)*
- Says: let contributions add but let a device cube what passes. Grouping holds at every spot; linearity fails. Linearity needs both of:
  - **R15**, devices see only the total;
  - **R19**, whole routes add.
  Together they say (device on the sum) = (sum of device on each). With R10 the device must then act linearly.
- The cubing device against each:
  - cube the **total**: two routes of 1 give 8. Satisfies R15 (a single route carrying 2 also gives 8). Breaks R19 (each route alone gives 1, and 1 + 1 is not 8).
  - cube **each route**: gives 2. Satisfies R19. Breaks R15.
- Rests on: result 7, R10, R15 and R19 (both on trial).
- Limits: gives linearity over ordinary numbers only. A device could still mirror-flip the angle (G1).
- Corrects: X5. **Itself corrected in exchange 6 (X7):** Claude first claimed R15 alone was the missing assumption. Allen checked and found the cubing device satisfies it.

**9. Odds = size squared.** *(Deduction, using borrowed mathematics)*
- Says: with linear mixing, conserved total odds and gradual mixing, the only power rule is the square. Every other power allows only reshuffles and sign or angle changes.
- Rests on: result 8, R13, R14, R16.
- Limits: linearity is essential. Without it any power can be conserved: stretch the weights, rotate, stretch back (checked). For plus/minus contributions the power-rule restriction can be dropped, by a sketch that is not yet a proof. For contributions with an angle it has not been dropped.
- History: stated in exchange 2 without the linearity condition. Corrected in exchange 3.

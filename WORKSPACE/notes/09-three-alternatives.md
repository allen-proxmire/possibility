# 09 · The count with three or more alternatives

Supports RESULTS 32 (corrected), 33–35. Rules used: R14, R17, R20, R25; results 7, 9, 18.

Allen (exchange 12):

> test whether the count is mathematically consistent when there are three or more alternatives instead of two. Can different pairs of alternatives reach the commitment threshold independently while maintaining a consistent whole pattern? Can you test that without knowing the threshold?

## The picture

With two alternatives there is one pair and one count. With three there are three pairs and three counts, and each pair reaches the threshold when it reaches it. Nothing ties them together.

Two detectors side by side, each responding weakly with n carriers:

- **A:** the left one fired.
- **B:** the right one fired.
- **C:** neither fired.

A and C differ in the left detector's n carriers. B and C differ in the right detector's n carriers. A and B differ in all 2n.

Now pick a threshold between n and 2n. The rule says A and B are settled apart. It says A and C are not, and B and C are not. So C is still tied to both A and B, while A and B are cut from each other.

What became actual? "Not B" and "not A" are not exclusive alternatives. C belongs to both.

## What "consistent" means

The pattern of the whole arrangement (R17) gives odds for any way of reading it, including blurred readings that combine alternatives. Those odds come from the alternatives' contributions and the relationships between pairs. A pattern is consistent if no reading gets negative odds.

Write a table S with one entry per pair of alternatives: 1 if the rule keeps their relationship, 0 if it cuts it. Applying the rule multiplies each pair's relationship by its entry.

**Fact used (Schur product theorem, from memory).** The result is a consistent pattern for every starting pattern exactly when S, as a table, has no negative "eigenvalue."

**For a table of 0s and 1s** this happens exactly when "kept" is transitive: A–C kept and C–B kept imply A–B kept. Reason: the offending three-by-three block

    A  B  C
    1  0  1
    0  1  1
    1  1  1

has eigenvalues 1, 1 + √2 and 1 − √2. The last is negative. Conversely, if "kept" is transitive the alternatives fall into blocks, and a table of all-ones blocks is fine.

Checked numerically: the two conditions agreed in all 22,230 random cases tried.

## A test that needs no threshold (result 33)

"Kept" means "count below the threshold." It is transitive **for every possible threshold** exactly when, among any three alternatives, the two largest counts are equal. Call such counts *tree-like*, because that is what successive branching produces.

So the test is: look at triples of counts. If the two largest are always equal, a sharp threshold is safe whatever its value. If some triple has them unequal, every threshold falling between them breaks the pattern.

Checked: all 1,014 tree-like random arrangements were consistent at every threshold.

## The result (result 34)

The two-detector counts are 2n, n, n. Not tree-like.

| n | threshold | pairs kept | transitive | lowest odds of any reading |
|---|---|---|---|---|
| 5 | 5 | none | yes | +33% |
| 5 | 6 to 10 | A–C, B–C | **no** | **−14%** |
| 5 | 11 | all | yes | 0 |
| 50 | 51 to 100 | A–C, B–C | **no** | **−14%** |

The −14% is for equal odds with every relationship intact beforehand. The reading that goes negative sets C against A and B together, with weights 1, −0.71, −0.71.

**Every threshold of 2 or more has such an arrangement:** take n to be half the threshold, rounded up. Checked for thresholds 2 to 199.

A threshold of 1 is always consistent ("differs in any carrier" is transitive in the right way). But a threshold of 1 says a single record commits, and erasure refuted that long ago (X6).

### Answers

- Can different pairs reach the threshold independently? **Yes.**
- While keeping a consistent whole pattern? **No, not in general.**
- Can this be tested without knowing the threshold? **Yes.** The failure occurs at every value from 2 up.

The sharp pairwise count, R25 as stated, is retired (X14).

## Repairs

### Tried and rejected: remove one of the pair

When A–B passes, remove A or B by chance and leave C alone. Start with odds 1/3 each. Afterwards C has odds 1/2. An alternative that was not involved has had its odds changed. That breaks conserved odds (R14).

### Survivor 1: gradual, carrier by carrier (R27)

Let each carrier that tells a pair apart reduce that pair's relationship by a fixed factor f. A pair differing in M carriers keeps f^M of its relationship. This is always consistent: 4,000 random arrangements with 3 to 7 alternatives never gave a negative value.

The reason is that it is what would happen if each carrier separately had its own condition settled, one at a time. Each such event is a proper commitment in the sense of R20: it settles that carrier's condition and whatever must be true given that, and leaves the rest open. Whole alternatives then come apart as carriers telling them apart are settled.

As a rule for commitment: one carrier at a time, by chance. The count is the number of chances. No threshold, but a rate, which is again a number nothing supplies. Allen has asked to leave the number open.

This is the structure of known "spontaneous collapse" proposals. It also passes the cat-state bound in its weakened form (result 28): a chance-based rule is not excluded by a fidelity of 0.56.

### Survivor 2: blocks (R28)

Put two alternatives in the same block if a chain of alternatives joins them, each link below the threshold. Commit only between blocks.

Always consistent, at any threshold. For the two detectors with n = 5:

| threshold | blocks |
|---|---|
| 4 | A, B, C separately |
| 7 | all three together |
| 11 | all three together |

It never produces the inconsistent middle case. The cost: C holds A and B together however unlikely C is. With a continuous range of in-between alternatives, such as a pointer that could rest anywhere, nothing would ever commit.

R28 depends on how the alternatives are arranged relative to one another, not on an amount. It is an example of what Allen meant by keeping other possibilities open.

## The correction to result 32

Claude wrote in exchange 11 that with independence from the future, "what remains is a threshold, or a chance, on some present amount." Allen: that does not follow. He is right. Independence from the future rules out looking ahead. It leaves open rules that depend on earlier interactions, on present conditions elsewhere, on the structure of the alternatives, on the kind of interaction, or on many small commitments.

## A question this raises

Tree-like counts make any sharp threshold safe. Successive branching gives tree-like counts: each new carrier records only something earlier carriers already told apart. Side-by-side responses do not. Whether the alternatives that matter physically are tree-like is open (OPEN_QUESTIONS Q26).

---

## Full record: results 33–35

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**33. When a sharp rule for several alternatives is consistent.** *(Deduction, using borrowed mathematics)*
- Says: suppose a rule keeps some pairs' relationships in full and cuts the others. The whole pattern stays consistent, meaning no way of reading the arrangement gets negative odds, exactly when "kept" is transitive: if A–C is kept and C–B is kept, A–B must be kept. Then the alternatives fall into blocks.
- A test that needs no threshold value: the rule is consistent at **every** threshold exactly when the counts are tree-like, meaning that among any three alternatives the two largest counts are equal.
- Rests on: results 7 and 9; the Schur product theorem (from memory).
- Checked: agreement in all 22,230 random cases tried; all 1,014 tree-like arrangements consistent at every threshold.

**34. The sharp pairwise count fails for three alternatives.** *(Calculation)*
- Arrangement: two detectors, each responding weakly with n carriers. A: left fired. B: right fired. C: neither fired.
- Counts: A–B differ in 2n carriers. A–C and B–C differ in n each. Not tree-like.
- For any threshold above n and up to 2n, the rule cuts A–B and keeps A–C and B–C. Starting from equal odds with every relationship intact, one way of reading the arrangement (C against A and B together) then has odds of −14%.
- For every threshold of 2 or more there is such an arrangement. So the failure does not depend on the threshold's value.
- Answers Allen's questions in exchange 12: different pairs **do** reach the threshold independently; the whole pattern is then **not** consistent; and this **can** be tested without knowing the threshold.
- Rules out: X14 (R25 as stated).

**35. What survives the three-alternative test.** *(Calculation)*
- **Gradual, carrier by carrier.** If each telling carrier reduces a pair's relationship by a fixed factor, the whole pattern is consistent for any number of alternatives (4,000 random arrangements, never a negative value). This is how ordinary records behave (result 18). Turned into a commitment rule it becomes R27: commitment one carrier at a time, by chance.
- **Blocks.** Committing only between blocks (R28) is consistent at any threshold. In the two-detector case it gives either three separate blocks or one block, never the inconsistent in-between. Cost: an unlikely in-between alternative holds everything together.
- **Rejected repair.** Removing one of a pair that passes, and leaving the third, changes the third's odds from 1/3 to 1/2.
- Limits: consistency only. Neither survivor has been tested against experiment.

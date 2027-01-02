# 08 · Multiplying, a self-multiplying chain, and the fourth case

> **Later corrections.** Some statements in this note were corrected, withdrawn or qualified in later exchanges. The account directly below was written at the time and may still state them. Each is marked in place in the full record further down, and the marked correction is the current position. Affected: result 32 (exchange 12).

Supports RESULTS 28 (corrected), 29–32. Rules used: R17, R25, R26; results 7–9, 19.

Allen (exchange 11):

> Check how IBM actually prepared those 120 qubits. Wasn't the distinction multiplying during preparation?
>
> Also consider a chain that multiplies a distinction through its own internal interactions, without further external intervention. Would that necessarily commit?

## 1. How the 120-qubit state was made (results 28, 29)

From the paper (Javadi-Abhari et al. 2025), read for this note.

- **A root qubit** is put in superposition. It sits near the middle of the chip.
- **The distinction is passed outward** by two-qubit gates along the chip's couplings, breadth-first. The 120-qubit circuit is 18 gate-layers deep. After each layer more qubits carry "0 or 1" in step with the root.
- **Each step is an outside gate.**
- **Temporary uncomputation.** The root is disentangled as soon as it has passed the distinction to its neighbours, left idle, and re-entangled only in the final layer.
- **Error detection.** Extra qubits check pairs for agreement. Runs with a flagged error are thrown away. The 120-qubit run kept 28% of its shots. These checks do not catch the kind of error that would look like a commitment to "all 0" or "all 1."
- **Verification.** Fidelity 0.56(3) at 120 qubits by direct fidelity estimation. At 100 qubits, parity oscillations gave 0.536(8). Anything above 0.5 shows all the qubits are involved.

**So Allen is right.** The distinction was multiplying during preparation, from 1 carrier to 120. Claude's statement in exchange 10 that "the carriers are held isolated and stay 120" described only the end of the run.

**Two things this changes.**

1. Multiplying under way did not commit (result 29). But every step was driven from outside, so this says nothing yet about self-driven multiplying.
2. The bound is weaker than "the threshold is above 120." Fidelity 0.56 means the relationship between "all 0" and "all 1" survived in part. That rules out a rule that commits **every time** below about 120. It does not rule out a rule that commits with some chance. Ordinary noise accounts for the shortfall in standard terms.

## 2. A system that multiplies a distinction by itself (result 30)

### The picture

A seed that is either "off" or "on," and N other carriers, all starting "off." One fixed interaction, never switched on or off: *if the seed is on, each other carrier steadily turns.* Nothing is done from outside after the start.

Put the seed in both alternatives at once and watch whether its two alternatives can still cancel.

### The calculation

With the seed off, the others stay as they are. With the seed on, each turns through an angle g·t. The likeness of one carrier's two conditions is cos(g·t), and for N carriers the likeness is cos(g·t)^N (result 18). The fringe strength on the seed is |cos(g·t)|^N.

| time | N = 1 | N = 5 | N = 20 | N = 120 |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 |
| T/2 | 0.71 | 0.18 | 0.001 | 0 |
| **T** | 0 | 0 | 0 | 0 |
| 3T/2 | 0.71 | 0.18 | 0.001 | 0 |
| **2T** | 1 | 1 | 1 | 1 |

At time T every one of the N carriers is fully turned if the seed is on, and each alone tells the alternatives apart. Multiplicity N. At 2T the same interaction has turned them all the way round and the distinction is back in the seed alone. Cancellation is complete again.

### A real chain

Nearest-neighbour version: each site, if on, turns the next one. Fixed interaction, computed exactly for short chains.

| sites | seed's fringe falls to | later returns, unaided, to |
|---|---|---|
| 4 | 0 | 0.93 |
| 8 | 0 | 0.44 (within the time examined) |

The chain scrambles the distinction more than it copies it, and the return is partial and slower as the chain grows. But a finite closed system keeps coming back.

### Answer

**Would such a chain necessarily commit? No.** Under the rules so far (adding, linear mixing, the square, and a pattern belonging to the whole arrangement), a closed system's multiplying is one gradual mixing of the whole, and it can run back, even unaided.

So if self-multiplying *did* commit, that would be a new rule, and it would predict something definite: the return at 2T fails. That is where a commitment rule and standard physics disagree (OPEN_QUESTIONS Q23).

## 3. The candidate, split by tense

"Multiplication that keeps going" has two readings.

- **Future tense:** the multiplying *will* continue. That depends on what the carriers meet later. Allen's working requirement R26 (a fact is independent of future events) excludes it before any test (X13).
- **Present tense:** the distinction *is being* multiplied by the carriers' own interactions, with no step-by-step outside control. Whatever the count. This satisfies R26 and was fixed as the candidate (X12).

## 4. The fourth case (result 31)

**Case, chosen by its structure:** many separate carriers whose mutual interactions create the two alternatives, followed by a check of the relationship between the alternatives.

**Predictions, fixed first.**

| Rule | Prediction |
|---|---|
| X12: commits once multiplying by its own interactions | relationship gone |
| R25: plain count, threshold above about 120 | relationship intact (20 is too few) |
| Standard quantum mechanics | relationship intact |

**The experiment.** Omran et al. (2019): 20 atoms in a row. All atoms are coupled alike to a laser. Neighbouring atoms cannot both be excited (the blockade), which is their own interaction. A shaped pulse takes the row to "0101…" and "1010…" together. Every atom alone tells which. Parity oscillations demonstrate the relationship; fidelity at least 0.54.

**Verdict.** The candidate fails.

**Caveats.**

- The laser acted on all atoms throughout, and addressing beams were applied to particular sites. This is not "no outside intervention at all." No laboratory case found is free of it.
- Claude knew this experiment and could guess its outcome. "Chosen in advance" holds only in this sense: the candidate's wording and its prediction were fixed before the paper was checked.
- The plain count is not tested by this case.

**Record, before anything is changed:**
- What X12 said: any self-driven multiplying is a fact, at any count.
- What went wrong: at 20 carriers the relationship between the alternatives was still there.
- Rescue considered: add a threshold. That turns X12 into R25. So X12 is retired and not kept as a separate candidate.

## 5. What kind of rule is left (result 32)

- R26 allows only what is present.
- "Is multiplying" has failed.
- What remains is a threshold, or a chance, on some present amount.

The plain count is the one candidate proposed and not refuted. It needs a number. Nothing in the picture supplies one.

In terms of START_HERE's three questions:

- **What did we start with?** Commitment as a sharp fact.
- **What did we have to add?** A number saying how much is enough. This is the first addition that is not already in standard physics.
- **What can we now explain that we didn't put in?** Nothing yet from this addition. It is unrefuted and uncredited.

---

## Full record: results 29–32

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**29. Multiplying, even while under way, did not commit.** *(Experiment)*
- Says: in the 120-qubit preparation the distinction passed from 1 carrier to 120 over 18 layers and the relationship between the alternatives was still demonstrable afterwards.
- Rests on: the paper's description of the preparation (Javadi-Abhari et al. 2025).
- Limits: every step was an outside gate. Says nothing about multiplying by the carriers' own interactions. See 30 and 31.

**30. A distinction that multiplies through a system's own interactions need not commit.** *(Calculation)*
- Says: take a seed and N other carriers with one fixed interaction that is never switched: if the seed is "on," each other carrier turns. At time T all N carry the distinction and each alone tells the alternatives apart. At 2T the same interaction has undone it and cancellation on the seed is complete again. Holds for any N (checked to 120).
- A nearest-neighbour chain behaves less cleanly but the same way: with 4 sites the seed's cancellation falls to zero and later returns to 93% with nothing done from outside; with 8 sites, to 44% within the time examined. A finite closed system keeps coming back.
- Rests on: results 7–9 (adding, linear mixing, the square) applied to the whole system as one arrangement (R17).
- Answers Allen's question in exchange 11 ("Would that necessarily commit?"): **no.** Nothing in the rules so far makes it commit. A rule that says it does is an addition, and it would predict that the return at 2T fails.
- Limits: calculation only. The clean case is a star, not a chain.

**31. Fourth-case test of "commits once it is multiplying by its own interactions."** *(Experiment)*
- Candidate (X12), fixed first: a distinction commits once it is being multiplied by the carriers' own interactions, whatever the count.
- Case, fixed by its structure before checking the paper: many separate carriers whose mutual interactions create the two alternatives, then a check of the relationship between them.
- Predictions: the candidate says the relationship is gone. The plain count (threshold above 120) says it is intact. So does standard quantum mechanics.
- Outcome: 20 atoms in a Rydberg array. The alternatives "0101…" and "1010…" arise through the atoms' own blockade interaction under a uniform laser pulse, and parity oscillations demonstrate the relationship (Omran et al. 2019).
- Verdict: **the candidate fails.**
- Caveats:
  - A uniform outside drive acted throughout, and addressing beams were used on particular sites. It is not a case with no outside influence at all. No laboratory case found is.
  - Claude knew this experiment existed. "In advance" means only that the candidate's wording and prediction were fixed before the paper was checked.
  - 20 is below the count's bound, so the plain count is not tested by this case.

**32. What kind of rule is left.** *(Deduction)*
- Says: with R26, a rule for commitment cannot look to the future. "Is multiplying" has failed (31).
- **Corrected in exchange 12.** Claude first concluded that what remains is "a threshold, or a chance, on some present amount." Allen: "independence from the future doesn't necessarily imply a threshold or a chance based on some present amount. Keep other possibilities open." He is right. R26 excludes one thing and selects nothing. Rules it leaves open include ones that depend on:
  - earlier interactions and how they accumulate;
  - present conditions elsewhere (if R24 fails);
  - the *structure* of the alternatives and not any amount (R28 is an example);
  - the kind of interaction and not how much of it;
  - many small commitments, each settling little (R27 is an example).
- Cost of the candidates so far: each needs a number that nothing in the picture supplies. Left open at Allen's direction.
- Rests on: R26, results 28–31.

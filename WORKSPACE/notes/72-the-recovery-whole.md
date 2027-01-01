# 72 · Multiplicity and the smallest whole needed to recover interference

Second investigation of exchange 77. Supports RESULTS 488–494. Nothing commits in any of it.

## 1. Three ways to hold a distinction

A thing on two routes; five carriers.

| | each holds a complete record alone | fewest from which the route can be told | fewest needed to recover interference |
|---|---|---|---|
| every carrier a complete record | 5 | 1 | 5 |
| every carrier a faint record | 0 | none suffices | 5 |
| one record held only jointly | 0 | 5 | 1 |

**Picture.** A secret. Told whole to five people: anyone can tell you, and to take it back you must reach all five. Written once and torn into five pieces that mean nothing alone: you need every piece to read it, and burning any one piece destroys it.

## 2. Three quantities

- **Multiplicity:** how many things each hold the distinction alone.
- **The reading set:** the fewest things from which it can be learned.
- **The recovery whole:** the fewest things that must be gathered, with the thing, to recover its interference.

They are not equivalent. Easy to read goes with hard to undo, and the reverse.

| effect | belongs to |
|---|---|
| what recovery takes; how near "never" is to "cannot" | recovery whole |
| how available and how robust the distinction is | multiplicity |
| whether it can be learned, and from how little | reading set |

## 3. The whole grows while the parts look classical

Faint records, 0.9 alike each:

| carriers | 1 | 5 | 20 | 100 | 1000 |
|---|---|---|---|---|---|
| thing alone: coherence | 0.900 | 0.590 | 0.122 | 0 | 0 |
| any one carrier tells the routes | 0.436 | 0.436 | 0.436 | 0.436 | 0.436 |
| all together | 0.436 | 0.807 | 0.993 | 1 | 1 |
| recovery whole: the thing and | 1 | 5 | 20 | 100 | 1000 |

The openness has not gone. It has moved to a whole too large to handle.

A candidate meaning for relational size: the size of the recovery whole, for a stated pair of alternatives. A bound thing whose internals stand the same under both has a recovery whole of one.

## 4. Source

All from our rules, with no commitment. Standard physics by another route (from memory; nothing searched).

## 5. For commitment

Directly, nothing. Indirectly: the recovery whole is the scale on which a commitment's one sign, failed recovery with everything included, stops being observable.

---

## Full record: results 488–494

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

---

## Second investigation: multiplicity and the smallest whole needed to recover interference (exchange 77)

Kept distinct from the first. One small calculation, in `WORKSPACE/checks/smallest_whole.py`. Nothing commits anywhere in it.

**488. Three ways a distinction can be held, and three quantities.** *(Calculation)*
- A thing on two routes and five carriers whose conditions depend on the route:

| how the distinction is held | carriers that each hold a complete record alone | fewest carriers from which the route can be told | fewest carriers needed, with the thing, to recover its interference |
|---|---|---|---|
| (1) every carrier holds a complete record | 5 | 1 | **5** |
| (2) every carrier holds a faint record | 0 | none suffices; all five together tell it 0.81 of perfectly | **5** |
| (3) one complete record, held only by all five jointly | 0 | 5 | **1** |

- In every case the thing alone has lost coherence (0.59 in case 2; none in cases 1 and 3).
- So there are three quantities here, not one:
  - **multiplicity:** how many things each hold the distinction alone;
  - **the reading set:** the fewest things from which the distinction can be learned;
  - **the recovery whole:** the fewest things that must be taken together with the thing to recover its interference.

**489. Are multiplicity and the recovery whole equivalent? No.** *(Deduction from result 488)*
- **They agree in case 1.** Each of the carriers holds a complete record; all must be included to recover.
- **Case 2 separates them one way.** No carrier holds a record worth the name, so multiplicity is nil. Yet every one of them must be included to recover in full: leave one out and recovery falls to 0.9.
- **Case 3 separates them the other way, and more sharply.** No carrier, and no four carriers, hold any trace of the route. The route can be read only from all five. Yet interference is recovered with the thing and **any one** carrier.
- **Cases 1 and 3 are mirror images.** Where the distinction can be read from any one, recovery needs all. Where it can be read only from all, recovery needs one. What is easy to read is hard to undo, and the reverse.
- The only general relation: every carrier that holds a complete record alone must be in the recovery whole. So the recovery whole is at least as large as the multiplicity, and can exceed it without limit.
- So my suggestion in result 480, that multiplicity "may be better put as the size of the smallest whole in which coherence is still intact", is **wrong as an equivalence.** They are different quantities.

**490. Which effects belong to which.** *(Deduction; corrects result 472)*

| effect | belongs to |
|---|---|
| what recovery takes | the recovery whole |
| how near "never recombined" is to "cannot be recombined" | the recovery whole |
| how available the distinction is to many independently | multiplicity |
| how robust the distinction is to loss of carriers | multiplicity |
| whether the distinction can be learned at all, and from how little | the reading set |

- "A distinction distributed among many things with no individual holding a complete record" has two opposite meanings, which cases 2 and 3 show: many faint independent shares (hard to undo); or one record held only jointly (easy to undo, hard to read).

**491. Can the relevant whole grow while its constituents behave more and more classically? Yes.** *(Calculation)*
- Faint records, each carrier's two conditions 0.9 alike:

| carriers | 1 | 5 | 20 | 100 | 1000 |
|---|---|---|---|---|---|
| the thing alone: coherence between its routes | 0.900 | 0.590 | 0.122 | 0.000 | 0.000 |
| any one carrier: how well it tells the routes apart | 0.436 | 0.436 | 0.436 | 0.436 | 0.436 |
| all carriers together | 0.436 | 0.807 | 0.993 | 1.000 | 1.000 |
| recovery whole: the thing and | 1 | 5 | 20 | 100 | 1000 |

- The thing alone comes to behave as if it simply took one route or the other. No single carrier ever holds a record. And the arrangement in which the interference still lives is the thing with all thousand.
- **So the relevant whole grows without limit while every constituent, taken alone, looks less and less like anything with open alternatives.** The openness has not gone. It has moved to a whole too large to handle.
- This gives one definite meaning to Allen's "relational size", distinct from mass, number of constituents and extent: **the size of the recovery whole for a stated pair of alternatives.** A bound thing of thousands of constituents whose internals stand the same under both alternatives has a recovery whole of one: itself.

**492. What follows from our rules, and what is established physics.** *(Accounting)*
- **From our rules:** all of results 488–491. They use only that contributions add, that a relationship takes coherence out of a thing's own pattern (R17), and that reversible change can undo it. Nothing about commitment.
- **Established physics:** the loss of a thing's own coherence into a growing whole is the ordinary account of why large things show no interference. Many independent records of one distinction, readable by many, is also a studied idea. The mirror relation of cases 1 and 3 is the familiar complementarity between two ways of questioning the same linked arrangement (it is the same pair of questions as in result 385). All from memory; no literature was searched, at Allen's earlier direction.
- So this is standard physics by another route. What the route adds is the sorting into three quantities and the assignment of effects to each.

**493. What this contributes to the question of commitment itself.** *(Assessment)*
- **Directly, nothing.** Every number above is obtained with nothing actual. Allen's instruction in his note, "Do not identify decoherence with commitment", is borne out: a recovery whole of any size is still a whole in which nothing has happened.
- **Indirectly, three things:**
  1. *Where a commitment's sign can be looked for.* The one potential sign is failure of recovery with everything included (result 422). "Everything" is the recovery whole. So its size is the scale on which a commitment becomes indistinguishable, in practice, from an unexamined relationship.
  2. *What "a complete response" and "an irreversible response" are degrees of.* Completeness is how well the routes can be told from the reading set. Irreversibility, in degree, is the size of the recovery whole. Neither is being settled.
  3. *A caution for any N.* Multiplicity, reading set and recovery whole are all continua on the side of possibility. If N is one of them it describes how classical things look. By result 465 it does not then say that anything happened.
- And one observation, not a proposal: case 3 shows that a large number of things can be involved in a distinction that a single act on one of them undoes. So "many things are involved" does not by itself mean "hard to reverse". Any measure of relational size has to say which of the three it is.

**494. Attempts to break.** *(Deduction)*
- **Is "recovery whole" well defined when recovery is only partial?** In case 2 leaving out one carrier gives 0.9, two 0.81. So it needs a stated degree of recovery. For full recovery it is every carrier with any trace.
- **Does case 3 cheat by using a specially arranged joint record?** It is special. That is its use: it shows the quantities are separable in principle. Ordinary surroundings are like cases 1 and 2.
- **In case 3, is the interference "intact" with one carrier, or only recoverable?** Recoverable by a reversible act on the thing and that one carrier alone, with certainty. That is the sense of "recover" in Allen's question.
- **Does the recovery whole depend on which alternatives?** Yes. Like multiplicity, it belongs to a pair of alternatives.
- **Could the recovery whole shrink?** Yes: any reversible change that undoes part of the record shrinks it (result 433). It is not a one-way quantity.

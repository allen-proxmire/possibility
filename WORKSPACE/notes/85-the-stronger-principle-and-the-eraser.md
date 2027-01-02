# 85 · The stronger principle and the eraser

> **Later corrections.** Some statements in this note were corrected, withdrawn or qualified in later exchanges. The account directly below was written at the time and may still state them. Each is marked in place in the full record further down, and the marked correction is the current position. Affected: result 641 → [result 650](86-remaining-available.md); result 642 → [result 653](86-remaining-available.md).

Supports RESULTS 637–649. Check: `checks/keeping_distinctions.py`.

## 1. Two counterexamples (GPT's)

- **Blurring:** two alternatives, odds move halfway to even each step. Every distinction kept; earlier odds recoverable; no inverse on all patterns; patterns ever harder to tell apart; a direction with nothing actual. Among rules held, only "spreading can be reversed by a fixed process" excludes it.
- **Rates 0, 1, √2:** reversible, every distinction kept, returns as nearly as you like, never exactly.

My capacity argument counted patterns. Capacity has meant alternatives. Two alternatives have unlimited patterns.

## 2. Not a ladder

| world | differ | degree | recover | inverse | exact | nearly | two-way |
|---|---|---|---|---|---|---|---|
| blurring | yes | no | yes | no | no | no | no |
| three rates | yes | yes | yes | yes | no | yes | yes |
| adding one | yes | yes | yes | no | no | no | no |
| re-arrangement | yes | yes | yes | yes | yes | yes | yes |

Two branches: through keeping the degree of difference, and through an available inverse.

## 3. Telling apart

The best odds of saying which of two patterns is present, over all permitted procedures. Uses odds and procedures only.

- No process raises it.
- A process with an available inverse keeps it.

## 4. What the stronger principle adds

- Excludes blurring.
- With limited alternatives: an inverse on every pattern, and near return.
- With "unsorted cases behave as their average": for ordinary chances only leave and swap are allowed, so gradual reversible spreading needs more than odds.
- A reason why sizes and relationships are kept while nothing happens.
- Not: the angle, addition. The square rule only through the earlier route.

## 5. Meanings of the second principle

1. different stays different;
2. the degree of difference is unchanged;
3. what could be brought out still can be, by an available process;
4. only what a happening settles is excepted;
5. available to the whole, not to each part.

## 6. The two principles together

The first lets the past be lost. The second forbids the present to be lost until something happens. So presents correspond one to one between happenings, and histories merge only at happenings.

## 7. The eraser

| found | from the second principle? | else needed |
|---|---|---|
| distinction not destroyed by marking | yes | — |
| undoing restores | yes | an available inverse |
| thing alone no longer returns | no | isolation; order independence; no signalling |
| sorted recovery | no | pair rules |
| faint marker, partial | no | square rule |

The principle supplies the book-keeping. The core principles supply the rest.

---

## Full record: results 637–649

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

---

## Keeping distinctions: two counterexamples, the stronger principle, and the eraser (exchange 90)

Check: `WORKSPACE/checks/keeping_distinctions.py`. No web, capacity mechanism or threshold. Kept open, at Allen's direction: that patterned possibility may have change, duration and some direction of its own, while commitments supply the accumulation of actual history, and that these directions need not have one origin.

**637. The world that blurs.** *(GPT's counterexample; verified)*
- Two alternatives; the whole pattern is the odds p; at each step p′ = 1/4 + p/2.
- Verified: patterns starting at 1 and 0 differ at every step (difference 1, 0.5, 0.25, … 0.00098 at step 10); total odds are kept; the earlier odds are 2p′ − 1/2; that inverse sends the permitted patterns 0 and 1 to −0.5 and 1.5, which are not odds; and the best odds of telling the two apart in one trial fall 1.0, 0.75, 0.625, … 0.5005.
- It is ordinary spreading of chance: the rule on shares [[3/4, 1/4], [1/4, 3/4]]. With nothing becoming actual, it has a direction.

**638. Which existing principles exclude it?** *(Deduction)*

| principle | excludes it? |
|---|---|
| different patterns stay different (G26, weakest meaning) | no |
| every difference is carried in the present (R65, G24d) | no: the odds are the whole pattern |
| total odds kept (R14) | no |
| description independence (G24c); a certain answer changes nothing (R64); order independence (R61); no signalling (R62) | no |
| **spreading can be reversed by a fixed process (R97)** | **yes:** no process undoes it on every permitted pattern |
| direction only from commitments (R89) | yes, but Allen now keeps open that possibility may have some direction of its own |

- So among rules held, **only R97 excludes it**, and R97 went on trial one exchange ago. It is not excluded by anything older, and I do not exclude it for failing to be the standard theory.
- It is the world of result 617: possibility that spreads and blurs with no fact.

**639. Capacity: my error.** *(Correction; GPT's)*
- In result 633 I argued from a limited number of complete patterns. Our meaning of capacity has been a limited number of independent alternatives. Two routes support unlimited patterns, through odds and relationships. On an unlimited set a rule can keep all distinctions and still not be a re-arrangement. The blurring world is one.
- So "keeps distinctions, with limited capacity, therefore reversible" is withdrawn in that form. What replaces it is in result 642.

**640. Three rates 0, 1 and √2; and whether the properties form a ladder.** *(Calculation and deduction)*
- Three alternatives turning at those relative rates. Every distinction kept, the change reversible. The least departure of the relative angles from their start, up to time 10, 100, 1000, 4000: 1.03, 0.077, 0.013, 0.0024. It comes back as nearly as you like and never exactly, since that would make √2 a ratio of whole numbers.
- So result 560's "a closed confined arrangement returns" should read: returns as nearly as you please.
- **The seven properties do not form one ladder.**

| world | differ | degree kept | recoverable | available inverse | exact return | near return | two directions alike |
|---|---|---|---|---|---|---|---|
| blurring | yes | **no** | yes | no | no | no | no |
| three rates | yes | yes | yes | yes | **no** | yes | yes |
| adding one, from zero | yes | yes | yes | **no** | no | no | no |
| re-arrangement of four | yes | yes | yes | yes | yes | yes | yes |

- What implies what:
  - staying different and being recoverable are one statement;
  - degree kept ⇒ staying different. Not the other way (blurring);
  - an available inverse ⇒ degree kept (result 641). Not the other way (adding one);
  - exact return ⇒ near return, and ⇒ a mathematical inverse. Near return does not give exact (three rates);
  - two directions alike ⇒ an available inverse. Not the other way;
  - degree kept, **with a limited number of alternatives**, ⇒ a mathematical inverse on every pattern, and near return (result 642).
- So there are two branches, through degree and through an available inverse, which meet only under further conditions.

**641. Telling patterns apart, defined without the rules we are trying to obtain.** *(Definition and deduction)*
- *(Corrected later. Exchange 91, [result 650](86-remaining-available.md): this definition was stated for pairs and permits a loss in three-way examinations; examinations with any number of answers must be kept. This mark was added in the housekeeping pass after the reorganisation; the correction itself was made in exchange 91.)*
- How well two patterns can be told apart: the best odds of saying correctly which of the two is present, over every procedure that is permitted, a procedure being any devices followed by a question.
- This uses only that procedures have repeatable odds (R5). No square rule, no adding, no angle.
- Two consequences of the definition alone:
  - **no process can make two patterns easier to tell apart.** Whatever can be done afterwards is a procedure that could have been done before, with the process as its first part;
  - **so a process with an available inverse keeps the degree exactly:** neither it nor its inverse can raise it.
- That is why the blurring world fails both: its degree falls, so it can have no available inverse.

**642. What the stronger principle adds to the weaker.** *(Deduction)*
- *Weaker:* patterns that differ go on differing. *Stronger:* how well any two can be told apart is unchanged.
1. **It excludes blurring.** The weaker does not.
2. *(Wrong as stated. Exchange 91, result 653, GPT: a limited number of perfectly distinguishable alternatives does not make the set of patterns bounded and closed in the needed sense. What is needed is that a pattern be fixed by a limited number of numbers.)* **With a limited number of alternatives it gives an inverse on every permitted pattern, and near return.** A change that keeps every degree of difference, on a set of patterns that is bounded and closed, reaches every pattern. (A standard fact about such sets, borrowed; stated from memory.) This is the repaired form of result 633: the relevant limit is on alternatives, and the principle must be the stronger one.
3. **It does not give exact return** (three rates), nor a beginning-free world (adding one keeps degree among definite conditions where alternatives are unlimited).
4. **It does not by itself make the inverse physically available.** That remains R97.
- So on Allen's earlier question: possibility alone can have a direction under the weaker principle, by blurring. Under the stronger it can have one only where alternatives are unlimited or there is a pattern with no predecessor. Those are directions of a different origin from the accumulation of facts, as he asks be kept open.

**643. Does the stronger principle constrain the form of reversible change?** *(Deduction)*
- **Yes, substantially, once one more thing is granted:** that unsorted cases behave as the average of their cases (a process acts on each case as it would alone).
- Then reversible changes are exactly the re-arrangements of the set of patterns that keep every degree of difference and respect averaging.
- **For ordinary chances over two alternatives there are two such changes: leave, and swap** (check D: 2 of 10201 rules). No gradual spreading is among them. So gradual reversible spreading (R14, R96, R97 together) needs a set of patterns richer than odds: one in which a definite pattern can be carried smoothly into a spread one while staying perfectly distinguishable from its partner.
- That is the conclusion of exchange 88 reached by another way, and it adds that the extra must be continuous enough to allow a smooth path.
- **Sizes and relationships of contributions.** For change in which nothing happens: yes, an independent reason. Every comparison that any procedure could make between patterns is kept, so whatever in the pattern bears on outcomes, relative sizes and relationships included, is carried forward. For what remains **after a commitment** (R21): no. Something happened, and the principle is silent unless read as in meaning (iv) of result 645.

**644. The angle, the square rule, addition.** *(Assessment)*
- **The angle: no.** A smooth reversible path from a definite pattern to a spread one can be had with two signs only, the sign changing where one alternative's odds pass through nothing. What needs a continuous relationship is a change confined to one route that no isolated route shows: a delay by any fraction (R8, a fit). The principle does not supply that such changes exist.
- **Addition: no.** Respect for averaging is about odds of unsorted cases. That contributions add is a statement about the parts of one pattern (R19, R99). Not obtained.
- **The square rule: only by the earlier route.** Given contributions that add, and a continuous family of reversible mixings that keep total odds, our earlier result was that odds go as the square (R16 with R14). The principle supplies a reason for the second premise. It does not supply the first.
- So the stronger principle reaches the shape of the set of patterns and the kind of change allowed. It does not reach how a pattern is built from contributions.

**645. Possible meanings of Allen's second principle.** *(Analysis; none adopted)*
- "Until something happens, everything about the present that can make a difference remains available to the future."

| | meaning | what it gives | what it leaves |
|---|---|---|---|
| i | patterns that differ go on differing | level 1 of opposition | allows blurring |
| ii | how well they can be told apart is unchanged | excludes blurring; with limited alternatives an inverse and near return; constrains reversible change | availability of the inverse |
| iii | what could be brought out can still be brought out by an available process | R97; and then ii follows (result 641) | a strong physical claim |
| iv | "until something happens" excepts only what the happening itself settles | R20 and R21: what a commitment does not settle stays as it was | needs a rule for what a happening settles |
| v | "available to the future" means to the future of the whole, not of each part | the eraser: the relationship is there for thing and marker together | presupposes parts |

- "Everything … that can make a difference remains" reads nearest to ii: under i a difference can make less and less difference for ever. The eraser needs v. R21 would need iv.
- These are independent choices. ii and v seem to me the least that the wording asks.

**646. The two principles together.** *(Deduction)*
- *First:* everything the past can still influence is carried by the present. *Second:* until something happens, everything about the present that can make a difference remains available to the future.
- **They are not mirror images, and that is what makes them work together.**
  - The first allows the past to be lost: two pasts may lead to one present. Allen: "The present may contain everything the past can still do, without containing everything the past was."
  - The second forbids the present to be lost, so long as nothing happens.
- Together: **between happenings, presents correspond one to one, and histories can merge only where something happens.** That is what we found when histories were made to converge: the procedure included commitments (results 385–388).
- So the present fails to contain everything the past was only to the extent that things have happened. That joins the two sentences of Allen's to his third, that history accumulates while its particulars need not stay recoverable.
- They also divide the work with no overlap: the first says nothing outside the present matters; the second says nothing inside it is dropped. Neither implies the other. The blurring world satisfies the first and fails the second (on meaning ii).

**647. The eraser, as a test of what the principle supplies.** *(Deduction; illustration in check E)*
- The arrangement: the device of exchange 88; a marker that comes to depend on the route, with nothing happening; then the reversing device on the thing.
- Four things are found (early results 12–14; in the signed form, check E: return 1.000 with no marker; 0.946, 0.794, 0.500 as the marker strengthens; 1.000 after undoing; sorted by a crosswise question on the marker, 1.000 to entrance 1 in one group and 1.000 to entrance 2 in the other; sorted by "which route", 0.500 in both).

| what is found | supplied by the second principle? | what else is needed |
|---|---|---|
| **the entrance distinction is not destroyed by marking** | **yes** (meaning ii): nothing happened, so it is still there, and since no isolated route or the marker alone tells it, it is in the relationship of thing and marker together (meaning v) | — |
| **undoing the marking restores the return** | yes, given that the marking has an available inverse | R97, or meaning iii |
| **the thing alone no longer returns** | **no** | that the marker, if asked which route, leaves the thing on an isolated route (R98); that the count does not depend on which is asked first (R61); that asking the marker does not change the thing's unsorted odds (R62). Then the thing's odds are the mixture's, whether or not the marker is ever asked |
| **sorting by a crosswise question on the marker recovers return in each group** | no | that the marker has such a question, and the rule for what a commitment on one member does to the pair (results on linked pairs) |
| **a faint marker loses part** | no | amounts: the square rule |

- **So the principle supplies the book-keeping and no more:** where the distinction went and that it can come back. Why the thing alone behaves as an unknown route comes from the first principle's companions, order independence and no signalling, which were already in the core.
- **The eraser row of result 635 was too generous.** Correct reading: the eraser follows from the two principles **together with R61 and R62**, qualitatively; its amounts need the square rule.
- And that is nearly the core we had already: R61, R62 (in its weak form R64), R65, with the second principle now standing beside them.

**648. Where this leaves the consolidation.** *(Assessment)*
- Re-stated after this exchange's corrections:

| earlier result | now rests on |
|---|---|
| opposites, levels 1–2 | second principle (i suffices for level 1); a returning process; isolation; G25 |
| eraser | the two principles, R61, R62 |
| sharing-out of relationships | second principle (ii), limited alternatives |
| convergence of histories | the two principles together (result 646) |
| direction | second principle (ii) removes blurring; a direction from unlimited room or a beginning remains possible |
| the mark of commitment | second principle: only where something happens need a difference go |

- On Allen's second assessment, consolidation: the core is now the two principles about the present, with order independence and no signalling, plus spreading, isolation and composition on trial. Opposites has left the list of fits.
- On his first, what follows from the ontology: unchanged. The second principle expresses the picture; it is not derived from the premise (result 634).
- Standard by another route: keeping the ability to tell states apart under reversible change is a known starting point for deriving the quantum form (from memory; no search).

**649. Attempts to break.** *(Deduction)*
- **Is the definition of telling apart circular?** It uses odds and procedures only. But "every permitted procedure" depends on what is permitted, which the rules fix. In a world with fewer procedures, fewer things differ.
- **Is "unsorted cases behave as their average" innocent?** It is what makes result 643 bite, and it is close to the old grouping clause. An assumption.
- **Does the blurring world really have nothing happening?** One can read its shares as hidden facts being shuffled. Then something happens at every step, unknown. On that reading it is excluded by R9 (nothing is singled out before commitment), not by the second principle.
- **Does the borrowed fact in result 642 hold for our patterns?** It needs the set of patterns for limited alternatives to be bounded and closed, and the measure of difference to be a true distance. Assumed.
- **Meaning v and separated parts.** If the marker goes far away, the distinction is available only where the two can be brought together. "Available to the future" then has a where in it. Not examined.

# 88 · The four linked patterns, together and apart

Supports RESULTS 672–684. Rule R101 (provisional). Check: `checks/four_linked_patterns.py`.

Literature consulted for this question, at Allen's direction:
- Ghosh, Kar, Roy, Sen(De), Sen, "Distinguishability of Bell states", Phys. Rev. Lett. 87, 277902 (2001); arXiv:quant-ph/0106148.
- Bandyopadhyay, Russo, "Entanglement cost of discriminating noisy Bell states by local operations and classical communication", arXiv:2106.08721.

## 1. The patterns

Routes agree or differ; recombined exits agree or differ. Four joint patterns. Each member alone has even odds in all four.

## 2. Four arrangements

| | together | apart, compared later | apart for good | apart for good, second pair |
|---|---|---|---|---|
| relationship survives | yes | yes | yes | yes |
| constrains joint histories | yes | yes | yes | yes |
| whole distinction can be settled | yes | one two-way part | one two-way part | yes |
| one place can establish it | yes | that part | nothing | nothing |
| earlier pattern restorable | yes | only before any commitment, if reunited | no | no |

- Together: one four-answer question, certain for each pattern, so it changes nothing.
- Apart: at best 0.5 for naming the pattern (one class of schemes checked; the general result is from the literature). The unasked part is gone after the commitments.
- With a second shared pair: each party asks a four-answer question of its two members. Each answer alone is even. The pair of answers fixes the pattern. The second pair is used up.

## 3. What it shows

- Separation alone reduces what can be settled and destroys nothing.
- A further relationship restores what can be settled. Not where it can be established.
- What can become actual next depends on: the pattern; what can pass; what other relationships are held.
- Relationships are spent in use.
- Settled and established differ by the passage of answers.

## 4. What survives change in possibility

Not the odds under a fixed examination: a turn of angle changes those. What survives is every difference between this pattern and any other the whole could have had.

**Candidate wording.** Until something becomes actual, change in possibility leaves every difference between patterns of the whole as it was: whatever an examination of the whole could tell apart before, a correspondingly changed examination of the whole could tell apart after. Which examinations can be carried out, and so what can be settled, depends besides on where the parts are and on what other relationships they hold.

## 5. Accounting

- From our rules: the pair structure, joint odds, no signalling, a certain answer changes nothing. All numbers above.
- From established theory: that no local scheme with communication does better; that one shared pair is the least that suffices.
- From the premise: truths about the whole with no establishing occurrence.

---

## Full record: results 672–684

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

---

## The four linked patterns, together and apart (exchange 93)

Allen provisionally accepts truths about the whole that no part can establish (R101). Check: `WORKSPACE/checks/four_linked_patterns.py`, one copy of the pattern throughout. Literature consulted at Allen's direction, for this question only: Ghosh, Kar, Roy, Sen(De) and Sen, "Distinguishability of Bell states", Phys. Rev. Lett. 87, 277902 (2001), arXiv:quant-ph/0106148; Bandyopadhyay and Russo, arXiv:2106.08721. No commitment mechanism, threshold, gravity or cosmological model.

**672. What survives when outcomes and odds change.** *(Correction; Allen's)*
- A reversible turn of relative angle can make an exit that was certain impossible, with nothing committing. So "what can become actual, and with what odds" is **not** kept by change in possibility, for any fixed examination.
- What is kept: **there is still an examination whose answer is certain**, the correspondingly turned one. The odds for a given examination change; the table of odds for patterns against examinations is carried along whole, with both changed together.
- Put without the table: what survives is **the pattern's place among patterns**: every difference between it and any other pattern the whole could have had, for examinations with any number of answers (result 651).

**673. Occurrence, truth about occurrences, establishing occurrence.** *(Allen's distinction)*
- An occurrence: a commitment. A truth about occurrences: that two answers agree. An establishing occurrence: a further commitment somewhere that holds both.
- The second needs no third. Used below.

**674. The four patterns.** *(Calculation, from our pair rules in the signed form)*

| pattern | both asked which route: agree? | both asked recombined exit: agree? | one of each | each alone |
|---|---|---|---|---|
| routes agree, exits agree | 1.00 | 1.00 | 0.50 | even |
| routes agree, exits differ | 1.00 | 0.00 | 0.50 | even |
| routes differ, exits agree | 0.00 | 1.00 | 0.50 | even |
| routes differ, exits differ | 0.00 | 0.00 | 0.50 | even |

- Two two-way distinctions make up the four-way one. A member alone shows neither.

**675. Arrangement 1: together.** *(Calculation)*
- One joint question with four answers gives each pattern its own answer with certainty (the table of odds is 1 on the diagonal, 0 elsewhere).
- Since the answer is certain, asking changes nothing (R64). The pattern is left as it was. The distinction is settled, established at one place, and nothing needs restoring.

**676. Arrangement 2: apart, local questions, answers compared afterwards.** *(Calculation; general statement from the literature)*
- Both asked which route: the answers settle routes-agree against routes-differ, and nothing else. Both asked recombined exit: the other two-way distinction, and nothing else.
- Best odds of naming the pattern, the first party asking any two-answer question and the second adapting: **0.5** (search over questions). A bound for any such one-way scheme: after the first answer the second holds one of four arrows in two dimensions, so at most 2 in 4.
- **From the literature, not from my check:** no scheme of local operations with communication in either direction, however many rounds, tells three or four of these patterns apart with certainty from one copy (Ghosh et al.). I checked one class of schemes only.
- After the local commitments the unasked distinction is **gone**: following "which route" with answers 0 and 0, the pair is the same whichever of the two routes-agree patterns it was (0.5 and 0.5). It was lost where something happened, which the second principle allows.

**677. Arrangement 3: apart for good, answers never compared.** *(Deduction)*
- By R61 the same joint odds hold as in arrangement 2. The pair of answers respects one two-way distinction, according to what the two were asked. No place holds both answers.
- A truth about the whole, with no establishing occurrence (R101).

**678. Arrangement 4: apart for good, with a second linked pair shared beforehand.** *(Calculation)*
- Each party asks one four-answer joint question of its own two members, one from each pair.
- Each party's answer alone is even over its four values, whichever pattern (0.25 each): nothing is shown locally.
- The pairs of answers that can occur, by pattern: (0,0),(1,1),(2,2),(3,3); (0,1),(1,0),(2,3),(3,2); (0,2),(1,3),(2,0),(3,1); (0,3),(1,2),(2,1),(3,0). **No pair of answers belongs to two patterns.**
- So **the complete four-way distinction is settled in the pair of answers**, with certainty, by local commitments alone. No one place can establish it unless the answers are brought together.
- The second pair's relationship is used up in this: afterwards each party's two members are related to each other, and nothing relates the parties.
- From the literature: one such shared pair is both necessary and sufficient for telling the four apart by local means with communication (Bandyopadhyay and Russo). My check shows the sufficiency.

**679. The five questions, by arrangement.** *(Summary)*

| | 1 together | 2 apart, compared later | 3 apart for good | 4 apart for good, with a second pair |
|---|---|---|---|---|
| original relationship survives, until a commitment | yes | yes | yes | yes |
| constrains which joint histories occur | yes | yes | yes | yes |
| complete distinction can be settled by the available interactions | **yes** | **no:** one two-way part | **no:** one two-way part | **yes** |
| some one place can establish the answer | yes | that one part, after comparing | nothing | nothing |
| earlier pattern can be restored | yes; the examination itself leaves it | only if brought together before any commitment | no | no |

- **Separation alone reduces what can be settled, and destroys nothing.** Between arrangements 1 and 2 the relationship is the same. What has gone is the four-answer question, which needs both members at one place.
- **An additional relationship restores what can be settled**, though not where it can be established.

**680. What this says about capacity, availability and existing relationships.** *(Deduction)*
- What can become actual next is fixed by three things together, not by the pattern alone:
  1. **the joint pattern** examined;
  2. **the relationships of passage:** which members are at one place, and which answers can be brought together;
  3. **the other joint relationships held** by the parties.
- **Existing relationships are a means, and they are spent.** A shared pair lets two separated parties jointly settle a four-way distinction that neither could settle locally. Doing so uses the pair up. So relationships are not only constraints on what becomes actual. They are part of what decides how much can become actual, and where.
- **On capacity.** Each party holding one member has two alternatives and can settle one two-way distinction. Holding two members it has four and can settle a four-way one, but only the shared pair makes the two parties' answers bear on each other. So there are two separate limits: how many alternatives a party has at hand, and what relationships join the parties. Neither is the number of parameters of a pattern. This may be nearer to what Allen means by physical capacity; I do not assume so.
- **Settled and established come apart by exactly the passage of answers.** In arrangement 4 the distinction is settled with nothing passing. To establish it, both four-valued answers must meet.

**681. The second kind of relationship: what the test shows for Allen's three readings.** *(Observation; all three kept open)*
- **Where the members are makes no difference to the constraint** (arrangements 1–4, first two rows). That fits reading 1 and reading 2.
- **Where the members are makes a large difference to what can be settled** (third row). So the relationship is not indifferent to spatial structure in what can be done with it. That tells against reading 1 in its strongest form and fits reading 2: the members have locations; the constraint needs no continuing passage; using it does depend on location.
- **A second joint relationship can stand in for being together.** With it, a question that needed both members at one place is settled with the members apart. So a joint relationship does part of what nearness does. That is at least suggestive for reading 3, that spatial relationships are one kind among relationships. Not more than suggestive: establishing still needs passage.

**682. A wording of the preservation principle that survives all four.** *(Candidate; not adopted)*
- Failed wordings: "what can become actual, and with what odds, is not narrowed" (fails by the turn of angle, result 672, and by separation, result 679); "can be brought out wherever influences can meet" (empty where there is nowhere, result 669).
- **Candidate:** *Until something becomes actual, change in possibility leaves every difference between patterns of the whole as it was: whatever an examination of the whole could tell apart before, a correspondingly changed examination of the whole could tell apart after. Which examinations can be carried out, and so what can be settled, depends besides on where the parts are and on what other relationships they hold.*
- Against the four arrangements: in 1 the examination is available. In 2 and 3 the difference between the four patterns is intact and the examination that would show it is not available. In 4 it is available again by other means. In each, what is lost is lost at a commitment.
- **What it asserts where no examination of the whole can ever be carried out:** the joint odds of whatever local commitments do occur (truths about the whole), and what would become settlable if further relationships were held. That is less than demonstrability and more than nothing.
- It separates **what the pattern is** from **what can be done with it**. The first is kept by change in possibility. The second is not.
- Restoration stays outside it, as a stronger candidate.

**683. From CO's rules, and from established theory.** *(Accounting)*
- **From our rules:** the pair structure and joint odds (exchanges 31–35), R61, R62, R64; hence the table of result 674, arrangement 1 given that a joint question may be asked of two members at one place, the particular local questions of arrangement 2, and the whole of arrangement 4. All in the signed form, so with addition (R19) assumed.
- **Supplied by established theory:** that **no** local scheme with communication does better in arrangement 2; that one shared pair is the least that suffices. These are statements over all schemes. I verified one class and one sufficient scheme.
- **From Allen's premise:** that arrangement 3 and 4 contain truths about the whole (R101).

**684. Attempts to break.** *(Deduction)*
- **Is "settled" in arrangement 4 real, if no one can ever know?** By R101, yes. Without R101 the claim has no content.
- **Is the candidate wording only "patterns of the whole change reversibly"?** Its first sentence is the level of result 651 that keeps examinations. It does not assert an inverse. Its second sentence is new.
- **"Examination of the whole" where none can be carried out.** The phrase is counterfactual there. Its cash value is stated in result 682. A stricter reader may want only that.
- **Does the second pair smuggle in passage?** It had to be shared beforehand, so passage at an earlier time. Relationships of joint constraint are made through passage (result 667). What the test shows is that they can then do work where passage is no longer available.
- **Does spending a relationship conflict with "a difference isn't lost unless something happens"?** No. It is spent at commitments.
- **The signed form is used throughout.** The qualitative pattern of results 679–680 depends on it only through the pair rules. I have not examined which of it would hold in a non-classical world of another form.

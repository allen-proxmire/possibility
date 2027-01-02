# 76 · A bottleneck found; what the count does and does not establish

> **Later corrections.** Some statements in this note were corrected, withdrawn or qualified in later exchanges. The account directly below was written at the time and may still state them. Each is marked in place in the full record further down, and the marked correction is the current position. Affected: result 538 → [result 543](77-routing-rule-law-preparation.md); result 541 → [result 543](77-routing-rule-law-preparation.md).

Supports RESULTS 533–542. Corrects parts of notes 74 and 75. Confinement is not pursued here.

## 1. GPT's counterexample, reproduced

Ninth web of `midpassage_capacity.py` (seed 80). 33 independent origins, 244 ways on.

| moment | 0.20 | 0.39 | 0.40 | 0.80 | 0.95 |
|---|---|---|---|---|---|
| carried | 244 | 244 | 243 | 243 | 241 |

Origins 919 and 928 both lead straight to place 1109, which has nine ways in and one way on. Together they supply 20 and 19 get through.

## 2. Why I missed it

Averages of three other webs, rounded to whole numbers, at four moments. One of those three also loses one, at a moment not printed.

## 3. What kind of shortage it is

**Picture.** A town whose map ends at the county line. A road that runs out of the county looks like a dead end on the map.

- 1109 has a successor almost on top of it (0.005 later). Nearly everything 1109 can reach, that successor reaches too, so 1109's other direct ways on lie in a thin sliver along a light line, out beyond the web's future edge.
- Extended at random beyond the edge, twelve times: 1109 has two to five ways on, and 244 of 244 are carried every time.
- With one variation per origin: 33 of 33. The demand of 244 was the greatest imaginable and nothing justifies it.

## 4. A routing is not a rule

The count finds the best routing given the whole web. A rule that acts place by place, knowing nothing ahead:

| | |
|---|---|
| places asked to pass on more than they have ways on | 441 of 1015 |
| of 244: kept whole / weakened / lost | 20 / 223 / 1 |
| total odds kept | 0.53 |
| a single pattern from a single origin | 0.53 |

| statement | true? |
|---|---|
| a routing exists that carries everything | nearly always |
| a rule using only what is at each place achieves it | no |

## 5. Capacity and the future

- Capacity to pass onward refers to later places. Consistent with "a fact does not depend on the future" only if later places are already there as possibility.
- Capacity to accommodate what is present refers to nothing ahead.

## 6. What a commitment loses globally

In the counterexample of note 75: which alternative occurred is kept at B. The relationships between the alternatives over A and B are lost. "Nothing is lost" was wrong.

| | which occurred | relationships between alternatives |
|---|---|---|
| reversible change on A and B together | kept | kept |
| commitment at A | kept, at B | lost |
| commitment at A, no record anywhere | lost | lost |

## 7. Where it stands

Not established that room is ever short in the web as a whole; not established that it never is. Established: rules acting place by place with no knowledge ahead lose about half the odds wherever ways in and ways on are unequal.

---

## Full record: results 533–542

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

---

## A bottleneck found; what the count does and does not establish (exchange 81)

Confinement is not pursued. Not assumed: that commitment or the creation of a place is the answer. The old formalisation is not imported. The ratio of demand to available capacity stays a candidate only.

**533. GPT's counterexample, reproduced exactly.** *(Calculation; with the original maxflow function, read from `midpassage_capacity.py`)*
- Seed 80, the ninth web generated (third of section C), section D's selection of independent origins: **33 origins, 244 ways on.**

| moment | 0.20 | 0.30 | 0.39 | 0.40 | 0.60 | 0.80 | 0.95 |
|---|---|---|---|---|---|---|---|
| carried | 244 | 244 | 244 | 243 | 243 | 243 | 241 |

- The bottleneck: origins 919 (nine ways on) and 928 (eleven) both lead directly to place 1109 (time 0.399), which has nine ways in and **one way on**, to place 331.
- Either origin alone: all carried (9 of 9; 11 of 11). Together: 19 of 20.
- One distinction fewer from 919 or from 928: 243 of 243 carried. One fewer from an unrelated origin (14, or 781): 242 of 243. The shortage is at that meeting and nowhere else.
- GPT's deliberate repair (one place added just inside 1109's light line at time 1.01): 1109 has two ways on and all 244 are carried. **No predictive credit:** the place was put where it would help.
- All as GPT found.

**534. Why my previous conclusion missed it.** *(Correction)*
1. **Result 528's table was of three other webs, averaged and printed to the nearest whole number, at four moments ending at 0.8.** Web by web those three give 244 of 244, 270 of 270 falling to 269 at 0.95, and 243 of 243. So even there one was lost, at a moment I did not print. The ninth web was not among them.
2. **I generalised from those three to "everything is carried, at every moment".** Three webs cannot carry that.
3. In result 525 I put the missing one (41 of 42) down to two origins being related, without checking.
4. I read "a routing exists" as "a rule exists" (result 538).
- Result 529's "no shortage persists for origins independent of one another" is withdrawn in that form.

**535. Is the shortage genuine under the stated assumptions, or an artefact of the finite future boundary?** *(Calculation + Deduction)*
- **Genuine under the stated assumptions:** in the web as generated, with each origin varying in as many ways as it has ways on, no routing carries more than 243.
- **And it is an artefact of the boundary.** Place 331 lies 0.005 later than 1109 and 0.002 to one side. Almost everything 1109 can reach, 331 can reach too, so almost none of it is reached from 1109 *directly*. What remains for 1109 is a thin sliver along one of its light lines. Within the web as generated that sliver is empty. Light from 1109 reaches the web's future edge between positions 1.33 and 2.54, well inside its sides. So the missing ways on lie beyond the **future** edge, not the sides.
- So: a place with a very near successor has nearly all its ways on pushed out along its light lines to remote later places. In a web cut off at a finite time they are cut off.

**536. Does it survive random extension?** *(Calculation)*
- The web extended at the same density, at random and not by design: times 1 to 2 over positions −1 to 4, and the sides filled in. Demand kept at the original 244. Twelve extensions:

| | |
|---|---|
| ways on from 1109 | 5, 5, 3, 3, 3, 2, 3, 3, 3, 4, 3, 4 |
| carried to 0.80, 0.95, 1.50 and 1.90 | 244 of 244 in all twelve, at all four moments |

- **It does not survive.** In twelve of twelve the shortage is gone, including the further loss at 0.95.
- Caution: the demand was held at what the origins had in the original web. In an extended web the origins gain ways on too. A test in which demand and room both grow was not made.
- And a general point: in a web with no detectable rest a place has no finite number of ways on (result 280). They run out along the light lines without end. Any count of ways on is then a count up to some cut-off, and the cut-off supplies the shortage.

**537. Is the independent variation of all outgoing alternatives physically justified?** *(Deduction + Calculation)*
- **Not by anything in our rules.** It is the greatest demand an origin could make: as many independent patterns as it has ways on.
- With one variation per origin: 33 of 33 carried, at 0.8 and at 0.95. **The shortage disappears,** as GPT notes.
- Under our rules an origin's outgoing pattern is what the rule makes of what came to it. Its independent variations are then at most those of what arrives, and these origins have nothing arriving within the web. An emission as a single fact gives one pattern.
- So the demand of 244 was mine. The shortage of one in 244 rests on it.

**538. Does the count establish that a rule using only what is at each place achieves the routing?** *(Calculation)*
- **No.** The count finds the best routing given the whole web, bottlenecks ahead included.
- *Test.* Each place turns what arrives into what leaves by a fixed rule of its own, chosen without regard to anything downstream: keeping odds where it has at least as many ways on as in, as nearly as possible otherwise. Ninth web, original boundary:

| | |
|---|---|
| places reached | 1015 |
| places asked to pass on more than they have ways on | 441 |
| of 244 supplied, at moment 0.8: kept whole / weakened / lost | 20 / 223 / 1 |
| total odds kept, averaged over the 244 | 0.533 |
| one pattern per origin, same rules: total odds kept | mean 0.534 (0.388 to 0.693) |

- **A place-by-place rule keeps about half the odds, even for a single pattern from a single origin.** *(Too broad. Corrected in exchange 82, result 543, on GPT's tests: that is true of the random mixing rule I chose. Other rules using only what is at a place keep far more.)* 49% of places in the middle of this web have fewer ways on than ways in, and at each of them a rule that knows nothing of what is coming cannot keep odds for whatever arrives.
- So two very different statements must be kept apart:
  - **a routing exists:** nearly always (244 of 244 once the web is extended);
  - **a rule using only local information achieves it:** no. To keep odds, what is sent toward a place would have to be arranged in advance to fit the ways on that place has. That is knowledge of what lies ahead.
- My result 527, "a rule exists that carries everything", claimed the second on the strength of the first. Corrected.
- This is the old difficulty of results 290–297 (unequal ways in and on; exact conservation), now with its meaning clearer. **Under rules that act place by place with no knowledge of what is ahead, a place with fewer ways on than in is over capacity for what generically arrives.** Under rules allowed to be tuned to the whole web, it is not.
- Which kind of rule is allowed is not settled. Locality (R24, R74) and no dependence on the future (R26) favour the first.

**539. Can capacity be defined independently of future places and relationships?** *(Deduction)*
- **Capacity to pass possibility onward: no.** A way on is a relationship to a later place. In result 535 the ways on that mattered were to places later than anything then in the web.
- Is that consistent with "a fact does not depend on the future" (R26)? It depends on what a later place is:
  - if later places are **possible events already there** in patterned possibility (the reading Allen carried forward, G22), then ways on are part of the present structure of possibility. No fact to come is consulted. Consistent;
  - if later places **come into being** as things happen, then ways on do not yet exist, and a commitment that depended on them would depend on the future. Not consistent.
- Even on the first reading there is a difficulty of extent: the ways on run out along the light lines without limit, so "how many ways on" has no value short of the whole future.
- **Capacity to accommodate what is present: yes.** How many ways lead in, and how much is there now, refer to nothing ahead.
- So of Allen's four, two can be defined from the present and the past (what is present; the rate at which possibility arrives) and two refer ahead (passing onward; the rate at which more becomes accessible). If a capacity is to bear on commitment consistently with R26, either it is of the first kind, or later places must be taken as already there.
- This is a constraint from a rule we hold. It selects nothing.

**540. The earlier counterexample: what is kept and what is lost globally.** *(Correction of result 523)*
- I wrote that the commitment at A "loses nothing globally". **Wrong.**
- **Kept:** which of the three alternatives occurred. B tells it with certainty.
- **Lost:** the relationships between the three alternatives, over A and B together. Before the commitment A and B are in one joint pattern, in which the three could still be brought together by a joint examination. Afterwards they cannot. How far A and B together are from a single definite pattern: 0.000 before, 0.656 after.
- A reversible change on A and B together, with the same routing, would leave it at 0.000.
- So the local and global distinction stands, with the global column corrected:

| | local room at A | which occurred | relationships between the alternatives, over A and B |
|---|---|---|---|
| reversible change on A alone | impossible (needs 3) | | |
| reversible change on A and B together | 2 suffice | kept | **kept** |
| commitment at A | 2 suffice | kept, at B | **lost** |
| commitment at A, no record anywhere | 2 suffice | lost | lost |

- This is result 373 again: which answer became actual can be kept while the fact that something became actual still makes a difference.

**541. Where this leaves the question of a shortage.** *(Summary)*
- **Found:** one shortage of 1 in 244 (and 3 in 244 later), reproducible.
- **Its standing:** it needs a finite future edge (gone in 12 of 12 random extensions) and a demand that nothing justifies (gone with one variation per origin).
- **So it is not established that reversible continuation ever becomes impossible for want of room in the web as a whole.** Nor is the opposite established: the extension test held demand fixed.
- **What is established, and is a different thing:** rules that act place by place, knowing nothing ahead, cannot keep odds in a web where ways in and ways on are unequal. They lose about half. *(Corrected in exchange 82, results 543–547: "lose about half" belongs to one rule. What holds for every local rule is narrower: at a place that receives more independent patterns than it has ways on, some combination is not carried.)* That is an impossibility for a class of rules, which is what Allen asked to be kept separate from an impossibility under any allowed rule.
- Every resolution of result 531 remains available. For the place-by-place failure in particular: the ways are in fact balanced (result 297, the thread web, with its detectable rest); or the ways are not finite (result 280); or the rule is not local; or something that is not reversible happens. None is selected.
- **The ratio of demand to available capacity** appears three times now (results 528, 533, 538) and means something different each time, because "demand" and "available" each have several meanings (results 530, 537, 539). A candidate only.

**542. Attempts to break.** *(Deduction)*
- **Is the place-by-place rule of result 538 a fair representative?** It is one family: independent random rules. A family tuned to each place's neighbours might do better. Tuned to everything ahead, it is the global routing. Where the line between "local" and "tuned" falls is the open question.
- **Does the single-pattern loss (0.534) contradict result 290's earlier finding of odds near 1?** That used a rule rescaled over the whole web, later withdrawn for opening routes the web does not permit (result 296). Consistent.
- **Is result 536 too kind, with demand fixed?** Possibly. With demand growing as fast as room, the answer could differ. Not tested.
- **Does "already there" in result 539 smuggle in a block of space and time?** It takes the places for granted, as every web in this record has. Said before; said again.
- **Have I now overcorrected, and is there really no shortage?** What the record supports: none established in the whole; one class of rules fails everywhere. Both stated.

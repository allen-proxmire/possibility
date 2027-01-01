> **Historical archive.** State of this document before the reorganisation of 1 January 2027 (commit `7ce8c7f`). It may contain superseded conclusions; corrections are marked where they were made. Current position: [STATUS.md](../../../STATUS.md). Links inside are as originally written, relative to the repository root.

**487. What the first investigation leaves.** *(Summary)*
- N as "how much is settled relative to how much could be" is a well-formed description of an arrangement. As a *cause* of commitment it is excluded twice over.
- The denominator, capacity, is the part that survives as something commitment may depend on.
- So the two roles Allen's N has had, a description of how real an arrangement is and a condition for commitment, come apart under the rules: the description may use what is settled; the condition may not.
- Whether they should be one quantity is open. Nothing selected.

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

---

## Capacity for unresolved possibility (exchange 78)

Allen supplied his own earlier wording as philosophical leads only: "if a place is over capacity with possibility it commits"; a pattern meeting a particle "achieves some limit of capacity and the pattern commits too"; "maintaining a relationship is itself an ongoing physical activity requiring possibility"; "The universe could lose its ability to maintain relationships before it actually runs out of possibility." The old rules and their mathematics are not imported, and the earlier repository was not consulted. On the history-independence tension he leans toward: "whatever continues to have physical consequences being represented in the present. That doesn't require every fact to leave a permanent distinguishable mark." R65 unchanged.

Conceptual, from existing results. No mechanism, threshold, constant or new model. It is **not** assumed that exceeding a capacity forces commitment.

**495. Two readings of capacity, kept distinct.** *(Definitions, following Allen)*
- **Capacity to be settled:** how much could simultaneously be true of an arrangement (result 481). The recent reading.
- **Capacity to sustain the unresolved:** "how much unresolved possibility an arrangement can sustain before something must become actual." Allen's original question.
- They face opposite ways. The first bounds what is closed. The second bounds what is open. Whether they are one number seen from two sides is result 503.

**496. Does sustaining an unresolved relationship require anything physically?** *(Deduction from existing results)*
- **Nothing is expended.** Under the rules a relationship between two things, once made, simply persists. Free patterns turn; total odds are kept (R14); no rule uses anything up. On this the rules do not support "an ongoing physical activity".
- **But three things are required, and each is finite:**
  1. **Something to hold the other end.** A relationship needs a partner with alternatives of its own to stand in it.
  2. **A share of each party's own capacity.** A thing bound up in a relationship has, to that extent, no pattern of its own (result 433: from 0 to 0.5 for a thing of two alternatives, and no further). What it holds in relationship it does not hold by itself.
  3. **That nothing further becomes related in a way that tells the alternatives apart.** Otherwise the relationship is no longer in the pair but in a larger whole (R17, result 491).
- **One distinction that matters for Allen's phrase.** A *relationship* in the sense of a link persists with no activity. A *binding* is an interaction that goes on: constituents keep passing possibility between them, with an energy (R67, result 212). By R27b an interaction that is present supplies opportunities for commitment for as long as it lasts. So **"maintaining a relationship is an ongoing activity" is false of links and true of bindings**, under our rules.

**497. Is there a finite capacity for sustaining unresolved possibilities or relationships?** *(Deduction)*
- **Yes, in several places in the existing results. They are all counts of independent alternatives.**

| what | its capacity | where in our results |
|---|---|---|
| a thing | how much it can hold in relationship: bounded by its own number of alternatives | result 433 (0.5 for two alternatives) |
| a carrier | how much of a distinction it can take up: one complete record for two conditions | results 471, 488 |
| a responder | what share of cases it can settle exactly: 2/3 with three levels | results 221–222 |
| a place, as where relationships meet | how many independent ways possibility can be carried on from it | results 296–297 (arrival channels; places with more ways in than out) |
| an interaction | how much relationship it can establish in a given time | result 242 (a front), result 145 |

- **One fact underlies them all:** change that can be run backward keeps every distinction (result 375). It cannot put distinguishable alternatives into fewer distinguishable conditions. So whatever is to carry a distinction onward, reversibly, must have at least as many independent conditions as there are alternatives to be kept apart.
- This is a counting fact, in the rules already. It is the nearest thing in them to a physical meaning for capacity.

**498. A capacity is shared out, not added to.** *(Deduction)*
- In result 433, when B hands its relationship with A on to C, B is left with a pattern of its own and A is as bound up as before. A's relationship moved; it did not double.
- So a thing's capacity for relationship is a fixed amount divided among its partners and itself. Being wholly bound up with one thing leaves nothing over to be bound up with another. (Established physics, from memory; here it follows from the hand-on.)
- This gives sense to "the universe could lose its ability to maintain relationships before it actually runs out of possibility". A thing wholly bound up in relationships has not run out of possibility: all its alternatives are still open. But it has nothing of its own left with which to enter a **new and independent** relationship. It can only pass on, or share out, what it already holds. Under the rules that is a coherent condition for a thing to be in.

**499. What happens when a capacity is reached?** *(Deduction)*
- **Under the existing rules, nothing is forced.** Each of Allen's alternatives is available:
  - **Redistribute.** A thing at its limit goes on interacting; its relationships are shared out or handed on, and the whole in which the pattern lives grows (results 433, 491).
  - **Cease interacting in that respect.** A carrier that already holds a complete record takes up nothing further from the same distinction.
  - **Change structure.** Where a place had more ways in than out, keeping the ways of arriving as further alternatives restored exact passage (result 297). The capacity was enlarged.
  - **Undo.** Reversible change can give back capacity (result 433, third row).
- **Nothing prevents further relationships being established** with other things. They go into larger wholes. The limit is on each party, not on the total.
- So the rules as they stand do not contain "over capacity, therefore commits".

**500. But the rules do contain what makes that intuition coherent.** *(Deduction)*
- Suppose more distinguishable possibility arrives somewhere than there are independent ways to carry it on, and suppose none of the four ways out of result 499 is open: nowhere to redistribute, no further structure, no undoing.
- Then by result 497 **no change that can be run backward is possible.** That is arithmetic, not an added rule.
- The rules contain exactly one kind of change that is not of that sort, and it does exactly what is needed: **a commitment reduces the number of alternatives.** It is the only process in our rules that fits more into less. *(Too quick. Challenged by GPT and examined in exchange 79, results 507–511: a commitment reduces the alternatives open in one case, not the number of possible outcomes across cases. It saves room only if which answer occurred is kept nowhere.)*
- So the intuition has this form under the existing rules: *where reversible continuation is impossible for want of room, the only change left is one that excludes alternatives.* Whether reversible continuation is ever impossible is what the rules do not say. In every case we have examined, a way out was available.
- This is a statement of what would have to be so. It is not a mechanism, and it does not establish that exceeding capacity forces commitment.

**501. Could the capacity of a place and the capacity involved in measurement be one limitation?** *(Deduction; conjecture)*
- **Conceivably, and the common element is visible:** both are the number of independent conditions available to carry distinctions onward without loss. A place carries on what arrives; a responder and its surroundings carry on what they are asked to distinguish.
- For them to be the same limitation, these would have to be true:
  1. **A place is nothing over and above where relationships meet,** with a definite number of independent ways in and out. (Allen's picture; candidate G20, paused.)
  2. **"Possibility arriving at a place" and "alternatives to be kept apart by a responder" are counted in the same currency:** distinguishable alternatives.
  3. **The capacity is a fixed property,** not a feature of the pattern, so that no distant choice can alter it (result 485).
  4. **The ways out of result 499 can fail.** If redistribution is always available, no limit is ever met.
  5. **It shows no state of motion** (R80). A count per region of space and time is agreed by all observers; a count per place at a moment is not (result 317). So the capacity would have to belong to a region of space-and-time, not to a place at a time.
- The fourth is the hard one. The fifth is a constraint we already paid for once.

**502. The extent of the recovery whole against the strength of its relationships.** *(Deduction)*
- Allen's case: a billion extremely faint carriers. Almost all interference is available without them, yet perfect recovery needs every one.
- Three different measures, all for a stated pair of alternatives:

| measure | one perfect carrier | a billion perfect carriers | a billion extremely faint carriers |
|---|---|---|---|
| **extent:** how many things hold any trace | 1 | a billion | a billion |
| **strength:** how much coherence the thing alone has lost | all | all | almost none |
| **occupancy:** how much of the thing's own capacity is held in relationship | full | full | almost none |

- Extent counts heads. Strength and occupancy weigh them. For independent carriers the losses multiply, so a natural strength adds carrier by carrier, and a perfect record counts as unlimited strength.
- **Occupancy is the bounded one.** Whether there is one perfect carrier or a billion, the thing is wholly bound up and no more. So of the three, only occupancy is a share of a capacity.
- "Relational size" as extent alone misleads in both directions: a billion faint carriers are large in extent and negligible in effect; one joint record is small for recovery and total in effect (result 488, third case). Result 491's candidate is qualified accordingly.

**503. How much possibility an arrangement contains, and how much is required to maintain its relationships.** *(Deduction)*
- **Yes, a meaningful distinction, in the terms already found.**
  - **Contains:** its alternatives. Its capacity. Fixed by what the arrangement is.
  - **Required for its relationships:** the share of that capacity held in relationship with other things (occupancy). This varies.
- What is left over is what the thing has as its own: a pattern of its own, which may be settled in some respects and open in others.
- So a thing's capacity is divided at any moment between **what it holds with others** and **what it holds by itself**. That is one number seen from two sides, which answers result 495: the capacity to be settled and the capacity to sustain the unresolved are the same capacity. What is unresolved and shared leaves that much less to be definite alone.
- **Conserved, expended, returned?** Allen keeps the words open. What the rules say in these terms:
  - capacity itself does not change;
  - nothing is expended;
  - occupancy rises when a relationship is made and falls when it is undone;
  - and **a commitment elsewhere frees it**: in result 433 a commitment at B gave A a pattern of its own, with nothing done to A.
- That last gives a second reading of "possibility returns", different from result 365's: **what a thing held in relationship comes back to it as its own when its partner's alternative becomes actual.** Offered as a reading. Not adopted.

**504. Allen's lean on history-independence, and capacity.** *(Deduction)*
- "Whatever continues to have physical consequences being represented in the present." That is the first way out of result 483, without requiring permanent marks. It means any N that matters is a property of the present.
- Occupancy is such a property: it is readable from the present pattern. So is capacity. So the quantities of this exchange are all on the permitted side of R65.
- The second limit still applies (result 484): a thing's occupancy, reckoned given everything actual, can be altered by a distant partner's commitment. So a chance of commitment cannot simply follow occupancy. Capacity itself, being fixed, is not open to that objection.
- So if capacity is to bear on commitment, it must do so through what is fixed (how much room there is) and through odds, and not through how full the room presently is as a distant partner could rearrange it. That is a sharp condition. It does not say what form such a rule would take, and none is proposed.

**505. What the existing rules do and do not contain.** *(Summary)*

| | in the rules? |
|---|---|
| a finite capacity for a thing, carrier, responder or place | **yes**, as a count of independent alternatives |
| that sustaining a relationship takes up capacity | **yes** |
| that sustaining a link is an ongoing activity | **no**; true of bindings |
| that anything is expended | **no** |
| that capacity is shared out among relationships | **yes** |
| that reaching capacity forces anything | **no**: redistribution, ceasing, restructuring and undoing are all available |
| that if none of those is available, reversible change is impossible | **yes**, by counting |
| that commitment is the one change that makes room | **yes** |
| that those ways out ever fail | **no** |
| one capacity for places and for measurement | **not stated**; conceivable on five conditions |

**506. Attempts to break.** *(Deduction)*
- **Is "capacity" here more than the number of alternatives under another name?** No, and that is the point: the rules give it that meaning and no other. Whether that meaning is rich enough for Allen's intuition is open.
- **Is result 500 an argument that commitment must occur?** No. It is conditional on reversible continuation being impossible, and the rules never make it so. An unlimited surrounding world always offers somewhere to redistribute.
- **Does that make the intuition empty?** It makes it depend on whether the room is finite: on a place having a definite number of ways onward and nowhere else to put what arrives. That is a claim about what space is, which we paused.
- **Is occupancy well defined for a thing whose partners are themselves bound up elsewhere?** It is defined for the thing against everything else taken together. How it divides among partners need not be unique.
- **Have the two readings of capacity really been shown to be one?** For a single thing with a fixed number of alternatives, yes (result 503). For a place, or for an arrangement whose alternatives are not fixed in number, not shown.

---

## Does commitment solve a shortage of room? Accessible capacity; the capacity of a place (exchange 79)

Allen: whether there is ever nowhere to put what arrives is "something I want to discover rather than assume." Not assumed here: that commitment resolves a shortage; that new places must be created; that reversible continuation ever becomes impossible. Old formalisation kept separate. No constants, no threshold.

### First challenge: does commitment actually solve the capacity problem?

**507. The case.** *(Setup, GPT's)*
- Three independent alternatives arrive where only two independent conditions are available to carry them on.
- No rule that can be run backward keeps all three apart in two conditions. That is counting (result 497).
- A commitment occurs and one alternative becomes actual. Where is "which of the three" then carried?

**508. Two numbers that must not be confused.** *(Deduction)*
- **Alternatives open in an individual case.** After the commitment: one (or, for a coarse commitment, those it leaves).
- **Possible resulting conditions across all cases.** Still three, one for each answer that might have occurred.
- A rule of continuation does not know which case it is in. It is one rule. If it is to be reversible it must keep apart every condition that might be handed to it. So **the commitment by itself leaves the requirement where it was**: three conditions that might arise still need three conditions' worth of room to be carried on reversibly.
- My statement in result 500 that commitment "fits more into less" ran the two numbers together. **GPT is right to challenge it.**

**509. Counted honestly.** *(Calculation)*
- Every condition of everything involved is counted: the two for continuation, and any responder, record or further thing.

| arrangement | room needed |
|---|---|
| (a) nothing commits; a further thing takes up which branch the arrival was in | 3 |
| (b) a commitment, and a responder keeps a record of the answer | 3 |
| (c) a commitment, and nothing keeps the answer | **2** |

- In (a) and (b) the requirement is **transferred**, not reduced. And they need the same room. So wherever there is room for a record of the answer, there was room to carry on reversibly with no commitment at all.
- In (c) every case ends somewhere among the two conditions. Three have gone into two.

**510. How case (c) works, and what it costs.** *(Calculation)*
- The commitment has two answers: "among alternatives 1 and 2" and "3". The first leaves two alternatives open, and they are carried into the two conditions with their relationship intact. The second is carried into one of the two conditions.
- The two answers exhaust the odds (checked: total 1.000 for every arriving pattern).
- **The same carrying-on with nothing settled first does not conserve odds:** 0.960, 1.018, 1.159, 0.522, 0.347 for five arriving patterns. So it is not available to possibility alone. It is available after the commitment because, in each individual case, only one branch is there to be carried, and on each branch alone odds are kept.
- **The cost:** which answer occurred cannot afterwards be recovered. What "3" leaves overlaps what alternatives 1 and 2 leave (likeness 0.64 and 0.76). The distinction between the answers is carried nowhere.
- So, exactly: **a commitment makes permissible a continuation that brings together alternatives which reversible change would have to keep apart. It does so by settling them apart first, and then not keeping the answer.**

**511. Can a commitment accomplish something with less total capacity than reversible continuation requires?** *(Deduction)*
- **Yes, under the rules we have, on one condition: that the answer is kept nowhere.** *(Too strong. Corrected in exchange 80, results 520–523, on GPT's counterexample: the condition is that the answer is not kept in the room that is short. It may be held elsewhere already.)*
- **If the distinction must be preserved:** no. The room needed is the same, merely moved. Then commitment is no remedy for a shortage.
- **If it need not be preserved:** yes. And the earlier result that different histories can become physically indistinguishable (results 363, 385) **is essential**, as GPT suspected. It is the same fact: the saving of room *is* the loss of the distinction between histories.
- This ties together two questions Allen has kept open:
  - does every fact leave a permanent distinguishable mark? (results 388, 418)
  - does commitment relieve a shortage of room?
  **They cannot both be answered yes.** A mark is a condition somewhere, and it takes up the room that was to be saved. *(Withdrawn in exchange 80, result 523. A mark held elsewhere does not prevent a local saving. What cannot both hold: a mark that must be newly made where room is short, and a saving of room there.)*
- It also gives the first instance in this record of something a fact can do that possibility cannot, beyond the bare exclusion (result 425): **bring more alternatives into fewer conditions while total odds are kept.** It is still exclusion at work. But here exclusion has a consequence for what can happen next, not only for what is absent.
- Two cautions:
  - this needs a commitment that is not, underneath, a reversible interaction with something that keeps the answer. That is Allen's premise. If commitment were only that, case (c) would be case (b);
  - nothing here says such a commitment occurs when room is short. It says that if one does, and the answer is not kept, the shortage is relieved.

### Second challenge: capacity that exists but cannot be reached in time

**512. Four things to distinguish.** *(Definitions)*
- **Total capacity:** every independent condition there is, anywhere.
- **Locally available capacity:** the independent conditions that can be reached from here, through the relationships there are, in the interval in question, and that are free to take something up.
- **Capacity for passage:** how many independent ways lead on from here. Whatever is to reach the room beyond must go through these.
- **The rate at which capacity becomes available:** how fast the reachable region grows, and how fast what already fills it moves on to make room.

**513. Could there be ample capacity elsewhere and too little accessible here and now?** *(Deduction)*
- **In principle, yes.** Two existing results make it possible:
  - controllable influence cannot outrun the causal limit (R79, accepted provisionally). So in a given interval only a bounded region can be reached;
  - if possibility passes only through relationships (R74), everything bound for the room beyond must pass through the ways that lead on from here.
- So an unlimited world does not mean unlimited room at hand. Room at hand is bounded by the ways on and the time allowed. My remark in result 506, that an unlimited surrounding world "always offers somewhere to redistribute", was too quick. **GPT is right.**
- What it would take for a shortage: independent alternatives arriving at a place faster than its ways on can carry them away, over an interval too short for anything else to help.
- One thing works against a shortage: the reachable region grows with the interval, so capacity at hand rises as time goes on. A shortage, if it can occur, is a matter of rates.

**514. Independent distinctions against copies.** *(Calculation + Deduction)*
- One two-way distinction copied onto n carriers: n carriers fully taken up, and **2 joint conditions in use** out of 2, 8 or 1024 for n = 1, 3, 10.
- So copying does not use up room in the sense that matters for result 507. A billion records of one distinction are still one distinction.
- It does take up each carrier's own capacity (result 498): a carrier holding a complete copy has nothing of its own left for another independent relationship.
- Two different capacities, then: **room for independent distinctions**, which copies do not consume; and **each thing's capacity to be related**, which they do.
- For "three into two" the first is what counts.

### The capacity of a place

Allen's picture of a place as where relationships meet is kept available and not assumed.

**515. Three things a place's capacity could mean, and what our results say of each.** *(Accounting)*

| meaning | in our rules? | what existing results say |
|---|---|---|
| **how much can be at a place:** a limit on the odds, or the number of things, there together | **no.** Nothing in the rules limits how many things can be at one place | Not examined. Ordinary physics has such a limit for like things of one kind (from memory); we have derived nothing of the sort |
| **how many independent ways lead on from a place** | **yes**, wherever places have finitely many direct relationships | Scattered places have unequal ways in and out: a 40% mismatch in the case computed, and GPT's count of 88 earlier places sharing 64 permitted destinations (results 296–297). With the ways of arriving kept as further alternatives, passage was exact (result 297) |
| **how many places a region of space and time contains** | **as a candidate** (G22, number) | The only count every observer agrees on (result 317) |

**516. What is already established, and what is not.** *(Deduction)*
- **Established, under stated conditions:** in a web of separate places with finitely many direct relationships, places generally have unequal numbers of ways in and ways on. At a place with fewer ways on than ways in, **no single rule that acts only at that place can carry on every pattern that might arrive while keeping all distinctions.** That is result 507's counting, at a place.
- **Not established:** that this ever bites. Three reasons already in the record:
  1. *Which patterns can actually arrive?* A rule must handle every pattern that might arrive, not every pattern imaginable. If what can arrive at a place is itself limited by the web behind it, a place with fewer ways on may never be asked for more than it has.
  2. *What must be kept?* Results 323 and 329 found that odds need total one only over a complete set of exclusive alternatives, and that such a set is one outcome per succession from the pattern's origin. Those are better counted as relationships in mid-passage than as places. Whether their number can fall from one moment to a later one, for a pattern from a given origin, has **not been tested.**
  3. *Finite ways at all?* With "no experiment distinguishes states of motion" (R80) and separate places, a place has no finite set of nearest neighbours (result 280). With infinitely many ways on, each of small weight, no count at a place can be exceeded. Then a capacity, if there is one, belongs to a region and not to the ways on from a place.
- So the three meanings in result 515 fare differently under R80: ways on from a place is definite only if the count is finite, which R80 disputes; places in a region is definite and agreed by all.

**517. What would have to be shown, and has not been.** *(Questions)*
- That the number of independent alternatives a pattern carries across some moment can exceed the number of independent ways of carrying them on. The test: for a pattern from one origin in a scattered web, count the relationships in mid-passage at successive moments, and ask whether a norm-keeping rule acting place by place exists.
- That no help arrives in time (result 513).
- That the shortage is not an artefact of a web we chose.
- None of these is done. So it remains **not established that reversible continuation ever becomes impossible**, and equally not established that it never does.

**518. The two investigations together.** *(Deduction)*
- If a shortage of room can occur, result 511 says what a commitment would have to be like to relieve it: its answer kept nowhere.
- If every commitment's answer is kept somewhere, a shortage cannot be relieved by commitment, and Allen's earlier intuition fails on its own terms.
- So the intuition "over capacity, it commits" is coherent only together with "a fact need not leave a permanent distinguishable mark". That is a sharp constraint, and it comes from counting alone. *(Withdrawn in exchange 80, result 523.)*
- It also fits Allen's present lean: what continues to have consequences is in the present; not every fact leaves a mark.

**519. Attempts to break.** *(Deduction)*
- **Is case (c) a hidden record after all?** The object's own condition afterwards is partly informative about the answer (the likenesses are 0.64 and 0.76, not 1). It holds some of the distinction, as much as two conditions can. The rest is nowhere.
- **Does case (c) break "a certain answer changes nothing" or the rule for what is left?** No. The settling is the ordinary coarse commitment. What is unusual is the carrying-on, which is permitted only because the settling came first.
- **Does it permit signalling?** Unsorted, it is one fixed change to the arriving pattern, the same whatever anyone distant does. No.
- **Does it conserve energy?** Not examined. Bringing alternatives together may need the two conditions to match the three in energy, on average at least (R48).
- **Could possibility achieve (c) by sending the answer far away?** That is case (a) with the further thing out of reach. It needs room out there, and ways to get it there in time. Which is result 513's question.
- **Is "the answer is kept nowhere" compatible with R22a**, that alternatives be ones the surroundings could respond to differently? Capable of responding is not the same as keeping a response. Compatible as worded; on trial.

---

## Local and global shortage; independent distinctions in mid-passage (exchange 80)

Not assumed: that commitment is the solution to any shortage. Kept separate throughout: an arrangement that cannot continue under a particular chosen rule, and one that cannot continue reversibly under any allowed rule. No mechanism, constant or formula. Allen's inclination toward a ratio kept available.

### GPT's counterexample

**520. The arrangement.** *(Setup, GPT's)*
- A has three independent incoming alternatives and two conditions to carry on, "left" and "right". A distant B already holds a complete record of which of the three.
- After a commitment at A: 1 goes left and B holds 1; 2 goes right and B holds 2; 3 goes left and B holds 3. Nothing is done at B.

**521. It works, under every rule asked about.** *(Calculation)*
- **Conservation of odds.** The three answers at A exhaust the odds. Odds 0.36, 0.25, 0.39; total 1.000000.
- **The joint rule.** Given answer i, the joint condition is A's outgoing condition with B holding i, as specified.
- **No signalling.** B's own odds are 0.36, 0.25, 0.39 before and after. Nothing at B changes.
- **The distinction is preserved globally.** The three resulting joint conditions are fully distinguishable from one another.
- **Room used:** at A, two conditions for three alternatives. Over A and B together, three distinguishable conditions out of six available.
- **So yes:** a commitment at A accomplishes this locally, with the distinction kept in full, and with nothing done at B.

**522. Compared with a reversible change confined to A.** *(Calculation + Deduction)*
- A change at A that can be run backward cannot put three alternatives into two conditions. It needs three. That does not depend on B.
- The same carrying-on (1 to left, 2 to right, 3 to left) taken as one rule with nothing settled:
  - on this joint pattern it keeps total odds, 1.000000, because B's records already keep 1 and 3 apart;
  - on a pattern at A with 1 and 3 in step and no record anywhere, it gives total odds 2.000.
- So it is not a rule that keeps odds for every pattern that could be at A, and a rule acting at A cannot know what B holds. It is not an allowed reversible rule. As the carrying-on after a commitment it is allowed, because the commitment settles 1 and 3 apart whatever B holds.
- A reversible change on A **and B together** could do it. That needs B's participation, and B is distant.
- So the commitment does at A what reversible change could do only by acting on A and B jointly. This is "separation at a distance" (result 433) again.

**523. Local shortage and global shortage.** *(Deduction; corrects results 511 and 518)*
- **Local shortage:** fewer conditions at a place than alternatives arriving there.
- **Global shortage:** fewer conditions in everything concerned than distinctions to be kept.
- In GPT's arrangement there is a local shortage at A (three into two) and no global one (six conditions for three distinctions).
- **A commitment relieves the local shortage and loses nothing globally.** The answer is not kept at A. It is kept at B, where it already was. *("Loses nothing globally" is wrong. Corrected in exchange 81, result 540: which alternative occurred is kept; the relationships between the alternatives, over A and B together, are lost.)*
- So result 511's condition was wrong. Not "the answer is kept nowhere", but: **the answer is not kept in the room that is short.**
- And result 511's incompatibility is withdrawn. "Every fact leaves a permanent distinguishable mark" and "commitment relieves a shortage of room" **can** both hold, when the mark is held somewhere that has room. What cannot both hold is narrower: a mark that must be newly made in the place that is short, and a saving of room in that place.
- Where nothing anywhere holds the distinction and nothing has room to take it, result 510's case stands: room is saved and the distinction is lost.
- Commitment therefore has two distinct uses against a shortage:
  1. **relieving a local shortage** when the distinction is already held elsewhere: nothing is lost;
  2. **relieving a global shortage:** the distinction is lost.
  The second needs histories to be able to become indistinguishable. The first does not.

### Relationships in mid-passage

**524. What is counted.** *(Definitions)*
- **Routes:** relationships in mid-passage at a given moment that can be reached from the origins.
- **Independent distinctions:** the number of patterns that can be kept apart as far as that moment by some rule acting place by place. For a web in which each direct relationship carries one thing, this is the greatest number of routes from the origins that share no relationship. It is a counting fact about the web and does not depend on any rule of passage.
- Allen: "One origin spreading through a thousand routes need not supply a thousand independent incoming patterns." These two counts are how that shows.

**525. A few origins.** *(Calculation)*
- Six origins close together, in webs of 1,300 scattered places:

| moment | routes available | independent distinctions that can be carried that far, if each origin can vary in as many ways as it has ways on | in one way each | in one way each, and a place holds one condition |
|---|---|---|---|---|
| 0.20 | 236 | 41 | 6 | 6 |
| 0.35 | 418 | 41 | 6 | 6 |
| 0.50 | 583 | 41 | 6 | 6 |
| 0.65 | 670 | 41 | 6 | 6 |
| 0.80 | 601 | 41 | 6 | 6 |
| 0.95 | 265 | 41 | 6 | 6 |

  (Ways on from the six origins together: 42. The fall in routes at the end is the edge of the web.)
- **Routes run to hundreds. Independent distinctions are 6, or 41, and do not change from the first moment to the last.**
- **No shortage, and none developing.** Whatever the origins can supply is carried as far as the web goes. The room for passage grows far faster than anything that has to pass.

**526. What patterns can actually arrive.** *(Deduction)*
- From one origin, one pattern. However many routes it takes, it is one thing to be carried, and one thing can always be carried on.
- The independent variations physically available are: **which origin**; and, if an origin's ways of leaving are separate alternatives, **in which way it leaves**. Nothing else in the web adds any.
- **A link to something outside the region adds no variations. It changes what must be preserved.** A pattern linked to an outside partner is not one pattern but a whole family, any member of which the partner's commitment could leave. So the rule must keep odds and distinctions over the whole family together. That is why the count that matters is of independent distinctions, and why a rule that works for one pattern is not enough.

**527. A single place can be over-filled, and it does not matter.** *(Calculation)*
- In the picture where a place's ways of arriving are separate alternatives: for 75 sampled places, mean ways in 6.0, mean ways on 5.7. To **52%** of them, more independent distinctions can be brought at once than there are ways on.
- So a rule can be chosen under which those places cannot carry on what arrives. That is "cannot continue under a particular chosen rule".
- But result 525 shows a rule exists that carries everything the origins supply. So it is **not** "cannot continue under any allowed rule". *(Overstated. Exchange 81, result 538: the count shows that a routing exists given knowledge of the whole web. A rule using only what is at each place does not achieve it: it keeps about half the odds.)* The over-filling of a place is a feature of the rule that sent so much there, not of the web.
- (47% of places in the middle of these webs have fewer ways on than ways in. The imbalance is real and common. It does not produce a shortage.)

**528. Where a shortfall does appear.** *(Calculation)*
- Many origins over a wide band, each varying in as many ways as it has ways on:

| origins | ways on from them | carried to 0.2 | 0.4 | 0.6 | 0.8 |
|---|---|---|---|---|---|
| (i) every place in the band (122) | 872 | 661 | 654 | 654 | 654 |
| (ii) only places none of which can reach another (34) | 252 | 252 | 252 | 252 | 252 |

- **Origins independent of one another: everything is carried, at every moment.** *(Wrong as a general statement. Corrected in exchange 81, results 533–535, on GPT's counterexample: in the ninth web of that same script 243 of 244 are carried from moment 0.40 and 241 at 0.95. This table gave averages of three other webs to the nearest whole number, at four moments.)*
- **Origins that can reach one another: about a quarter cannot be carried,** and the loss is at the outset. It arises where a place is asked both to originate as much as it has ways on and to carry what arrives from an earlier origin. Its ways on are spoken for twice.
- After the outset almost nothing more is lost (661 to 654).
- So the one shortfall found is not a shortage of room in the web. It is a place's capacity being **shared between what originates there and what passes through.** That is result 498's sharing, at a place.

**529. Does any shortage persist under Allen's conditions?** *(Summary)*
- Counting independent distinctions and not routes; with only the variations physically available; requiring the whole family to be preserved when the pattern is linked outside: **no shortage persists** for origins independent of one another.
- A shortfall appears only when independent distinctions originate densely enough along the way to compete with those passing through.
- It is **not established that reversible continuation ever becomes impossible** in such a web. In this test it does not, except by that competition.
- Limits of the test: one kind of web; one space dimension; finite; each relationship taken to carry one thing; nothing confining the pattern. And in such a web nothing **can** confine it: leaving places out blocks nothing, because relationships step over the gap (result 350).

**530. Four capacities and their relationship.** *(Deduction, following Allen)*

| | in this test |
|---|---|
| capacity to accommodate what is present | a place's ways in (6.0 on average), if they are separate alternatives; one, if a place holds one condition |
| capacity to pass possibility onward | its ways on (5.7) |
| the rate at which possibility arrives | independent distinctions arriving or originating per place |
| the rate at which additional capacity becomes accessible | routes available: 236 rising to 670 as the reachable region widens |

- Allen: "It may be the relationship between these that matters." The test agrees. No one of them decides anything. What decided the single shortfall was the **relation between how much originates at a place and how many ways lead on from it**: 654 carried of 872 originated, where origins competed; 252 of 252 where they did not.
- That is a ratio in the plain sense, and it arose without being looked for. No formula is adopted. Allen's inclination toward a ratio is kept available.

**531. If a shortage were established: every available resolution.** *(Accounting; commitment not assumed to be the answer)*
1. **Less originates than supposed.** A place carrying what arrives has that much less of its own to originate. Then there is no shortage, only an accounting of one capacity (result 528).
2. **A different rule.** One that does not send more to a place than it can pass on. Available whenever the whole web has room (result 527).
3. **More structure.** Further alternatives at a place, such as its ways of arriving kept distinct (result 297).
4. **More ways on.** With no detectable rest a place has no finite set of neighbours (result 280), and then no count at a place is exceeded.
5. **Waiting.** The reachable region grows. Capacity at hand rises with time (result 513).
6. **The distinction is already held elsewhere,** and a commitment brings the alternatives together locally with nothing lost (result 523).
7. **A commitment with the distinction lost** (result 510).
8. **Odds not conserved.** Excluded by R14.
- Six of these involve no commitment. So a shortage, even if established, would not by itself call for one.

**532. Attempts to break.** *(Deduction)*
- **Is "a rule exists" enough?** The count shows room exists. It does not show that the actual rule of passage uses it. That rule is not known; the weights are held.
- **Does result 525 depend on origins being close together?** Result 528 (ii) spreads 34 independent origins over a wide band with the same outcome.
- **Is the loss in 528 (i) an edge effect?** It appears at the first moment and stays. Edges would grow with time.
- **Does GPT's counterexample need B's record to be complete?** With a partial record at B, 1 and 3 are only partly kept apart, and bringing them together loses the rest. Between results 510 and 521.
- **Does result 522's "A cannot know what B holds" assume locality?** Yes: R24 in its true reading, and R65.
- **Could a confined pattern run short where a free one does not?** Very likely, and it is the case nearest Allen's original picture. But this web offers no way to confine. That would need responders, which are not in it.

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


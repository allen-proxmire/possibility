> **Historical archive.** State of this document before the reorganisation of 1 January 2027 (commit `7ce8c7f`). It may contain superseded conclusions; corrections are marked where they were made. Current position: [STATUS.md](../../../STATUS.md). Links inside are as originally written, relative to the repository root.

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

---

## A routing, a local rule, a law, and every preparation (exchange 82)

Allen favours "rules that depend on what is physically available at a place, including its existing relationships", and not rules that "consult future facts or a global routing plan". Recorded. Confinement waits. Not assumed: that a failure requires commitment or the creation of space.

**543. My "place-by-place rules lose about half" was too broad.** *(Calculation; GPT's correction accepted)*
- GPT, with other local rules on the ninth web: 98.8% kept with 244 independent inputs; 99.4% with 33 evenly spread origins; 100% with 33 origins each using one outgoing route. Illustrative, not optimised; some use coordinates and knowledge of which incoming patterns are possible, whose physical availability is not established. (Relayed by Allen. I have not seen those rules.)
- My own comparison, 33 origins with one independently variable pattern each:

| rule at each place | how an origin's pattern leaves | odds kept per origin (mean, least) | combinations of the 33 carried whole | places receiving more independent patterns than they have ways on |
|---|---|---|---|---|
| a fixed mixing of its own | spread evenly | 0.534, 0.388 | 0 of 33 | 249 of 792 |
| a fixed mixing of its own | all on one way on | 0.495, 0.064 | 3 of 33 | 150 of 664 |
| each way in handed to a way on, in turn | spread evenly | 1.000, 1.000 | 12 of 33 | 11 of 466 |
| each way in handed to a way on, in turn | all on one way on | 1.000, 1.000 | 33 of 33 | 0 of 93 |

- So the half was a property of mixing, which spreads everything everywhere and fills every place. A rule that hands on without mixing fills few places and loses little.
- A caution on my hand-on rule: it hands on only the ways in that are in use, and so uses knowledge of which those are. That is the same kind of information GPT flags. A rule fixed in advance for every way in would collide more.
- **What is true of every local rule is narrower, and is result 544.**

**544. The meeting at 1109, with one variation per origin.** *(Calculation + Deduction; GPT's question)*
- Let each of 919 and 928 have one independently variable pattern, spread evenly over its ways on. The law fixes the spread; the origins do not choose.
- 919 sends 0.1111 of its pattern's odds directly to 1109; 928 sends 0.0909. They arrive on different ways in. Each can be present without the other. So **two independent directions arrive, and 1109 has one way on.**
- A rule at 1109 is one fixed combination of what arrives on its ways in. One combination cannot keep two independent directions.
- **So no. No local linear rule at 1109 preserves every possible incoming combination,** without more capacity there, without the possibility having been sent elsewhere, and without the two patterns having been arranged beforehand to agree.
- The best any rule at 1109 can do is carry one direction whole. Then the other is lost there: 0.0909 of 928's odds if 919's is kept, or 0.1111 of 919's the other way.
- So **a shortage exists here with one variation per origin**, as GPT says. Result 537's "the shortage disappears" was true of routing and not of a law.

**545. Why the count of 33 out of 33 did not see it.** *(Deduction)*
- The count asked whether routes exist that share no relationship. It let each origin put its one pattern on whichever route works, which means away from 1109.
- A physical law of passage does not choose. It fixes how each origin's pattern is distributed over its ways on. If it sends some of 919's and some of 928's to 1109, they meet there whatever routes existed elsewhere.
- So the count answers "could any routing carry them?" and not "does the law carry them?". Those are different questions. See result 546.

**546. Four different requirements.** *(Deduction + Calculation, following Allen)*

| question | what it asks | answer on the ninth web |
|---|---|---|
| **1. Could any conceivable routing carry the supplied possibilities?** | room in the web as a whole, used with full knowledge | **yes**: 33 of 33 (and 244 of 244 once extended) |
| **2. Could a rule using only locally available information carry them?** | no plan; each place acts on what is at it | **depends on the rule and on what counts as locally available**: 0.53 for mixing; 1.000 for handing on; GPT's 98.8% to 100% |
| **3. Could a fixed physical law of passage carry them?** | the law, not the origins, fixes the distribution; each supplied pattern taken by itself | **for some laws**: handing on carries each origin's pattern whole; mixing does not |
| **4. Could that same law carry every independently permitted preparation?** | every combination of the supplied patterns, at once | **no, with even spreading**: only 12 of the 33 combinations are carried whole; 11 places receive more than they can pass on. **Yes, with each origin on one way on**: 33 of 33, no place over-filled |

- Each is stricter than the one before. My earlier results answered the first and were read as answering the others.
- The fourth is the one history-independence and linking require. A pattern linked to something outside is a whole family of preparations, any of which a distant commitment could leave (result 526). So a law must pass the fourth, not merely the third.
- **On the fourth, the ninth web fails under a law that spreads evenly.** That is a shortage in the sense Allen asked to have established: not under a chosen routing, but under a fixed law for every permitted preparation.
- It passes under a law that never spreads. But a law under which nothing spreads has no interference and is not our physics. *(The implied general prohibition is wrong. Exchange 83, result 554: GPT's law spreads each origin over two ways on, mixes at 57 places, and carries all 33 combinations exactly to the cutoff.)*

**547. Is it the future edge again?** *(Calculation)*
- The web extended at random as before, same origins, even spreading:

| extension | ways on from 1109 | places in the middle with fewer ways on than in | mixing: odds kept; places over-filled | handing on: odds kept; places over-filled |
|---|---|---|---|---|
| 1 | 5 | 24% | 0.886; 105 of 796 | 1.000; 3 of 468 |
| 2 | 5 | 23% | 0.887; 98 of 796 | 1.000; 1 of 467 |
| 3 | 3 | 24% | 0.879; 104 of 799 | 1.000; 0 of 466 |
| 4 | 3 | 25% | 0.881; 101 of 797 | 1.000; 1 of 466 |

- **Much reduced, not removed.** With the future extended, fewer places are short of ways on (24% against 49%), mixing keeps 0.88 and not 0.53, and handing on over-fills from none to three places and not eleven.
- At 1109 itself: it now has three to five ways on, enough for two independent directions. But **14 origins** can reach it. Under a law that spreads, more independent patterns can arrive than five.
- A further caution: the extension added a future and not a past. The 24% reflects that. In a web extended both ways, ways in would grow as well as ways on.
- So the shortage at a single meeting place under a spreading law is **not** only an edge effect. How much of it remains in a web without edges cannot be read from these counts, because there both ways in and ways on are without limit (result 280).

**548. Three readings of a future place.** *(Deduction, following Allen)*
1. **A future place already exists.** What every web in this record has assumed: the places are laid out, later ones included, and a way on is a relationship to one of them.
2. **A future place comes into existence through becoming.** Then there are no ways on until something happens.
3. **A present arrangement has the capacity to support a future place or relationship.** The place is not there, and is not yet to come in any settled way. What is there now is how much onward relationship the present can support.

**549. Does the third reading make sense under our existing rules?** *(Deduction)*
- **Yes.** It is the form Allen's premise already has: what is present is patterned possibility, and possibility is of what is not actual. A capacity for a later relationship is a possibility belonging to the present.
- It also has a definite counterpart in our record: candidate G20, possibility "carried on the relationships", with "as many leaving as arriving". There a place is where relationships meet, and what leaves it is the continuation of what arrived. How much can go on from a place is fixed by what is at the place. No later place is consulted.
- And it fits the reading of places as possible events that Allen carried forward (G22), without requiring them to be laid out in advance.

**550. Does it provide anything beyond a restatement?** *(Deduction)*
- **Yes, three things, and one cost.**
  1. **Capacity becomes definable from the present.** On the first reading, capacity to pass onward refers to later places without limit (result 539). On the third it is a property of what is here. So it can bear on what happens consistently with "a fact does not depend on the future" (R26), and with Allen's preference for rules that use what is available at a place.
  2. **It removes the imbalance, and with it this kind of shortage.** Unequal ways in and on arise when later places are laid down independently of what arrives. If what leaves is the continuation of what arrived, they are equal by construction. Results 544–547 would not occur. *(Allen, exchange 83: "why should that imply as many ways on as in? That appears to be a further assumption. Keep it separate." Right. Separated in result 556: the third reading does not give balance. Balance came from the further assumption that what leaves is the continuation of what arrived.)*
  3. **It gives different counts, so it is testable against the first reading.** Under the first, about a quarter to a half of places are short of ways on. Under the third, none.
- **The cost.** The one construction of this kind we tried, the web of light-like threads, kept odds exactly and had a state of rest that could be detected from inside (results 303–312). Allen has kept open whether threads keep their identity. So the third reading is not free: it inherits that difficulty until a version without it is found.
- So the three readings are not three ways of saying one thing. The first gives shortages under a spreading law. The second gives no capacity to speak of beforehand. The third gives balance, at a known price.

**551. Every explanation of the shortage at 1109, kept side by side.** *(Accounting; nothing selected)*
1. **The edge.** Partly (result 547).
2. **The law does not spread as supposed.** A law that sends less to places with few ways on would avoid it. That needs the law to depend on what lies ahead of a place, or on a property of the relationship itself that reflects it.
3. **The two patterns are not independently variable.** If what arrives at 1109 from 919 and 928 were always in a fixed proportion, one way on would do. Nothing in the setup makes it so.
4. **Ways of arriving are kept as further alternatives** at 1109 (result 297), so it has room.
5. **The third reading** (result 550): as many ways on as in, always.
6. **Ways on are without limit** (result 280), so nothing is ever short.
7. **Something not reversible happens at 1109.** A commitment that brings the two directions together. By results 521–523 and 540, with which-occurred kept elsewhere if something already holds it, and the relationships between the alternatives lost.
8. **A new place or relationship comes to be.** Not in our rules. Allen's earlier picture. Kept available.
9. **Odds are not conserved.** Excluded by R14.
- Six of the first eight involve neither commitment nor new space.

**552. The ratio, as a candidate only.** *(Note)*
- At 1109 the ratio of demand to capacity is well defined for once: two independent directions arriving, one way on. And it is the fourth question that makes "demand" definite: **the number of independent patterns that can arrive at a place under the law, over every permitted preparation,** against **the number of ways on from it.**
- That removes the ambiguity result 541 complained of, for this one meaning. Under the first reading of future places the denominator still refers ahead. Under the third it does not.
- Recorded as a candidate. No formula, no threshold.

**553. Attempts to break.** *(Deduction)*
- **Could 1109 keep both directions by sending a combination whose size carries both?** One way on carries one number. Two independent numbers do not fit in one.
- **Are the two contributions really independent?** As set up, yes: 919's pattern can be present with 928's absent. If some rule tied them, explanation 3 applies.
- **Does "handing on" pass the fourth question trivially?** Only with no spreading at all (one way on per origin). That gives no interference.
- **Is the third reading just the first with the places unnamed?** No: it changes the count of ways on from "how many later places" to "as many as arrived". That is a physical difference.
- **Have I assumed a law must be linear at each place?** Yes (R19, R15). A rule that is not would be outside our rules for possibility.
- **Does the shortage need a finite web?** To be counted, yes. Whether an edgeless web has it is not settled by counting.

---

## Confinement, and whether sustaining possibility could make commitment necessary (exchange 83)

The third reading of a future place is kept available; no further web is constructed. No mechanism, threshold, constant or new space. Not assumed: that confinement bears on commitment.

### Two corrections first

**554. GPT's counterexample to "only a law without spreading passes".** *(Calculation; rebuilt from Allen's description of GPT's rule)*
- Each origin sends its contribution equally down its first two ways on. At each later place the incoming channels available under this family of preparations are taken in a fixed order; the first two are combined by sum and difference; the rest are handed on; onto the first ways on in order. Availability is fixed across preparations.
- Ninth web, 33 origins, cutoff 0.8: 187 later places visited (220 with the origins); **57 mixing events; no place over-filled; all 33 combinations carried whole**; greatest departure from exact conservation 6.7 × 10⁻¹⁶. First failure beyond the cutoff: place 146 at time 0.8068594158511471, three independent incoming directions and one way on. **As GPT found.**
- So a law that spreads and interferes can pass the fourth question on this web up to that moment. Result 546's suggestion that only a law without spreading passes is **wrong as a general statement.**
- As GPT says, this refutes the general prohibition and nothing more. The ordering, and the knowledge of which channels are available, have no physical justification. The rule is not pursued.

**555. Why carrying each origin separately is not enough.** *(Calculation; GPT's illustration verified)*
- My hand-on rule with even spreading: origin 919 alone, total odds 1.00000000; 928 alone, 1.00000000. The two together, equally weighted: **1.10050378 agreeing, 0.89949622 opposing.**
- So a law can keep the odds of every supplied pattern taken singly and fail for their combinations. That is the difference between the third and fourth questions of result 546, in two numbers.

**556. The third reading does not imply as many ways on as in.** *(Correction; Allen's point)*
- Two separate things:
  - **the third reading:** the capacity to support further relationships belongs to present possibility, without the future already existing;
  - **balance:** a place has as many ways on as ways in.
- I ran them together in result 550. The first says where capacity is to be found. It does not say how much there is.
- Balance came in with a further assumption: that what leaves a place is the continuation of what arrived (candidate G20). That is separate and stays a candidate.
- What can be said without it: if one law at a place is to carry every permitted preparation, the place needs at least as many ways on as independent patterns can arrive (result 544). If the same is required of the law run backward, it needs at least as many ways in as independent patterns can leave. So **what is used** must balance, whatever is available. That follows from asking for a reversible law at each place. It does not follow from the third reading.

### Confinement

**557. The five cases, and whether any needs increasing capacity.** *(Deduction from existing results)*

| case | what it is | does it need capacity that increases over time? |
|---|---|---|
| 1. a pattern passing through a region | there for a while; may leave relationships behind in what it met | no |
| 2. a pattern confined to a region | kept there by a continuing interaction with whatever confines it | no |
| 3. a confined pattern continually entering **new** relationships | a stream of fresh things meet it, each coming away related to it | **yes, in one sense**: it needs a continual supply of partners with capacity to spare. That capacity arrives with the partners and leaves with them |
| 4. a confined pattern continually **renewing** existing relationships | the same partners, the same relationships, an interaction that goes on | no |
| 5. a confined pattern whose relationships are also confined | a closed arrangement | no: fixed |

- In case 3 the confined thing's own share does not grow. It can be bound up only so far (result 433). Past that, each new meeting hands on part of what it already holds. What grows is the whole in which the pattern lives (result 491), and the room for that is brought by what arrives.

**558. Sustaining a relationship against establishing another.** *(Deduction)*
- **Sustaining** an existing relationship needs nothing beyond the shares of capacity it already occupies in its parties. **Under our rules it simply persists.** Nothing maintains it and nothing is spent (result 496). A binding is an interaction that goes on, and even that costs nothing under the rules.
- **Establishing another independent relationship** needs capacity to spare in both parties. A thing already wholly bound up has none. It can take on a new partner only by handing on some of what it holds with the old (result 498).
- So the two differ: the first is free and indefinite; the second is limited by what is unoccupied.
- This is where the rules and Allen's earlier intuition part. "Maintaining a relationship is itself an ongoing physical activity requiring possibility" is **not** what the rules say. If it were so, see result 563.

**559. The means of confinement, included.** *(Deduction)*
- Whatever confines is a thing with alternatives of its own, in continuing interaction with what it confines. No external wall of unlimited capacity is assumed.
- It acts in two ways at once (result 459): as a **shared constraint**, alike for every alternative inside, which removes the alternatives outside; and, to whatever extent its own condition differs according to where the confined thing is, as a **relationship that distinguishes**, which takes that much coherence into the pair.
- **Does confinement reduce the number of independent alternatives?** Not by itself. A region holds alternatives without limit if ever finer patterns are allowed. What bounds the number is confinement **together with a bound on turning**, that is, on energy: in a region of given size only so many independent patterns exist below a given rate of turning (from the matter wavelength, R30; the counting is standard physics). Energy is conserved at least on average (R48). So a confined arrangement with a fixed store of energy has a finite number of independent alternatives open to it, confiner included.
- That is one more place where our rules give capacity a definite meaning: **the number of independent alternatives available to a confined arrangement at its energy.**

**560. The central fact: reversible change neither makes nor destroys distinctions.** *(Deduction)*
- Change that can be run backward keeps every distinction (result 375). So it keeps their number. The independent patterns an arrangement might be in are as many afterwards as before.
- So under possibility alone the demand for room **never grows**. Whatever room sufficed once suffices for ever.
- In a closed confined arrangement (case 5) the alternatives are finite and fixed, and reversible change only rearranges the pattern among them. It can always continue. It never runs short. What it does, given long enough, is return: relationships that formed unform (result 413's responder with one "responded" state "swings back").
- **So a closed confined arrangement never needs a commitment in order to go on.** Not for want of room for passage, nor for relationships, nor for distinguishable alternatives.

**561. The three shortages, under confinement.** *(Deduction)*

| shortage of | what would be short | can it arise in a closed confined arrangement under our rules? |
|---|---|---|
| **room for passage** | ways on from a place, against independent patterns arriving | not applicable to what stays put. It is a matter of places and a law of passage (results 544–547) |
| **room for relationships** | a party's unoccupied share, against a new independent relationship | a party can be full. Nothing is forced: relationships are handed on or shared out (result 499) |
| **room for distinguishable alternatives** | independent alternatives available, against independent distinctions to be kept | no. Their number is conserved (result 560) |

- For an **open** arrangement, with things arriving: each arrival brings its own alternatives with it, and energy that opens more. Demand and room arrive together. Nothing in our rules limits how many things can be at a place (result 515). So no shortage there either, under our rules.

**562. Where, then, does a need for more room come from?** *(Deduction)*
- Not from sustaining patterned possibility. By result 560 that needs no more room, ever.
- From two other sources only, in everything we have examined:
  1. **The structure of places.** If places are laid out with unequal ways in and on, and the law of passage spreads, a meeting place can receive more independent patterns than it can pass on (result 544). That is a condition on what places and the law can consistently be. It is a misfit between a given space and reversible passage, not a consequence of possibility being sustained.
  2. **Commitments themselves.** A commitment with open answers adds a distinction that was not there: which answer occurred. Across all cases there are more possible conditions afterwards than before. **History is what grows** (result 449: 3.6 to 124 questions' worth). If every answer must be kept, it is the keeping of history that calls for ever more room.
- So the direction is the reverse of the earlier intuition. Under our rules possibility never outgrows its room. Facts do, if they must all be kept. And what relieves that is that they need not be (results 385, 510, 523).

**563. Does confinement bring us closer to a physical meaning of capacity relevant to commitment?** *(Assessment)*
- **To a physical meaning of capacity: yes.** The number of independent alternatives available to a confined arrangement at its energy; and each party's share for relationships.
- **To commitment: under the existing rules, no.** A confined arrangement, closed or open, can always continue reversibly. Confinement makes an interaction continual, and by R27b a continuing interaction supplies continuing opportunities. So it makes commitment continually **permitted**. Nothing makes it **necessary**.
- **What would make it necessary.** Each of these is an addition; none is in the rules:
  1. *Relationships need upkeep.* Allen's earlier intuition: maintaining a relationship is an ongoing activity requiring possibility. If sustaining a relationship continually drew on something finite, a confined arrangement entering or holding relationships would in time exhaust it, and something would have to give. *(Two corrections from Allen, exchange 84. His intuition does not say possibility is consumed; I had read consumption into it. And exhaustion would show only that something must change, not that a commitment must occur. See results 565–573.)* The rules say the opposite (result 558). This is the one premise that would turn "sustaining patterned possibility" into a source of necessity.
  2. *A region's capacity is bounded whatever arrives.* If a region could hold only so many independent alternatives regardless of the things and energy entering it, inflow could exceed it. Our rules have no such bound. Established physics has bounds of that general kind once gravity is included (from memory; not derived here, and gravity's response to possibility is kept open).
  3. *Places with fixed, finite, unequal ways and a fixed spreading law* (result 562, first source).
  4. *Every fact must be kept*, in finite room (result 562, second source).
- So the investigation answers the objective in the negative for the rules as they stand, and names what would have to be added.

**564. Attempts to break.** *(Deduction)*
- **Does result 560 hold if the confiner loses energy to the outside?** Then the arrangement is open. What leaves carries its relationships with it (result 491). The count over everything is still conserved.
- **Is "finite alternatives at finite energy" safe?** It uses the matter wavelength and standard counting, and assumes the confiner does not supply unlimited energy. Borrowed in part.
- **Could recurrence itself be a problem that commitment solves?** Nothing in the rules objects to recurrence.
- **Is source 2 of result 562 circular?** It says commitments create the need for room that commitments (unkept) relieve. That is not a reason for a first commitment. It is an account of what accumulating history costs.
- **Does result 563 dismiss Allen's intuition?** No. It locates it: the intuition is exactly the premise the rules lack. Whether it is right is not something the rules can say.
- **Have I assumed confinement is harmless?** The rules make it so. Under R27b it is also where opportunities for commitment are continual. Permission, not necessity.

---

## Upkeep in its weakest form (exchange 84)

Allen puts his original intuition on trial in its original and weakest form (R94), and records conservation of possibility as a supposition distinct from conservation of odds (R95). Conceptual; no calculation, mechanism, threshold, constant, web, or assumption of consumption. No source of upkeep is chosen.

**565. Four things "maintaining a relationship" could mean.** *(Definitions, Allen's)*
1. A relationship simply exists, requiring nothing further.
2. A relationship occupies capacity while it exists, and releases it when it ceases.
3. A relationship requires ongoing activity, drawing on and returning possibility with no net consumption.
4. A relationship continually consumes something finite.

**566. What the existing rules say of each.** *(Deduction)*

| reading | under the existing rules | ground |
|---|---|---|
| 1. simply exists | **true as far as it goes:** nothing need be done to keep it. **False if it means it takes nothing up** | results 496, 433 |
| 2. occupies capacity, released on ceasing | **required** | result 433: a thing bound up in a relationship has to that extent no pattern of its own; when the relationship is undone it has one again |
| 3. ongoing activity, no net consumption *("in part already there" withdrawn, exchange 85, result 577: turning is not maintenance)* | **permitted, and in part already there** | a pattern is never at rest: it turns (R30). A pair turns jointly, at the sum or difference of its members' rates (results 136–141). A bound pair turns at a rate that includes its interaction (R75) |
| 4. continual consumption of something finite | **excluded** | change that can be run backward loses nothing (result 375); total odds are kept (R14); a closed arrangement returns (result 560) |

- So the rules do distinguish them. They require the second, allow the third, and rule out the fourth.
- Allen's weakest form, "an ongoing physical activity requiring possibility", is the second and third together. **It is consistent with the rules and largely contained in them.** I had contrasted it with the rules in result 558 by reading consumption into it. That was my addition, not his.

**567. Two things unrelated, then fully related, then unrelated again.** *(Deduction)*
- Two things of two alternatives each. The whole has four independent conditions throughout. That never changes.
- **What changes is how the capacity is held.**
  - Unrelated: each thing holds its two alternatives as its own. Each has a pattern of its own. Each can show interference alone. Each could enter a full relationship with some third thing.
  - Fully related: the same capacity is held jointly. Neither has a pattern of its own (0.5 on the scale of result 433). Neither shows interference alone. Neither can enter a second, independent, full relationship without giving up part of this one (result 498).
  - Unrelated again: as at first.
- **So yes, something is meaningfully occupied and released**, and it can be told by two tests on a party alone: whether it shows interference by itself, and whether it is free to be fully related to something else.
- Nothing is used up. What was held severally was held jointly for a while.

**568. Four quantities.** *(Definitions)*
- **Total capacity:** the independent alternatives an arrangement has. Fixed by what it is.
- **Occupied capacity:** how much of that is held jointly with other things.
- **Available capacity:** the remainder, held as its own. This is what a new independent relationship needs.
- **Ability to sustain simultaneous activity:** how much can be going on at once. A rate, not an amount.
- The first three are shares of one fixed number. The fourth is different in kind.

**569. Could an arrangement exhaust its ability to sustain further relationships without exhausting its possibility?** *(Deduction)*
- **Yes, and in two different ways.**
  - *By occupancy.* A thing wholly bound up has every alternative still open, and nothing available for a further independent relationship (result 498). Its possibility is intact; its ability to take on more is gone.
  - *By rate.* Under the rules the rate at which a pattern turns is its energy (R30), and energy is conserved (R48). Every interaction that goes on has an energy of its own (R75). So an arrangement with a fixed store of energy can sustain only so much activity at once. *(Does not follow. Exchange 85, result 578: there is no least energy per interaction, and interaction energies need not be positive.)* Established physics has a limit of this kind on how fast any arrangement can change (from memory; not derived here). This is a limit on **simultaneous activity**, separate from how many alternatives there are.
- The second is the nearer to "drawn upon and returned": each turn returns to where it began, nothing is consumed, and how much turning can go on at once is finite.
- Neither way forces anything (result 499).

**570. Is there anything requiring a source?** *(Deduction)*
- Under the existing rules, **no.** A relationship's occupancy is a share of its parties' own capacity. Its activity is its own turning, at the rate of its own energy. Nothing drains, so nothing needs replenishing.
- A source would be needed only on the fourth reading, which the rules exclude.
- So the question of parties against place, as the source of upkeep, does not yet arise. Left unchosen, as Allen directs.

**571. "The pattern is the relationship."** *(Deduction)*
- Allen's earlier statement. Have we been assuming a distinction between a pattern and the activity that sustains its relationships, which his picture does not require? **Yes, I have, and the rules do not require it either.**
- In the rules a relationship is not a thing held in place by something else. It **is** the joint pattern: the arrangement of the alternatives of several things together. And a pattern is not a still arrangement. It turns. Its turning is what it is to be that pattern over a duration (R30).
- So there is no separate activity that sustains a relationship. The relationship's going on and its being sustained are one thing. *(Overstated. Exchange 85, result 577: I ran existence, turning and maintenance together. A relationship can exist with nothing whatever going on in it.)*
- My distinction in result 496, a link that "persists with no activity" against a binding that is "an interaction that goes on", was drawn too sharply. Both are patterns turning. They differ in whether the members pass possibility between them and whether there is an energy of interaction, and so in **how** they turn. Not in whether anything is happening.
- On this reading Allen's sentence is not an additional claim. "Maintaining a relationship is itself an ongoing physical activity" says what a pattern is.
- And conservation of possibility (R95) has a reading the rules already give. If the amount of possibility is the number of independent alternatives an arrangement has, then it never changes: not under reversible change (result 560), and not under commitment, which changes which alternative is actual and not how many the thing has. What changes is how it is held: as a thing's own, jointly, or settled. "Possibility returns, and its total amount remains unchanged" is then true by the rules, while history, which is not an amount of possibility, accumulates. Offered as a reading. Not adopted.

**572. Exhaustion would not establish commitment.** *(Correction; Allen's)*
- I wrote in result 563 that if upkeep drew on something finite, "something would have to give", and listed that as making commitment necessary. **That does not follow.** It would establish that something must change.
- What else could change, all without any alternative being excluded:
  - **relationships weaken:** the members' conditions come to depend less on each other. Reversible;
  - **relationships cease:** undone, or handed on (result 433). Reversible;
  - **redistribution:** capacity held with one partner comes to be held with another. Reversible;
  - **further relationships fail to form:** an interaction that would have made one leaves the parties as they were. Nothing in the rules obliges a relationship to form.
- Every one of these is open to a world of pure possibility. So exhaustion, even if it occurred, would not distinguish that world from one in which things become actual.

**573. What, specifically, would require the exclusion of alternatives?** *(Deduction)*
- All the changes in result 572 **rearrange** how a fixed number of distinguishable conditions is held. None reduces that number.
- A commitment is the one change in our rules that does something else: it brings conditions together that reversible change must keep apart, with total odds kept (results 510, 523).
- So exclusion is specifically required only where **the number of distinguishable conditions available must fall, or is smaller than the number arriving, and there is nowhere else for the difference to go.** That is a shortage of room for distinguishable alternatives. It is not a shortage of room for relationships, and not a shortage of activity.
- Applied to upkeep: upkeep would force exclusion only if what it drew upon were **that very room**. If sustaining relationships shrank the number of distinguishable conditions available, reversible continuation would in time be impossible and only exclusion could go on. If it drew on anything else, energy or time or capacity for further relationships, things would slow, weaken or cease, and nothing would need to become actual.
- Nothing in the rules makes that room shrink (result 560).

**574. Does sustaining patterned possibility impose a physical requirement?** *(Summary)*
- **Yes, two, both already in the rules:**
  1. it occupies capacity: what is held jointly is not held severally;
  2. it is activity at a rate: a pattern turns at the rate of its energy, and only so much can go on at once.
- Both are met for ever by change that can be run backward. Capacity is rearranged and never lost. Turning returns and consumes nothing.

**575. Could that requirement distinguish a world of pure possibility from one in which things become actual?** *(Assessment)*
- **Not as the rules stand.** A world of pure possibility meets both requirements indefinitely.
- **The one kind of requirement that could:** a requirement that change which can be run backward cannot meet. There is exactly one such thing in our rules: fitting more distinguishable conditions into fewer. Any physical requirement that comes to that, a region whose room is bounded whatever enters, a meeting place with fewer ways on than independent patterns arriving, a room that shrinks as it is used, would be met by a world with commitment and not by a world without.
- So the last several exchanges reduce to one statement: **commitment is necessary, and not merely permitted, exactly where more must go into less and nothing else can take the difference.** *(Too strong. Exchange 85, result 579: what would be necessary there is an irreversible loss of distinctions. That one alternative becomes actual is a further claim.)* Whether there is any such place is not established. Three candidates are on the table (result 563, items 2 to 4, with item 1 now restated as: upkeep that shrinks the room).
- This does not decide Allen's premise. It says what would have to be true of the world for becoming actual to be something possibility cannot do without.

**576. Attempts to break.** *(Deduction)*
- **Is reading 3 only a redescription of turning?** As the rules stand, yes: "drawn upon and returned" fits a turn exactly. If Allen means an exchange with something outside the pattern, that would be more than turning and would need a partner in the exchange.
- **Is the "ability to sustain simultaneous activity" really finite?** It rests on energy being finite and conserved and on a borrowed limit on rates of change. Within our rules: R30 and R48.
- **Does commitment conserve "the number of alternatives"?** The thing has as many after as before; its pattern is narrower. If "possibility" means the pattern's openness, a commitment reduces it and later change restores it. If it means the number of alternatives, nothing changes. Two readings of R95; both kept.
- **Could weakening or ceasing be excluded, leaving commitment?** Only by a rule that forbids relationships to be undone. That is close to "every fact leaves a permanent mark", applied to relationships. Not in the rules.
- **Have I dismissed upkeep?** No. In its weakest form it is on trial and consistent. What was wrong was my reading consumption into it, and my inference from exhaustion to commitment.

---

## What is meant by possibility (exchange 85)

The search for places where more must go into less is paused. Conceptual only: no calculation, mechanism, threshold, constant, web or formalisation. Possibility is not assumed to be a substance, a quantity, a resource, a mathematical space or a conserved amount, and none of those readings is ruled out.

### Three challenges from GPT

**577. Does the turning of a pattern establish that maintaining its relationships is an ongoing activity? No.** *(Deduction; corrects results 566 and 571)*
- GPT's case: two like things sharing the alternatives "A higher, B lower" and "A lower, B higher". Both alternatives have the same total energy. The whole turns. The relationship between the two alternatives never changes, and the interaction that made it can be switched off.
- Three things I ran together:
  - **existence:** the relationship is there;
  - **turning:** the whole pattern turns at the rate of its total energy. Where every alternative turns at the same rate this makes no difference to anything within the pattern (result 229);
  - **maintenance:** something being done to keep the relationship as it is.
- In GPT's case there is existence and turning and **no maintenance whatever.** Nothing is going on in the relationship. So turning does not establish that a relationship is an activity.
- What the rules do support in R94: that a relationship **requires possibility**, in the sense that it takes up capacity in its parties (result 567). What they do not establish: that it is **an ongoing physical activity**. They permit that, in an interaction that goes on. They do not require it.
- My statement in result 571 that "maintaining a relationship is what a pattern is" is withdrawn. Allen's sentence remains a claim the rules neither contain nor exclude.

**578. What limitation on simultaneous activity follows from our rules?** *(Deduction; corrects result 569)*
- I said a fixed store of energy limits how much activity can go on at once. **That does not follow.** As GPT says: nothing in our rules sets a least energy for an interaction, and the energies of interactions need not all be positive, so a finite total does not bound their number.
- What does follow, and it is less:
  - **a limit on independent full relationships per party**, through occupancy (result 498). That limits relationships, not activity;
  - **a limit on how fast a pattern can come to differ from itself**, set by how different the rates of turning of its alternatives are (R14, R30). That limits a rate, given the pattern, and not how many things go on together;
  - **a limit on how far an influence reaches in a given time** (R79, provisional).
- No limit on the number of simultaneous interactions follows from the rules. Result 568's fourth quantity, "the ability to sustain simultaneous activity", has no definite meaning under them yet.

**579. Irreversible loss, exclusion and actualization.** *(Deduction; corrects result 575)*
- Three different things:
  - **irreversible loss:** a distinction, or a relationship between alternatives, is destroyed and cannot be recovered. Nothing need be selected;
  - **exclusion:** some alternatives are no longer available;
  - **actualization:** one alternative is what happened.
- They come apart:
  - exclusion without actualization: walls that remove alternatives (results 268–270). Nothing has happened;
  - irreversible loss without exclusion: a relationship between two alternatives lost for good, both alternatives still available with their odds;
  - actualization brings exclusion of the other alternatives. Allen keeps open whether it is more than that.
- **Could a fundamentally irreversible change destroy distinctions without making one alternative actual? Conceivably, yes.** A world in which patterns simply lose relationships for good, by law, with no selection of anything, is not contradictory. What it leaves would be a pattern that is not definite, with no partner holding the remainder and no fact behind it. Our rules have no such thing (a pattern that is not definite is, in them, either bound up with something else or a description of unsorted facts). But that is a feature of the rules, not a proof.
- So result 575 claimed too much. Where reversible continuation is impossible, what is necessary is **an irreversible loss of distinctions.** That the loss takes the form of one alternative becoming actual is a further step. Within our rules commitment is the only irreversible change there is, so the two coincide there. That is because of what the rules contain.
- And, as before, the unsorted odds are the same either way (results 418, 422). The difference is that in one case something happened.

### Possibility itself


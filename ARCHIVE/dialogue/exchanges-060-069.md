> **Historical archive.** State of this document before the reorganisation of 1 January 2027 (commit `7ce8c7f`). It may contain superseded conclusions; corrections are marked where they were made. Current position: [STATUS.md](../../STATUS.md). Links inside are as originally written, relative to the repository root.

---

## 60. Describing a route more finely; adding over all successions

*(31 December 2026.)*

**Allen:**

> Take duration adding along a specified route on trial. Keep greatest as a candidate. Keep even scattering as a test arrangement.
>
> GPT reproduced your duration ratios but broke result 335. On your web with 199,457 intermediate places, describing the same longest succession in 1, 10, 100, 400 and 873 segments gives relative durations by number of 1.000, 0.990, 0.993, 1.049 and zero. By longest succession, counting links, it remains exactly 1 throughout. Please verify and correct.
>
> Hold the conservation investigation briefly. Remember that successions can interfere, so one outcome per succession doesn't by itself establish how odds must be assigned.
>
> Next question. Can the requirement that turning along a given route must be independent of how finely we describe that route establish anything about how duration must be measured? Does it favour greatest, or do other measures survive equally well?
>
> Then investigate whether adding contributions over all successions supplies a reason for greatest. Keep those two investigations separate.

**Decisions recorded:** duration adding along a specified route on trial (R84). Greatest a candidate (G23). Even scattering a test arrangement. Conservation held briefly.

**Claude**

- **GPT's break verified (result 336).** On a fresh web: 1.000, 0.989, 1.001, 1.067, 0 by number; exactly 1 by steps. Result 335's claim withdrawn; it was the wrong way round.
- **Independence of description (results 337–339).** It establishes that a specified route's duration is a sum over its direct steps, and that number between segment ends is only a coarse stand-in. It does not favour greatest: least passes exactly too (4 = 1 + 3); mean fails (45.19 against 46.33). Least fails only against the budget (4.5 to 4.8 when duration doubles). Greatest is a fit.
- **All successions, separately (results 340–341).** With every succession alike the sum follows the mean; successions near the greatest are 1 in 10⁵ to 1 in 10¹⁰. No reason for greatest. With borrowed weights the sum reproduces ½J₀(mτ) (0.341, 0.015, −0.193, … against 0.336, 0.001, −0.196, …): the budget's turning with no succession singled out, and no single succession carrying any turning.
- **The two disagree about what is basic (result 342).**

**Asked of Allen:** which to treat as basic; whether CO can supply the weights.

---

## 61. What independence of description excludes; what the borrowed rule supplies

*(31 December 2026.)*

**Allen:**

> I don't accept the choice between a route's duration and the sum over all successions. Keep both available.
>
> GPT reproduced your web. Only 8.58% of the successions pass through your chosen B. Keeping every succession and dividing each at its halfway-time crossing preserves the mean exactly. Please verify and reconsider what independence of description actually excludes.
>
> Don't assume every direct step counts alike. Their interiors are identical, but their relationships with the rest of the web can differ.
>
> Before deriving Johnston's weights, establish what they actually supply.
>
> Can the borrowed rule reproduce our earliest interference results, including the relationships between contributions and their response to a quarter-turn delay? What must be added to make it do so?
>
> Keep the investigation limited to that question.

**Decisions recorded:** both a route's duration and the sum over all successions kept available. Steps not assumed to count alike. Weights not to be derived yet.

**Claude**

- **GPT's finding verified (result 344).** 8.58% exactly. Mean before 21.0871 + after 24.0983 = 45.1854 = mean of the whole.
- **What the requirement excludes (result 345).** Only measures that are not sums over steps. Greatest, least and mean all pass. I had confused describing the same successions more finely with naming a place, which removes successions.
- **What the borrowed rule supplies (results 346–347).** Adding, exactly (0.262501 − 0.126059 = 0.136441). Opposites. Dependence on duration. Each contribution a plain number.
- **Where it fails (results 348–349).** A lone delayed route's odds swing 0.0375 → 0.0001. Quarter-turn delay on one of two routes: 0.0331 against the arrows' 0.0749.
- **What must be added (result 350).** Squaring; a second component, which a source that persists and turns steadily supplies (pair turns, sum of squares 0.01252 throughout); a common sense of turning; a responder to stop possibility. The first two are held or on trial already.

**Asked of Allen:** whether to derive the weights next or to ask what makes a source persist and turn.

---

## 62. Value and rate of change

*(31 December 2026.)*

**Allen:**

> Hold the weights and the question of stopping possibility for now. Keep a sharp emission available.
>
> GPT found that a single instantaneous emission using Johnston's smooth response supplies a rotating pair for each frequency when both the response and its rate of change are retained. A persisting source isn't necessary for that construction.
>
> Please verify independently.
>
> Then ask this:
>
> Can two patterns have identical present values everywhere, with their sources gone, and subsequently behave differently? If so, does our history-independence principle require the present pattern to include how it is changing?
>
> If it does, investigate whether conservation then determines how those two quantities combine into a turning arrow.
>
> Keep separate what follows from CO, what follows from the borrowed rule, and what needs adding.

**Decisions recorded:** weights held; stopping of possibility held; a sharp emission kept available.

**Claude**

- **GPT's construction verified (result 352).** For k = 0, 3, 7 the pair (wV, R) has length 1.0000 and angle wt at every time tried. My "persisting source" was sufficient, not necessary.
- **Identical values, different futures (result 353).** Yes: three patterns with the same values everywhere drift right, left, and not at all (mean place 3.32, −3.32, 0 at time 4).
- **History-independence (result 354).** R65 then requires the present to include what distinguishes them: how it is changing, or in a web, what is in passage. CO supplies the requirement; the borrowed rule supplies the fact that values are not enough.
- **Conservation (result 355).** For each frequency the only conserved combination of squares and products is (wV)² + R². So value and rate are the two components of one arrow turning at w. Values alone: 1.77, 1.00, 0.03, 0.56, 1.64.
- **Not fixed (result 357).** The weighting between frequencies: both the factor 1 and the factor 1/w are conserved.
- **Table of what comes from where (result 358).**

**Asked of Allen:** whether to put "the present includes what is in passage" on trial; whether to check that R80 fixes the weighting.

---

## 63. Review of the programme

*(31 December 2026.)*

**Allen:**

> I'd like a review of the research program so far. No new investigations yet.
>
> My objective is a coherent understanding of reality underneath established physics that connects otherwise disconnected physical puzzles.
>
> Assume possibility and commitment as my starting premises. I'm interested in consilience and explanatory economy. I'm comfortable introducing additional assumptions and subsequently investigating whether they share an underlying explanation.
>
> Please review the complete investigation and answer:
>
> Which independently introduced assumptions have subsequently explained something else without adjustment?
>
> Which assumptions appear to be different expressions of the same underlying principle?
>
> Which results genuinely constrain what CO can become?
>
> Which results primarily recover information already contained in borrowed assumptions?
>
> Where has my original philosophical picture contributed something substantive to the direction or outcome of an investigation?
>
> Which connections between different domains are most promising?
>
> What are the strongest reasons to doubt the program?
>
> What would you prioritize if the next stage were consolidation rather than expansion?
>
> Finally, give me your independent assessment of whether this is developing into a coherent underlying explanation of physics.
>
> Don't require that the philosophy be uniquely necessary, that fundamental constants be derived, or that familiar physics be overturned. Do require intellectual honesty about circularity, flexibility and explanatory content.
>
> Separately, identify anything that deserves a standalone research paper, regardless of whether the whole program succeeds.

**Claude**

The review is in [WORKSPACE/notes/60-review-of-the-programme.md](WORKSPACE/notes/60-review-of-the-programme.md). No new investigation was made. Assessment in brief: a coherent framework for asking, with durable constraints; not yet an explanation. Strongest doubt: no commitment rule. While reviewing, wrong rule numbers in recent citations were found and corrected (result 359).

**Asked of Allen:** whether to begin consolidation, and with which item.

---

## 64. Commitment, history and time; first consolidation

*(31 December 2026.)*

**Allen:**

> I've been thinking about commitment, history and time. I want to clarify my picture before we proceed.
>
> A commitment is something that actually happened. It cannot be undone in the sense of making it never have happened. Even a perfect physical reversal of an event would itself be a further event, with its own consequences.
>
> I suspect every commitment continues to have consequences for as long as becoming continues. Those consequences needn't constitute recognizable or recoverable records.
>
> My speculation that everything eventually returns to absolute possibility is considerably less certain. Keep that separate from the starting premises.
>
> I'm also reconsidering what I mean by time coming from becoming.
>
> Perhaps time, or something with the mathematical properties of time, already belongs to patterned possibility. Patterns can change, turn, interact and reverse. In the world of commitments, however, time has a direction because commitments accumulate and consequences cascade.
>
> Possibility returns. History accumulates.
>
> Keep these as my suppositions, with their uncertainties intact.
>
> Before beginning consolidation, investigate the following:
>
> Does the distinction between reversible patterned possibility and accumulating commitments give us a meaningful account of the direction of time? Where, if anywhere, am I assuming what I'm trying to explain?
>
> Can physical change be reversed completely while the history of commitments remains irreversible, consistently with our existing rules?
>
> Does every commitment continuing to have consequences require that two different histories remain physically distinguishable forever? Or can their consequences converge?
>
> Is history-independence compatible with all of this? Does the present carry everything the past can still influence without needing a separate store of history?
>
> Have we already encountered anything in our physics investigations that supports, constrains or contradicts this picture?
>
> Try to break it. In particular, distinguish the direction of time, the ordering of events, the measurement of duration and the occurrence of change. Don't assume these must all have the same origin.
>
> Then begin consolidation with the relationship between history-independence, locality, no-signalling, order independence and what commitment preserves. Determine which principles actually imply others and which remain independent.
>
> Hold new models of space, propagation weights and literature searches for now.
>
> Keep it in plain language. I'm interested in how much these ideas explain together and how much additional structure we still have to supply.

**Decisions recorded:** suppositions R87–R89 and speculation R90 entered in Allen's words with their uncertainties. New models of space, weights and literature searches held.

**Claude**

- **Four things called time (result 360).** Change and duration are found in uncommitted patterns and have no direction. Order is in the relationships. Direction is facts lying on one side.
- **Direction (result 361).** The derived commitment rule has none: forward and reversed experiments agree exactly when nothing is settled beforehand, and differ by 0.39 when a fact precedes. The account is economical, not a derivation. "Accumulate", R26 and the orientation of R82 each assume a direction.
- **Reversal (result 362).** Consistent only if what can be wholly reversed was never a commitment. That is the missing rule again.
- **Converging histories (results 363–364).** Allowed by the rules: after crosswise questions to object and responder, odds 0.25 each either way and identical patterns. "Consequences" must mean descent, not lasting difference, unless a rule is added.
- **Possibility returns (result 365).** The first question is open again, 0.5 and 0.5, and the trace of its answer is gone.
- **History-independence (result 366).** Compatible; no separate store. The count of commitments is not carried by the present.
- **Consolidation (results 369–372).** Five independent statements: R20, R61, R26, R65 for definite patterns, R66. No signalling follows from order independence with R26; locality in its true reading is no signalling; R21, R63 and the update rule follow. Possible further reduction: order independence from order as reachability.

**Asked of Allen:** statuses; whether a certain answer is a commitment; which reading of "consequences"; whether to pursue result 372 next.

---

## 65. The occurrence of a commitment; boundary conditions; the core tested

*(31 December 2026.)*

**Allen:**

> Don't change the rule statuses yet.
>
> GPT repeated your convergence experiment with a third case. Starting from the linked pattern (00 + 11)/√2, the crosswise answers agree 100% of the time without the earlier commitment, and 50% after commitment to either 00 or 11.
>
> So which answer became actual can cease to matter while whether something became actual continues to matter.
>
> This gives a third reading of continuing consequences, between mere descent and permanent distinguishability of the particular outcome.
>
> Can the physical consequences of the occurrence of commitment itself ever disappear completely, even when the consequences distinguishing its particular answers have disappeared?
>
> Investigate that first. Include all responders and distinguish restoring an earlier pattern from making the intervening event never have happened.
>
> Also reconsider result 361. A definite preparation can produce symmetric forward and reverse odds. Check whether your conclusion concerns the existence of prior facts or the particular boundary conditions.
>
> Keep open whether an event that was already certain can become actual. Certainty and actuality have always been distinct in my picture.
>
> Then return to consolidation. Before declaring the five principles independent, test each against the remaining four.

**Decisions recorded:** statuses unchanged. Whether a certain event can become actual kept open.

**Claude**

- **GPT's case verified (result 373).** 1.00, 0.50, 0.50.
- **No reversible change brings the histories together (result 375).** Overlaps 0, 0, 0 before and after any such change, responder included. Only a further commitment can: Allen's "a further event", obtained from the rules.
- **With further commitments (result 376).** By chance yes: odds 0.333, 0.167, 0.167 of arriving at one identical present. With certainty no: the pair can always be restored, but the asker then holds an answer that was certain otherwise and is 0.50, 0.50 now. The settled question moves; it is not reliably removed.
- **R88 (result 377).** Holds in the middle reading as what cannot be undone by design. Not a guarantee case by case.
- **Result 361 (result 378).** GPT right: difference 0.0000 when the end conditions are exchanged with the order; 0.4174 was from keeping the definite pattern at both starts. The direction is in which end can carry a condition.
- **The five tested (results 380–381).** A rival for each that keeps the other four. All independent. R61 without R26 does not give no signalling. R66 is an assumption about what exists.
- **Meeting point (result 383).** Part of Allen's picture of history follows from the five.

**Asked of Allen:** whether R88 is meant without exception; next consolidation step.

---

## 66. Removing distinctions; the core rechecked; the commitment specification

*(31 December 2026.)*

**Allen:**

> GPT has constructed a counterexample to results 376, 377 and 383. The physical distinction between all three starting histories can be removed statistically by a fixed procedure, including every new answer record, without selecting favourable outcomes.
>
> Please reproduce the calculation in the attached note.
>
> Keep distinct:
>
> Making something never have happened.
>
> Removing every present physical distinction between histories.
>
> Restoring a particular predetermined physical state.
>
> I haven't decided that "history accumulates" requires permanent physical distinguishability. Keep that question open. Don't replace it with "settledness by chance" yet.
>
> Recheck the five independence tests against the complete wording of the remaining rules, particularly the rival for R26 against R61 and already-certain alternatives.
>
> Then proceed to the commitment specification. Before seeking another mechanism, establish exactly what a commitment must accomplish, what it may accomplish, and what it cannot accomplish under our existing rules.
>
> Hold the order-from-reachability

*(The message ends there. Read as: hold the order-from-reachability investigation. No note was attached to the message as received.)*

**Decisions recorded:** whether "history accumulates" requires permanent distinguishability kept open; "settledness by chance" not adopted; order from reachability held.

**Claude**

- **The note did not arrive.** A construction was rebuilt from Allen's description (result 385): two different crosswise questions to the pair and a three-way question to the responder give odds 0.0833 for each of twelve triples in all three histories, difference 4 × 10⁻¹⁷. Results 376, 377 and 383 are wrong where they say the occurrence cannot be reliably erased.
- **Three things kept distinct (result 386).** Never happened: no. Removing every present distinction: yes, by further commitments. Restoring a predetermined state of everything: no.
- **The core rechecked (results 389–391).** The R26 rival breaks R61's complete wording; no signalling follows from R61 and R14 without R26. R20's second clause presupposes R61. R61's own content is that separated commitments count as one joint commitment. Four principles about commitment on top of the single-thing rules; R26 independent and unused there.
- **The specification (results 392–396).** Ten musts, nine mays, nine cannots, six things unspecified. The "how" is nearly fixed; the "when" is untouched. A mechanism must add an occasion, a rate and a criterion of completeness.

**Asked of Allen:** whether the rebuilt construction matches GPT's; what follows the specification.

---

## 67. Audit of the commitment specification

*(31 December 2026.)*

**Allen:**

> GPT checked your reconstruction. It works. Its manuscript uses a slightly different construction with eight outcomes and reaches the same conclusion.
>
> Hold only the order-from-reachability investigation. Keep permanent physical distinguishability open.
>
> Audit the commitment specification before proposing another mechanism.
>
> For every must and cannot, distinguish:
>
> What follows from my premise.
>
> What follows from additional rules on trial.
>
> What follows only under the conditions of a particular calculation.
>
> What is actually a requirement we have imposed.
>
> In particular, investigate these questions.
>
> Does leaving the remaining possibilities open necessarily preserve their relative sizes and relationships? Have we quietly strengthened my wording?
>
> What distinguishes an unused opportunity, an actual failure, and an interaction that never offered an opportunity? When does each change the pattern, and when does each constitute a fact?
>
> Does the record-dependent signalling result exclude every such mechanism, or only those with the particular unsuccessful branch we tested?
>
> Is conservation of each total-energy sector derived or independently required?
>
> Have we established that every commitment requires an interaction, or adopted that from the cases examined?
>
> Are the four remaining principles genuinely independent, including the two separate clauses of R66?
>
> Then give me the smallest defensible specification, with conditional requirements kept separate from universal ones.
>
> Don't seek a mechanism yet. Don't strengthen my premises to preserve a result. Keep the original question in view throughout.

**Decisions recorded:** only order-from-reachability held. Permanent physical distinguishability open. No mechanism sought.

**Claude**

- **The premise alone gives five statements (result 397).**
- **"Stays open" (result 398).** Does not preserve sizes or relationships. The specification had strengthened Allen's wording. Sizes come from the joint-commitment rule; relationships from that with R64, R65, R66a; both only for a bare commitment.
- **Three cases (result 399).** No opportunity: reversible change, no fact. Unused opportunity and actual failure are one: "not yet" is an answer, a fact where settled, and the re-weighting is the ordinary rule. What separates the first from the others is not in the pattern.
- **Record dependence (result 400).** Excluded only with the unsuccessful branch tested. With a record that can never be undone already present, exit odds are 0.850, 0.150 whatever the record. If that record can be undone, signalling returns.
- **Energy (result 401).** Imposed. The lowest-pattern result needs only conservation on average.
- **Interaction (result 402).** Adopted, not established.
- **Independence (result 403).** R66b follows from the single-thing rules. Three independent additions: R61\*, R65, R66a; one convention with content.
- **Classification and smallest specification (results 404–406).** Five universal statements; nine conditional; three shown in particular arrangements; three not established.

**Asked of Allen:** whether the smallest specification stands; whether "settled", "complete" and "never undone" are one question to take up next.

---

## 68. The unused opportunity; waiting; settled, complete, irreversible

*(31 December 2026.)*

**Allen:**

> Accept the smaller specification provisionally, with the following qualifications.
>
> Keep settled, complete response and irreversible response separate. Investigate whether any actually imply another under our existing rules. Do not define commitment through irreversibility.
>
> First, investigate the unused opportunity more carefully.
>
> Suppose two alternatives are equally likely, but one is more likely to produce a response. Allow the interaction to proceed reversibly, with nothing committing. Examine the part of the resulting pattern in which no response has occurred.
>
> Has that part already been reweighted, despite nothing becoming actual?
>
> Can the entire interaction still be reversed?
>
> What physically distinguishes the possibility that nothing has happened yet from the fact that nothing has happened yet?
>
> Does the waiting law require repeated commitments to "not yet", or can it exist entirely within patterned possibility? Separate divisibility from any assumptions about constant rates or memory.
>
> Then revisit your alternative record-dependent mechanism. You established that the object's exit odds are unchanged. Have you established no signalling for every possible examination of the complete resulting arrangement? Keep "never recombined" separate from "cannot be recombined".
>
> Finally, qualify the fifth statement of my premise. What remains possible given the commitment stays open. I have not yet stipulated precisely what must be preserved about those possibilities.
>
> Keep order-from-reachability held. Don't propose a new mechanism yet.

**Decisions recorded:** smaller specification accepted provisionally. Settled, complete response, irreversible response kept separate. Commitment not defined through irreversibility. Fifth statement qualified in Allen's words. Order-from-reachability held.

**Claude**

- **Already re-weighted (result 410).** Yes: the no-response part is 0.600 of the whole, alternatives 0.667 to 0.333, with nothing actual and the whole at 0.5, 0.5.
- **Reversible (result 411).** Yes, odds 1.000000. Had "not yet" been a fact: 0.600.
- **Possibility against fact (result 412).** Whether the other part still counts. Tested by anything that brings the parts together.
- **Waiting (results 413–414).** No settled "not yet" is needed: a many-state responder gives 0.1356 against 0.1353 within possibility. Frequent settling stops the response (0.94 at 512). Divisibility holds for any reversible change; the law needs no memory and constant conditions.
- **The record mechanism (result 415).** Not established. Object and carrier examined together give 0.150, 0.194, 0.300. Stands only if that examination is impossible.
- **The three (results 416–418).** None implies another outright. Settled implies no one reversible change undoes it whichever answer. An irreversible complete response cannot be told from settled. The rules give "settled" no sign of its own.
- **Specification amended (results 419–420).**

**Asked of Allen:** whether "settled" having no sign under the rules is acceptable; where "no memory" comes from.

---

## 69. What a fact can do that a possibility cannot

*(31 December 2026.)*

**Allen:**

> Stay with commitment.
>
> I am not yet requiring that commitment have a detectable signature in every individual case.
>
> First, recheck your conclusion that settled has no sign of its own. In your reversible responder example, GPT calculates that recovery of the original pattern is 100% without commitment and 52% with commitment when the answer is unknown. Is that correct? Distinguish having a potential physical signature from knowing when it should occur, and from being able to distinguish it from an unexamined relationship.
>
> Second, GPT points out that no return doesn't establish memorylessness. Your two alternatives with response chances 0.2 and 0.6 leave 60% after one interval and 40% after two, even with no return. A memoryless law would leave 36%. Correct the accounting and identify what actually supplies memorylessness.
>
> Then return to my original definition of commitment as a consequence that can itself have consequences.
>
> We've established that uncommitted possibilities can influence other possibilities and that those influences can cascade. How far can that go?
>
> Is there anything a fact can physically accomplish that a possibility cannot, apart from excluding the alternatives that didn't happen?
>
> Investigate that question from the existing rules. Include relationships, subsequent interactions, the production of records and the ability to occasion further commitments.
>
> Don't assume the answer. Don't introduce a mechanism yet. If the exclusion of alternatives is the only distinction we find, examine what that distinction itself makes possible.
>
> Keep the original objective of CO in view. Given that reality begins with possibility and becomes actual through commitment, how much of the observed structure of the universe can we account for without independently specifying that structure?

**Decisions recorded:** stay with commitment. A detectable signature is not required in every individual case.

**Claude**

- **GPT's 52% verified (result 422).** 1.0000, and 0.6 × 0.6 + 0.4 × 0.4 = 0.5200. Settled has a potential sign. Not known: when. Not distinguishable from an unexamined relationship (also 0.5200) unless everything is included (then 1.0000).
- **Memorylessness corrected (result 423).** 0.60, 0.40, 0.288 against 0.60, 0.36, 0.216. The re-weighting is the memory. Needed besides no return: that not having responded tells nothing about the pattern.
- **How far (result 424).** Without limit in the rules: relationships, later interactions, records of records, occasioning commitments.
- **What only a fact does (result 425).** Excludes the alternatives that did not happen. Nothing else.
- **A sharpening (result 426).** A possibility cannot have an actual consequence and remain a possibility.
- **What exclusion makes possible (result 427).** Separate things; particularity (0.167 everywhere without it); conditions; direction; history; possibility returning; a bounded present; definite amounts.
- **Division of labour (result 428)**, as a conjecture: forms from possibility, particular structure from commitment.
- **Strongest objection (result 430).** The rules are indifferent to commitment except in recovery tests, unless parts ever act jointly.

**Asked of Allen:** whether exclusion as the only distinction matches his picture; whether gravity answers to the whole pattern or part by part.


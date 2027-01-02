# 101 · The direction of a circulation, and the absent reference

> **Later corrections.** Exchange 112, GPT: the absent reference does not by itself give the angle. Marked in place under "Turning, and the absent reference". Not yet investigated.

Continues [note 100](100-circulation-and-balance.md). Result 796. Exchange 111.
Check: [four_ring_direction.py](../checks/four_ring_direction.py), [output](../checks/four_ring_direction_output.txt).
Rules used: R7, R19, R22, R105, G34, G36. No rule is changed.

## The question

GPT proposed the ring of four under one fixed law,

da/dt = k(d − b), db/dt = k(a − c), dc/dt = k(b − d), dd/dt = k(c − a),

with the patterns x = (+1,+1,+1,+1)/2 and y = (+1,−1,+1,−1)/2. The same law permits both directions, so detecting a difference is not detecting the handedness of the law. Allen asked six questions about it, and asked that three things be kept apart: the physical significance of the direction, the existence of a mathematical current, and the claim that something literally passes. He then asked whether the inaccessibility of a turning pattern's components could follow from the absence of an independent reference and not from a prohibition.

## Verification

Both patterns are stationary. Each member's odds are 1/4 in both. The link terms are +0.5 on every link for x and −0.5 for y. The two patterns have overlap 0 (check, part 1).

## Result 796

**796. The direction of a circulation is the relative sign of neighbours, and is physical. That something passes adds nothing to it. A turning pattern's components are inaccessible for want of a reference, not by prohibition.** *(Deduction and calculation; the second half is standard physics reached by another route)*

**Picture.** Four people in a ring, each holding hands with two neighbours. In one arrangement every pair of hands is held the same way up. In the other they alternate. Anyone can tell the two apart by looking at a pair of hands. Whether something is "flowing round" is a further thing to say, and looking at hands never requires it.

### The six questions

| Question | Answer |
|---|---|
| 1. Can an examination tell the directions apart with certainty and leave each intact? | Yes. Even split on (a,b) and on (c,d): x goes wholly to outputs 1 and 3, y wholly to 2 and 4. A coarse question answers with odds 1.0. Reverse the splits and each is restored (part 2) |
| 2. Can a responder become related to the direction and not to the member? | Yes. Given either answer of the responder, each member's odds are still 1/4 (part 3) |
| 3. With existing interactions, and no coupling to current put in by hand? | Yes. Only the even split, a coarse responder and reversal are used. And there is no *further* coupling to add: a coupling to the link terms is a coupling to the products of neighbours, which is a response to their relative sign |
| 4. Can the direction influence another arrangement while the pattern stays stationary? | Yes, and throughout, not only at the end. Under a steady coupling to the neighbour products the ring stays exactly x or exactly y while a responder is turned one way for x and the other way for y (part 4) |
| 5. Is everything obtainable from the circulation obtainable from the neighbours' relative signs? | Yes. The link term is k times the product of neighbours, and nothing else |
| 6. Is "the relationship constitutes the circulation" physically different from "merely permits it"? | Not under the existing rules. See below |

**A side result of question 2.** A pattern on the even members only is x + y. Once a responder is related to the direction, its member odds go from (1/2, 0, 1/2, 0) to 1/4 each. "Even or odd members" and "which direction" cannot both be kept sharp. This is with signs alone. *Recalled, not checked:* it has the form of the standard exchange between place and motion.

### Three things kept apart

- **The physical significance of the direction.** Established. The two patterns are as distinct as patterns can be, can be told apart with certainty, and can drive another arrangement differently.
- **The existence of a mathematical current.** Established, and unique given the members and the law. Its value is (relative sign of neighbours) × (the law's handedness). Reverse k and the same two patterns exchange directions. Set k = 0 and the same two patterns, still distinct, have no current (part 1).
- **That something literally passes.** Not established. Every consequence found belongs to the relative sign, with k as a fixed property of the law. Removing a link also tells x from y (rates +0.5 and −0.5 at a, part 6), and that too is the relative sign showing through the law.

So on question 6: the relationship between neighbours does not by itself constitute a circulation, since with k = 0 it is there and nothing could pass. Together with the law it fixes the link terms completely. Whether to say it then "constitutes" or "permits" makes no difference to anything obtainable.

**Correction to result 795** (marked in place). Its title said a balanced circulation "is not an activity". That went further than shown. The rules do not make it an activity and do not exclude it. Allen: "Our distinction between patterned possibility and actuality should not silently make all physical activity a commitment." Continuous change of a pattern is already physical activity with no commitment. Whether stationary circulation is too is kept open, and the ring of four strengthens the case for asking: its two directions are physically different states of affairs in which no odds change.

### Turning, and the absent reference

Allen's four statements, for a contribution with two components:

| Statement | Standing |
|---|---|
| No question can examine the internal components | False as it stands. I wrote this in notes 98 and 100; corrected in place |
| No question confined to the thing itself can examine them | True |
| Their relationship to another pattern can be examined | True. Bring the two together, and again after a quarter turn of one: the odds give the other's two components *relative to the first* (0.8824 and 0.8221 for a relative angle of 0.7; part 7) |
| Their absolute orientation has no physical significance | True. Turn every contribution alike and every odd is unchanged, while the components along an outside axis take any values (part 7) |

These are not equivalent. The fourth gives the second and the third. The first does not follow and is not true.

**Does inaccessibility follow from the absence of a reference?** Yes, and no prohibition is needed. By R22 an alternative is a respect the surroundings would respond to differently. Two alternatives in passage are alternatives because something responds to one and not the other: that something is a reference for the pair. Take the reference away, so that nothing anywhere responds to one direction in the pair as against another, and the same two components in the same passage are no longer alternatives. What remains examinable is their orientation relative to another pattern of the same kind. That is the angle.

So the difference between "two alternatives in passage" and "one alternative turning" is not in the law. It is whether anything stands outside the pair to refer it to.

*(Challenged. Exchange 112, GPT, through Allen; accepted as a limitation and not yet investigated. "That is the angle", above, claims too much. The absence of an absolute reference explains why only relative orientation is physically significant. It does not explain why relative orientation changes: two patterns could keep a fixed relative orientation for ever. And sameness under turning everything together does not guarantee that relative orientation can be examined: that needs suitable interactions. Three questions are to be kept distinct: why there is no absolute reference; why relative orientation can have physical consequences; why relative orientation changes.)*

**What this assumes.** Stated as a symmetry: *no law and no responder distinguishes one orientation of the pair from another, for every contribution of everything, and the pair is the same pair for all of them* (or relative orientation between different things would mean nothing). This is G34 in a fifth wording. It is weaker in flavour than a prohibition, and fits "relational to the bones" (G33): every reference is another pattern, itself turning. It is not derived. Standard physics has it as the insignificance of overall phase.

## Attempts to break

- **The direction is not new physics.** It is relative sign, already physical under opposites (R7). Nothing about passage was needed to obtain any answer above.
- **A responder to neighbour products** is a responder to a relationship between two members. That such responders exist is assumed, as in earlier results where a third responds to the agreement of two.
- **"For want of a reference" moves the question.** Why is there no reference for the pair, when there is one for a pair of places? Nothing here answers that.
- **The sense of turning.** Whether turning one way round as against the other has absolute significance is not examined.

## Standing

From the ontology itself: nothing new. As consolidation: direction of circulation is reduced to relative sign and law; and the one assumption behind the angle is restated as the absence of an independent reference for a pair in passage. Both homes for the drain and pump (G36) stay available, as Allen asked: simultaneous balance, and continuous internal turning.

## Open

- Why a pair in passage should have no reference outside it.
- Whether passage is physical activity without being a commitment.

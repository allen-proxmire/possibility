# 04 · The faint record, erasure, and what a commitment settles

Supports RESULTS 12–16. Rules used: results 7 and 9, R17, R18, R20.

## The picture

Two routes to a spot. On the way, each route nudges a marker. A strong record leaves the marker in clearly different conditions for A and B. A faint record leaves it in nearly the same condition.

Observed: as the record gets stronger, cancellation at the spot fades smoothly.

The worry: Allen's commitment is all-or-nothing ("it will still have happened"). Does smooth fading need a partial commitment?

## The account (result 12)

Take "the same outcome" to mean the same in everything, marker included (R17). Routes add only into the same complete outcome.

Let the marker's condition after route A be m_A, and after route B be

    m_B = c·m_A + s·m_other,    |c|² + |s|² = 1

where c says how alike the two conditions are (1 = identical, 0 = fully distinct). This applies the same adding to the marker's own alternatives.

With route contributions a and b, the complete outcomes at the spot are

- spot + marker like A: a + c·b
- spot + marker other: s·b

and the odds at the spot are

    |a + c·b|² + |s·b|² = |a|² + |b|² + 2·Re(a* c b)

So:

- **Fading.** The cancelling term is multiplied by c. For equal routes the fringe strength is |c|.
- **Trade-off.** The best possible guess of the route from the marker succeeds with chance (1 + D)/2, where D = √(1 − |c|²). So (fringe strength)² + D² = 1 in the ideal case, and at most 1 otherwise.
- **Nothing partly commits.** The smooth quantity is c, the likeness of two conditions.

What was put in: R17, chosen to get the fading. What then follows without adjustment: the trade-off, and erasure below.

**Experiment.** Dürr, Nonn and Rempe (1998) stored partial route information in an atom's internal state, measured fringe strength and D separately, and found agreement with the trade-off.

## Erasure (results 13, 16)

Take a perfect record, c = 0. Unsorted, the odds at the spot are |a|² + |b|²: no cancellation.

Now read the marker.

- **A route-telling reading** (is it m_A or m_B?). Sort arrivals by the answer. Pile "A" has odds |a|², pile "B" has |b|². No cancellation in either.
- **A blurred reading** (is it m_A + m_B or m_A − m_B?). Pile "plus" has odds |a + b|²/2, pile "minus" has |a − b|²/2. Full cancellation in each, with the two patterns shifted so that together they show none.

**Experiment.** Walborn et al. (2002) marked the routes through a real double slit, lost the pattern, then erased the mark and recovered it in the sorted counts.

### What this shows about commitment

Suppose the marker had **committed to a route-telling condition** before the blurred reading. Then the pattern would already be either (a, m_A) or (b, m_B), and the blurred piles would each have odds (|a|² + |b|²)/2. No cancellation. That is not what is seen.

- So a record of the route is not a commitment to the route (result 13). This retired Claude's trial idea X6.
- Claude first went further and said nothing became actual at the marker. That was too strong (X9).

### Allen's question (exchange 6)

> Can something definitely happen at the marker without settling which route was taken? Does a commitment necessarily settle everything about the pattern, or only the particular alternative that became actual?

The blurred reading is itself a definite event at the marker. A detector fires "plus" or "minus." If anything is a commitment, that is. And it leaves the route unsettled: cancellation between A and B is complete in each pile.

So, within this account:

- **Yes**, something can definitely happen at the marker without settling the route.
- A commitment settles **the alternative that became actual**. What remains is the part of the old pattern consistent with that alternative, relationships intact (R20).
- "A commitment settles everything" is ruled out (X8).

Consequences.

- Sharp commitment and smooth fading are compatible. A marker could commit among alternatives that only partly tell the route. Part of the cancellation would be lost for good and the rest kept, and the unsorted odds at the spot would be exactly as before.
- Commitments could in principle be frequent without destroying cancellation, provided what they settle does not tell the routes apart. *(A possibility, not a claim. It may bear on Allen's persistence lead.)*

## What the experiment cannot tell us (result 14)

Summed over all marker readings, the odds at the spot are the same whether the marker committed or not, and whichever alternatives it committed among. Only a later recombination of the marker's alternatives distinguishes the cases.

## What is still missing

- **Which alternatives?** A commitment picks one out of a set. The same marker can be read in a route-telling way or a blurred way. What decides the set, when no experimenter is choosing? (OPEN_QUESTIONS Q12.)
- **When?** (OPEN_QUESTIONS Q1.) If there is a physical trigger such as size, interference of molecules of about 2,000 atoms (Fein et al. 2019) puts it above that.
- **Circularity.** R18 defines commitment as what no recombining can undo. That is testable but does not say when it happens (Q7).

---

## Full record: results 12–16

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**12. A faint record: fading, trade-off and erasure.** *(Calculation + Experiment)*
- Says: let each route leave a marker in a condition, and let the two conditions be partly alike. Then
  - cancellation fades in step with how alike the conditions are;
  - (fringe strength)² + (how well the marker tells the route)² cannot exceed 1;
  - reading the marker in a way that blurs the two routes, and sorting arrivals by the reading, gives piles that each show cancellation.
- Rests on: results 7 and 9, R17.
- Experiment: trade-off measured in an atom interferometer in 1998 (Dürr, Nonn, Rempe). Marking and erasing shown with a real double slit in 2002 (Walborn et al.).
- Limits: R17 was chosen to reproduce the fading. The trade-off and erasure then follow with nothing adjusted.
- Rules out: separate patterns for separate things. Rules out the need for "partial commitment."

**13. A record of the route is not a commitment to the route.** *(Deduction from 12 and the erasure experiments)*
- Says: if the marker had committed to a route-telling condition, the sorted piles would show no cancellation. They do. So a record that can still be erased is not a commitment to what it records.
- Rests on: result 12, R18.
- Rules out: X6.
- Limits: narrowed in exchange 6 (X9). It does **not** show that nothing became actual at the marker. See result 16.
- Bears on Allen's own question: "Where did I establish that nothing became actual along the way?" The erasure experiments show that nothing telling the route did, at the marker.

**14. This experiment cannot locate commitment.** *(Deduction)*
- Says: the odds at the spot, taken over all marker readings, are the same whether or not the marker committed, and whichever alternatives it committed among. Only recombining the marker's alternatives can tell.
- Rests on: results 7, 9, 12.
- Consequence: the faint record does not break R9, and it does not say when a commitment happens.

**15. A lower bound, if commitment has a size trigger.** *(Experiment)*
- Says: molecules of up to about 2,000 atoms (over 25,000 atomic mass units) still show cancellation (Fein et al. 2019). Any size trigger lies above that.
- Rests on: option 1 of OPEN_QUESTIONS Q1, which has not been chosen.

**16. Something can definitely happen at the marker without settling the route.** *(Calculation + Experiment)*
- Says: read the marker in a way that blurs the two routes. The reading is a definite event. Cancellation is complete in each sorted pile. Read it in a way that tells the route, and cancellation is gone. So a commitment settles the alternative that became actual, and not everything about the pattern.
- Rests on: results 7, 9, 12; that a detector reading is a commitment if anything is.
- Experiment: the erasure experiments (Walborn et al. 2002).
- Rules out: X8, "a commitment settles everything about the pattern."
- Consequence: sharp commitment and smooth fading are compatible. A marker could even commit among alternatives that only partly tell the route; part of the cancellation would then be lost for good and the rest kept.
- Limits: says nothing about what fixes the set of alternatives (OPEN_QUESTIONS Q12).
- Origin: Allen's question in exchange 6.

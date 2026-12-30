# 01 · What a pattern must carry

Supports RESULTS 1–5 and 11. Rules used: R4–R8, R12.

## The picture

One source, two routes, one spot. With either route open there are arrivals at the spot. With both open there can be almost none. Something about the two routes undoes each other.

## Odds alone fail (results 1, 2)

Write P_A, P_B for the odds with one route open and P_AB with both.

- "Only an amount": P_AB = P_A + P_B. Never less than either.
- Observed: P_AB can be near zero where P_A and P_B are not.

This uses R6: opening B does not change A's contribution. Without R6 the observation could be blamed on the slits disturbing each other, but then the routes are related, which is the point.

Since odds are never negative, the thing that cancels is not odds. Give each route a contribution, combine contributions, and turn the total into odds afterwards. *("Combine" is shown to be addition in note 02.)*

## A sign fails (result 3)

R8 says a delay can be applied in parts and does not change a lone route's odds. Let the full delay reverse a contribution: x → −x. Let h be the half delay, so h applied twice is the reversal.

Suppose contributions are plus-or-minus numbers.

- **With the size condition.** h keeps size, so h(x) is x or −x for each x. If h(x) = x then h(h(x)) = x, not −x. If h(x) = −x then h(−x) must equal −x for h(h(x)) = −x, but then h(h(−x)) = −x, not x. Contradiction either way.
- **Without it.** A smooth, reversible step on a line either keeps the line's order or reverses it. Done twice, it keeps the order. Reversal does not. Contradiction.
- **A random flip.** If the half delay flips the sign with some chance, two half delays flip it with a chance that is never 1 unless each flip is certain, which is the first case again.

No linearity is used anywhere here.

## One angle suffices (result 4)

Let a contribution be a size and a direction in a plane. A delay turns the direction. A quarter turn twice is a half turn, which is reversal. Any fraction of the delay is a fraction of the turn. So R8 is satisfied.

**Sufficient, not necessary.** A direction in three or more dimensions also has half-reversals. So do the three-part directions of quaternions. Nothing so far selects one angle. This was overclaimed in exchange 2 and corrected in exchange 3.

## Same odds, different pattern (result 5)

Two routes of size 1. Alone, each gives odds 1 whatever its angle. Together they give 2 + 2 cos(angle between them): anywhere from 0 to 4. So two patterns can agree on every single-route odds and still be different patterns. The difference is a relationship between the possibilities, not a property of either.

## When more than an angle distinguishes routes (result 11, counterexample)

Let a contribution also carry a polarization, written as a pair (horizontal part, vertical part).

- A = (1, 0), B = (0, 1), C = (i, 0), where i is a quarter turn.
- A with B: |1|² + |1|² = 2.
- B with C: |i|² + |1|² = 2.
- A with C: |1 + i|² = 2.

With one angle only, AB = 2 and BC = 2 would force AC to be 0 or 4. Here it is 2. So that rule holds only when a single angle is all that tells the routes apart.

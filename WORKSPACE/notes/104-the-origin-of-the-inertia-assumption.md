# 104 · The origin of the inertia assumption

> **Later corrections.** Exchange 117, [result 801](105-a-common-turning-law-through-fourth-order.md): "falling alike comes with it" widened the premise silently and is corrected; the lead on universality beyond second order has been pursued, and "exactly two rates" is no longer needed. Marked in place below.

Result 800. Exchange 116 (2 January 2027).
Check: [inertia_origin.py](../checks/inertia_origin.py), [output](../checks/inertia_origin_output.txt).
Rules used: R30, R31, R32, R33, R36, R58, R75, R80. No rule is changed. Allen's hold stands: no change to the physical rules yet.

## The question

The inertia papers need: *inertia is rest energy, for every branch, positive or negative.* Allen asked where that could come from within CO, and to keep two questions apart:

1. Why inertia should be **proportional** to rest energy, in one proportion for everything.
2. Why the proportion should have the **value** fixed by the universal limiting speed.

Not to be assumed: the relativistic energy law, the Dirac algebra, exact pairing.

## The earlier arguments, brought in

At Allen's request ("Bring in the specific earlier arguments on which the two papers rely, clearly identifying their provenance and assumptions") three documents were read in his earlier CO repository (the 2027 edition, commit e31b4c2): `WORKSPACE/every_state_falls`, `WORKSPACE/why_the_least`, `WORKSPACE/opposites_traced`, and the five register lines they cite. Nothing else there was opened. They are summarised, not copied.

| Earlier argument | What it assumes | What it concludes | Its own statement of standing |
|---|---|---|---|
| *Every state falls* | Two rest sectors at m and −m, put in. Whatever has mass falls as everything falls, whatever its inner state: "taken here as a posit". Nothing outruns light. Matter light on the web's scale | Equal numbers of states in the two sectors | Falling alike was, in that formalisation, a result obtained from a chosen Dirac-type step. So it was not available as a rule, and was posited |
| *Why the least* | The same, in every direction | The three ways of passing square to one and anticommute; states in fours; Dirac's long-wave law | "Dirac's law is the rule said again, and not a further gain" |
| *Opposites traced* | Inertia goes with rest energy in one unknown proportion κ for all | Both senses of turning must occur. With two rates: exact opposites, and κ is the square of that matter's own top speed. With three or more: κ = top speed squared must be borrowed | Its table marks "inertia goes by the turning too, in one proportion" as **not** from the picture ("how hard a thing is pulled, and not how readily it moves"; measured), and "one top speed for every kind" as **not** from the picture |

So the earlier record already separated Allen's two questions, and answered: the proportionality was not supplied; the value comes out for two rates and is borrowed otherwise.

## What our existing rules say

- Mass is the rate of turning at rest (R33, borrowed).
- The turning along a route is that constant times √(t² − x²/c²) (R30, borrowed; chosen from moving clocks and from matter turning at rest). Each component of a pattern obeys it with its own constant along the same route (R32). It holds for composites (R75).
- Turning is slower nearer a mass (R36), **fitted** so that the route of stationary turning reproduces ordinary falling.

From R30 and R33, inertia equal to rest energy follows at once, with the right value. But R30 *is* the relativistic energy law in another form. Allen has ruled it out as a premise here. And R36 was fitted to falling, so falling gives it no independent support. Our rules as they stand supply the condition only by borrowing it.

## Result 800

**800. Proportionality follows from the budget in its weakest form. The value comes out for matter of two rates. Neither follows from the ontology itself.** *(Deduction and calculation; standard physics reached by another route)*

**Picture.** A runner's watch. Suppose every moving thing's own turning is slowed by motion, and by the same factor for everything at the same speed, whatever that factor is. Then a thing that turns twice as fast at rest loses twice as much turning for the same speed. The turning lost is what motion costs, so it is twice as hard to set moving.

### Question 1: proportionality

**Premise (weak budget).** For a travelling pattern, its own turning along its route is its turning at rest, m, times a factor f(v) that depends only on its speed and is the same for every pattern. Nothing is said about the form of f except that it is smooth and even.

**Wave fact used.** A packet of a wave with energy E(k) travels at v = dE/dk, and the turning it accumulates along its own route is E − kv per unit time. Standard; from adding and stationary turning (R19, R30's reading).

**Deduction.** E − kv = m f(v). Differentiating along k gives k = −m f′(v). Near rest, v = −k/(m f″(0)), so

E = m − k²/(2m f″(0)) : inertia = −f″(0) × m.

One proportion for everything, κ = −1/f″(0), for either sign of m (check, part 1: four different f, both signs, the product of rest energy and curvature is the same number).

**What this does.** It separates the two questions exactly. Universality of the slowing gives the proportionality. The *second derivative at rest* of the slowing function is the value. And it answers the earlier record's objection: if the turning is what motion slows, then the turning is also what measures how readily a thing moves.

*(Corrected. Exchange 117, GPT, [result 801](105-a-common-turning-law-through-fourth-order.md). The premise above is about speed. The paragraph below uses it for "any route", which includes a dent, and that is a second premise: that the slowing near a mass is common to every pattern. Without it, branches can fall differently and have the same free spectrum. Falling alike and inertia in proportion are therefore two premises of the same kind, not one.)*

**Falling alike comes with it.** If the turning along any route is m times a factor the same for every pattern, m drops out of which route is stationary. So everything falls alike. Falling alike and inertia in proportion are one premise, not two, and the papers' argument from free fall is this premise seen in a dent.

**Standing of the premise.** It is Allen's lead that travel and becoming share a budget (START_HERE), with the form of the sharing left open, together with R33. It is R30 with its square root removed. It is not derived from possibility and commitment. Observationally it is the statement that all moving clocks slow alike.

**Negative branches.** Our rules speak only of positive turning rates. The theorem needs the premise for patterns turning the other way. The weak budget extends naturally if the slowing is blind to the sense of turning: the deduction above then gives the signed law with no further input, and no appeal to holes or filled states. Whether the sense of turning has any absolute significance was left unexamined in note 101. *Maybe* this is where it matters. It remains an assumption.

### Question 2: the value

| Case | Is κ = (limiting speed)² supplied? |
|---|---|
| Matter with just two rates of turning | **Yes, it comes out.** Two rates with one proportion must be exact opposites in equal numbers, and κ is the square of that matter's own long-wave top speed (check, part 3; the rank argument of note 102). No speed bound is assumed |
| Then, for that matter | The full slowing function comes out too: E² = m² + κk², so f(v) = √(1 − v²/κ) (check, part 2). The square-root budget of R30 is a consequence here, not an input |
| Three or more rates | **No.** Lopsided sets meet the weak budget to second order (3, 1.5, −1). κ = (limiting speed)² must be supplied; the pairing theorem then applies |
| That the limiting speed is the same for every kind, and is light's | **No.** Not supplied. R80 (no experiment distinguishes states of motion, on trial) would bear on it |

*(Pursued. Exchange 117, [result 801](105-a-common-turning-law-through-fourth-order.md): universality through fourth order already forces pairing, the speed relation and the square-root budget for any number of rates. The rows above for "just two rates" and "three or more" are superseded by that.)*

A stronger premise is available and was not pursued: a slowing function universal at *all* speeds, of unknown form. For the three lopsided rates the branches share the curvature at rest and differ beyond it (check, part 2), so that premise would exclude them without any speed bound. Recorded as a lead.

### Independence from the paired structure

- The weak budget is stated for one pattern at a time. It does not mention partners, opposite energies or the Dirac algebra. **Independent.**
- The value, in the two-rate case, is obtained *through* the theorem that two rates are opposite. So it is not independent of pairing; it is a consequence alongside it. What is assumed there is that one kind of matter has exactly two rates, which is a structural assumption and is not pairing.
- One rate alone cannot have inertia from passing at all: with a single rest energy there is nothing to pass to at first order. Two is the least. (Noted beside "two to do"; the number is not made to work.)

## Attempts to break

- **Is the weak budget the relativistic law in disguise?** No: f = 1 − v²/2 and f = cos v satisfy it and have no limiting speed. But it is the part of that law that does the work at low speed, and it is borrowed in the same sense R30 is.
- **E − kv as "own turning"** takes a packet and a route for granted, and so space and time.
- **The wave must be first-order in passing** (energy linear in k at leading order) for the two-rate result. That is the papers' standing assumption and is not derived here.
- **Circularity with gravity.** R36 was fitted to falling. Nothing here uses it.
- **Universality over inner states** (every branch slowed alike) is the same strength of assumption as "falls alike whatever its inner state". It is not weaker.

## Standing

*From the ontology itself:* neither the proportionality nor the value.
*As consolidation:* three things the papers took separately, inertia in proportion, falling alike, and the extension to negative branches, reduce to one premise: turning along a route is rest turning times a universal factor, blind to the sense of turning. For two-rate matter the value of the proportion and the square-root form of the budget then come out. That would make R30 a consequence of its own low-speed universality plus first-order passing, for such matter. Standard physics by another route, as far as I recall without looking it up.
*Kept separate:* mathematical validity (the deductions above are elementary and checked); physical motivation (the premise is an observation about clocks and a lead of Allen's, not a derivation); originality (not assessed); relevance to CO (a possible reduction of supplied structure, conditional on Allen adopting the premise).

## Open, for Allen

- Whether to put the weak budget on trial as a rule. No rule has been changed.
- Whether one kind of matter having exactly two rates is something CO should explain or may take.
- Why the limiting speed should be one speed for every kind.

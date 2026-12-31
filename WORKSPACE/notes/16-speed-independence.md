# 16 · Speed independence of the pull

Supports RESULTS 68–73. Rules used: R30, R32, R36, R37 (general form), R40, R41, R42.

Allen (exchange 19):

> consider two radial free fallers with different initial speeds.
>
> Suppose the mass's influence on natural passage is independent of how fast a pattern was already travelling. Require the radial acceleration, using circumference radius and each faller's own clock, to be the same at the same radius for both fallers.
>
> Does that make the assumption of plain falling space unnecessary? Can you derive anything from speed independence alone, before requiring the inverse-square law?
>
> Try to break it.

## The picture

Two things fall straight toward a mass. One was at rest far away. The other was already moving fast. They pass the same ring around the mass. Does the mass pull them equally?

"Equally" needs a way of reckoning. Allen specifies one: how far out is read from the ring's circumference, and each faller times its own acceleration with its own clock.

## 1. Setting it up without assuming any amounts

Let the turning of a thing held still at radius r be slowed by some factor, and let radial distance there be stretched by some factor. Write A(r) for the square of the slowing factor and B(r) for the square of the stretching factor. Nothing is assumed about either, except that each depends only on r and both go to 1 far away. Units with c = 1.

The budget rule in this general form: turning² = A·(time)² − B·(radial distance by circumference radius)² − (the part around the rings).

For a thing falling straight in along the route of stationary turning, one quantity E stays fixed. E = 1 for a thing at rest far away. E is larger for a thing that was already moving.

Its radial speed by its own clock satisfies

    (dr/dτ)² = (E² − A) ÷ (A·B)

and so its radial acceleration by its own clock is

    d²r/dτ² = ½ · E² · d/dr[ 1 ÷ (A·B) ]  −  ½ · d/dr[ 1 ÷ B ]

Two parts. The second is the same for every faller. The first is multiplied by E², so it is larger for faster fallers.

## 2. What speed independence forces (result 69)

The pull is the same for all fallers exactly when the first part vanishes at every radius:

    d/dr[ 1 ÷ (A·B) ] = 0     ⇔     A·B = 1

So **speed independence holds if and only if the stretching factor is the exact reciprocal of the slowing factor.** Space gains exactly what turning loses. Not approximately, and not only where gravity is weak.

Check at r = 10 (units GM = c = 1; Newton's value there is −0.010000):

| space gains | from rest far away | arriving at 0.6 c | arriving at 0.9 c |
|---|---|---|---|
| half | −0.012578 | −0.016508 | −0.042368 |
| **equal** | **−0.010000** | **−0.010000** | **−0.010000** |
| twice | −0.006000 | −0.000375 | +0.036632 |

Each entry was computed from the formula and again by following the faller and measuring the change in its speed. The two agree to six places.

With "twice," a fast enough faller is pushed outward. With "half," it is pulled several times harder. Only "equal" treats all speeds alike.

This is the "independently motivated assumption" asked for in exchange 17. It was not available then.

## 3. Plain falling space follows (result 70)

With A·B = 1, take the family of fallers that were at rest far away (R40) and build the space they share at a common reading of their clocks. Compare the distance between two rings with what their circumferences imply.

The slice has radial factor √(−A·(dt/dr)² + 1/A) with dt/dr = √(E² − A) ÷ (A·E). Substituting, everything involving A cancels and the factor is 1 ÷ E. For E = 1 it is 1.

So the falling space is plain **for any form of the slowing.** Checked for four forms:

| form of slowing | ring ratio near the mass | far away |
|---|---|---|
| √(1 − 2u) | 1.000000 | 1.000000 |
| 1 − u | 1.000000 | 1.000000 |
| exp(−u) | 1.000000 | 1.000000 |
| an arbitrary one | 1.000000 | 1.000000 |

**The assumption of plain falling space is unnecessary.** It is a consequence of speed independence.

So is the rod half of "one cause." With A·B = 1, a rod held still along the radius is shorter than a faller's rod by √A, the same factor by which a held-still clock is slow. Result 58 had already derived the clock half. Both halves are now derived, and R38(b) is no longer a postulate.

## 4. What it does not give (result 71)

The strength of the pull. With A·B = 1 the pull is ½·dA/dr, one function of radius for all fallers, but A itself is free:

| form of slowing | pull at r = 10, any speed |
|---|---|
| √(1 − 2u) | −0.010000 |
| 1 − u | −0.009000 |
| exp(−u) | −0.008187 |
| an arbitrary one | −0.009750 |

To fix the amount one more assumption is needed: R41, the inverse-square law exact in a faller's own terms. With R42 in place it reads simply: that one function is GM ÷ r². Then A = 1 − 2u, the form that gives Mercury's 42.98.

The two assumptions stay separate, as Allen asked. R42 gives the *relation* between space and time. R41 gives the *amount*.

## 5. What gives the supposition its content (result 68)

On first sight "the pull is the same at all speeds" might seem either obviously true or impossible to fail. It is neither.

For any A and B at all, define a new radial label ρ by dρ = √(A·B)·dr. In terms of ρ and the faller's own clock, the pull is ½·dA/dρ for every faller: speed-independent. So a label with that property always exists.

What the supposition asserts is that **this label is the circumference radius.** The rings give a measure of "how far out" that uses no radial rod and no clock. Allen's supposition ties the natural passage of things to that measure.

## 6. Trying to break it (result 72)

### The rocket

"One cause" broke as a derivation on a uniform pull with no mass: all its premises held there and its conclusion was false (note 14).

Try the same here. In the rocket:

- reckoning height with a held thing's own rods, the pull depends on speed: −0.083 on a thing at rest, −0.439 on one passing at 0.9 c;
- reckoning with the label ρ of section 5, it does not: −0.100 at any speed.

Which reckoning is "right"? Around a mass the rings decide. In the rocket there are no rings: circles at different heights all have the same circumference. Nothing picks the label. So the supposition cannot be stated there.

The rocket is therefore **outside the scope** of R42. It does not refute it. It does not support it either.

That is the difference from "one cause." There the premises could be stated in the rocket and gave a false result. Here the premise has no meaning in the rocket.

### Whose clock, which radius

Change either of the two things Allen specified and the supposition is false even in the correct case:

| reckoning | from rest far away | arriving at 0.9 c |
|---|---|---|
| own clock, circumference radius | −0.010000 | −0.010000 |
| far-off clock, circumference radius | −0.003200 | +0.012352 |

By a far-off clock a fast faller near a mass appears to be pushed back. The supposition holds only in the faller's own terms.

### Inside matter

In established physics, where matter is present the product A·B changes with depth. By section 1, the pull then depends on speed. For uniform density and weak gravity a faster faller is pulled harder by a fraction of about 3 × (E² − 1):

| speed far away | extra pull |
|---|---|
| 0.001 c | 3 parts in a million |
| 0.1 c | 3% |
| 0.6 c | 170% |

So R42 is **not** a general property of how mass acts on passing things. It holds in empty space around a mass.

### A spinning mass

Not round. The setup of section 1 does not apply.

### Is the evidence independent?

Light is the fastest faller. The bending of light is, in effect, a comparison of the pull on something fast with the pull on something slow. So the observation that supports R42 is the bending of light, the same observation R37 was fitted to. R42 changes the bending from fitted to predicted. It does not bring new evidence.

### Is it new?

No. That the two factors are exact reciprocals under a condition of this kind is known. The usual statement concerns the fastest faller of all: the circumference radius advances uniformly along radial light rays exactly when the factors are reciprocal (Jacobson 2007), and in established physics that happens exactly where the surroundings are empty, or filled with something of a special kind.

### Verdict

Not broken within its scope. Its scope is a round, non-spinning mass in empty space.

## 7. Where the gravity rules now stand (result 73)

| | before exchange 19 | with R42 and R41 |
|---|---|---|
| time quality | fitted to falling (R36) | amount from R41 |
| space quality | fitted to light bending (R37) | derived from R42 |
| their equality | fitted | derived from R42, exactly |
| plain falling space | assumed (R38b, R40) | derived from R42 |
| "one cause," rods | postulated | derived from R42 |
| exact form of slowing | assumed (R38c) | R41 |
| bending of light | used to fit | predicted |
| travel-time delay | follows | follows |
| Mercury's orbit | follows from the postulate | follows |

Two assumptions in place of four, both stated in terms of natural passage:

- **R42:** the pull does not depend on the passer's speed (own clock, circumference radius).
- **R41:** the pull is the inverse square, exactly (own clock, circumference radius).

Costs, stated plainly:

- Both are assumptions. Neither is derived from possibility and commitment.
- R42 holds only in empty space around a round mass.
- Both were proposed knowing the answers.
- In established physics both are consequences of the field equations in empty space.

Allen directed that the equality of slowing and stretching stay marked as fitted to observation. That marking has been left in place, with a note that R42 derives it.

# The two halves (desk; entered in C6's grade)

**Asked.** Matter's inner states stand in two groups at rest, at energies m and −m. So far the two groups were put in (`../every_state_falls/`, `../why_the_least/`). GPT's 122: what fixes the partner's energy?

**Answer.** Falling alike does, asked of the lower states too, with nothing outrunning light. Leave the rest energies free, any number of them, of any size and sign, none nought. Then every pattern that has mass and falls as everything falls has to have a partner turning the other way round at just the same rate: for each m there is a −m, and passing always swaps the two. The two halves need not be put in.

## The argument

Put in, for long waves and light matter (as in `../every_state_falls/`): the energy is M + k·A + (terms of order k², of bounded strength). M holds the rest energies m_i. Each group is at rest when at rest: A has no part within a group.

Take one direction, A along it, d_i states in group i, and T_ij = tr A_ij A_ji, which is never less than nought and the same both ways.

*Falling alike* asks that every state's sluggishness be its rest energy, sign included:

$$2\sum_{j\neq i}\frac{A_{ij}A_{ji}}{m_i-m_j}=\frac{1}{m_i}\,1 \qquad\text{for each group } i .$$

**Step 0.** Take the trace and add over the groups. The left side cancels in pairs, so Σ d_i/m_i = 0. So there must be states below as well as above, with no word yet of light. With just two groups the condition also makes A₁₂ square, so d₁ = d₂ and m₂ = −m₁. For three groups or more light's limit is needed.

**Step 1.** Take the trace, multiply by m_i, add over the groups. Each pair gives 2T_ij (m_i − m_j)/(m_i − m_j):

$$\mathrm{tr}A^2 = 2\sum_{i<j}T_{ij}=\sum_i d_i = N .$$

So A² is 1 on the average. *Nothing outruns light:* for waves short against ħ/mc and long against the web the speeds are the eigenvalues of A, so A² is nowhere more than 1. Both together: **A² = 1.** Everything goes at light's speed there, no less.

**Step 2.** The same, multiplied by m_i³:

$$\sum_i m_i^2 d_i = 2\sum_{i<j}T_{ij}(m_i^2+m_im_j+m_j^2)=2\sum_i m_i^2 d_i+\mathrm{tr}(AMAM),$$

using A² = 1. So tr(AMAM) = −tr M². But AMA has the same size as M, and two matrices of one size can have a product of trace −tr M² only if one is minus the other:

$$\boxed{AMA=-M}\qquad\text{that is, } AM=-MA .$$

So A takes a state of rest energy m to one of −m, and to nothing else. The rest energies come in pairs m, −m, with equally many states in each.

For every direction the same holds. With A² = 1 along the slants too, this is where `../why_the_least/` starts. So its result stands with less put in.

*A shorter last step* (GPT's 123). With A² = 1, the cubic sum less Σ m_i² d_i is

$$0=\sum_{i<j}T_{ij}\,(m_i+m_j)^2 .$$

No term is less than nought, so passing joins only exact opposites. GPT also bounds what is left when the fall and light's limit hold only nearly, whatever the ratio of the largest mass to the smallest.

## Tried by search

One direction, rest energies given, A free. `the_two_halves.py`.

| rest energies | falls alike, at any speed | falls alike, nothing outrunning light |
|---|---|---|
| 1, −1 | yes | yes |
| 1, −2 | no | no |
| 1, 2 | no | no |
| 3, 1.5, −1 | yes | **no** |
| 1, 2, −1.2, −1.5 | yes | **no** |
| 1, −1, 2, −2 | yes | yes (then as two separate pairs) |

So lopsided sets of three groups or more are not excluded by falling alone. It takes light's limit as well.

*The lower states' fall does half the work.* Asked of the upper states only, 1 with −x passes for any x from 0 to 1. The rule as entered (C2) says *whatever its inner state*, so the lower are in it. For them there is only antihydrogen's fall, known to about a quarter.

## In the picture

A pattern turns, and its rate of turning is its mass. If it is to fall by paying with its turning, and never outrun light, there has to be a partner that turns the other way round at the same rate, and passing along a direction, all its hops together, is what changes the one into the other. A pattern at rest is all the one or all the other. A pattern that travels has some of each: the faster, the nearer to half and half.

## What it does not give

- *Why there is mass at all,* and how much. One group with no rest energy is not covered.
- *That the lower half is antimatter.* That takes the lower states to be filled (C6, C9), put in as before.
- *An exact statement at a given mass.* All is to leading order in the lightness (GPT's 122). "To nothing else" holds in the limit, and for rates well apart. Two rates that are close cannot be told apart by falling: with m and m(1 + m) above and their opposites below, each upper state may pass equally to both, the fall being right to within the lightness (GPT's 123; `close_rates.py`). The rates still match up in pairs, counting every state.
- *One four.* Matter may still come as several fours, or as GPT's eight-state kind whose second index is tied in weakly.

## By the bar

- *Goes out of what is put in:* two rest groups; that they stand at m and −m; that they are equally many.
- *Stays in:* falling alike, for lower states too, where it means that what is missing from them falls so; nothing outruns light; light matter, short reach and bounded strength; no motion at rest; rest energies not nought; inner states as wave components.

**Chosen (candidate, entered in C6's grade; GPT's wording):** *for light matter, with the usual slowing and common fall of every excitation, a missing lower state included, light's limit pairs the two senses of turning at equal rates, to leading order, counting every state. Passing can mix partners whose rates are too close for falling to tell apart.*

Numbers: `the_two_halves.py`, `the_two_halves_out.txt`; `close_rates.py`, `close_rates_out.txt`.

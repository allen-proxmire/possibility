# 17 · A tiny freely falling arrangement: the volume rule

Supports RESULTS 74–79. Rules used: R39, R41, R42, R43; the general form of note 16.

Allen (exchange 20):

> Challenge the empty-space qualification. A radial electric field contains energy, yet neutral falling objects still obey speed independence. Interestingly, the inverse-square law then fails. That separates the two assumptions beautifully.
>
> If space consists of relationships through which possibility passes, could gravity in empty space redistribute those relationships without producing a net initial expansion or compression of a tiny freely falling arrangement?
>
> Test that at different falling speeds. What follows? Can it account for both remaining assumptions? What would CO have to supply to justify it?
>
> Try to break it.

Units: G = c = 1, and everything is evaluated at circumference radius 10 around a mass of 1, so that effects are visible.

## 0. The empty-space qualification (result 74)

Claude wrote in note 16 that speed independence "holds in empty space around a mass." Allen's challenge: around a charged mass the space is not empty, since the electric field has energy, and yet a neutral faller should still feel a pull that ignores its speed.

Checked. Mass 1, charge 2, a neutral faller at radius 10:

| | from rest far away | arriving at 0.6 c | arriving at 0.9 c |
|---|---|---|---|
| pull (own clock, circumference radius) | −0.006000 | −0.006000 | −0.006000 |

And the inverse-square value would be −0.010000. The actual pull is weaker and falls off differently.

So:

- **Speed independence holds** with a field's energy present. The qualification "empty space" was wrong.
- **The inverse-square law fails** there.
- The two assumptions come apart in a real situation, not only on paper.

The correct condition, from established physics: speed independence holds wherever what fills the space pulls back along the radius exactly as hard as it weighs. Nothing at all satisfies that trivially. A radial electric field satisfies it, because a field pulls along its own lines with a tension equal to its energy density. Ordinary matter does not.

## 1. The picture

Take a handful of dust grains, close together, all falling freely and all at rest relative to one another at the start. Near a mass the grains nearer the mass are pulled harder, so the handful stretches along the line toward the mass. The grains on either side are pulled toward the centre line, so it is squeezed across. Its shape changes.

Allen's question is about its *volume*. Could gravity, where space is empty, rearrange the relationships of space without adding or removing any, so that the handful begins with no net growth or shrinkage? And is that so however fast the handful is falling?

Volume here is reckoned by the handful itself: its own clock and light time (R39 with the faller's clock).

## 2. The test at different falling speeds (result 75)

The slowing and stretching are again left as unknown functions of radius. For a tiny ball of mutually resting free fallers moving radially at a given speed, the initial rate of volume change (per unit volume, by its own clock) is computed. Units of one millionth. Negative means it begins to shrink.

| slowing and stretching | at rest | 0.6 c | 0.9 c |
|---|---|---|---|
| slowing 1 − u, **no stretching** | 0 | −1250 | −9474 |
| space gains half | +70 | −559 | −4696 |
| space gains twice | −100 | +800 | +6721 |
| equal, slowing 1 − u | −100 | −100 | −100 |
| equal, slowing exp(−u) | −164 | −164 | −164 |
| **equal, slowing √(1 − 2u)** | **0** | **0** | **0** |
| around a charge | −400 | −400 | −400 |

### Reading the table

1. **At rest alone the test settles little.** The first row has no stretching of space at all, and passes at rest. For any stretching one cares to choose, a slowing can be found that passes at rest. So "a handful released from rest keeps its volume" says nothing about space.

2. **The same at every speed exactly when space gains what turning loses.** Rows 4 to 7 are constant across speeds. Rows 1 to 3 are not. This is the speed independence of note 16, seen in a different quantity.

3. **Zero at every speed for one row only.** Equal, with the form √(1 − 2u). That form is the inverse-square law in the faller's own terms.

4. **Around a charge:** not zero, but the same at every speed. The −400 is exactly the effect of the field's energy (expected −400.000).

## 3. It accounts for both remaining assumptions (result 76)

| what is required of the tiny arrangement | what it is equivalent to |
|---|---|
| its initial volume change is the same at every radial falling speed | **R42**, speed independence of the pull |
| and that change is zero | **R41**, the inverse-square law, exactly |

### Why the inverse square comes out

With space gaining what turning loses, the common pull is one function of radius. "No volume change" then says: (radius² × pull) does not change with radius. So the pull is a constant divided by radius². The constant is the one free number. It is the mass.

So the inverse-square law is **derived.** Note 15 had to assume that "the mass's influence spreads evenly over spheres with nothing gained or lost." Here that is what "no net expansion or compression" turns out to mean.

### The shape

In the inverse-square case the arrangement begins to stretch along the radius at a rate 0.002 and to be squeezed across at 0.001 in each of two directions. 0.002 − 0.001 − 0.001 = 0. Redistribution without net change, as Allen put it.

### Allen's remark about the charge

Around a charge the first line of the table above holds and the second does not. Speed independence, yes. Inverse square, no. That is the separation he pointed out, and the volume rule shows what distinguishes the two: whether the common volume change is zero, or merely common.

## 4. What Commitment Ontology would have to supply (result 77)

Allen's picture: space consists of the relationships through which possibility passes; gravity in empty space redistributes them. For the volume rule to *follow* from the picture, and not just be stated in its language, the picture would need six things.

1. **A count.** Some measure of how much room a tiny region has, which turns out to be its volume as reckoned by co-falling clocks and light. Why volume, and not length or area? Why reckoned by the falling?

2. **Why empty space does not change it.** The relationships near a mass are rearranged but none are added or removed.

3. **Why that holds at every falling speed.** Section 2, point 1: at rest alone, nothing about space is fixed. All the content comes from requiring it of arrangements in every state of passage. The picture must say there is no preferred state of natural passage.

4. **Why only "initial."** Section 5 shows the volume does change later. The rule concerns how the arrangement begins.

5. **What changes it where space is not empty.** Around a charge the arrangement begins to shrink in proportion to the field's energy. Inside matter likewise. A rule is needed for how much, in terms of what is present, and it brings in a strength constant.

6. **The budget rule in general form.** The rule is about any tiny arrangement anywhere. Our budget rule is written only for the round, unchanging case.

None of these is supplied.

A possible link, not examined: Allen's conservation of possibility, "becoming actual doesn't consume underlying possibility," is also a statement that something is not used up. Whether it bears on item 2 is open.

## 5. Trying to break it (result 78)

### The rocket

This case broke "one cause" (premises true, conclusion false) and was out of reach of speed independence (no rings).

The volume rule needs no rings. It speaks only of a tiny arrangement and its own clock. So it can be stated in the rocket. Computed: the volume change there is zero (2 × 10⁻¹⁰, numerical noise) at every speed and in every direction. And space in the rocket is plain. Premise true, conclusion true. **It passes.**

### At rest only

Shown in section 2. A rule with no stretching passes at rest. That rule gives 0.876″ for the bending of light and 21.49 for Mercury. So the different falling speeds are not an extra check. They are the substance.

### Is "initial" needed?

A ball started at rest in the stretch-and-squeeze pattern:

| time | volume, as a fraction of the start |
|---|---|
| 1 | 0.99999950 |
| 5 | 0.99968958 |
| 10 | 0.99513368 |
| 20 | 0.92861402 |

It shrinks, slowly at first (as the fourth power of the time). It begins by not shrinking. A version of the rule without "initial" would be false.

### Where space is not empty

Around a charge: −400 from the start. The rule is about empty space and is silent here. The speed-independent half survives (section 0).

### A spinning mass

The rule needs no roundness. In established physics it holds outside a spinning mass as well. So it reaches a case that R40 and R42 could not. *(From memory; not computed here.)*

### Independence of the evidence

None gained. The supporting observations are still the bending of light and Mercury's orbit. The idea was proposed knowing the answer.

### Novelty

None. This is the established field equation for empty space, in the plain-language form of Baez and Bunn: a small ball of freely falling test particles, initially at rest with respect to one another, begins with no change of volume where there is no energy or pressure. They also note that to get the full content one must consider balls with every initial velocity, which is Allen's "test that at different falling speeds."

### What it stakes

Because it is that equation, everything the equation implies about empty space is now implied here, including consequences not examined in this project. Any of them failing in nature would break the rule. That is a larger exposure than R41 and R42 had.

### Verdict

Not broken. It passes the case that broke "one cause," and applies where speed independence could not be stated.

## 6. Where the gravity rules stand (result 79)

    R43  volume rule (empty space)
     ├── same at every speed  →  R42  speed independence
     │                              ├── equality of slowing and stretching (conditionally derived)
     │                              ├── plain falling space
     │                              └── "one cause," both halves
     └── and zero             →  R41  inverse-square law, exact
                                    └── exact form of the slowing

    then: bending of light, travel-time delay, Mercury's orbit

- **Assumed:** R43.
- **Supplied:** the strength, meaning the mass and G.
- **Borrowed:** the budget rule and its general form; light's behaviour.
- **R42 reaches further than R43 in one direction:** around a charge.

In the terms of START_HERE:

- *What did we start with?* Space as relationships through which possibility passes; free fall as natural passage. (Allen's picture, exchanges 18 and 20.)
- *What did we have to add?* That in empty space a tiny naturally passing arrangement begins with no net change of volume, at every speed.
- *What can we now explain that we didn't put in?* The inverse-square law; the equality of slowing and stretching; plain falling space; the bending of light, its delay, and Mercury's orbit.

And the honest counterweight: the added statement *is* the established law of gravity in empty space. The picture has given it a form. It has not yet given it a reason.

# 32 · Order and stages

Supports RESULTS 163–168. Rules used: R61, R62, R63, R64. The standard measurement rule is not assumed.

Pair on 00, 11, 22 with contributions √0.5, √0.3, √0.2. A settles "2 or not 2," then its exit after recombining routes 0 and 1. B makes one complete commitment.

## 1. What the order rule permits (result 163)

- Reckon B first.
- Then A, given B's answer, is one pattern.

It says nothing about A's two commitments in a row. That is what must be supplied.

## 2. The argument (result 164)

1. Reckon B's commitment first. B's answer has odds from the totals.
2. A is now a single pattern. Apply settling in stages to it alone: coarse then exit has the odds of the exit directly.
3. That gives every joint odds.
4. By the order rule, those are the joint odds with A's coarse commitment reckoned first.
5. A pattern is fixed by its odds for every device. So what the coarse commitment leaves of the pair is the consistent part, relationships intact.

| B's device | recovered | from totals |
|---|---|---|
| recombine 0,1 | 0.3936 0.0064 0.0064 0.3936 0 0 | same |
| recombine 1,2 | 0.25 0.25 0.075 0.075 0.075 0.075 | same |
| recombine all three | 0.2624 0.0042 0.0064 0.3936 0.1312 0.0021 | same |

## 3. Rivals (result 165)

| rule | B: 0,1 | B: 1,2 | B: all three |
|---|---|---|---|
| kept as it is | agrees | agrees | agrees |
| half-turn in one | differs | agrees | differs |
| secret record | differs | agrees | differs |
| half-turn only if uncertain | differs | agrees | differs |

B recombining 1 and 2 never looks at the relation between 0 and 1, so it cannot test it.

## 4. Certain, uncertain, and the weaker rule (result 166)

Allen's weaker rule: asking a question whose answer is already certain changes nothing.

- B recombines 0,1: every answer makes A's coarse answer certain. The weaker rule gives all the joint odds.
- B recombines all three: two answers leave it uncertain (0.8, 0.5). The weaker rule is silent there.
- But the first kind of device already fixes the pair's pattern. So the weaker rule is enough for this pair.

Why: B holds a complete record of A's coarse answer. One can always ask B in a way that makes A's question idle.

The rival "half-turn only if uncertain" keeps the weaker rule and still fails: B first, it does nothing; A first, it adds a half-turn. The order rule forbids the difference.

## 5. Where the weaker rule fails (result 167)

A alone, no partner with a record. Exit directly: 0.7873, 0.0127. With the rival: 0.0127, 0.7873. Nothing but settling in stages excludes it.

| assumed | suffices when |
|---|---|
| weaker rule + order rule | a partner holds a complete record |
| weaker rule + commitment preserves adding | always |
| settling in stages | always |

## 6. Trying to break it (result 168)

- B's commitment must be complete.
- B's examination is hypothetical; the argument rests on a pattern being what would be found.
- Partial records not tried.

---

## Full record: results 163–168

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**163. What the order rule permits, exactly.** *(Accounting)*
- R61 as on trial: for separated local operations that cannot influence one another, the joint odds are the same whichever is reckoned first, and for one commitment on each side they come from the joint totals.
- It permits: reckoning B's commitment first; and then describing A, given B's answer, as one pattern of its own (result 154), when B's commitment is complete.
- It does not, by itself, say anything about two commitments in succession on the same side. For those the "total" is not defined until one knows what the first leaves behind. That is the thing in question.

**164. B's exit first, then stages for A alone: the whole joint result is recovered.** *(Calculation)*
- Pair with contributions √0.5, √0.3, √0.2 on 00, 11, 22. A settles "2 or not 2," then its exit. B makes one complete commitment.
- Reckon B first. Given B's answer, A is one pattern. Apply settling in stages (R63) to A alone: its coarse commitment followed by its exit has the odds of the exit directly.
- Three devices for B; joint odds of (B's answer; A not on 2 and A's exit):

| B's device | B first, then stages for A alone | from the joint totals |
|---|---|---|
| recombine 0,1 | 0.3936 0.0064 0.0064 0.3936 0 0 | the same |
| recombine 1,2 | 0.25 0.25 0.075 0.075 0.075 0.075 | the same |
| recombine all three | 0.2624 0.0042 0.0064 0.3936 0.1312 0.0021 | the same |

- **Yes.** The entire joint result comes out, for every device of B's tried.
- By the order rule these are also the odds when A's coarse commitment is reckoned first. A pattern is fixed by its odds for every device. So what A's coarse commitment leaves of the pair is the part consistent with the fact, every relationship intact.
- So settling in stages need be assumed only for **one pattern alone.** For a linked pair it follows.

**165. Rival rules against it.** *(Calculation)*
- Reckoning A first with a proposed rule for what the coarse commitment leaves, compared with result 164:

| rule | B recombines 0,1 | B recombines 1,2 | B recombines all three |
|---|---|---|---|
| kept as it is | agrees | agrees | agrees |
| half-turn in one survivor | **differs** | agrees | **differs** |
| secret record | **differs** | agrees | **differs** |
| half-turn only if the answer was uncertain | **differs** | agrees | **differs** |

- B recombining 1 and 2 cannot see the relation between 0 and 1 at all, so every rule passes it. A device has to probe the relationship to test its protection.

**166. The two cases Allen asked for, and the weaker rule.** *(Calculation + Deduction)*
- **B's answer makes A's first answer certain.** B recombines 0 and 1: every answer of B's does so. Then the weaker rule R64 is enough: given B's answer, A's coarse question has a certain answer, so asking it changes nothing. The joint odds come out complete (0.3936 0.0064 0.0064 0.3936 0 0).
- **B's answer leaves A's first answer uncertain.** B recombines all three: two of its three answers leave A's coarse answer uncertain (odds 0.8 and 0.5). The weaker rule gives nothing for those. Settling in stages does.
- **Yet for this pair the weaker rule suffices after all.** B's devices of the first kind (all ways of recombining 0 and 1, with route 2 apart) already fix every joint odds given "not 2," and they show B is then never on route 2. A pattern is fixed by its odds for a complete set of devices, so the answers for B's other devices follow. *Deduction; uses that a pattern with no odds on an alternative has no relationships involving it.*
- The reason it works: B holds a complete record of A's coarse answer. So there is always a way of asking B first that makes A's question idle.
- Notably, the fourth rival (half-turn only if uncertain) obeys the weaker rule by construction, and is still excluded here: reckoned B first it does nothing, reckoned A first it adds a half-turn, and the order rule forbids the difference. **The order rule turns the certain case into a constraint on the uncertain one.**

**167. Where the weaker rule fails.** *(Calculation + Deduction)*
- A pattern with no partner holding a record: A alone on routes 0, 1, 2. Exit settled directly: 0.7873, 0.0127. Coarse commitment first, kept as it is: the same. With "half-turn only if the answer was uncertain": 0.0127, 0.7873.
- That rival obeys the weaker rule and the order rule (no answer of anyone's makes A's question idle, so neither ever applies). Only settling in stages excludes it.
- A repair: if what the commitment leaves is the same action on every pattern and preserves adding, the weaker rule suffices everywhere. A fixed action that leaves unchanged every pattern lying within routes 0 and 1 is, on those routes, no action at all (a half-turn in one fails at once: likeness 0 where 1 is required). But "preserves adding" for commitment itself is an assumption: R15 and R19 are about devices.
- So: **weaker rule + order rule** suffice when a partner holds a complete record. **Weaker rule + adding preserved** suffice always. **Settling in stages** suffices always and assumes most.

**168. Trying to break the argument.** *(Deduction)*
- **"Given B's answer, A is one pattern."** True only if B's commitment is complete. If B's is itself coarse, A is still linked, and the argument must be repeated. Not shown to terminate in general.
- **B is hypothetical.** The argument reckons B's commitment first whether or not B is ever examined. The order rule is about odds of things that do occur. If B is never examined, the argument still fixes the pair's pattern, because the pattern is defined by what would be found. This leans on "a pattern is fixed by its odds for every device."
- **Operations that can influence one another.** The order rule is on trial only where they cannot. A's two commitments can influence each other; B's is separate from both, which is all that is used.
- **The ideal commitment.** Everything is for the bare settling, with the device's delays and records accounted separately (Q80).
- **One pattern, one form.** Three joint alternatives in perfect correspondence. A pair with a partial record lies between results 166 and 167 and was not tried.
- Verdict: not broken. Settling in stages can be confined to single patterns; the weaker rule replaces it exactly when a complete record exists elsewhere.

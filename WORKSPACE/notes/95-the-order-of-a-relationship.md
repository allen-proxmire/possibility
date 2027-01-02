# 95 · The order of a relationship; exact and approximate blindness

> **Later corrections.** Some statements in this note were corrected, withdrawn or qualified in later exchanges. The account directly below was written at the time and may still state them. Each is marked in place in the full record further down, and the marked correction is the current position. Affected: result 762 → [result 776](96-successive-response-and-minimum-structures.md); result 767 → [result 777](96-successive-response-and-minimum-structures.md); result 771 → [result 782](96-successive-response-and-minimum-structures.md); result 773 → [result 784](96-successive-response-and-minimum-structures.md).

Supports RESULTS 761–775. Check: `checks/order_of_a_relationship.py`.

Literature consulted at Allen's direction: Walck, Lyons, "Only n-Qubit Greenberger-Horne-Zeilinger States are Undetermined by their Reduced Density Matrices", Phys. Rev. Lett. 100, 050501 (2008); arXiv:0707.4428.

## 1. A correction

After C has responded to whether A and B agree, every pair has route agreement 0.5 and exit agreement 1, with each exit even singly. Every pair is correlated. No pair is linked. My earlier test detected the linked kind only.

| term | meaning |
|---|---|
| independence | joint odds are products, for every pair of questions |
| correlation | not independent |
| entanglement (linked) | a correlation no unsorted collection of independent cases could give |
| relationship | any dependence of one thing's alternatives on another's |

## 2. Two patterns of three

Pattern 1: 000, 011, 101, 110. Pattern 2: 001, 010, 100, 111. Equal positive contributions.

- every member alone: the same in both;
- every pair: the same in both, completely;
- the whole: told apart perfectly, by whether the number on route 1 is even or odd.

Two arrangements can differ when every part and every pair is the same. The distinction does not exist until all three are taken together.

Settling it makes something actual about the three, and nothing about any one or any two. Any two route answers then fix the third.

## 3. Order

How many members must be included before a distinction exists. A sixth dimension of relational richness. Checked for up to six members. In the literature this exact feature is special: almost every pattern is fixed by its parts.

A distinction of order n can be responded to only by something standing to all n at once.

## 4. One thing

The rules have no primitive thing. A thing is an arrangement that stays together. Its own aspects can respond to each other, so the number of objects is not the count that matters.

Two identical things can respond to their own relationship if their separation comes to depend on whether they agree. A third aspect, not a third object.

## 5. Blindness

| responders | strength 0.01 each | strength 0.001 each |
|---|---|---|
| 1 | 1.000 | 1.000 |
| 100 | 0.988 | 1.000 |
| 10,000 | 0.291 | 0.988 |
| 1,000,000 | 0.000 | 0.291 |

Exactly blind: 1.000 for any number.

A responder to "none or one" that is exactly alike for every location is permitted by the rules. Physically I know it only for part of an arrangement, the rest of which is not blind.

With exact blindness, an actual answer to "none or one" leaves the interference among locations whole.

## 6. Three standings of existence

- **Certain:** every alternative has one electron.
- **Physically distinguished:** something would respond differently to one than to none.
- **Actual:** it has occurred.

An electron with nothing anywhere to respond to it has certain existence and, by our rule on alternatives, nothing actual about it.

---

## Full record: results 761–775

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

---

## The order of a relationship; exact and approximate blindness (exchange 101)

Check: `WORKSPACE/checks/order_of_a_relationship.py`. Literature consulted at Allen's direction: Walck and Lyons, "Only n-Qubit Greenberger-Horne-Zeilinger States are Undetermined by their Reduced Density Matrices", Phys. Rev. Lett. 100, 050501 (2008), arXiv:0707.4428. No formulation of N, threshold, mechanism, or revival of the old formalisation. README unchanged.

**761. Correction: every pair is already correlated.** *(GPT's; verified)*
- In result 749 I said that after C responds, "no pair is related", on the strength of a test that returned 0. **That test detects entanglement only.** Zero on it does not establish independence.
- Verified, after C has responded and with nothing committed:

| pair | route agreement | exit agreement | each exit alone | correlated? | linked (entangled)? |
|---|---|---|---|---|---|
| A and B | 0.5 | 1 | even | yes | no |
| A and C | 0.5 | 1 | even | yes | no |
| B and C | 0.5 | 1 | even | yes | no |

- Before C responded, A's and B's exits also agreed with certainty, but each exit was certain singly, and there was no correlation. Afterwards each exit is even singly and the two always agree. That is correlation made by the interaction.
- So result 750 must be restated. The interaction made a relationship among three **and a correlation in every pair**. What the commitment then did was to leave A and B in a **linked** relationship where they had only a correlation.

**762. Correlation, entanglement, independence, relationship.** *(Definitions)*
- **Independence:** for every pair of questions, the odds of the two answers together are the product of the odds of each.
- **Correlation:** not independent. Some pair of answers goes together more, or less, than chance.
- **Entanglement (our "linked"):** a correlation that could not be had by any unsorted collection of cases in each of which the two are independent.
- **Relationship:** as used in this record, any dependence of one thing's alternatives on another's. So it covers both. I have often used it as if it meant the linked kind only.
- **A caution for the record.** The "borrowed measure" of results 690, 714 and 749 counts the linked kind. Where it read 0 I wrote "no relationship" or "unrelated". Those statements are right only as "no linked relationship". I have not rechecked each for correlation. *(Rechecked in exchange 102, result 776.)*
- **One more distinction, which the example forces.** A correlation in a pair can look exactly like unsorted cases, both exits one way or both the other, and yet no such cases exist: nothing has been sorted or settled. It is correlation held inside a larger pattern.

**763. Two patterns of three members.** *(GPT's example; verified)*
- Pattern 1: equal positive contributions on 000, 011, 101, 110. Pattern 2: on 001, 010, 100, 111.
- Verified:
  - every one-member description is the same in both (even odds);
  - every two-member description is the same in both, completely: greatest difference 0 (route agreement 0.5, exit agreement 1);
  - the complete three-member patterns are told apart perfectly: odds of taking one for the other, 0.
- The question that tells them apart: is the number of members on route 1 even or odd. It needs all three.

**764. From the literature.** *(Walck and Lyons)*
- Established physics calls these patterns a form of GHZ state. Walck and Lyons show that states of this type, and those got from them by changes to single members, are the only patterns of n two-alternative members that are not fixed by their descriptions with one member left out. So the feature is real and is also special: almost every pattern of n members is fixed by its parts.
- My check reproduces the feature for n = 3, 4, 5 and 6 (greatest difference with one member left out: 0; complete patterns told apart perfectly). I did not check the "only".

**765. Relationships that are not relationships among pairs.** *(Deduction)*
- **Can two complete arrangements differ physically when every constituent and every pairwise relationship is the same? Yes.** Under our rules, in the signed form, and in established theory.
- So a relationship among three is not in general the sum of relationships among pairs. There are distinctions that **do not exist** until all the members are taken together. Not merely distinctions that are hard to see in the parts: the parts are identical.
- This is the strongest form yet of an earlier finding, that a distinction can be in the whole and in no part (results 433, 667). There it was two members. Here it survives the inclusion of every pair.

**766. Such a distinction becoming actual.** *(Deduction)*
- Let something respond only to whether the number of members on route 1 is even or odd, and commit. From three independent members each open evenly, the answers have odds 0.5 and 0.5, and leave pattern 1 or pattern 2.
- **What is then actual:** that the number is even, say. **What is not:** anything about any member (each still even), and anything about any pair (no pairwise route answer is fixed; the pairwise descriptions are the same as for the other answer).
- What the fact does: it constrains the three route answers jointly. Any two, once given, fix the third. No two constrain each other.
- So something can become actual about three that is not about any one or any two of them. Result 750 was the two-member case.

**767. The order of a relationship.** *(Deduction)*
- Yes: relational richness includes **how many members must be included before a particular distinction exists.** Call it the order of the distinction.
  - order 1: a member's own alternative;
  - order 2: whether two agree;
  - order 3: the even-or-odd distinction above;
  - and so on. The check shows distinctions of order n, invisible with any one member left out, for n up to 6.
- This is a sixth dimension beside the five of result 752, and it is not the same as the number of things responding (many responders to an order-1 distinction) or as relationships between relationships in general.
- **It bears on what can become actual.** By R22 a distinction can be settled only if something would respond to it. A distinction of order n can be responded to only by something that stands to all n members at once. *(Too strong. Exchange 102, result 777, GPT: one responder meeting the members in turn, with nothing committing between, ends holding the distinction. "At once" is not needed.)* So the higher the order, the more is required of a responder. What is left open by settling a high-order distinction is everything of lower order.
- From the literature: distinctions of this exact kind are rare among patterns (result 764). So high order in this strict sense is a special structure, not the general case.

**768. What constitutes one thing.** *(Deduction)*
- Our rules have no primitive notion of a thing. What we have called one thing is an arrangement that stays together: bound, with its separation confined over time (R71, exchange 38), and identified by how it stands to others (result 747).
- **Can something counted as one thing respond to its own conditions? Yes.** Allen, exchange 39: internal relationships count as responders, when something physically distinguishes the alternatives. A molecule whose insides respond differently according to its route carries its own marker (results 190–194).
- So **the number of objects is not the relevant count**, as Allen says. What matters is how many independent aspects there are that can respond to one another: alternatives of motion, of internal condition, of separation. One object with three such aspects can hold an order-3 distinction within itself.
- On the lead "One is none": what is "none" is one aspect with nothing whatever to respond to it. Not one object.

**769. Can two identical things respond to their own relationship with no third object?** *(Deduction)*
- **Yes, if they have a further aspect that depends on whether they agree.** If their energy together differs according to whether they agree, two things follow:
  - the agree and differ parts of their pattern turn at different rates (R75). That alone is a turning, not a response: nothing's alternatives depend on it;
  - but if the difference in energy shows in their motion, drawing together in one case and apart in the other, then their separation comes to depend on whether they agree. Their separation is then the responder. It is a third aspect, and no third object.
- So the "third" of result 748 is a third **aspect**. Two identical things with relative motion already have one.
- Whether such a response is undone again, or something occurs, is the commitment problem as before.

**770. Exact and approximate blindness.** *(Calculation and correction)*
- In result 754 I said distant things respond to how much charge there is "and hardly to where". **Hardly is not not at all.** Many faint distinctions together matter.
- The check: N responders, each distinguishing two locations with strength d. The relationship left between the locations is the single-responder figure raised to the power N.
  - d = 0.01: 1.000 for one responder, 0.988 for a hundred, 0.291 for ten thousand, 0.000 for a million;
  - d = 0.001: 1.000, 1.000, 0.988, 0.291;
  - exactly blind, d = 0: 1.000 for any number.
- So approximate blindness protects interference only while the number of responders is small against the inverse square of their strength. Distant things are very many. **Whether they are collectively blind to location cannot be read off from each being nearly blind.**
- This is multiplicity again (results 471–474), now with the strength of each distinction in it: two of the six dimensions acting together.

**771. Can an arrangement respond to none against one electron, and exactly alike to every location of the one?** *(Deduction)*
- *(Corrected later. Exchange 102, [result 782](96-successive-response-and-minimum-structures.md): exact blindness need not hold throughout, only in what is left behind when something becomes actual. This mark was added in the housekeeping pass after the reorganisation; the correction itself was made in exchange 102.)*
- **Logically, under our rules: yes.** It is the coarse question of result 734 with one class, "present, at any of its locations", and another, "absent". Nothing in the rules forbids a responder that answers alike across a class.
- **Physically: only as an idealisation, so far as I can say.** From memory of classical physics: for a charge inside a closed conducting shell, what is outside the shell is affected by how much charge is inside and not by where it sits. So things outside such a shell would be exactly blind to location and not to presence. But the shell itself is not blind: the charges on its inner surface arrange themselves according to where the electron is. The arrangement taken whole, shell included, responds to location.
- So exact blindness is available to **part** of an arrangement, by courtesy of another part that is not blind. Whether the part that is not blind disturbs the interference depends on whether its response is undone when the locations are brought together again. (From memory: real conductors do disturb it, and this has been measured. Not looked up.)
- I know of no arrangement that is exactly blind to location throughout and not blind to presence.

**772. Would an actual answer to "none or one" preserve complete interference between its locations?** *(Deduction)*
- **If the responder is exactly blind to location: yes, complete** (result 734: the relationship within a class is untouched).
  - If the electron's presence was certain, nothing changes at all (R64).
  - If its presence was open, as from a source that may or may not have emitted, the commitment settles presence. The relationship between "none" and "one" goes. The relationship among its locations stays whole.
- **If only approximately blind:** disturbed as in result 770.

**773. Existence certain, physically distinguished, actual.** *(Distinctions)*

| | what it is | can hold without the next? |
|---|---|---|
| **certain** | every alternative of the pattern has one electron in it | yes: an electron with nothing anywhere that would respond to its presence |
| **physically distinguished** | something would respond differently to one than to none | yes: a response that can be undone; or a source whose emission is open and unsettled |
| **actual** | it has occurred: an outcome has become a condition | — |

- They are three. Certainty is a feature of the pattern. Distinction is a relationship. Actuality is an occurrence.
- *(Overreached. Exchange 102, result 784: R22 is about settling among alternatives and is silent on a certain respect. Allen is not ready to accept this.)* The first row gives "One is none" a sharp reading under R22: **an electron alone in a world, its existence certain, has nothing actual about it**, since nothing could respond. Its existence would be definite and not a fact. I record that as a consequence of R22 together with Allen's lead, not as established.
- Whether blinking concerns the whole thing or particular relationships within it stays open. Result 756 showed only that the rules settle things respect by respect.

**774. What this adds to the six dimensions.** *(Summary; N not formulated)*
1. strength of a distinction;
2. number of things responding;
3. number of independent distinctions;
4. relationships between relationships;
5. an arrangement's ability to distinguish its own conditions;
6. **order:** how many members must be taken together before the distinction exists.
- The first two combine (result 770). The fifth means members need not be objects (result 768). The sixth limits what could respond (result 767).

**775. Attempts to break.** *(Deduction)*
- **Is the order-3 distinction only a phase, with no consequence?** It fixes which triples of route answers can occur: an even number on route 1, or an odd. That is a difference in joint odds, not a convention.
- **Do positive contributions everywhere mean this is classical correlation?** Ordinary chances give the same two sets of triples and the same identical pairs. So the existence of an order-3 distinction does not need opposites. What needs them is the certain agreement of recombined exits in each pair, which ordinary chances over routes would not give.
- **Result 769 and identical things.** If the two are truly identical and symmetric, their separation does not say which is which. It says only whether they agree. Consistent with result 747.
- **Does result 771 depend on electricity?** The logical point does not. The example does, and is from memory.
- **Have I now overcorrected "relationship"?** Possibly. Earlier statements used it for the linked kind, and most remain right in that sense. I have marked the one that was wrong.

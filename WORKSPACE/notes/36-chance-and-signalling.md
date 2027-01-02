# 36 · The chance candidate tested

> **Later corrections.** Some statements in this note were corrected, withdrawn or qualified in later exchanges. The account directly below was written at the time and may still state them. Each is marked in place in the full record further down, and the marked correction is the current position. Affected: result 195 → [result 198](37-opportunity-and-turning.md); result 196 → [result 198](37-opportunity-and-turning.md).

Supports RESULTS 190–196. Rules used: R18, R22, R27, R61, R62, R65, R66. The probability is left unspecified.

## 1. The arrangement (result 190)

- An object on two routes, L and R, with one internal marker.
- The marker is linked to a distant partner.
- The partner reads its own member in a way of its choosing. The marker is left as "0 or 1," or as "alike or opposed," or in between. Whichever way, the marker's own odds look the same from where the object is.
- If the object is on route R the marker is flipped.
  - Marker 0 or 1: the flip changes it. A complete record of the route.
  - Marker alike or opposed: the flip changes nothing that lasts. No record.
- The flip is undone. The routes are recombined.

With no commitment, full interference returns every time.

## 2. A chance tied to the record (result 191)

Object's exit odds, not sorted by the partner's answer, chance 0.3 for illustration:

| rule | record complete | partial | none |
|---|---|---|---|
| no commitment | 1, 0 | 1, 0 | 1, 0 |
| chance if the record is complete | 0.85, 0.15 | 1, 0 | 1, 0 |
| chance × degree of record | 0.85, 0.15 | 0.894, 0.106 | 1, 0 |
| chance whenever the interaction occurs | 0.85, 0.15 | 0.85, 0.15 | 0.85, 0.15 |

The partner chose the column. Under the second and third rules the object can read that choice from its own exits.

## 3. Which versions survive (result 192)

Signal = chance × (largest − smallest value of the rule's dependence on the record). The partner can set the record anywhere from none to complete.

- Any dependence on the record: fails, for every chance above zero.
- No dependence: survives.
- Record judged on marker and partner together: depends on whether the partner has read yet. Fails the order rule.
- Record judged on the marker's unsorted odds: treats "left as 0 by the partner" differently from "prepared as 0." Fails history-independence.

## 4. Two kinds of opportunity (result 193)

| | supplied by the interaction | supplied by distinguishable alternatives |
|---|---|---|
| what it is | a coupling between route and marker | the marker actually differing between routes |
| depends on the marker's pattern | no | yes |
| can a distant partner alter it | no | yes |
| in R22's terms | capable of responding | already has responded |
| may a chance depend on it | yes | no |

## 5. The survivor's cost (result 194)

A chance of commitment in every route-and-marker interaction, record or no record.

1. It makes the route a fact even when nothing records it.
2. Interactions that record nothing must still spoil interference a little. Light through glass and neutrons through matter keep theirs. So the chance is extremely small.
3. It needs a rate.

## 6. Where commitment stands (result 196)

Retired: a record commits; escape beyond recall; multiplying; a sharp count; a chance tied to a record. Each tied commitment to a feature of the pattern. What survives is tied to what is present at a place.

---

## Full record: results 190–196

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**190. The arrangement.** *(Setup, as Allen specified in exchange 39)*
- An object on two routes, with one internal marker. The marker is linked to a distant partner.
- The partner reads its own member in one of several ways. Read one way, the marker is left as "0" or "1." Read another way, as "both alike" or "both opposed." Read in between, in between. The marker's own odds, not sorted by the partner's answer, are identical in every case.
- Interaction: if the object is on route R, the marker is flipped. For a marker left as 0 or 1 this makes a **complete record** of the route. For a marker left as alike or opposed it makes **none** (a flip leaves those as they are, up to a reversal that the undoing removes). In between: a partial record (0.707 at the half-way reading).
- The interaction is then undone and the object's routes recombined.
- With no commitment the interference returns in full, whatever the partner did.

**191. A chance based on whether the marker holds a record allows signalling.** *(Calculation)*
- Let the route have a chance p of becoming a fact while the interaction is on. Object's exit odds afterwards, not sorted by the partner's answer (p = 0.3 for illustration):

| rule for the chance | partner reads so that the record is complete | partial | none | partner can signal |
|---|---|---|---|---|
| no commitment | 1, 0 | 1, 0 | 1, 0 | no |
| p if the record is complete | 0.85, 0.15 | 1, 0 | 1, 0 | **yes** |
| p × degree of record | 0.85, 0.15 | 0.894, 0.106 | 1, 0 | **yes** |
| p × (degree of record)² | 0.85, 0.15 | 0.925, 0.075 | 1, 0 | **yes** |
| p whenever the interaction occurs | 0.85, 0.15 | 0.85, 0.15 | 0.85, 0.15 | no |

- **Yes.** The distant partner, by choosing how to read its own member, changes what the object shows, with no answer sent.

**192. Exactly which versions survive.** *(Deduction + Calculation)*
- With the chance written as p × g(degree of record), the object's returning interference is 1 − p × g. The partner can set the degree of record anywhere from 0 to 1. So the signal is p × (largest g − smallest g).
- For every g that depends on the record at all, that is the full p (computed: 1.000 per unit p for "complete only," "in proportion," "squared," and "any record"). For constant g it is 0.
- So, with p unspecified:
  - **fail, for every p above zero:** any chance that depends on whether, or how far, the marker holds a record;
  - **survive:** p = 0; and a chance that is the same whatever record results.
- **Judging the record on the whole present pattern** (marker and partner together) does not rescue it. Before the partner reads, the route is fully recorded in the marker and partner *together* (likeness 0.0) and in neither alone. After the partner reads, the record is in the marker or nowhere, by the partner's choice. So such a rule gives different results according to whether the partner has read yet, against the order rule (R61).
- **Judging it on the marker's unsorted odds, ignoring the partner's fact,** gives no signal. But it treats a marker left as "0" by the partner differently from a marker simply prepared as "0." That is against history-independence (R65).
- Uses: R61, R62, R65; the conditional pattern of result 154; the kept-as-it-is rule for what a commitment leaves (results 154, 171).

**193. Two kinds of opportunity.** *(Deduction)*
- Allen asked to distinguish an opportunity to commit supplied by a physical interaction from one supplied by the existence of distinguishable alternatives.
- **Supplied by the interaction:** there is a coupling between the route and the marker: an energy with a cross part between them (result 145). It is there whatever pattern the marker happens to have. It is a fact about the arrangement at that place. A distant partner cannot alter it.
- **Supplied by distinguishable alternatives:** the marker actually stands differently for the two routes. That depends on the marker's pattern, and the marker's pattern can be prepared conditionally from far away.
- The first is local and fixed. The second can be steered. A chance of commitment may depend on the first and not on the second.
- In the terms of R22: the first is what the responder is **capable** of (R22a); the second is what it **already has** done (R22b). Exchange 8 distinguished them at Allen's request; this is the first test that tells between them.

**194. The surviving version and its cost.** *(Deduction; partly from memory)*
- R27b: a chance of commitment whenever the route-and-marker interaction occurs, regardless of the marker's pattern.
- It does not disturb the partner: the marker-and-partner pair is unchanged after commitment and undoing (checked).
- **Cost 1.** It commits the route even when nothing records it. When the marker is "alike," the interaction leaves no trace of the route anywhere, and still the route has become a fact with chance p. The object carries the fact (its later exits show it), so it is a consequence with consequences (R18). But it is a fact that nothing else responded to.
- **Cost 2.** Every interaction of this kind, including those that only delay or deflect without recording, must then spoil interference a little. Light keeps its interference through great thicknesses of glass, and neutrons through slabs of matter. So the chance per elementary interaction must be extremely small. *From memory; no figure checked.* To account for large things being located, an extremely small chance must be multiplied by an enormous number of interactions. That is the shape of the known spontaneous-collapse proposals. Standard by another route, and not established.
- **Cost 3.** It needs a rate, a new measured constant.

**195. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Assumptions: R61 (order), R62 (no signalling), R65 (history-independence), the kept-as-it-is rule; that the marker can be linked to a distant partner (R66 a); that the commitment, when it happens, settles the route.
- **Could the commitment settle something other than the route?** If it settled the marker's own condition in whatever way the marker distinguishes the routes, then with a complete record that is the route (same result), and with no record there is nothing to settle (same as "no chance"). So this is R27a again and fails alike.
- **Could p itself depend on something the partner cannot alter, other than the interaction?** The object's mass, the strength of the coupling, the place: yes, all allowed. Only dependence on the marker's steerable pattern is excluded.
- *Corrected in exchange 40 (result 198).* The last sentence is too strong. Dependence on the pattern is allowed when it has the form of odds: the chance may be the odds, for the present pattern, of a fixed alternative. What is excluded is dependence on features that are not odds of anything.
- **A marker that cannot be linked to anything distant.** Then the argument has no purchase. R66 (a) says there is no such thing in principle. If some carriers cannot be linked, R27a survives for them.
- **Is the signal real if p is tiny?** A signal of size p repeated many times is still a signal. Any p above zero fails.
- **Does the interaction-based version sneak the record back?** No: by construction the chance does not look at the marker's pattern.
- Verdict: the record-based chance is refuted, cleanly, for every non-zero chance. The interaction-based chance survives with three costs. No rule for commitment is adopted.

**196. Where this leaves the commitment question.** *(Summary)*
- Retired so far: a record commits (X6); escape beyond recall (X10); multiplying by own interactions (X12, X13); a sharp count (X14); a chance tied to a record (X16).
- A pattern in these failures: each tied commitment to a feature of the **pattern** (a record, a count, a spread). Features of the pattern can be undone, bridged, or steered from a distance.
- What has survived each test is what does not depend on the pattern's steerable features: the capable form of R22, and now a chance tied to the interaction.
- Suggestion only, not adopted: whatever commits, its occasion is fixed by what is physically present at a place (an interaction, an energy with a cross part), not by what the pattern there happens to be.
- *Amended in exchange 40 at Allen's objection (result 198).* The pattern may enter, in the way it enters all odds. The interaction fixes which alternatives and at what rate; the pattern fixes their odds.

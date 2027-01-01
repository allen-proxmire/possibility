# 33 · Preparation at a distance, and history

Supports RESULTS 169–174. Rules used: R13, R15, R61, R62, R64, R65, R66. Neither the standard measurement rule nor "commitment preserves adding" is assumed.

The rival to remove: after A's coarse commitment ("on route 2" or "among 0 and 1"), a half-turn in one survivor, only when the answer had been uncertain.

## 1. Preparing the pattern from far away (result 169)

**Picture.** Take A's pattern and divide it: the part within routes 0 and 1, and the part on route 2. Tie the first part to B's route 0 and the second to B's route 1.

- B reads its route. If 0, A is wholly within 0 and 1. If 1, A is wholly on 2. A's coarse question now has a certain answer.
- B recombines its routes. A is left with both parts together: the original pattern, or the same with route 2 reversed. A's coarse answer is uncertain.

B chooses which, at a distance, without touching A.

## 2. The rival signals (result 170)

A's exit odds, not sorted by B's answer:

| rule | B reads | B recombines |
|---|---|---|
| kept as it is | 0.7873, 0.0127 | 0.7873, 0.0127 |
| half-turn if uncertain | 0.7873, 0.0127 | 0.0127, 0.7873 |
| half-turn if uncertain and prepared alone | 0.7873, 0.0127 | 0.7873, 0.0127 |

Under the rival A reads B's choice off its own exits.

The third rule escapes. It differs from the second only by looking at the pattern's history.

## 3. The argument (result 171)

1. Any definite pattern of A could have been prepared by such a partner.
2. B reads: A's answer is certain; the weaker rule says the commitment changes nothing.
3. B recombines: A is the pattern or its mirror; let the commitment leave whatever it leaves.
4. No signalling: the two cases must average to the same thing, the "within" part.
5. A definite pattern is not an average of two different ones. So each case leaves exactly the "within" part.
6. The same present pattern behaves the same whatever its history. So this holds for a pattern prepared alone.

Step 6 is required. Nothing else supplies it.

## 4. Settling in stages (result 172)

Follows from the above. It can be retired as an independent assumption if step 6 is granted.

## 5. Is step 6 part of what a pattern is? (result 173)

- Devices respond only to the total (R15). Odds depend on the total (R13). Both already ignore history.
- For commitment this is new.
- As meaning: a pattern is all of present possibility that bears on what can happen.
- As physics: history is facts, and a fact about a pattern's past acts only through its present form.

## 6. Trying to break it (result 174)

- The partner is imaginary for a solitary pattern.
- The linked pair must be possible in principle.
- No-signalling does independent work here.
- "Preserves adding" comes out as a consequence.

---

## Full record: results 169–174

*The numbered results of this investigation, moved here unchanged from RESULTS.md in the reorganisation of 1 January 2027 (only link paths adjusted). Corrections made in later exchanges are marked in place; where a statement has been corrected or withdrawn, the marked correction is the current position. Index of all results: [RESULTS.md](../../RESULTS.md).*

**169. A distant partner can prepare the counterexample pattern exactly.** *(Calculation)*
- The rival of result 167: after the coarse commitment, a half-turn in one survivor, only when the answer was uncertain. It survived for a pattern with no partner.
- Allen asked (exchange 36) whether a distant partner, by choosing whether to read its route or recombine its routes, can conditionally prepare that same uncertain pattern.
- **Yes.** Split A's pattern into its part within routes 0 and 1 and its part on route 2. Link the first part to B's route 0 and the second to B's route 1.
  - **B reads its route:** A is left either wholly within routes 0, 1 (odds 0.8) or wholly on route 2 (odds 0.2). A's coarse answer is certain either way.
  - **B recombines its routes:** A is left, with odds ½, in exactly the pattern of the counterexample (0.7071, 0.5477, 0.4472), and with odds ½ in the same with route 2 reversed. A's coarse answer is uncertain either way.
- For 2,000 random patterns the conditionally prepared pattern equals the solitary one to 10⁻¹⁶. So this works for an arbitrary definite pattern.

**170. The rival then lets B signal.** *(Calculation)*
- A makes its coarse commitment and then observes its exits. A's odds, not sorted by B's answer:

| rule | B reads its route | B recombines | B can signal |
|---|---|---|---|
| kept as it is | 0.7873, 0.0127 | 0.7873, 0.0127 | no |
| half-turn if uncertain | 0.7873, 0.0127 | 0.0127, 0.7873 | **yes** |
| half-turn if uncertain *and prepared alone* | 0.7873, 0.0127 | 0.7873, 0.0127 | no |

- Under the rival, B's distant choice reverses what A sees. A can tell which choice B made without hearing B's answer. Excluded by no-signalling (R62).
- A family of rivals, altering one survivor by a degree t: the largest difference B can cause in A's later odds is 0 at t = 0, 0.0024 at 0.1, 0.064 at 0.5, 0.96 at a half-turn (2,000 random patterns and later devices each). Only "kept as it is" gives none.
- **The third row is the point.** A rule that adds the half-turn only for a pattern "prepared alone" cannot be caught: when B is involved it behaves, and when B is not there is no one to signal. It differs from the second rule only in treating one and the same present pattern differently according to its history.

**171. The argument, and what it requires.** *(Deduction)*
- For any definite pattern a of A, and the coarse question with answers "within" and "outside":
  1. a partner could have prepared a as in result 169 (R66 a);
  2. if B reads its route, A's answer is certain, so the commitment changes nothing (R64), and A's later odds are those of the "within" part of a;
  3. if B recombines, A is a or its mirror, with odds ½ each. Let the commitment leave whatever it leaves;
  4. B's choice must not alter A's unsorted odds (R62). So the average of what is left from a and from its mirror must be the "within" part of a, a definite pattern;
  5. a definite pattern is not an average of two different ones (R66 b). So what is left from a is exactly its "within" part: **kept as it is**;
  6. the same present pattern behaves the same however it arose (R65). So this holds for a prepared alone.
- **Does the argument require that identical present patterns behave identically regardless of preparation history? Yes.** Step 6 is that requirement, and result 170's third row shows nothing else supplies it.
- Also used: that A's pattern after B's complete commitment is the conditional one (R61, result 154), and the square rule for the odds of the coarse answer.

**172. Settling in stages can be retired as an independent assumption.** *(Deduction)*
- If the ideal commitment leaves the "within" part exactly, then settling the coarse answer and afterwards anything finer has the odds of the finer one directly. That is settling in stages (R63).
- So R63 follows from: the weaker rule (R64), no-signalling (R62), the order rule (R61), history-independence (R65), and R66.
- Count of what is assumed: R63 is replaced by R65 and R66, with R62 now used as a requirement in its own right and not only as a consequence. Whether that is a saving depends on R65. If R65 is part of what a pattern is, it is a saving. If R65 is a further physical assumption, one assumption about commitment has been traded for one about patterns.

**173. Is history-independence already implied by what a pattern is?** *(Deduction)*
- For devices it is on trial already: R15 says a device responds only to the total. Two different sets of routes with the same total are treated alike. The total carries no history.
- For odds it is on trial too: R13, a spot's odds depend on its own total.
- For what a commitment leaves, nothing so far says it. R20 says what a commitment settles, not that it acts on the present pattern alone.
- Two ways to regard it:
  - **as meaning:** a pattern is everything about present possibility that bears on what can happen. Then two things alike in every present respect that later behaved differently were not the same pattern, and R65 is true by the meaning of the word. The history rival is then a claim that patterns have a hidden part no device reveals;
  - **as physics:** history is facts ("History accumulates"), and facts can have consequences. A fact that a pattern was once linked could in principle bear on what happens to it. R65 says it does not, except through the present pattern.
- Claude's reading: the first, with the second as what would have to be true for it to fail. Not Claude's to settle.

**174. Trying to break it.** *(Deduction)*
- **The partner is imaginary.** For a pattern prepared alone, no B exists. The argument reasons about how the same pattern would behave had B prepared it, and carries the result over by R65. Without R65 it proves nothing about solitary patterns. With it, it does.
- **Availability (R66 a).** If some pattern could not be prepared at a distance even in principle, the argument would not reach it.
- **"Definite pattern" only.** A pattern that is itself still linked to something is handled by result 164, not here.
- **No-signalling as a requirement.** Allen's instruction is to count it as a consequence where it follows. Here it does not follow from anything else; it is doing independent work. Counted as a requirement.
- **Only one split of A's routes, three routes.** The construction does not depend on the number, but only this case was computed.
- **Preserving adding** was not assumed, as Allen directed. It comes out: "kept as it is" preserves adding. So Q82 is answered conditionally: yes, as a consequence.
- Verdict: not broken. Settling in stages is derivable. The price is R65.

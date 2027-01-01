# RESULTS

What we have established, what each result rests on, its limits and what it rules out. Updated in place.
Rule numbers (R…, X…) refer to [RULES.md](RULES.md). Details and checks are in [WORKSPACE/](WORKSPACE/README.md).

**Kinds**

- **Deduction** — follows from the listed rules by argument.
- **Calculation** — worked or checked numerically.
- **Experiment** — agreement with a published measurement.
- **Conjecture** — believed, not shown.

**Overall status so far.** Everything below is standard quantum mechanics, reached by routes that are already known in the literature. "Possibility" and "commitment" motivated the steps. They have not yet forced any of them. No new prediction. No measured constants used.

---

## Established

**1. Simple adding of odds fails.** *(Experiment)*
- Says: opening a second route can lower the odds of arrival at a spot.
- Rests on: R4, R5, R6.
- Limits: the experiment was used to choose the rules, so it earns no credit as a prediction.
- Rules out: X1, "only an amount."

**2. Cancellation needs an opposite.** *(Deduction)*
- Says: odds are never negative, so whatever cancels is not odds. Contributions must be combined first and turned into odds afterwards.
- Rests on: R5, R7.
- Rules out: any picture in which a route carries only a chance.

**3. A sign is not enough.** *(Deduction)*
- Says: a plus-or-minus contribution cannot satisfy R8. Holds with or without linearity.
- Why: a step that keeps size can only keep or flip a signed number, and no such step done twice is a reversal. Without the size condition, a smooth step on a line done twice can never reverse the line either. A random flip, done twice, is not a certain reversal.
- Rests on: R8.
- Rules out: X2.

**4. One angle is sufficient for the two-route delay.** *(Deduction)*
- Says: size plus one direction angle satisfies R8. A quarter turn, twice, is a reversal.
- Rests on: R8, R12.
- Limits: **not shown necessary.** Directions in a larger space also work. Claude overclaimed this in exchange 2 and corrected it in exchange 3 at Allen's prompting.

**5. Same odds, different pattern.** *(Deduction)*
- Says: two patterns can give the same odds for each route alone and differ only in the angle between routes. They then give different odds when both routes are open.
- Rests on: R12, result 7.
- Answers Allen's lead: "Could two patterns give the same odds at every place and still differ in the relationships among the possibilities?" Within this model, yes.
- Limits: shown for routes. Not yet stated for "every place" in a full pattern.

**6. Order alone does not give adding.** *(Calculation)*
- Says: the rule x + y + xy(x + y) ignores order, has a "nothing," and has opposites, yet 1, 1, −1 gives −9 or 1 depending on grouping.
- Rules out: X4.

**7. "Add first" follows from order and grouping.** *(Deduction, using borrowed mathematics)*
- Says: if combining ignores order and grouping, is smooth, has a "nothing," has opposites and does not wrap around, then after relabeling the contributions it is ordinary addition.
- Rests on: R7, R9, R10, R11.
- Limits: conditional on R9, which is on trial. The theorem is quoted from memory and not yet checked against a source (WORKSPACE/REFERENCES.md). Opposites are still supplied by observation.
- Supersedes: X3.

**8. Grouping does not give linearity. Two further assumptions together do, over ordinary numbers.** *(Deduction + Calculation)*
- Says: let contributions add but let a device cube what passes. Grouping holds at every spot; linearity fails. Linearity needs both of:
  - **R15**, devices see only the total;
  - **R19**, whole routes add.
  Together they say (device on the sum) = (sum of device on each). With R10 the device must then act linearly.
- The cubing device against each:
  - cube the **total**: two routes of 1 give 8. Satisfies R15 (a single route carrying 2 also gives 8). Breaks R19 (each route alone gives 1, and 1 + 1 is not 8).
  - cube **each route**: gives 2. Satisfies R19. Breaks R15.
- Rests on: result 7, R10, R15 and R19 (both on trial).
- Limits: gives linearity over ordinary numbers only. A device could still mirror-flip the angle (G1).
- Corrects: X5. **Itself corrected in exchange 6 (X7):** Claude first claimed R15 alone was the missing assumption. Allen checked and found the cubing device satisfies it.

**9. Odds = size squared.** *(Deduction, using borrowed mathematics)*
- Says: with linear mixing, conserved total odds and gradual mixing, the only power rule is the square. Every other power allows only reshuffles and sign or angle changes.
- Rests on: result 8, R13, R14, R16.
- Limits: linearity is essential. Without it any power can be conserved: stretch the weights, rotate, stretch back (checked). For plus/minus contributions the power-rule restriction can be dropped, by a sketch that is not yet a proof. For contributions with an angle it has not been dropped.
- History: stated in exchange 2 without the linearity condition. Corrected in exchange 3.

**10. Pairs fix the triple.** *(Deduction + Experiment)*
- Says: with three routes, all-three = (sum of the three pairs) − (sum of the three singles). Example: singles 1 each, pairs 2, 2 and 0, so all three must give 1. Simple adding says 3.
- Rests on: results 7 and 9, R6. **Does not need R12.**
- Experiment: a 2010 three-slit photon experiment bounded any extra three-way effect to under 1% of the two-way effect (Sinha et al.).
- Limits: R6 is not exact for real slits. A published analysis argues the three-way term is generally nonzero for realistic slit devices for that reason (De Raedt et al.). So a small measured deviation would not by itself break results 7 and 9.
- Not put in: this rule was not used to choose anything.

**11. Two pairs limit the third — only when a single angle is all that distinguishes the routes.** *(Deduction)*
- Says: singles 1 each, pairs AB = 2 and BC = 2, then AC must be 0 or 4.
- Rests on: R12 exactly, plus results 7 and 9.
- Limits: fails when routes differ in something else. Counterexample with polarization: A horizontal, B vertical, C horizontal with a quarter-turn delay gives 2 for every pair, AC included.
- Experiment: this is the idea of the Peres test (1979) for one angle against a richer three-part one. What the photon version rules out is disputed (Adler). **Open.**
- History: stated too generally in exchange 2. Narrowed in exchange 3.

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

**17. The experimenter never chooses the alternatives directly.** *(Deduction)*
- Says: in the eraser, the experimenter chooses which device the marker meets next. The device responds differently to some alternatives and not others, and that fixes what is settled. "No experimenter choosing" is the ordinary case.
- Rests on: R22.
- Limits: R22 is Claude's reading of R3 and has not been ruled on.

**18. Faint records multiply.** *(Calculation + Experiment)*
- Says: if a route nudges many markers, the overall likeness is the product of the individual ones. 1,000 markers each 99% alike leave 0.004% of the cancellation.
- Rests on: result 12, R17.
- Experiment: fullerene fringes fade progressively as background gas is added, in quantitative agreement with the theory (Hornberger et al. 2003).
- Rules out: the idea that a record must be strong to matter.

**19. Erasing needs every marker.** *(Calculation)*
- Says: cancellation returns in sorted piles only if every marker is read in the blurred way. One unread marker caps what comes back at that marker's own likeness. One unread perfect marker leaves nothing.
- Rests on: result 12, R17.

**20. Only some alternatives survive being recorded again.** *(Deduction + Calculation)*
- Says: let further things respond to "where." A "where" answer, read again after another record, is the same with certainty. A blurred answer is the same only half the time. So only "where" alternatives can pile up independent, agreeing traces.
- Rests on: results 12 and 18, R22, R23.
- For the meteor: the alternatives are "hit here" against "hit there," fixed by what Moon rock, dust and sunlight respond to. The impact is recorded in an enormous number of traces that agree. Any one could be consulted and none needs to be.
- Status: this is the standard account of how definite alternatives are selected (decoherence; Zurek's pointer states and redundant records). Reached here from R22 and R23. Not new.
- Limits: R23 is borrowed.

**21. Given one fact, what must be true of the rest.** *(Deduction)*
- Says: in a pattern of the whole arrangement, traces of the same event are strictly tied. By R20, once one of them is a fact, it must be true that the others agree with it. If the flash arrived from here, it must be true that the impact was here.
- Rests on: R17, R20 in Allen's meaning ("whatever must be true given the fact that occurred").
- Left open, by Allen's ruling in exchange 9: whether this makes the earlier event *actual* retroactively, or only fixes what is true of it (OPEN_QUESTIONS Q14).
- History: stated in exchange 8 as "one commitment settles everything strictly tied to it," with the reduction "the impact is a fact as soon as any one of its consequences commits." That went further than Allen's meaning (X11).

**22. What the rules still do not deliver.** *(Deduction)*
- Says: results 18–20 fix the *set* of alternatives and make undoing ever harder. They do not make one alternative actual, and they never make undoing impossible. Under the rules so far, the meteor's impact is a fact only for all practical purposes. Allen's premise (R3) says more than that.
- Rests on: results 14, 18, 19.
- Consequence: something must still be added: a rule for when a commitment occurs (OPEN_QUESTIONS Q1).

**23. Escape beyond recall is not fixed there and then.** *(Deduction + Experiment)*
- Says: whether a trace is ever brought back depends on what it meets later, far away. Two impacts alike in every local respect could differ only in whether a mirror sits far ahead. So "escaped beyond recall" is not determined by the conditions present when and where a commitment would occur.
- A local form fails too. "Nothing that starts from here afterwards can catch it" is fixed locally by the speed limit. But in delayed erasure the marker is already in flight, a device ahead of it erases the record, and cancellation returns in the sorted counts, even after the other particle has been registered (Kim et al. 2000).
- Rests on: G2 used as a test; results 12, 19.
- Rules out: X10.
- Answers Allen's question in exchange 9: no.

**24. Record-based rules put the fact after its consequences.** *(Deduction)*
- Says: "a count of records" and "a trace has escaped" both define a commitment by consequences it has already had (R22b). Allen's premise has the order the other way: a commitment is "a consequence that can itself have consequences," and every trace might disappear while "it will still have happened."
- Rests on: R3, Allen's distinction in exchange 9.
- Correction: Claude's meteor account in exchange 8 had this backwards. The many traces explain why cancellation is gone and which kind of alternative is in play. They do not explain why the impact is a fact.
- Consequence: results 18–20 stand as results about cancellation and about the set of alternatives. They are not an account of commitment.
- Narrowed in exchange 10 by Allen: "something being capable of consequences doesn't necessarily exclude previous interactions contributing to its commitment." So what is excluded is a fact depending on what comes *after* it. Interactions before and at the commitment may contribute. A count of responses made up to that moment is not excluded by this result.

**25. What a rule for commitment must now satisfy.** *(Deduction, conditional)*
- Says: three conditions.
  1. Fixed by conditions when and where it occurs (G2, if Allen adopts it).
  2. Depends on what the alternatives are capable of, not on what happens afterwards (R22a). *Corrected in exchange 10:* first written as "not on traces already made," which was too strong. Previous interactions may contribute.
  3. Not triggered by a single response, since one marker's response can be erased (result 13).
- What survives: some local measure of *how much* difference the alternatives are capable of making, there and then. A meteor striking rock: enormous. One photon's polarization turned by a plate: tiny. The earlier "count" and "size" candidates merge into this.
- Status: standard quantum mechanics contains no such rule. Any definite version would be a prediction that differs from it. Proposals of this type exist. One, tying the rule to gravity with no new number, has been tested underground, and its natural parameter-free version was ruled out (Donadi et al. 2021); whether that touches the underlying idea is disputed.
- Limits: conditional on R24 (formerly G2), now on trial. No measure has been proposed from within the picture.

**26. Irreversible, independent of the future, and entirely local are three different things.** *(Deduction)*
- Says: Allen's three propositions (exchange 10) are logically separate.
  - **Entirely local implies independent of the future**, since the future is not among the conditions present there and then.
  - **Independent of the future does not imply entirely local.** A fact could depend on distant present conditions, or on earlier interactions whose effects are now elsewhere.
  - **Irreversible is independent of both.** It is about what can be done afterwards, not about what fixed the fact.
- Examples from this investigation:
  - Escape beyond recall, strong form: irreversible by definition; not independent of the future; not local.
  - Escape, local form: local and independent of the future; but the "facts" it names can be undone (delayed erasure).
  - A threshold rule such as R25: local and independent of the future by construction; irreversible only by stipulation.
  - Standard quantum mechanics with no commitment rule: nothing is strictly irreversible.
- Rests on: definitions only.

**27. What differs at the plate and at the detector.** *(Deduction)*
- Says: not the photon's eventual consequences. A single photon could determine something enormous, and that is as true at the plate as at the detector if a detector lies ahead. That potential depends on what is downstream, so it is not local.
- What differs locally:
  - **Plate.** The plate comes out the same whichever alternative the photon carries. The difference stays in one carrier, the photon itself.
  - **Detector.** The difference is copied into a very large number of charges, each of which alone tells the alternatives apart. Stored energy powers the copying, and earlier interactions put that energy there.
- So the capacity for consequences is not the photon's alone. It belongs to the photon together with its immediate surroundings.
- Rests on: R22a, R24; ordinary facts about wave plates and avalanche detectors (figures from memory).
- Fits Allen's qualification: previous interactions (the charging of the detector) contribute.

**28. The multiplicity rule tested against a third case.** *(Experiment)*
- The rule (R25), held fixed: commitment when the number of separate carriers, each alone telling the alternatives apart, passes a threshold.
- Third case, not used to choose it: "cat" states in a quantum processor, where the alternatives are "every qubit 0" and "every qubit 1." Every qubit alone tells them apart. A state of 120 qubits has been prepared and its coherence certified (Javadi-Abhari et al. 2025; earlier, 14 ions, Monz et al. 2011).
- Outcome: multiplicity of about 120 does not commit. Cancellation between the alternatives is still there when all carriers are brought together.
- What this is worth:
  - **A bound.** The threshold is above about 120.
  - **No credit.** With a free threshold the rule could have absorbed either outcome.
  - **Not refuted.** A threshold of a few would have been. Nothing forces a finite threshold at all: every experiment so far is consistent with no commitment rule.
- What it shows about the quantity: count alone may be the wrong thing. In a detector each carrier makes more.
- Rests on: R25, R24, result 19.
- **Corrected in exchange 11**, after Allen asked how the state was prepared. Claude had written that in the processor "the carriers are held isolated and stay 120." Checked against the paper:
  - One root qubit is put in superposition. Gates then pass the distinction outward along the chip's couplings, breadth-first, through 18 layers. So the distinction **was multiplying during preparation.** Each step is an outside gate.
  - The root qubit was disentangled early and re-entangled only in the final layer. Carriers can be taken out and put back.
  - Runs flagged by error checks were discarded; 28% were kept. The checks do not detect the kind of error a commitment would be.
  - Fidelity 0.56 means the relationship between the alternatives survived in part, not in full.
- So the bound is narrower than first stated: a rule that commits **every time** below about 120 carriers is ruled out. A rule that commits with some chance is not (OPEN_QUESTIONS Q21).

**29. Multiplying, even while under way, did not commit.** *(Experiment)*
- Says: in the 120-qubit preparation the distinction passed from 1 carrier to 120 over 18 layers and the relationship between the alternatives was still demonstrable afterwards.
- Rests on: the paper's description of the preparation (Javadi-Abhari et al. 2025).
- Limits: every step was an outside gate. Says nothing about multiplying by the carriers' own interactions. See 30 and 31.

**30. A distinction that multiplies through a system's own interactions need not commit.** *(Calculation)*
- Says: take a seed and N other carriers with one fixed interaction that is never switched: if the seed is "on," each other carrier turns. At time T all N carry the distinction and each alone tells the alternatives apart. At 2T the same interaction has undone it and cancellation on the seed is complete again. Holds for any N (checked to 120).
- A nearest-neighbour chain behaves less cleanly but the same way: with 4 sites the seed's cancellation falls to zero and later returns to 93% with nothing done from outside; with 8 sites, to 44% within the time examined. A finite closed system keeps coming back.
- Rests on: results 7–9 (adding, linear mixing, the square) applied to the whole system as one arrangement (R17).
- Answers Allen's question in exchange 11 ("Would that necessarily commit?"): **no.** Nothing in the rules so far makes it commit. A rule that says it does is an addition, and it would predict that the return at 2T fails.
- Limits: calculation only. The clean case is a star, not a chain.

**31. Fourth-case test of "commits once it is multiplying by its own interactions."** *(Experiment)*
- Candidate (X12), fixed first: a distinction commits once it is being multiplied by the carriers' own interactions, whatever the count.
- Case, fixed by its structure before checking the paper: many separate carriers whose mutual interactions create the two alternatives, then a check of the relationship between them.
- Predictions: the candidate says the relationship is gone. The plain count (threshold above 120) says it is intact. So does standard quantum mechanics.
- Outcome: 20 atoms in a Rydberg array. The alternatives "0101…" and "1010…" arise through the atoms' own blockade interaction under a uniform laser pulse, and parity oscillations demonstrate the relationship (Omran et al. 2019).
- Verdict: **the candidate fails.**
- Caveats:
  - A uniform outside drive acted throughout, and addressing beams were used on particular sites. It is not a case with no outside influence at all. No laboratory case found is.
  - Claude knew this experiment existed. "In advance" means only that the candidate's wording and prediction were fixed before the paper was checked.
  - 20 is below the count's bound, so the plain count is not tested by this case.

**32. What kind of rule is left.** *(Deduction)*
- Says: with R26, a rule for commitment cannot look to the future. "Is multiplying" has failed (31).
- **Corrected in exchange 12.** Claude first concluded that what remains is "a threshold, or a chance, on some present amount." Allen: "independence from the future doesn't necessarily imply a threshold or a chance based on some present amount. Keep other possibilities open." He is right. R26 excludes one thing and selects nothing. Rules it leaves open include ones that depend on:
  - earlier interactions and how they accumulate;
  - present conditions elsewhere (if R24 fails);
  - the *structure* of the alternatives and not any amount (R28 is an example);
  - the kind of interaction and not how much of it;
  - many small commitments, each settling little (R27 is an example).
- Cost of the candidates so far: each needs a number that nothing in the picture supplies. Left open at Allen's direction.
- Rests on: R26, results 28–31.

**33. When a sharp rule for several alternatives is consistent.** *(Deduction, using borrowed mathematics)*
- Says: suppose a rule keeps some pairs' relationships in full and cuts the others. The whole pattern stays consistent, meaning no way of reading the arrangement gets negative odds, exactly when "kept" is transitive: if A–C is kept and C–B is kept, A–B must be kept. Then the alternatives fall into blocks.
- A test that needs no threshold value: the rule is consistent at **every** threshold exactly when the counts are tree-like, meaning that among any three alternatives the two largest counts are equal.
- Rests on: results 7 and 9; the Schur product theorem (from memory).
- Checked: agreement in all 22,230 random cases tried; all 1,014 tree-like arrangements consistent at every threshold.

**34. The sharp pairwise count fails for three alternatives.** *(Calculation)*
- Arrangement: two detectors, each responding weakly with n carriers. A: left fired. B: right fired. C: neither fired.
- Counts: A–B differ in 2n carriers. A–C and B–C differ in n each. Not tree-like.
- For any threshold above n and up to 2n, the rule cuts A–B and keeps A–C and B–C. Starting from equal odds with every relationship intact, one way of reading the arrangement (C against A and B together) then has odds of −14%.
- For every threshold of 2 or more there is such an arrangement. So the failure does not depend on the threshold's value.
- Answers Allen's questions in exchange 12: different pairs **do** reach the threshold independently; the whole pattern is then **not** consistent; and this **can** be tested without knowing the threshold.
- Rules out: X14 (R25 as stated).

**35. What survives the three-alternative test.** *(Calculation)*
- **Gradual, carrier by carrier.** If each telling carrier reduces a pair's relationship by a fixed factor, the whole pattern is consistent for any number of alternatives (4,000 random arrangements, never a negative value). This is how ordinary records behave (result 18). Turned into a commitment rule it becomes R27: commitment one carrier at a time, by chance.
- **Blocks.** Committing only between blocks (R28) is consistent at any threshold. In the two-detector case it gives either three separate blocks or one block, never the inconsistent in-between. Cost: an unlikely in-between alternative holds everything together.
- **Rejected repair.** Removing one of a pair that passes, and leaving the third, changes the third's odds from 1/3 to 1/2.
- Limits: consistency only. Neither survivor has been tested against experiment.

**36. An isolated thing is not repeatedly committing to a location.** *(Experiment)*
- Says: if location were settled at a steady rate while two routes are held apart, cancellation would fall off as the expected number of settlings grows: one settling leaves 37%, three leave 5%. Cancellation is seen after long flights with widely separated routes.
- Experiment: atoms with wave packets separated by up to 54 cm for about a second still interfered, with 28% contrast (Kovachy et al. 2015). Electrons arriving one at a time build up two-slit fringes *(from memory)*.
- Limits: the reading of the half-metre experiment as a superposition has been challenged in print and defended by its authors. The bound is on location settled finely enough to tell the routes apart. Coarser settlings are not excluded.
- Rules out: persistence as frequent recommitment to location.

**37. Under R22 an isolated pattern has nothing available to settle.** *(Deduction)*
- Says: R22 takes the alternatives of a commitment to be those the surroundings would respond to differently. An isolated electron has no surroundings responding. So between preparation and detection there is no alternative on offer. Its persistence cannot consist of commitments.
- Rests on: R22 (on trial).
- Tension: R27 (carrier by carrier, by chance) would have to act without surroundings, or not act on isolated things at all.

**38. Existence can be settled without location.** *(Deduction)*
- Says: the preparation is a fact, for example that the source fired. By R20, whatever must be true given that fact is settled. That there is one electron of this kind must be true. That it is at any particular place need not be. So existence is settled once, at preparation, with location left open.
- Committing to "it exists" again later, where "it exists" has no rival, settles nothing and changes nothing: the odds at every spot are exactly as before (checked). Such commitments are allowed, idle and undetectable.
- Rests on: R20 in Allen's wording, R29, result 16.
- Bears on G3, which Allen asked to keep open: supported.

**39. What persists is the pattern and its conserved total.** *(Deduction)*
- Says: between preparation and detection,
  - what is **settled** is the preparation fact and what must be true given it: one electron, of this kind;
  - what is **open** is the pattern: where it could be found and the relationships among those possibilities, mixing gradually;
  - what is **conserved** is the total: one electron's worth of possibility, neither more nor less.
- Rests on: R14, R20, R29; results 7–9.
- Credit: R14 was brought in to fix the square rule. Here it does a second job with nothing adjusted. One assumption, two jobs.
- **Corrected in exchange 14.** The credit is R14's, conservation of total probability. Claude had called it "your conservation hunch." Allen: conservation of total probability, conservation of possibility and persistence of a particular pattern have not been shown to be the same. See result 41. Also, "what persists is the pattern" ran together two things: that the electron's existence stays certain (R14 with R29) and that it is the same pattern throughout (which rests on other rules).
- Status: this is standard physics (the conservation that goes by the name unitarity does both jobs there too). A familiar result by our route, not a new one.
- Limits: R29 is borrowed. "Between" uses laboratory time (R4); see OPEN_QUESTIONS Q27.

**40. Where existence is open, settling it is a real act.** *(Calculation + Experiment)*
- A third case, not used above: something whose continued existence in a condition *is* open, because it can change or decay.
- Calculation: settle "has it changed yet?" N times, evenly, during a change that would otherwise complete. The chance that it never changed is 0% for N = 1, 53% for 4, 86% for 16, 96% for 64. Settled without pause, it would never change.
- Experiment: frequent checking held back a driven transition in trapped beryllium ions, in good agreement with calculation (Itano et al. 1990). In a truly unstable system, repeated checking during the brief early period either suppressed or enhanced the decay, depending on how often (Fischer et al. 2001).
- So: settling existence has consequences when existence is open, and nature is not doing it without pause, or nothing would decay.
- Limits: for ordinary spontaneous decay the early period is extremely short, so re-settling at any slower pace would leave no mark. The experiment excludes only continual re-settling.
- Rules out: persistence as continual recommitment to existence.

**41. Three things that are not the same.** *(Deduction + Calculation)*
- Allen's three (exchange 14), and what each rests on:
  - **Conservation of total probability (C1).** The odds over all alternatives add to the same total. This is R14.
  - **Conservation of possibility (C2).** Allen's hunch. Not defined. Nothing below is claimed to be it.
  - **Persistence of a particular pattern (C3).** The pattern at detection is the one prepared.
- How C1 and C3 differ:
  - A pattern does not stay the same in flight. Its relationships change (result 42). So C3 cannot mean "unchanged." It can mean that the pattern remains one pattern, traceable step by step to the one prepared. That needs gradual linear mixing (R15, R19) and isolation, not just C1.
  - A commitment keeps C1 (the odds still total 1 afterwards) and breaks C3 (the pattern is narrowed to what became actual).
- A deduction linking them part-way: if a gradual *linear* mixing conserves the total for **every** pattern, it also conserves the likeness between any two patterns. Different patterns stay exactly as different as they were. Checked: 2,000 such mixings changed no likeness. A mixing that conserves only one pattern's total need not.
- At a commitment that fails: two patterns of likeness 0.05 both committed to the same alternative end up identical. Two possibilities have become one.
- So three candidate meanings for "possibility is conserved," **none adopted**:
  1. the total of the odds stays fixed (C1): holds in mixing, and trivially across a commitment;
  2. distinctness is conserved, nothing merges or splits: holds in mixing, fails at a commitment;
  3. something that would remain if all becoming ceased, as Allen pictures: not formulated.
- Rests on: R14, R15, R19; results 7–9.

**42. A pattern can change without anything becoming actual.** *(Experiment, already in hand)*
- Says: yes. Increase a delay in one route and the odds at the spot slide smoothly from high to zero, with nothing committing along the way. That observation is what R8 was built on.
- What changes: only relationships among the pattern's possibilities, and with them where a later commitment is likely. If the whole pattern turns together, no odds change at all (checked: 0.115 before and after). Unequal turning changes them (0.115 to 0.040).
- What does not happen: nothing becomes actual. In Allen's terms there is change without becoming.
- Rests on: R8, R12.

**43. What "change" can mean for a pattern with no time of its own.** *(Deduction + Calculation)*
- Three readings. All give the same odds for everything. They differ in what they say is going on.
  1. **Borrowed time.** The pattern is described as a function of laboratory time (R4). The time is supplied from outside.
  2. **A relation between two facts.** The pattern does not change. It is one standing relation from the preparation fact to possible later facts, and the odds of a later fact depend on how it is separated from the earlier one. "It changes" is shorthand for "a commitment further off has different odds."
  3. **A relationship inside a larger pattern that does not change.** Tie the electron to a clock in one pattern of the whole arrangement (R17). Calculation: the whole pattern is exactly unchanged by "clock advances and electron steps together," yet the odds of finding the electron as it started, given the clock reads 0, 1, 2, 3, 4, are 100%, 85%, 50%, 15%, 0%.
- Readings 2 and 3 need no time for the isolated pattern. In both, a time is fixed only when something becomes actual: the later fact in 2, the clock's reading in 3. That agrees with Allen's hunch that time comes from becoming, without equating turning with becoming.
- Status: reading 3 is a known proposal (Page and Wootters), illustrated in the laboratory with two photons, one used as the clock (Moreva et al. 2014).
- Limits: observation cannot choose among the three. No reading has been adopted.

**44. The budget in known physics is between travel and turning.** *(Deduction)*
- Says: in established physics, what shares a budget with travel is the turning of a pattern's angle along its route, not becoming. At rest all of the budget goes to turning. At the speed of light none does.
- Allen does not equate turning with becoming, so his picture, "travel and becoming as sharing a budget," is not yet this.
- Where becoming does follow the budget: in a clock. Each tick of a real clock is a fact, and the ticks are paced by turning. A moving clock turns less and so ticks less. For an isolated electron there is turning and no becoming.
- So what can be said so far: turning shares a budget with travel; becoming inherits that budget only where commitments are happening and are paced by turning.
- Rests on: R30; known behaviour of clocks.

**45. The budget rule tested on a case not used to choose it.** *(Calculation + Experiment)*
- The rule (R30), held fixed: turning along a route = (mass × c² ÷ ħ) × √(time² − distance² ÷ c²).
- Chosen from: moving clocks run slow by the factor √(1 − v²/c²); a thing with mass turns even at rest.
- Test case: the wavelength of matter. Compare the turning along neighbouring routes; the distance over which it differs by a full turn is the wavelength.
- Prediction for an electron given 54 volts: 1.67 ångström.
- Experiment: Davisson and Germer (1927), nickel crystal, spacing 2.15 ångström, strongest reflection at 50°: 1.65 ångström.
- Also follows: light, having no mass, does not turn along its own route.
- Credit and its limits: the wavelength was not put in. But this is de Broglie's own argument of 1924, the rule is borrowed whole from relativity, and it uses three measured numbers. A familiar result by a known route. One rule, three jobs (clocks, mass, matter waves).
- Limits: says nothing about becoming. Takes space and time for granted.

**46. All change without becoming is unequal turning.** *(Deduction, using borrowed mathematics)*
- Says: by R31, any steady mixing of a pattern is the same as its components each turning at its own rate. If all components turn at one rate, the whole pattern turns together and nothing observable changes (result 42). So whenever a pattern changes with nothing becoming actual, the cause is that its components turn at different rates.
- Rests on: R31; results 7–9, 42.
- Consequence: a thing that can change by itself must have more than one turning rate. A thing with a single rate cannot change at all.

**47. An unstable thing is a pattern with a spread of turning rates.** *(Deduction + Calculation)*
- Says: a stable thing has one turning rate, and its survival stays at 100% however long one waits (checked). An unstable thing's pattern has a spread. Its components drift out of step, and the odds of finding it as it was fall away. With the natural bell-like spread the fall is the familiar steady decay, with lifetime = 1 ÷ spread (checked: 50.2 against 50.0).
- Rests on: result 46, the square rule (result 9).
- Not derived: *why* a given thing has a spread, or how wide. The lifetime at rest is a measured input.
- **Corrected in exchange 16.** Allen: "Unequal turning alone can also produce a stable oscillating pattern." Right. "A spread of turning rates" was too loose. Two rates give an oscillation that never ends. Decay needs a *continuous* spread. See result 51.

**48. Lifetime against speed, from the turning rule alone.** *(Calculation + Experiment)*
- The question (Allen, exchange 15): "Can we account for its changing lifetime without independently specifying that its decay follows proper time?"
- **Yes.** Nothing was specified about decay and speed. What was used:
  - decay is components drifting out of step (result 47);
  - each component turns according to R30, with its own constant (R33), along the same route (R32).
  Then every component's turning is slowed by the same factor √(1 − v²/c²), so they drift out of step more slowly by that factor, and the lifetime is longer by 1 ÷ √(1 − v²/c²).
- Calculation: lifetime relative to rest at 0.3, 0.6, 0.9, 0.99 and 0.9994 of light speed comes out 1.048, 1.250, 2.294, 7.089, 28.87. Identical to 1 ÷ √(1 − v²/c²) in each case.
- Experiment, not used to choose R30: muons circling in a storage ring at 0.9994 of light speed. Predicted 2.197 × 29.33 = 64.44 microseconds. Measured 64.419 ± 0.058 for positive muons. The dilation factor agrees to about two parts in a thousand (Bailey et al. 1977).
- Credit: R30 was fixed from clocks and mass and had already passed the matter-wavelength test. This is a second case it was not chosen from, and it concerns the timing of an actual event.
- Rests on: R30, R31, R32, R33; result 47. Measured input: the muon's lifetime at rest.

**49. Limits of result 48.** *(Deduction + Calculation)*
- **Is it circular?** R30 was chosen from "moving clocks run slow." If decaying particles were counted among those clocks, the test would be circular. The clock evidence meant is clocks that count turning directly, such as atomic clocks. Decay is a different kind of thing: an actual event. Stated so the dependence is visible.
- **Same route or same push?** If the components are given the same momentum instead of the same route, the lifetime differs slightly from the exact factor. With the spread exaggerated to 2% of the mass the difference is about 0.3%. For the muon the spread is 3 × 10⁻¹⁸ of the mass, so the difference is far beyond measurement. The choice does not matter in practice. It was a choice.
- **The ring.** The muons circled. Applying R30 needed "turning adds up along the route" (R32). The measured lifetime in the ring matches, which supports that addition.
- **Not explained:** the lifetime at rest; why muons are unstable; the moment of any single decay, which is a matter of chance.
- **Status:** this is how established physics accounts for it too. A familiar result by our route.

**50. The timing of what can become actual follows the budget.** *(Deduction)*
- Says: becoming is not turning (G4). But the *odds of when* a change can become actual are set by components drifting out of step (results 46, 47), and that drift obeys the budget rule. So the timing of actual events inherits the budget, not only in clocks but wherever a pattern changes by itself.
- On Allen's "perhaps" (G5): supported in this form. Unequal turning sets how soon a commitment to "it has changed" becomes likely. Not every turn is a commitment. Turning that is equal across a pattern never leads to one.
- The extreme case: something with no mass does not turn along its own route. Nothing about it can change in flight, so nothing about it can become actual in flight. In Allen's terms: all travel, no becoming.
- A known consequence of the same kind: neutrinos change type in flight, and that is taken as showing they have mass (Nobel Prize 2015). Under results 46 and R30 it has to be so.
- What remains outside the budget: the commitment itself. The rule gives the odds of when. That one alternative then becomes actual, and exactly when, is not given.
- Rests on: R30–R33; results 46–48.

**51. Changing, decaying and becoming actual are three things.** *(Calculation)*
- **Changing.** Two components with different turning rates: the odds of finding the pattern as it started go 100%, 54%, 1%, 39%, 98%, 67%, … and never settle. A stable oscillating pattern.
- **Decaying.** A continuous spread of rates: 100%, 38%, 14%, 5%, 2%, 1%, 0. It falls away and does not return.
- **Becoming actual.** Neither. Both of the above are changes in a pattern. A decay is a fact only once something commits.
- Rests on: results 9, 46.
- Corrects: result 47.

**52. What fixes light's route.** *(Deduction)*
- The difficulty: R30 gives light zero turning along every route. It cannot choose among them.
- What does: light carries its source's angle unchanged (R34). Two routes with different travel times deliver the source's angle from different moments, and the source turns in between. Contributions from neighbouring routes add (result 7). They agree, and reinforce, only where the travel time does not change from one route to the next. Elsewhere they cancel.
- So light takes the route of **stationary travel time.**
- Rests on: R34; results 7, 9; that the source turns steadily.
- Status: this is Fermat's principle, reached from "add first." Familiar.

**53. Matter's route, and falling, from slowed turning.** *(Calculation + Experiment)*
- By the same reasoning, matter takes the route along which the turning does not change from one neighbouring route to the next: stationary turning.
- With R36, a thing thrown up and caught two seconds later has its greatest turning on the route with acceleration 9.81 m/s². That is free fall. (R36 was chosen to give this. No credit.)
- Not used to choose R36: a clock raised 33 cm should run faster by 3.6 parts in 10¹⁷. Clocks less than a metre apart in height have been seen to differ (Chou et al. 2010).
- Rests on: R30, R36.

**54. Working backward from the bending of light.** *(Calculation + Experiment)*
- Observed: starlight grazing the Sun is bent by 1.75 seconds of arc.
- For the route of stationary travel time to bend that much, light near a mass must be slowed, as judged from far off, by the fraction 2GM ÷ (r c²).
- R36 alone, slower turning near the mass, supplies GM ÷ (r c²). **Exactly half: 0.875 seconds of arc.** This is the value Einstein obtained in 1911 before doubling it in 1915.
- So space must supply the other half: more distance near the mass, by the same fraction (R37). Either quality alone gives 0.876; both give 1.751.
- **Qualities needed:** (1) turning slower nearer a mass; (2) more distance nearer a mass; (3) the two equal in size.
- Credit: none for the bending. It was used to choose R37.
- Rests on: R34, R36, R37; result 52.

**55. The extra travel time of light passing a mass.** *(Calculation + Experiment)*
- The rule held fixed: R36 and R37 as chosen.
- Prediction: a radio signal from Earth to a craft 8.43 times as far from the Sun, passing at 1.6 solar radii, takes 262 microseconds longer there and back than it would with no Sun. With R36 alone it would be 131.
- Experiment: radio links with the Cassini craft in 2002 agree with the full value to about 2 parts in 100,000 (Bertotti et al. 2003).
- Credit and its limits: the delay was not adjusted. But the bending and the delay both read off the same slowing of light. In the standard description both are proportional to one number. So this is one rule confirmed in a second way, not two independent successes.
- Rests on: R34, R36, R37.

**56. Difficulties met with clocks, space and gravity.** *(Deduction)*
- Recorded because Allen asked whether a fresh attempt meets them.
  1. **The turning rule is silent for light.** A new rule was needed (R34).
  2. **Slower turning alone gives exactly half the bending.** The whole of ordinary falling, and the whole of the clock effect, come from the time quality. Half of light's bending does not.
  3. **The space quality cannot be felt by slow matter.** Only light fixes it. So it had to be chosen from the very observation we wanted to explain.
  4. **Nothing makes the two qualities equal.** In established physics the equality belongs to general relativity and fails in rival theories. In our rules it is a coincidence.
  5. **"Slower near a mass" needs a far-off standard.** Measured on the spot, light always moves at c and clocks tick normally. The slowing appears only when near and far are compared. If time comes from becoming, it is unclear whose time the comparison uses.
  6. **Why a mass does this, and why as 1 ÷ r, is untouched.** G and the mass are supplied.
  7. **Only the first step.** The rules are fixed to first order in GM ÷ (r c²). The slow turning of Mercury's orbit needs the next order, which nothing here supplies.
- Claude cannot compare these with difficulties met in earlier work, which it has not seen.

**57. The earlier rules allow space to gain twice, or half, what turning loses.** *(Calculation)*
- Allen's question (exchange 17): "Could the earlier rules accommodate space gaining twice what turning loses, or half as much?"
- **Yes.** Nothing in R30–R36 ties the space quality to the time quality. Falling and clock rates depend on the time quality only, so they are the same in every case. Only fast things tell the cases apart:

| space gains | bending at the Sun's edge | Cassini delay, there and back |
|---|---|---|
| none of it | 0.876″ | 131 μs |
| half of it | 1.313″ | 196 μs |
| all of it | 1.751″ | 262 μs |
| twice it | 2.627″ | 393 μs |

- Observation picks "all of it," to 2 parts in 100,000. The rules do not.
- Rests on: R30–R37.

**58. A held-still clock is slowed exactly as a clock moving at the fall speed.** *(Deduction + Calculation)*
- Says: let a thing fall freely from rest far away, along the route of stationary turning. When it passes a clock held still at some depth, compare two factors: how much the held-still clock is slowed relative to far off, and how much the motion budget would slow a clock moving at the speed with which the faller goes by. They are equal.
- This holds for any form of the time quality. Checked for three forms: 0.895322 against 0.895322; 0.900898 against 0.900898; 0.905739 against 0.905739.
- Why: along a route of stationary turning one quantity is conserved, and the equality is that conservation written out.
- Significance: **this was not put in.** The slowing chosen to give falling (R36) turns out to be exactly the slowing of motion at the speed the falling produces. In that sense the budget of motion and the time quality of gravity already have one cause.
- Rests on: R30, R32, R36.

**59. What "one cause" would give.** *(Deduction)*
- If a held-still thing is like a moving thing in every respect (R38), its rods along the direction of fall are shortened by the same factor that slows its clocks. Shortened rods mean more of them fit, so there is more distance, by exactly as much as turning is slowed.
- The equality would then come from the budget of motion itself, where travel and turning share one total and rods and clocks change by one factor. Twice or half would be excluded.
- This answers Allen's question in the affirmative **if** R38 is granted: the relation between travel and turning in motion, and between distance and turning in gravity, would be the same relation.
- Rests on: R38, result 58.

**60. Breaking it.** *(Deduction)*
- **As a derivation, it breaks.** Take a uniform pull with no mass, as in a rocket under steady thrust. Clocks at different heights run at different rates there, and result 58 holds. The one-cause reasoning would then give shortened rods and stretched space. But in that case space is not stretched. Same premises, wrong conclusion.
- So the equality does **not** follow from the budget of motion plus falling. It needs a further clause: the frames that see plain space are those falling from rest *far from all masses.* Near a single mass there is such a family. In a uniform pull there is not.
- That clause is an assumption. It also leans on a far-off plain region, the same dependence as difficulty 5 in result 56.
- This is known. The idea is the Lenz–Schiff argument, and the uniform field is Rindler's 1968 counterexample to it. There are also consistent rival theories in which freely falling things behave normally and space gains a different amount.
- **Verdict:** R38 excludes "twice" and "half" only by assuming something equivalent to "space is plain for the fallers." It is a postulate that packages the two qualities as one. It is not an independently forced exclusion. The equality stays marked as fitted to observation.

**61. A test of the one-cause form that was not used to choose it.** *(Calculation + Experiment)*
- R38 fixes more than the equality. It fixes the exact form of the slowing: the motion-budget factor at the escape speed, √(1 − 2u), where u = GM ÷ (r c²). The first-order rules could not tell this from other forms that agree for falling and for clocks.
- The slow turning of Mercury's orbit depends on that form. Calculated, in seconds of arc a century:

| turning slowed by | space gains none | half | equal | twice |
|---|---|---|---|---|
| motion budget at the fall speed, √(1 − 2u) | 28.65 | 35.82 | **42.98** | 57.31 |
| the plain fraction, 1 − u | 21.49 | 28.65 | 35.82 | 50.14 |
| exponentially, exp(−u) | 14.33 | 21.49 | 28.65 | 42.98 |

- Observed excess: 42.98, known to about a tenth of one percent.
- The one-cause entry is the bold one. The other entry that reaches 42.98 (exponential with twice) is excluded by the bending of light.
- Credit: the form was fixed by "motion at the escape speed" before Mercury was computed. Mercury was not used to choose it.
- Limits: it needs part (c), that the fall speed is exactly Newton's. Claude knew that established physics gives 43 and that this form reproduces it, so "not used" means only that the rule's wording was fixed first.
- So R38 is broken as a derivation (result 60) and yet, taken as a postulate, passes a test it was not chosen from.

**62. What constitutes distance.** *(Deduction)*
- In the rules so far: **nothing does.** Distance was taken for granted with the laboratory (R4) and then used in the budget rule (R30).
- The one thing the rules can offer (G7, not adopted): light travels without turning, so it can serve as the standard of pure travel. Then the distance from here to there is the time light takes there and back, counted in turns of a clock kept here, halved. Distance becomes a count of turning, in the same currency as time.
- What that would do:
  - The budget rule becomes a statement in one currency: turning along a route = √((time)² − (light-time distance)²).
  - Rods agree with it, because the sizes of atoms are set by turning rates. *(Borrowed.)*
  - "More distance near a mass" gets a meaning that needs no far-off ruler: the distance between two rings around the mass is more than their circumferences would imply.
- What it does not do: it presupposes that "here" and "there" are already different places. It says how far apart, not why there are places, directions or three dimensions.
- In Allen's terms, offered and not adopted: distance is how much must turn here before possibility that set out comes back from there.
- Status: this is how the metre is defined in practice. Not new.

*Results 63–65 concern which fallers see plain space. Result 66 concerns why the fall speed is exactly Newton's. Allen asked that the two be kept separate.*

**63. Free against held is not the dividing line.** *(Deduction)*
- Allen's picture (G8): free fall is natural passage, being held still is interference.
- Test: throw a ball upward. At the top of its flight it is free, and for that moment it is at rest beside a thing held there. Clocks and rods depend on how a thing is moving, not on whether it is being pushed. So for that moment the free ball and the held thing have the same clock rate (0.89443 of the far rate, in the strong-field example) and the same rods.
- So "free" does not mean "sees plain space." Free things at one place differ among themselves. What matters is how a thing moves relative to one particular family of free fallers.
- Rests on: R30, R32.
- Consequence: Allen's picture, as stated, does not select the fallers. It needs something that picks one family out of all the freely falling.

**64. Among round families of free fallers, exactly one sees plain space, and it can be picked out far away.** *(Calculation)*
- Take families of things falling straight toward a round mass, each family alike in all directions. For each, compare the distance between two rings around the mass with what their circumferences would imply in plain space:

| family | near the mass | far away |
|---|---|---|
| at rest far away | 1.00000 | 1.00000 |
| moving inward at 0.3 c far away | 0.95394 | 0.95394 |
| moving inward at 0.6 c far away | 0.80000 | 0.80000 |
| dropped from rest at a finite height | 1.02062 | never gets there |
| held still (not falling) | 1.11803 | 1.00000 |

- Only the family at rest far away gives 1 everywhere. The others are not plain **even far away**: things converging from all sides are not at rest with one another, so they do not share a plain space to begin with.
- So the selection can be made without looking near the mass: *take the family that forms plain space far away.* That is the family at mutual rest there. (Its mirror image, moving outward, also qualifies.)
- Rests on: the established description of a round, non-spinning mass. Standard physics (the Martel–Poisson family).

**65. What Allen's picture supplies for the selection, and what it does not.** *(Deduction)*
- **Supplies:** where to look. The standard of plain space is to be found among things in natural passage, not among things held. Combined with "plain far away" (result 64) this picks a unique family, and the criterion does not use the answer near the mass.
- **Does not supply:**
  - that natural passage *keeps* the space plain all the way in. That is the content of R38(b)/R40 and is still assumed;
  - a standard when there is no far plain region, as in a uniform pull;
  - a family at all for a spinning mass. In established physics a spinning mass admits no family of observers whose shared space is plain. So R40 cannot be exactly right in general. For the Sun the difference is far below anything discussed here.
- **A pointer from our own results:** result 58 was derived, not assumed, and it is an identity about exactly this family. A held-still clock's slowing *relative to far away* equals motion-slowing at the speed of the faller *from rest far away*. So for clocks this family was not chosen. R38 asks rods to follow the same family.
- Verdict on Allen's question: his picture, with one addition, gives a reason for *which* fallers. It does not give a reason *why* their space is plain.

**66. Why the fall speed would be exactly Newton's.** *(Calculation + Experiment)*
- Kept separate from results 63–65.
- "The escape speed is exactly √(2GM ÷ r)" is the same statement as: **the inverse-square law holds exactly in the faller's own time**, with distance from the centre read from circumference.
- The law could instead be exact in someone else's terms. Each choice gives a different exact form of the slowing, all agreeing for falling and for clocks:

| the inverse-square law is exact for | form of slowing | Mercury, seconds of arc a century |
|---|---|---|
| a thing in free fall, in its own time | √(1 − 2u) | **42.98** |
| a thing held still, reckoning stretched distance | 1 − u | 35.82 |
| a thing held still, reckoning plain distance | exp(−u) | 28.65 |

- Observed: 42.98.
- So an independent requirement that would do it: *the mass's influence spreads evenly over spheres, with nothing gained or lost in empty space, and the reckoning in which that is exact is free fall's own.* The spreading idea is what the inverse-square law has always expressed. The new content is whose reckoning.
- It is a different assumption from R40. One can hold either without the other.
- Fits Allen's picture (G8): the law is plain for natural passage and distorted for things held.
- Limits: still an assumption. In established physics it is a consequence of the field equations. Claude knew which row would win.
- Rests on: R38, R41; result 61.

**67. Whose clock.** *(Calculation)*
- For R39. At the Sun's edge take two rings around the Sun whose circumferences differ by 2π km. How far apart are they?
  - By light time on a clock **held still** there: 1 km plus 2.12 mm.
  - By light time on a clock **falling past** (from rest far away): 1 km.
  - By a **far-off clock** timing the same hop: no local distance; light appears to take longer by 4.25 parts in a million.
- Three clocks, three descriptions of one situation: stretched space, plain space, slowed light.
- Rests on: R38, R39.

**68. What speed independence asserts.** *(Deduction)*
- Allen's supposition (R42): two things falling straight in, with different speeds, feel the same radial acceleration at the same radius, when radius is read from circumference and each uses its own clock.
- A point found on examining it: for *any* amounts of slowing and stretching, one can invent a radial label for which the pull is the same at every speed. So "there is a label for which the pull is speed-independent" asserts nothing.
- What R42 asserts is that this label **is the circumference radius.** The rings supply a measure of "how far out" that owes nothing to radial rods or to anyone's clock, and the supposition ties the fall to that measure.
- Rests on: R30, R32, R36, R37 in their general form (some slowing, some stretching, each depending only on radius).

**69. Speed independence forces space to gain exactly what turning loses.** *(Deduction + Calculation)*
- Write the slowing as a factor and the stretching as a factor, each an unknown function of radius. Work out the radial acceleration of a free faller in its own time. It has two parts: one the same for all fallers, and one proportional to the square of the faller's conserved energy, which is larger for faster fallers. The second part vanishes exactly when (slowing factor)² × (stretching factor)² = 1 at every radius.
- So speed independence holds **if and only if** stretching is the exact reciprocal of slowing. Not only to first order.
- Checked at one radius, pull in units where Newton's value is −0.010000:

| space gains | from rest far away | arriving at 0.6 c | arriving at 0.9 c |
|---|---|---|---|
| half | −0.012578 | −0.016508 | −0.042368 |
| equal | −0.010000 | −0.010000 | −0.010000 |
| twice | −0.006000 | −0.000375 | +0.036632 |

- Answers the question of exchange 17 ("What independently motivated assumption would exclude those possibilities?"): **this one would.** Twice and half both make the pull depend on speed.
- Rests on: R42, and the general form in result 68.
- Not used: the inverse-square law; plain falling space; "one cause."

**70. Plain falling space, and "one cause," then follow.** *(Deduction + Calculation)*
- Given result 69, build the space shared by the fallers from rest far away. It is plain, whatever the form of the slowing. Checked for four forms, including an arbitrary one: ring ratio 1.000000 near and far in each.
- So the assumption that natural passage keeps space plain (R38(b), R40) is **unnecessary.** It is a consequence of R42.
- Likewise part (b) of "one cause": held-still rods along the radius are shortened by the same factor that slows held-still clocks. Derived.
- Answers Allen (exchange 19): "Does that make the assumption of plain falling space unnecessary?" **Yes.**
- Rests on: result 69; R40 for *which* family.

**71. What speed independence alone does not give.** *(Deduction)*
- It does not give the strength of the pull. With "equal" in place, the pull is the same at all speeds for every form of slowing tried, but its size differs: −0.010000, −0.009000, −0.008187, −0.009750 for four forms.
- So "derive anything from speed independence alone, before requiring the inverse-square law?": **yes**, the exact equality, plain falling space, and the rod half of one cause. **Not** the amount.
- The amount needs R41. With R42 in place R41 is simpler: the pull is one function of radius for all fallers, and R41 says that function is the inverse square. Together they give the form that yields Mercury's 42.98.
- The two assumptions remain separate, as Allen asked.

**72. Trying to break it.** *(Calculation + Deduction)*
- **The rocket, which broke "one cause" as a derivation.** In a uniform pull with no mass there are no rings whose circumference changes with height, so R42 cannot be stated. Reckoned with a held thing's own rods, the pull there does depend on speed (−0.083 at rest, −0.439 at 0.9 c). Reckoned with a suitably chosen label it does not (−0.100 at any speed). Nothing in the rocket says which label is right. So the rocket is **outside R42's scope.** It is not a counterexample, and it is not support either.
- **Whose clock, which radius.** With a far-off clock in place of the faller's own, the pull depends on speed even in the correct case (−0.0032 from rest, +0.0124 at 0.9 c). With held-still rods in place of circumference, likewise. The supposition holds only as Allen worded it.
- **Inside matter.** There it fails. In established physics the product of the two factors changes with depth wherever matter is present, and a faster faller is pulled harder: by about 3 parts in a million more at a thousandth of light speed, 3% more at a tenth. So R42 is a statement about **empty space around a mass**, not about gravity everywhere. ***Corrected in exchange 20 (result 74):*** *"empty space" is too narrow. It also holds around a charge, where a field's energy is present. It fails in ordinary matter.*
- **A spinning mass.** Not round. Out of scope.
- **Is it independent of what it explains?** Only partly. Light is the fastest faller there is, so the bending of light is itself a test of whether the pull depends on speed. R42 turns the bending from something fitted (R37) into something predicted, but the observation that supports R42 is the same one.
- **Is it new?** No. That the two factors are reciprocal exactly when a certain speed-related condition holds is known; the usual statement is that the circumference radius then advances uniformly along radial light rays (Jacobson 2007).
- Verdict: **not broken** within its scope. Its scope is narrower than "gravity."

**73. Where the gravity rules now stand.** *(Deduction)*
- Before exchange 19: a time quality fitted to falling (R36); a space quality fitted to the bending of light (R37); their equality fitted; "one cause" a postulate that fails as a derivation; plain falling space assumed.
- With R42 and R41:
  - R42 (speed independence) gives the equality exactly, plain falling space, and the rod half of one cause;
  - R41 (inverse square, exact in a faller's own terms) gives the amount;
  - the bending of light, the travel-time delay and Mercury's orbit then all follow.
- Two assumptions in place of four, each stated in terms of natural passage. The bending is predicted, not fitted.
- What it costs: R42 and R41 are assumptions; R42 holds only in empty space; both were proposed knowing the answers.
- In established physics both are consequences of the field equations for empty space. A familiar result by our route.

**74. The empty-space qualification, corrected.** *(Calculation)*
- Claude's claim in result 72: speed independence "is a statement about empty space around a mass."
- Allen's challenge (exchange 20): "A radial electric field contains energy, yet neutral falling objects still obey speed independence. Interestingly, the inverse-square law then fails."
- Checked, around a mass carrying charge, for a neutral faller at one radius:
  - pull from rest −0.006000; arriving at 0.6 c −0.006000; at 0.9 c −0.006000. **Speed-independent.**
  - the inverse-square value would be −0.010000. **Not inverse-square.**
- So Allen is right on both counts, and the qualification was wrong. Speed independence does not need emptiness. It holds wherever what fills the space pulls back along the radius as hard as it weighs. A radial electric field does. Ordinary matter does not (it pushes, or does nothing).
- This shows the two assumptions are separate in nature, not only in logic: around a charge R42 holds and R41 fails.
- Rests on: the established description of a charged round mass.

**75. A tiny freely falling arrangement, tested at different falling speeds.** *(Calculation)*
- Allen's question (exchange 20): could gravity in empty space redistribute the relationships of space "without producing a net initial expansion or compression of a tiny freely falling arrangement? Test that at different falling speeds."
- Setup: a tiny ball of free fallers, at rest relative to one another, falling radially. Its initial rate of volume change, by its own clock, in units of one millionth; negative means it begins to shrink:

| slowing and stretching | at rest | 0.6 c | 0.9 c |
|---|---|---|---|
| slowing 1 − u, no stretching | 0 | −1250 | −9474 |
| space gains half | +70 | −559 | −4696 |
| space gains twice | −100 | +800 | +6721 |
| equal, slowing 1 − u | −100 | −100 | −100 |
| equal, slowing exp(−u) | −164 | −164 | −164 |
| **equal, slowing √(1 − 2u)** | **0** | **0** | **0** |
| around a charge | −400 | −400 | −400 |

- What follows:
  1. **The test at rest alone settles little.** The first row passes it with no stretching at all.
  2. **The volume change is the same at every speed exactly when space gains what turning loses.** That is R42.
  3. **It is zero at every speed for one case only:** equal, with the inverse-square form. That is R41 as well.
  4. Around a charge it is not zero, because the field's energy is there (−400 is exactly that energy's effect), but it is the same at every speed.
- Rests on: the general form of result 68; R39 with the faller's clock for volume.

**76. The volume rule accounts for both remaining assumptions.** *(Deduction)*
- From result 75, for a round, unchanging situation:

| statement about the tiny arrangement | equivalent to |
|---|---|
| its initial volume change does not depend on its radial falling speed | R42, speed independence of the pull |
| and that change is zero | R41, the inverse-square law, exactly |

- The inverse-square law is now **derived.** "No net volume change" forces the pull to fall off exactly as the inverse square of the circumference radius. The one number left free is the strength, which is the mass.
- The shape still changes: the arrangement begins to stretch along the radius by twice what it is squeezed in each of the two directions across. The sum is zero.
- So one statement replaces two, and through result 73 it yields the equality of slowing and stretching, plain falling space, the bending of light, the travel-time delay and Mercury's orbit.
- Allen's remark about the charge is the same separation seen from here: there the first row of the table holds and the second does not.
- Rests on: R43.

**77. What Commitment Ontology would have to supply to justify it.** *(Deduction)*
- Allen's picture: space consists of the relationships through which possibility passes, and gravity in empty space redistributes them. For R43 to follow from that, the picture would need:
  1. **A count.** Something that says how much "room" a tiny region has, such that it is the volume reckoned by co-falling clocks and light. Why volume, and not length or area?
  2. **A reason it is not changed in empty space.** Redistribution without creation or loss: the relationships near a mass are rearranged (shape) but none are added or removed (volume).
  3. **A reason this holds at every falling speed.** This is where all the power is. At rest alone leaves the stretching of space completely free (result 75, first row). The picture must say there is no preferred state of passage.
  4. **A reason for "initial."** The volume does change later (result 78). The statement is only about how the arrangement begins.
  5. **What changes it where space is not empty.** Around a charge the arrangement begins to shrink. A rule is needed for how much, in terms of what is present, and it brings in a strength constant.
  6. **The general budget rule.** A version of R30 whose qualities may differ from place to place and direction to direction, of which the round case is one instance.
- A possible link, not examined: Allen's conservation of possibility ("becoming actual doesn't consume underlying possibility") is also a statement that something is not used up. Whether it bears on item 2 is open.
- None of these is supplied yet.

**78. Trying to break it.** *(Calculation + Deduction)*
- **The rocket.** R43 needs no rings, so it can be stated in a uniform pull with no mass. There the volume change is zero at every speed and in every direction, and space is plain. Premise true, conclusion true. "One cause" gave a false answer there and R42 could not be stated. **R43 passes.**
- **At rest only.** If the test is made only for arrangements released from rest, a rule with no stretching at all passes. That rule gives half the bending of light and 21 for Mercury. So the falling speeds are essential. Allen's instruction to test at different speeds is what gives the idea its force.
- **"Initial" is essential.** Started at rest in the stretch-and-squeeze pattern, a ball's volume is 0.9999995 of its start after one unit of time, 0.9951 after ten, 0.929 after twenty. It does shrink, but it begins by not shrinking. A reading without "initial" is false.
- **Where space is not empty.** Around a charge the arrangement shrinks from the start. Inside matter likewise. R43 is silent there, by its own wording.
- **A spinning mass.** R43 needs no roundness. In established physics it holds outside a spinning mass too. So it reaches where R40 and R42 could not. *(From memory.)*
- **Is the evidence independent?** No. It is the bending of light and Mercury again. And it was proposed knowing the answer.
- **Is it new?** No. It is the established field equation for empty space, in the plain-language form given by Baez and Bunn: a small ball of freely falling particles, initially at rest with respect to one another, begins with no change of volume in empty space, and one must consider balls with every initial velocity to get the full content.
- **What it stakes.** Because it is that equation, everything the equation says about empty space follows from it, including things not examined here. Any of them failing would break R43.
- Verdict: **not broken.** It passes the case that broke "one cause," and applies where R42 could not be stated.

**79. Where the gravity rules stand after exchange 20.** *(Deduction)*
- One statement, R43, in place of R41 and R42, for empty space.
- R42 keeps a wider reach than R43 in one direction: it holds around a charge, where R43 does not apply.
- Chain of dependence now: R43 → R42 and R41 → equality of slowing and stretching (conditionally derived), plain falling space, "one cause," the exact form of the slowing → bending, delay, Mercury.
- Still assumed, and stated in terms of natural passage: R43 itself. Still supplied: the strength (the mass and G). Still borrowed: the budget rule and its general form.
- Status: this is general relativity in empty space, reached from Allen's question. The contribution of his picture is the form of the statement. The justification of it from possibility and commitment has not been given (result 77).

**80. One cloud sent sideways through the charged example.** *(Calculation)*
- Around a charge, clouds moving radially all gave the same answer (result 75). Allen (exchange 21): "Send one cloud sideways."
- Initial volume change, units of one millionth:

| around a charge | at rest | 0.6 c | 0.9 c |
|---|---|---|---|
| moving inward | −400 | −400 | −400 |
| moving sideways | −400 | −850 | −3810 |

- **The sideways cloud disagrees.** Around a charge the agreement was only among clouds moving along the line of the field.
- Why: an electric field looks unchanged to anything moving along it, and changed to anything moving across it. At 0.6 c across the field, the field seen is 1.25 times as strong with a magnetic part of 0.75 added. So clouds moving along the field cannot tell their speeds apart by it. Clouds moving across it can.
- The same sideways test also sinks the two "equal" forms with the wrong strength law that had agreed radially: −100, −212, −953 and −164, −354, −1609. In empty space with the inverse square: 0 in every case.
- Rests on: the established description of a charged round mass; result 75.

**81. If every arrangement agrees, the common answer cannot vary from place to place.** *(Deduction + Calculation)*
- Allen's supposition (R44), with the requirement of zero dropped: at a given place every freely falling arrangement gives the same initial fractional volume acceleration, regardless of speed or direction. His question: "Can that common answer vary from place to place?"
- **No.**
  - Worked directly for the round case: agreement among radial clouds fixes one relation between the common answer and the slowing. Agreement with sideways clouds fixes a second. The two are compatible only if the common answer has no dependence on radius.
  - In general it is a borrowed mathematical identity that any such geometry satisfies. *(From memory.)* The common answer cannot vary in time either.
- Checked:
  - a mass in a space with one universal number: every cloud, inward or sideways, at rest, 0.6 c or 0.9 c, at three different radii, gives 300;
  - a trial built so that inward-moving clouds agree while their common answer rises with radius (360, 600, 1200): the sideways clouds then disagree at every radius (428, 713, 1425 at 0.6 c).
- So agreement regardless of speed **and direction** leaves exactly one number free, the same everywhere.
- Notable: nothing was assumed about places being alike. "No speed or direction is singled out at any place" forces "no place is singled out."
- Rests on: R44; the general form of the budget rule.

**82. What the distant boundary settles.** *(Deduction)*
- Since the number is the same everywhere, knowing it anywhere fixes it. Far from all masses is where it can be read off.
- If tiny arrangements far away keep their volume (R45), the number is **zero everywhere.** Then R43 is recovered whole, and its "zero" was never a separate requirement. It is agreement plus the boundary.
- If instead distant arrangements all begin to change at one common rate, that rate holds everywhere, including near the mass.
- So the logical order is now: R44 (agreement) → one number → R45 (boundary) → zero → R43 → R42 and R41.
- Rests on: result 81, R45.

**83. With a universal number present, the two gravitational assumptions separate again.** *(Calculation)*
- A mass in a space whose common answer is not zero:
  - pull on a faller at one radius: −0.009000 from rest, −0.009000 arriving at 0.9 c. **Speed independence holds exactly.**
  - the inverse-square value would be −0.010000. **The inverse-square law is slightly off**, by a term that grows with distance.
- So speed independence depends only on agreement. The inverse-square law depends also on the boundary.
- Three situations now separate the two: around a charge (result 74), with a universal number (here), and, the other way, nowhere yet found.
- For the real universe: astronomers report a very small universal rate. Near the Sun its effect on the pull is far below anything measurable. *(From memory; not computed from a checked value.)*

**84. Does anything in the picture independently motivate the agreement?** *(Deduction)*
- A candidate (G9): **where nothing is present, nothing is singled out.** Empty space holds nothing that could mark one falling speed or one direction as special.
- It is the same kind of principle as R9, on trial since exchange 3: "until something commits, neither a route nor a grouping of routes is singled out." There it gave "add first." In both cases a distinction would need something to make it, and nothing has.
- It was tested on cases with different things present:

| what is present | what it singles out | predicted | found |
|---|---|---|---|
| nothing | nothing | all agree | all agree (zero) |
| a universal number only | nothing | all agree | all agree (300) |
| a radial electric field | the line of the field | agreement along the field, not across | −400 along; −850, −3810 across |
| ordinary matter | a state of rest | faster clouds differ | faster clouds are pulled harder (result 72) |

  Four for four. The charged case is the telling one: the principle says in advance *which* clouds should still agree.
- What it does not do:
  - **The mass's direction.** Near a mass, the direction toward the mass plainly matters to a falling cloud: it is stretched that way. Yet its volume change agrees for all clouds. So the principle applies to volume and not to shape. That needs volume to answer only to what is present *at the place*, with a distant mass able to rearrange but not to add or remove. This is the count, which Allen has asked to leave for later. The motivation is incomplete without it.
  - **Its pedigree.** It is motivated at least as much by the budget rule, which has no preferred state of rest, as by possibility and commitment. And established physics uses this very argument: empty space looks the same to every freely moving observer.
  - **Whether it is R9.** The resemblance is of form. R9 concerns routes within a pattern before a commitment. This concerns states of passage where nothing is. One principle or two is open.
- Verdict: there is a motivation of the right kind, already in the picture's own style, and it survives a test it could have failed. It is not yet a derivation.

**85. Trying to break the agreement rule.** *(Deduction)*
- **Is direction really needed?** Yes. With zero required, radial speeds were enough (result 75). With zero dropped, radial agreement alone allows a common answer that changes from place to place. The charge is exactly such a case.
- **Does the charge refute it?** No. The space around a charge is not empty, and R44 is about empty space. The sideways cloud shows the difference.
- **No distant plain region.** Then the number stays open. It becomes one measured input for all of space.
- **Is "zero" then false?** In our universe, very slightly, if the reported universal rate is right. R43 as worded would then be an excellent approximation and R44 the exact statement.
- **Novelty.** None. Agreement is the statement that empty space looks the same to all freely moving observers; the constancy of the number is a standard consequence; the number is the cosmological constant.
- Verdict: not broken. It is weaker than R43 in what it assumes and stronger in what it explains, since the zero comes out as a boundary fact.

**86. Two clouds and a wave: what the existing rules say.** *(Deduction)*
- Allen's setting (exchange 22): a gravitational wave and a light wave, each passing through a region. Both distinguish a direction. Neither needs to be caught there. Two freely falling clouds of neutral, transparent test particles, one moving with the wave and one against it. Do they agree about their initial fractional volume acceleration? The agreement rule R44 is set aside.
- **What allows a difference:** the wave has a direction, and the two clouds move differently relative to it.
- **What would require a difference:** the budget rule. A wave travelling at the limit speed has no state of rest. A cloud moving with it meets it weakly, a cloud moving against it meets it strongly: by the factors (1 − v) ÷ (1 + v) and (1 + v) ÷ (1 − v). At 0.6 c that is ¼ and 4. So **if the wave contributes anything at all to a cloud's volume change, the two clouds must disagree,** by those factors.
- So for a wave at the limit speed it is all or nothing. The clouds agree only if the wave contributes nothing to volume. A common non-zero answer is impossible.
- **Whether it contributes** is what the existing rules must supply. They say what a mass does (R36) and nothing about anything else.
- *Corrected in exchange 23 (result 91).* This entry first said the rules "name one cause of gravity" and so predict zero for both waves. That overstated them. They are silent about light, not against it.
- Rests on: R30, R33, R34, R36, R43.

**87. Checked against established physics.** *(Calculation)*
- Computed for each wave; units of one thousandth; negative means the cloud begins to shrink:

| wave | cloud | volume | stretch across, one way | the other way |
|---|---|---|---|---|
| gravitational | at rest | 0 | +1.00 | −1.00 |
| | with, 0.6 c | 0 | +0.25 | −0.25 |
| | against, 0.6 c | 0 | +4.00 | −4.00 |
| light | at rest | −2.0 | −1.00 | −1.00 |
| | with, 0.6 c | −0.5 | −0.25 | −0.25 |
| | against, 0.6 c | −8.0 | −4.00 | −4.00 |

- **Gravitational wave:** the clouds agree about volume, at zero. They disagree sixteen-fold about shape, exactly by the factors of result 86.
- **Light wave:** the clouds disagree about volume, sixteen-fold at 0.6 c, 361-fold at 0.9 c.
- So the all-or-nothing reasoning of result 86 is right, and the existing rules, read as naming mass alone, would be right about the gravitational wave and **wrong about light.** (They are in fact silent: result 91.) Light does change a cloud's volume though it has no mass and is not caught.
- What decides agreement, then: whether the wave contributes to volume at all. The direction decides nothing by itself.

**88. The smallest assumption found, and what each wave is.** *(Deduction)*
- Needed: a rule for which things change volume. The smallest found is R46: what is **located** at the place changes volume, in the amount the cloud itself reckons; a **rearrangement** of the relationships changes only shape.
- The test for "located" does not mention volume, so the rule is not circular: *could a single thing at that point respond to it?*
  - Light: yes. One absorbing grain at a point can catch it. That these clouds are transparent does not matter.
  - A gravitational wave: no. One freely falling grain feels nothing. Only the relation between two grains shows it.
- In Allen's terms, as he suggested looking: a light wave is possibility passing **through** the relationships of space. A gravitational wave is a pattern **of** those relationships. The first is something in space. The second is space rearranging.
- The same line sorts the earlier cases: a charge's field (one test charge at a point responds: located; volume −400); the tide of a distant mass (one grain feels nothing: rearrangement; volume 0, shape changed).
- With result 86, R46 gives the numbers of result 87: zero for both clouds in the gravitational wave; ¼ and 4 times the resting value for light.
- Rests on: R46, R30.

**89. Trying to break it.** *(Calculation + Deduction)*
- **A gravitational wave carries energy.** It does: it can heat a detector, and orbiting stars lose energy to it. Should it not then count as located and change volume? No, and "initial" is why. A cloud left in the wave's stretch-and-squeeze keeps its volume to begin with and loses it later: 0.99999983 of the start after one unit of time, 0.9983 after ten, 0.973 after twenty. The wave's energy acts on volume through accumulated distortion, not at once. And once a detector catches some of it, that energy is located in the detector and counts like any other.
- **The universal number.** No single grain can respond to it, so by the test it is a rearrangement, and yet it changes volume (result 81). A counterexample to the bare statement. It is the one exception already identified: a number belonging to no place, set by the boundary. R46 is worded to exclude it.
- **Light never at rest.** There is no cloud for which a light wave is at rest. A cloud moving with it sees it weaken toward nothing as its speed approaches the limit (×0.053 at 0.9 c). So there is no preferred cloud, and none is needed.
- **Whose reckoning.** The cloud's own, as in R41. With any other the factors of result 86 would not come out.
- **"Not caught" still counts.** This is the uncomfortable part. R46 makes gravity answer to possibility that is present whether or not anything becomes actual there. For a bright light wave that is established physics. For a single thing whose pattern is in two places at once, whether gravity answers to the whole pattern or to one actual place is not known. Experiments have been proposed that look for entanglement produced by gravity alone between two such things. The picture's own distinction between possibility and commitment bears directly on this, and R46 as worded takes a side. Marked open (OPEN_QUESTIONS Q55).
- **Is it new?** No. It is the established division between the part of gravity fixed at each place by what is there, and the free part that travels and makes tides.
- Verdict: not broken, with one exception built into its wording and one open question it sharpens.

**90. What this does to "nothing present, nothing singled out."** *(Deduction)*
- A gravitational wave passing through a region singles out a direction. All clouds still agree about volume. So G9 cannot mean "nothing whatever going on." It must mean: nothing *located*.
- This also closes the gap noted in result 84: near a mass, the direction toward the mass counts for a cloud's shape and not its volume, because the mass's tide is a rearrangement and the mass itself is located elsewhere.
- What remains open is why volume is the thing that answers to located content. That is the count, on hold at Allen's direction.

---

## Conjectures

None adopted. Candidate ideas are in [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md).

## Withdrawn or narrowed claims

- "One angle is needed" (exchange 2) → narrowed to "one angle is sufficient" (result 4).
- "AC must be 0 or 4" as a general rule (exchange 2) → narrowed to result 11.
- "Only the square conserves odds under gradual mixing" (exchange 2) → true only with linear mixing (result 9).
- "Commitment is what ends the relationship between routes" (exchange 1) → withdrawn (result 13).
- "The bundle clause is the missing assumption for linearity" (exchange 4) → needs R19 as well (result 8).
- "Nothing became actual at the marker" (exchange 4) → narrowed to "nothing that tells the route" (results 13, 16).

**91. Did the earlier rules exclude light as a cause of gravity?** *(Check of the record; a correction)*
- Allen asked (exchange 23). Checked rule by rule.
  - R36 says turning is slower nearer a mass. It does not say *only* a mass.
  - R33 says a thing's mass is its rate of turning at rest. Light has none (R34).
  - R37 to R43 concern the space round a mass, or empty space.
- So the rules **had not addressed** light. Nothing in them excludes it. Claude's statement in exchange 22 that they "wrongly make light gravitationally inert" required reading "a mass does this" as "only a mass does this." That reading was Claude's.
- One earlier case had already shown a cause other than mass: the field of a charge (result 77, volume −400). So the record itself contradicted the narrow reading.

**92. Matter and two beams, from the picture first.** *(Deduction)*
- Allen's setting: cold matter at rest, and two equal light beams passing in opposite directions. Same energy density. No net momentum. One freely falling cloud.
- **R46 alone** says both change the cloud's volume. It does not say how much. If the amount is energy and nothing else, the two arrangements act alike.
- **The budget separates them.** Cold matter spends its whole budget turning. Light spends its whole budget travelling. Nothing else distinguishes the two arrangements, so if the answers differ, this is what they differ by.
- **The rules already contain a weight of this kind,** on the receiving side. A thing passing a mass is deflected by Newton's amount from the time quality, plus its travel share again from the space quality: weight 1 + v²/c². Slow matter, 1. Light, 2. That is the doubled bending of light (result 54).
- **If acting matches responding** (G10, not a rule of ours), the same weight applies to what a thing does. Then: cold matter once, each beam twice, and the cloud among the beams begins to shrink **twice as fast.**
- So the picture's answer is: equal, if energy is all that counts; twice, if mutuality holds. The picture as it stands does not choose.

**93. Checked against established physics.** *(Calculation)*
- Twice. In units where cold matter at rest gives −1:

| cloud | cold matter | two beams |
|---|---|---|
| at rest | −1.00 | −2.00 |
| 0.6 c along the beams | −2.125 | −4.25 |
| 0.6 c across the beams | −2.125 | −3.125 |
| 0.9 c along the beams | −9.53 | −19.05 |
| 0.9 c across the beams | −9.53 | −10.53 |

- Along the beams the ratio is exactly 2 at every speed. Across them it is 2 ÷ (1 + v²/c²).
- So energy density and zero net momentum do not settle the answer. The mutuality answer of result 92 is the right one.

**94. It is the budget.** *(Calculation)*
- A gas of things all at one speed, equal in all directions, same energy density, cloud at rest:

| speed | turning share | travel share | volume |
|---|---|---|---|
| 0 | 1.00 | 0.00 | −1.00 |
| 0.5 c | 0.75 | 0.25 | −1.25 |
| 0.8 c | 0.36 | 0.64 | −1.64 |
| 0.95 c | 0.10 | 0.90 | −1.90 |
| c | 0.00 | 1.00 | −2.00 |

- The weight is 1 + the travel share, exactly. Energy spent turning counts once. Energy spent travelling counts twice.
- General statement (R47): 2 × the energy the cloud reckons − the turning part. The turning part is the same for every cloud (2,000 random arrangements, three clouds each, error 9 × 10⁻¹⁶). It is the one thing about the content on which all clouds agree.
- This is standard physics by another route: "energy density plus three times pressure." Pressure here is the travel share.

**95. Trying to break it.** *(Deduction; partly from memory)*
- **A mirrored box of light would weigh double.** It does not. Far from the box its pull is that of its total energy. The walls are under tension from holding the light, and tension counts negatively by the same rule, cancelling the extra. So "light counts twice" is a statement about a place, not about a closed thing. *From memory; not computed here.*
- **Energy alone would be simpler.** It gives equal answers here, against the check. And it fails for a second reason: it is inconsistent with the content of space being neither created nor destroyed, unless the turning part is the same everywhere. That is the same borrowed identity as in result 81. *Deduction with borrowed mathematics; not computed here.*
- **A cloud chasing one beam.** It reckons almost no energy, and the turning part of light is nil, so it is barely affected. Consistent with exchange 22 (×0.053 at 0.9 c).
- **Direction.** Across the beams and along them give different answers. Content singles out a direction for volume. Consistent with G9 as sharpened: only where nothing is passing through is nothing singled out.
- **Mutuality (G10)** is not shown by any of this. It gives the right weights. It rests on balance of momentum, which the picture has not stated.
- Verdict: R47 not broken; it is borrowed. The picture-first route to it needs G10.

**96. The box of light, walls included, weighting left open.** *(Calculation)*
- Weighting left open as Allen directed: a cloud at rest responds to energy density + w × the three stresses added. w = 0 is energy alone; w = 1 is established physics.
- Box: light inside a sphere, held by a wall. The wall's stresses are fixed by balance of forces alone.
- Light's stresses add up to +12.566. The wall's add up to −12.566. Total: zero.
- So the pull far outside, divided by total energy, is 1.00000 for w = 0, ½, 1 and 2.
- **The box does not determine the weighting.** For any closed thing at rest, the stresses sum to nothing, whatever w is.
- What it does show:
  - a cloud **inside** would tell: it responds 1 + w times the light's energy;
  - a closed thing at rest counts by its whole energy, which is R33 again: its mass is its rate of turning at rest, whatever travels inside it.
- Assumed: weak pull; pulls add; the wall holds by balance of forces (local conservation of momentum, R48). Correction to result 95, which gave this from memory as support for "twice": it supports no particular weighting.

**97. A lump of cold matter whose density varies.** *(Calculation)*
- Density falling off from a centre. Weighting w open. Geometry: one slowing of clocks and one stretching of distances, to be found.
- The cloud at rest fixes the slowing. Clouds moving in all directions, averaged, fix the stretching. Then a cloud moving toward the centre and one moving sideways are compared with what the content says they should find (0.6 c, units of the at-rest value):

| w | radial cloud: geometry / content | sideways cloud: geometry / content |
|---|---|---|
| 0 | −1.716 / −1.563 | −1.486 / −1.563 |
| ½ | −1.920 / −1.844 | −1.805 / −1.844 |
| 1 | −2.125 / −2.125 | −2.125 / −2.125 |
| 2 | −2.534 / −2.688 | −2.764 / −2.688 |

- **Only w = 1 gives one geometry that every cloud agrees with.** For any other weighting no geometry exists.
- With density the same everywhere the mismatch vanishes for every w (below 10⁻⁷). Uniform matter cannot tell. That is why the varying density was needed.
- At w = 1 the stretching equals the slowing (ratio 1.0000; ¼ at w = 0; 1.75 at w = 2).

**98. Conservation and consistent geometry determine the weighting.** *(Deduction, borrowed mathematics; supported by result 97)*
- Given R48 (what passes through is locally conserved), R49 (volume answers only to content at the place, in proportion) and R50 (one geometry for every cloud): w = 1, unless the turning part is the same at all places and times, in which case the leftover acts exactly like the universal number of R44.
- So R47 is conditionally derived. Mutuality was not used.
- Turning counts once and travel twice because that is the only weighting under which every cloud's reckoning fits one geometry while content is conserved.
- Not three independent successes. The equality of slowing and stretching has now come out of speed independence (result 70), the volume rule (result 76) and this. They are faces of one equation. Credit once.

**99. What tension is. Can travel be negative?** *(Deduction; partly from memory)*
- For free things, stress in a direction is energy × the share of the budget spent travelling that way. It cannot be negative.
- A wall under tension has negative stress. In the box the sideways stress in the wall reaches −3.7 times the light's pressure.
- What a wall is made of: things that move (their travel counts positively) and the fields that bind them. The negative part is the binding. Two patterns that attract have less energy together than apart, and that deficit carries stress in the same proportion that light does. Negative energy of binding, counted the way travel is counted, gives negative stress.
- So **travel is not negative. Binding is.** Tension is where binding outweighs the motion of what is bound.
- *Corrected in exchange 25 (results 101–103).* "The deficit carries stress as light does" is true only when binding energy goes inversely as separation. In general the stress of a relationship is set by how its energy changes with separation, not by how much energy it holds.
- Then "pressure is the travel share" holds for free things only. Inside a bound thing the budget cannot be assigned piece by piece: the turning part there (energy less stresses) exceeds the energy.
- The quantity that survives is the **turning part**, energy less the three stresses. For a closed thing at rest it adds up to the whole energy (result 96). A bound thing, taken whole, spends its budget turning.
- Limit, *from memory*: in ordinary matter tension is far below energy density. The extreme is tension equal to energy density in every direction, and that is exactly how the universal number behaves: weight 1 − 3 = −2, so clouds grow.
- Not shown here: the binding claim is standard (the virial theorem) and was not computed.

**100. Assumptions identified, and attempts to break.** *(Deduction)*
- Assumptions: R48, R49, R50; weak pull and adding of pulls in results 96–97; cold matter counted once (Newton, measured G).
- **A further ingredient.** If something besides the relationships and the content carries part of gravity, other weightings become consistent, with stretching unequal to slowing. Breaks R49, not the argument. Measurement: the delay of light passing the Sun (result 56) holds stretching equal to slowing to a few parts in 100,000.
- **Uniform matter.** Cannot tell (result 97). Real matter varies in place and time, so this escape is not available.
- **Content not conserved.** Then energy alone (w = 0) is consistent. So R48 is doing the work.
- **Energy carried by gravitational waves** is not in the tally of R48. That is R46 used again: only what passes through is counted. If that distinction fails, so does R48 as worded.
- **The lump check** uses conservation only trivially (nothing flows at the first instant). The general statement rests on the borrowed identity, not on the computation.
- **Strong pulls.** Results 96–97 are weak-field. The identity is not.
- Verdict: not broken. The box fails as a test of the weighting. The lump succeeds.

**101. The spring: binding energy is not sufficient.** *(Calculation; a correction)*
- Allen's case (exchange 25): an ideal spring stretched and compressed by the same amount. Same stored energy, opposite stresses.
- Computed: stored energy 0.0050 both ways; stress × length −0.110 stretched, +0.090 compressed.
- So the amount of energy in a relationship cannot fix its stress. Result 99 said tension is the binding deficit. That fails here: the stored energy is positive in both arrangements.
- What differs: what happens to the energy if the separation is increased a little further. Stretched: it rises, so the spring pulls in. Compressed: it falls, so the spring pushes out. **The slope, not the amount.**

**102. One statement covers travel and binding.** *(Calculation)*
- R51: stress is minus the change of energy per fractional stretch of the separations.
- **Free things** (with R52, the wave count kept): this gives energy × travel share exactly, at every speed tried (0.2000, 0.8000, 0.9975, 1.0000 against v²/c²). So "pressure is the travel share" is this statement for free things. Why: stretching lengthens the wavelength, which lowers the travelling part of the energy and leaves the turning part alone.
- **By how energy goes with separation:**

| energy goes as | example | stresses summed ÷ energy |
|---|---|---|
| 1 ÷ separation | light | +1 |
| 1 ÷ separation, negative | inverse-distance binding | +1 (so the stress is negative) |
| no dependence | cold matter | 0 |
| 1 ÷ separation² | a slow confined thing | +2 |
| fixed per volume | the universal number | −3 |

- The universal number's tension, noted as an oddity in result 99, is this: its energy per volume does not thin out when space is stretched, so stretching costs energy in proportion, in every direction.

**103. Inside a bound thing.** *(Calculation)*
- Model: a thing confined to a size, with motion forced by confinement (R52: less room, shorter wavelength, more travel), held by inverse-distance binding.

| | size | energy | motion | binding | stress × size |
|---|---|---|---|---|---|
| relaxed | 1.000 | −0.5000 | 0.500 | −1.000 | 0 |
| compressed | 0.900 | −0.4938 | 0.617 | −1.111 | +0.123 |
| stretched | 1.125 | −0.4938 | 0.395 | −0.889 | −0.099 |

- Same energy stretched and compressed. Compressed: more motion, stronger binding, motion wins, it pushes. Stretched: less motion, weaker binding, binding wins, it pulls.
- Here stress = 2 × motion + binding, so result 99's "binding outweighs motion" holds. But only because this binding goes inversely as distance. With spring-like binding the same sum gives +1.88 and +1.42 where the true stresses are +0.92 and −0.92. The slope rule gives the right ones.
- So the spring's two states differ in how the stored energy is divided between motion and binding, and that division is set by the separation.

**104. Does it follow from what the picture already holds?** *(Deduction)*
- Largely, given what is on trial:
  - space as relationships through which possibility passes (Allen, G8): stress is then how a pattern's energy answers when those relationships are stretched;
  - the budget rule (R30) with R52: a travelling pattern loses energy when stretched, a turning one does not. That gives pressure for free things;
  - local conservation (R48): the energy lost is the work done, so this response *is* the stress that R47 counts.
- New: R52 only, and it is borrowed.
- Allen's inclination, "binding is a quality of the relationships between patterns," is what R51 says of every stress. No third budget category is needed. Stress is not a share of a budget at all. It is a response. For free things the response happens to equal the travel share.
- The turning part (energy less the three stresses) becomes: the part of the energy that does not care how far apart things are. Light has none. A mass sets its own rate and so has it all. *Standard physics in other words; from memory.*

**105. Trying to break it.** *(Deduction)*
- **A rubber band.** Its energy barely changes when stretched, yet it pulls. That would break "slope of energy." It does not, because of the condition in R51: no heat in or out. Stretched that way, rubber warms, and its energy rises. With heat allowed to leak the rule fails as stated, so the condition is doing real work.
- **Fast stretching.** The pattern is disturbed and R52 fails. The rule is for slow changes only.
- **A commitment during the stretch.** Not covered. R51 assumes the pattern persists.
- **The ideal spring has no insides.** Then there is no motion and no binding to divide the energy between, and result 103 says nothing. Result 101 still holds: the slope rule needs no insides. So the slope is the explanation, and the motion-and-binding account is one case of it.
- **Is the gravitating stress the same as this mechanical one?** Only through R48. If content were not conserved the two could differ.
- **Negative stress beyond the energy.** Nothing in R51 forbids it. Ordinary matter stays far below. *From memory.*
- Verdict: not broken, within its stated conditions. Result 99's account is narrowed, not kept.

**106. The charged plates: stresses from the energy response.** *(Calculation)*
- Allen's case (exchange 26): two oppositely charged plates, disconnected, a still field between. Charge fixed.
- Stretch **along** the field (plates further apart): the field is unchanged and there is more of it. Energy rises in proportion. Stress = −1 × the energy density. **A pull along the field.**
- Stretch **across** the field (plates wider one way): the same charge is spread thinner, the field weakens. Energy falls in proportion. Stress = +1 × the energy density. **A push across the field,** in each of the two cross directions.
- Check: the pull along is the attraction between the plates, 0.5000 against the textbook 0.5000.
- Stresses summed: +1 × the energy. Turning part: 0. The same totals as light, though nothing here moves.
- Rests on: R51, R53 (a), (b).

**107. These stresses give the earlier cloud results exactly.** *(Calculation)*
- Earlier (results 77, 80): round a charge, clouds falling along the field found −400 at every speed; clouds crossing it found −850 at 0.6 c and −3810.5 at 0.9 c. Those came from the full geometry round a charge.
- Now from the plates' stresses and the amount rule R47, with the at-rest value set to −400:

| cloud | from the stresses | earlier | by transforming the field directly |
|---|---|---|---|
| along, 0.6 c | −400.0 | −400.0 | −400.0 |
| along, 0.9 c | −400.0 | −400.0 | −400.0 |
| across, 0.6 c | −850.0 | −850.0 | −850.0 |
| across, 0.9 c | −3810.5 | −3810.5 | −3810.5 |

- Three routes, one answer. The third column uses borrowed electromagnetism only (a cloud crossing the field finds it stronger, and finds a magnetic field too).
- **Why along the field the answer is the same at every speed:** the pull along the field equals the energy density. A cloud moving along it reckons more energy from its motion and loses exactly as much to the pull. This is the speed independence of result 74, now with a reason: it holds round a charge because the field's tension along itself equals its energy.
- Not independent of the earlier results: both are established physics. What is shown is that R51 and R47 together reproduce them from energy bookkeeping, without the geometry round a charge.

**108. What this says about the travel budget.** *(Deduction)*
- Nothing between the plates travels. Yet the field's stresses sum to its whole energy and its turning part is nil, exactly as for light.
- And along the field the "travel share" would be −1. A share cannot be negative.
- So "travel" in R47 cannot mean motion. What R47 weighs twice is energy that **depends on the separations**: energy that would change if the relationships were stretched. What it weighs once is energy **indifferent to them**: the turning part.
- For a free thing the two readings coincide: its travelling energy is the part that stretching takes away (result 102). For a still field they come apart, and the separation-dependent reading is the one that works.
- Proposed rewording, not adopted: the budget of R30 stays as it is, for a thing moving. The split used by gravity is **turning part / relationship part**. A still field is all relationship part: it has no rate of its own.
- This agrees with Allen's inclination (exchange 25) that binding is a quality of the relationships between patterns. A field between two charges is a relationship that holds energy.

**109. Trying to break it.** *(Calculation + Deduction)*
- **Leave the supply connected.** Voltage fixed in place of charge. The naive energy response gives +1 along and −1 across: both signs wrong. Energy passes in from the supply as the plates move. So "nothing passes in or out" is essential, as Allen's "disconnected" required.
- **Where is the stress?** R51 gives the total for the region. That it sits in the space between the plates, where a cloud can feel it, is borrowed (R53 c).
- **Fringes.** Real plates have edge fields. Ignored. The result is for plates large compared with their separation.
- **The whole arrangement.** The field pulls the plates together, so whatever props them apart is squeezed, and the plates must hold their own charge against spreading. Field, props and plates sum to zero stress, as result 96 requires of any closed thing at rest. *Deduction; not computed.*
- **A magnetic field instead.** Not tried.
- **Is the agreement in result 107 a test?** Only of consistency between R51, R47 and the borrowed electromagnetism. A failure would have broken R51. It did not fail.
- Verdict: not broken. One condition (nothing in or out) shown to be necessary.

**110. What comes from the picture and what is borrowed.** *(Accounting)*
- From rules on trial: stress as energy response (R51); the amount (R47); how a moving cloud reckons energy and stress (budget rule R30, with conservation R48).
- Borrowed from electromagnetism (R53): the field is fixed by charge per area; its energy is its square; the energy is in the space between. Also the direct transformation of the field in result 107's third column.
- Not explained: why a charge has a field, why its energy goes as the square, why charge is a fixed count.

**111. The capacitor reversed: what agreement along the field requires.** *(Deduction + Calculation)*
- Allen's reversal (exchange 27): the field's energy rule left completely open. Kept: the charge, the relationships, the geometry.
- Clouds moving along the field agree at every speed **if and only if the pull along the field equals the energy density.** By R51 that means: the energy is proportional to the gap.
- It requires nothing about how the energy depends on the charge. Rules with energy going as the charge to the power 1.5, 2 or 3 all pass.
- One curiosity: energy simply proportional to charge gives a cloud at rest no volume change at all.

**112. What the sideways cloud adds.** *(Calculation)*
- The cloud crossing the field is sensitive to the push across the field, and through it to how energy depends on charge per area.
- Its ratio to the resting cloud is 2.125 at 0.6 c and 9.526 at 0.9 c when, and only when, the push across equals the pull along.
- Eight trial rules:

| energy goes as | along test | sideways test |
|---|---|---|
| charge² × gap ÷ area | pass | pass |
| charge³ × gap ÷ area² | pass | fail (1.844) |
| charge^1.5 × gap ÷ √area | pass | fail (2.687) |
| charge² × gap² ÷ area² | fail | pass |
| charge² × √gap ÷ √area | fail | pass |
| charge² ÷ gap | fail | fail |
| charge² × gap³ ÷ area² | fail | fail |

- **Yes: different rules pass one test and fail the other, in both directions.** The tests are independent. Together they leave one rule: charge² × gap ÷ area.
- *Corrected in exchange 28 (result 118).* The last sentence holds only among rules of the tried form. The charge is fixed in every stretch, so no cloud test can see how energy depends on charge. Result 111's "the sideways cloud adds the dependence on charge" was true only with R55 assumed.

**113. Stretching everything alike.** *(Deduction)*
- If the field has no scale of its own (R54), stretching every separation by the same proportion, charge fixed, lowers the energy in that proportion.
- By R51 the three stresses then sum to the whole energy. So the field counts in gravity exactly as light does, before anything else about it is known.
- By itself this does not fix the rule: two of the failing rules in result 112 also have no scale.

**114. Two requirements from the picture fix the energy rule.** *(Deduction + Calculation)*
- R55 (every layer alike, set by charge per area): energy = area × gap × some function of charge per area. This alone gives the pull along the field equal to the energy, so agreement along the field is **derived**, not required.
- R54 (no scale): with every separation doubled, the energy must halve. Trying powers of charge per area: power 1 doubles it, 1.5 leaves it, **2 halves it,** 2.5 quarters it, 3 gives an eighth.
- So energy = a pure number × charge² × gap ÷ area. That is the electromagnetic answer. The known answer was not used, nor the earlier cloud numbers.
- The pure number is not determined. It is the measured strength of electric force.
- **Held fixed and tested** on the earlier results, which were not used: along −400.0 and −400.0; across −850.0 and −3810.5. Earlier: the same.
- A side result: for two charges alone, no scale gives an energy going inversely as their separation, which is the inverse-square force. How it depends on the two charges is not given.

**115. Assumptions, all of them.** *(Accounting)*
1. R51 stress as energy response, with its five conditions.
2. R47 the amount; R48 local conservation; R49 content only; R50 one geometry.
3. R54 no scale, with its four parts: charge a pure count; the field without a rate of its own; the field's energy separable from the plates'; three directions of space.
4. R55 every layer alike and set by charge per area.
5. That the energy is located in the gap, where a cloud can feel it (R53 c, borrowed).
6. Energy is a rate of turning for a field as for a thing (R30 extended beyond things with mass).
7. The strength: measured.

**116. Trying to break it.** *(Calculation + Deduction; partly from memory)*
- **A rule with a built-in scale.** Energy as (charge per area)² × (1 + (charge per area ÷ some fixed amount)²). Doubling everything multiplies the energy by 0.5000 for weak fields, 0.4954, 0.2656 and 0.0781 as the field strengthens. It fails R54, as it should. Real electromagnetism has a small term of this kind at enormous field strengths, set by the electron. So R54 is an approximation, and where it fails the known physics departs in the way this predicts. *From memory.*
- **A field with a rate of its own** (a carrier with mass). Has a scale; excluded by R54 (ii). Measurement allows none so far. *From memory.*
- **Does the same argument give gravity's inverse-square law?** No. Masses are rates, so a scale is present. No-scale is sufficient for an inverse-distance energy, not necessary.
- **Is charge a pure count?** In the picture's units, with the two constants of the budget rule, the strength of charge is a pure number near 1/137. That is a measured fact used as an assumption. Why charge comes in counts is untouched.
- **Was the electromagnetic answer smuggled in?** R55 is close to it: it is the statement that the field between large plates does not depend on the gap. It is geometry plus "nothing begins or ends in the empty gap," and Allen allowed the geometry. Still, it is the place to look for circularity.
- **Space.** Three directions were used in the counting. Taken for granted.
- **Edges.** Ignored.
- Verdict: not broken. The energy rule is conditionally derived, up to its strength. R55 is the weakest link.

**117. The two additions are different in kind.** *(Deduction)*
- Allen split "every layer alike" (exchange 28) into: **S**, identical arrangements joined side by side have energies that add; **G**, each additional thickness of gap adds the same energy.
- **G is the along-the-field test again.** Agreement of clouds along the field at every gap says energy is proportional to the gap. That is G. So no rule can pass the along test at every gap and fail G.
- **S is new information.** Nothing in the three tests touches it.

**118. Rules that pass all three tests and fail an addition.** *(Calculation)*

| rule | along (want 1) | sideways (2.125) | all doubled (0.5) | joined side by side (S wants 2) | next thickness (G wants 1) |
|---|---|---|---|---|---|
| charge² × gap ÷ area | 1.000 | 2.125 | 0.500 | 2.000 | 1.000 |
| charge³ × gap ÷ area | 1.000 | 2.125 | 0.500 | **4.000** | 1.000 |
| charge⁴ × gap ÷ area | 1.000 | 2.125 | 0.500 | **8.000** | 1.000 |
| charge² × gap ÷ area × a factor depending on the shape | 1.000 | 2.125 | 0.500 | **2.009** | **1.364** |

- **Any** dependence on charge passes both cloud ratios and the scaling test. The tests stretch separations with the charge fixed, so they are blind to it. Only S fixes the square of the charge.
- The last rule passes all three tests at the one shape tested and fails both additions. Real plates behave this way a little, because of their edges. So S and G are statements about plates large compared with the gap.
- Correction to results 112 and 114: the square came from S, not from the sideways cloud. With S and the scaling test, the square follows. Without S it does not.

**119. Do the earlier principles require either addition?** *(Deduction)*
- **Energies of different places add, if energy has a place.** Local conservation (R48) needs energy to be somewhere and to flow from place to place. Then the energy of a region is the sum over its parts. This much follows from a rule on trial.
- **That is not yet S or G.** Both also need the pattern at each place to be unchanged when more identical arrangement is added beside it or the gap is widened. Allen's question: "Why should a local relationship care how much identical arrangement exists elsewhere?"
- Locality as we have it (R24, R49) says what happens at a place depends on what is at that place. It does not say that what is at that place is independent of distant charge. The pattern between the plates is *made by* the charge, all of it.
- So whether the local pattern cares is a fact about how contributions from distant charge accumulate. That is not in the earlier principles.
- Answer: **not required by the earlier principles.** They supply "energies of places add." They do not supply "the local pattern is the same."

**120. When the local pattern does not care.** *(Calculation)*
- Let each bit of charge contribute to the pattern at a place, thinning as 1 ÷ distanceᵖ, and let contributions add. A flat sheet; a place above its centre.

| p | wider sheet changes it? | height changes it? |
|---|---|---|
| 1 | yes (2.89 → 4.34) | yes |
| 2 | no (6.22 → 6.28) | no (6.28 → 6.27) |
| 3 | no | yes (31.4 → 15.7) |

- Only the inverse square gives a local pattern indifferent both to how much sheet lies elsewhere (S) and to height (G). With p = 1 the local pattern does care how much arrangement exists elsewhere. With p = 3 it does not care about elsewhere but layers differ.
- Inverse square is what no-scale gives for two charges in three directions of space (result 114).
- So S and G follow from: no scale (R54, on trial) + contributions add at a place + energy depends on the summed contribution there (G11, candidate). The local relationship does not care about elsewhere because distant charge is spread over more directions exactly as fast as its contribution thins.
- Three directions of space are used. Taken for granted.

**121. Adding energies and adding contributions.** *(Deduction + Calculation)*
- Two arrangements **side by side**: energy 1 + 1 = 2. Energies of different places add.
- Two arrangements **overlaid** in the same place, same sense: contributions add first, (1 + 1)² = 4. Not 2. Opposite sense: (1 − 1)² = 0.
- This is the form of the first result of the investigation: for one outcome, contributions add and then the total is squared; for different outcomes, odds add (results 7, 12).

| | quantum part | here |
|---|---|---|
| what adds first | contributions of routes to one outcome | contributions of charges to one place |
| what is then squared | the total, giving odds | the total, giving energy |
| what adds without cross terms | odds of different outcomes | energies of different places |
| the cross term | interference | energy of interaction: binding |

- So the binding of exchange 25 would be a cross term: the part of the energy that belongs to neither charge alone.
- **Differences, kept explicit.** Odds are what a commitment draws from; energy is not. The route contributions carry an angle (R12); these carry a direction in space. The square for odds came from conserving total odds under mixing (result 12). The square for energy came from no-scale with S (result 118). Two different arguments reached a square. Whether there is one reason is open, and nothing here shows it.
- Overlaying is not allowed by S: S is about different places only. A rule could satisfy S and still not be a square without the scaling test.

**122. Trying to break it.** *(Deduction)*
- **Circularity.** G11 part 1 uses inverse square from no-scale; result 114 got the pair energy from no-scale directly. But "a contribution at a place" and "energy from the summed contribution" are new notions, close to the electromagnetic field. G11 is electromagnetism's structure restated, not derived. Marked candidate.
- **Do contributions have to add?** If they combined some other way the sheet argument fails. Adding is assumed, as it was for routes before grouping justified it (result 7). No such justification is offered here.
- **Edges.** Result 118's fourth rule shows what edges do. Everything here is for large plates.
- **Does S hold for gravity's own energy?** Not examined.
- **G equals the along test:** then counting both as support is double credit. Counted once.
- Verdict: the split stands. S is a real additional assumption; G is not additional. Neither is forced by the earlier principles.

**123. The shape-factor rule rechecked.** *(Calculation; a clarification)*
- Allen asked (exchange 29): can it really pass the along-field test at every gap while failing thickness addition?
- **No.** It passes at one gap only, the one it was tested at.

| gap | pull along ÷ energy (want −1) | cloud at 0.6 c ÷ rest (want 1) | at 0.9 c |
|---|---|---|---|
| 0.05 | −0.975 | 1.014 | 1.105 |
| 0.1 | −1.000 | 1.000 | 1.000 |
| 0.2 | −1.190 | 0.893 | 0.188 |
| 0.4 | −1.828 | 0.535 | −2.528 |

- This is as result 117 requires: passing the along test at every gap *is* thickness addition. No rule can do one and fail the other. Result 118's table tested one shape, and its fourth row should be read so.
- The charge³ and charge⁴ rules are unaffected. They pass every stretch test at every shape and fail side-by-side addition.

**124. A nonlinear rule that respects grouping, order, cancellation and scale.** *(Calculation)*
- Combine two contributions along a line as the cube root of the sum of their cubes.
- Grouping: 1.781183 both ways. Order: same both ways. A contribution and its opposite: 0. Stretching both by a factor stretches the result by that factor.
- So those four requirements do not force plain adding. They force only that *some* relabelling of contributions adds (borrowed theorem, as in result 7), and scale narrows the relabelling to a power.
- This is the cubing counterexample of exchange 4 again, in a new place.

**125. What excludes it.** *(Deduction + Calculation)*
- The rule is about a physical quantity (R57): push per unit test charge. So it can be confronted with pushes.
- Put N equal charges at one place.

| N | cube rule | plain adding |
|---|---|---|
| 2 | 1.26 | 2 |
| 8 | 2.00 | 8 |
| 27 | 3.00 | 27 |

- Each charge exchanges momentum with the test. Momentum is conserved and belongs to places (R48), so what the test receives is the sum of what each source gives. If each gives what it would give alone (independence, R57), the test receives N times as much. The cube rule gives less.
- So the cube rule is excluded by **local conservation of momentum together with independence.** Not by grouping, order, cancellation or scale.
- Independence is assumed. With it, plain adding. Without it, the cube rule survives: it describes sources that weaken one another's action.

**126. Directions.** *(Deduction, borrowed theorem; Calculation)*
- Two equal contributions, each at an angle to either side of a line. Assumed:
  1. no direction in space is singled out, and neither side of the line is, so the result lies along the line;
  2. along one line, contributions add plainly (result 125);
  3. grouping does not matter;
  4. the result varies smoothly with the angle;
  5. two contributions cancel only when exactly opposite.
- Then the result is twice the size times some factor g of the angle, and grouping forces g(s + t) + g(s − t) = 2 g(s) g(t).

| candidate g | satisfies it | exact opposites cancel | cancels earlier |
|---|---|---|---|
| cosine of the angle | yes | yes | never |
| cosine of 3 × angle | yes | yes | at 30° |
| cosine of 5 × angle | yes | yes | at 18° |
| the "hyperbolic cosine" | yes | no | never |
| 1 (direction ignored) | yes | no | never |
| straight-line fall to zero | no | yes | never |

- Only the cosine passes all five. That is ordinary vector addition: the result of two arrows is the diagonal.
- So **vector addition follows without being assumed,** from grouping, plain adding along a line, no direction singled out, smoothness, and cancellation only for opposites. Assumption 5 does real work: without it the triple-angle rule survives, in which two contributions 60° apart cancel.
- *Corrected in exchange 30 (result 129).* Assumption 5 is not separate. It follows from grouping. The triple-angle rule satisfies the equation above and still fails grouping.
- Space and its directions are taken for granted throughout.

**127. Compared with adding routes.** *(Accounting)*

| requirement | routes (exchanges 2–4) | charges (here) | shared? |
|---|---|---|---|
| grouping and order do not matter | R9 grouping clause | assumed for sources | **the same theorem:** some relabelling adds |
| opposites cancel | R7, fitted to two slits | opposite charges, opposite directions | same form, separate fact |
| contributions are independent | R6 | R57 | same form, separately assumed |
| something responds only to the total | R15 (devices) | test charge and energy at a place | same form, separately assumed |
| whole contributions add, not relabelled ones | R19 | from R48 + R57 | **different reasons** |
| arrows in a plane | R12, one angle, sufficient not necessary | derived for space directions (result 126) | same mathematics; here derived, there not |
| the square | R14, conserved total odds | R54 + R55a | **different reasons** |
| smoothness | R10 | assumption 4 | same |
| nothing singled out | R9, before commitment | no direction of space | kept separate, as Allen ruled for G9 |
| used only on one side | commitment, odds | momentum, scale | not shared |

- **Genuinely shared:** the grouping theorem and smoothness. Everything else is parallel in form and separately assumed, or reached by a different argument.
- One thing runs the other way: result 126's argument for arrows might be applied to routes, where one angle was shown sufficient and not necessary (result 5). Not tried.

**128. Trying to break it.** *(Deduction; partly from memory)*
- **Gravity.** Masses' contributions do not add plainly: the extra turn of Mercury's orbit is a failure of plain adding. So "contributions add at a place" cannot be a general principle of the picture. For gravity independence fails, and that fits R46: gravity is a pattern *of* the relationships, and its own arrangement affects what each source does.
- **Extreme fields.** Electric contributions also fail to add, very slightly, at enormous strengths. Same scale-breaking term as in result 116. *From memory.*
- **Is the definition independent?** It uses a test charge and a push. It does not use energy or the field's own rules. But "source alone present" cannot be arranged for the parts of one object, so independence is partly built into what is being measured.
- **Momentum for a test held still.** Something holds it. The push is what the holder must supply. Uses R48.
- **Assumption 5** (cancel only when opposite) is close to assuming the cosine. It is weaker, but it is where to look.
- Verdict: plain adding along a line is conditionally derived (R48 + R57). Vector addition is conditionally derived. Neither follows from grouping alone.

**129. "Cancel only when opposite" follows from grouping.** *(Deduction; Allen's argument)*
- Allen (exchange 30): "If A and B cancel, add the opposite of A to the arrangement and regroup."
- Suppose A and B cancel. Add the opposite of A. Grouped one way: (−A) with (A + B) = (−A) with nothing = −A. Grouped the other: ((−A) + A) with B = nothing with B = B. So B = −A.
- Uses: grouping; a contribution and its opposite cancel; adding nothing changes nothing.
- So assumption 5 of result 126 is redundant. Four assumptions suffice for vector addition.
- The triple-angle rule: A at +30°, B at −30° cancel. Then one grouping gives −A = (−0.866, −0.5) and the other gives B = (0.866, −0.5). Grouping fails. The equation of result 126 is necessary for grouping and not sufficient, which is how that rule slipped through. Claude called assumption 5 "the one to distrust"; it was the one not needed.

**130. Routes as arrows in any number of dimensions: one delay can sweep more than a plane.** *(Calculation)*
- Granted, as Allen directed: contributions are arrows that add in the ordinary way, in as many dimensions as needed.
- Established earlier and kept: a delay preserves adding (R15, R19); delays compose (R8); change is smooth (R10); a delay alone does not change a single route's odds, so it preserves an arrow's size; some delay reverses every arrow, and twice that delay restores it.
- These allow the arrow to turn in several planes at once, at different rates, provided every rate is an odd multiple of the slowest:

| rates | dimensions swept | reverses at half period | returns | size kept |
|---|---|---|---|---|
| 1 | 2 | yes | yes | yes |
| 1, 1 | 2 | yes | yes | yes |
| 1, 3 | 4 | yes | yes | yes |
| 1, 3, 5 | 6 | yes | yes | yes |
| 1, 2 | 4 | **no** | yes | yes |

- **So yes:** one adjustable delay can move a pattern through more than a plane while keeping cancellation, reversal and smoothness. One angle is not forced by what we had.
- Reversal does exclude something: even multiples, and any part that does not turn at all.

**131. The least that forces one angle, for one preparation.** *(Calculation)*
- What differs between the cases is visible. The fringe as the delay is varied:
  - rates 1: one plain wave;
  - rates 1 and 3: a wave with a threefold ripple (strengths 0.13 and 1.87 in the case computed);
  - rates 1, 3, 5: three ripples.
- **Least addition, as an observation:** the fringe against delay is one plain wave, with no finer ripple. Then that preparation holds one rate, and its arrow turns in one plane.
- As an assumption instead: the pattern holds a single rate of turning.

**132. One preparation, and every pattern.** *(Deduction + Calculation)*
- **One preparation.** A plain fringe shows that *that* pattern turns in a plane. It says nothing about another preparation, which may turn at another rate or in another plane. Computed: with two equal rates, arrow a sweeps 2 dimensions, arrow b sweeps 2, and together they span 4. Each has its own plane. (Polarization is such a case: result 9.)
- **Every pattern.** Literally one plane for all: false. A pattern holding several rates sweeps more than a plane, and such patterns exist: light of mixed colours, or a mixture of components with different masses (R31).
- What can hold for every pattern: it is a sum of single-rate parts, each turning in its own plane. If all parts turn in the same sense, the "quarter of a turn" is one operation J on all patterns, with J twice = reversal. One angle becomes: one J.
- That is the usual structure of quantum theory (complex numbers in any number of components). Standard physics by this route.

**133. What we have learned since supplies part of it.** *(Deduction + Calculation)*
- **The budget rule (R30, R33).** A delay is a lapse of time, and each part of a pattern turns at a rate fixed by its energy. So "one rate" is "one energy." A free thing of one mass at one speed has one rate, hence one angle. This is the missing requirement for a single-component pattern, from a rule introduced for another purpose.
- **Unequal turning (R31, result on change without becoming).** A pattern with two rates was already met: it changes while nothing becomes actual. That is the more-than-a-plane case of result 130. So the exception to one angle was already in the record under another name.
- **Positive rates.** Mass is a rate of turning at rest (R33) and rates are positive. Then all parts turn in the same sense, and J is fixed by the delay itself, with no choice: J.J = −1 to 10⁻¹⁵ in three cases.
- **Devices.** A device that acts the same whenever it is used (R58) commutes with every delay, and then it respects J (error 10⁻¹⁵; an arbitrary device 5 to 7). So "devices respect the angle" (G1, identified in exchange 3 and never adopted) follows for such devices.
- **Relationships and stress** (R51 onward) supplied nothing here.

**134. Assumptions.** *(Accounting)*
1. Arrows adding in the ordinary way (granted by Allen for this exchange; derived for space directions only).
2. A delay preserves adding, composes, is smooth, preserves size.
3. Some delay reverses every arrow.
4. For one angle in a preparation: its fringe is one plain wave (observation), or it has one energy (R30).
5. For one J on all patterns: all rates positive (R33).
6. For devices to respect J: they act the same whenever used (R58).

**135. Trying to break it.** *(Deduction; partly from memory)*
- **Devices that change with time.** R58 fails for them, and the argument says nothing. In practice they still respect J. So R58 is sufficient, not necessary. One might treat the device together with whatever drives it as a larger thing that does not change; not shown.
- **A part that does not turn.** Zero rate gives no J there. Excluded by reversal only if that part is present in the pattern tested.
- **Two things together.** Whether one J serves a pair of separate things (R17, same in everything) is not addressed. Experiments on linked pairs have been reported to rule out a version of quantum theory without J. *From memory; not checked.*
- **Size preserved by a delay.** An observation about single routes, not derived.
- **Is "one plain wave" really the least?** It is one observation about one preparation. Any weaker statement found so far allows the ripple.
- **Credit.** Result 133 does not make the quantum part depend on gravity. It uses only the budget rule and mass as a rate.
- Verdict: one angle for every pattern is false as first stated and is replaced by one J. For single-energy preparations it is now necessary, not only sufficient.

**136. Two independent patterns of equal energy: the pair makes a half turn.** *(Deduction)*
- Allen's case (exchange 31): two completely independent patterns of equal definite energy. Energies add. Each turns a quarter turn in the same interval.
- A rate of turning is an energy (R30), and turning adds (R32). The pair has twice the energy, so it turns twice as fast. In the interval in which each member makes a quarter turn, the pair makes a **half turn: it is reversed.** Set against an undelayed alternative, it cancels.
- Standard physics by this route: a composite's wave is set by its total energy and mass.

**137. Without assuming how things combine: the pair's space holds two parts.** *(Calculation)*
- Each member's arrow lies in a plane. By R59 the pair's arrow is built from products of the members' arrows. With nothing further assumed, that gives four dimensions.
- Turning member A a quarter turn (X) and turning member B a quarter turn (Y) each give reversal when done twice, and they can be done in either order. Then the four dimensions split in two:
  - an **agree** part, two dimensions, where X and Y do the same thing;
  - a **differ** part, two dimensions, where X does the opposite of Y.
- Delaying the whole experiment turns the two parts at different rates:

| member rates | agree part | differ part | energies adding requires |
|---|---|---|---|
| 1, 1 | 2 | 0 | 2 |
| 1, 3 | 4 | 2 | 4 |
| 2, 5 | 7 | 3 | 7 |

- The agree part turns at the sum. The differ part turns at the difference. An ordinary product of two arrows lies half in each.

**138. The energy-turning rule requires the members' quarter turns to act alike.** *(Deduction + Calculation)*
- Allen asked whether the rule requires that turning either member a quarter turn has exactly the same effect on the pair. **Yes.**
- The pair has one definite energy, the sum, so it is a single-rate pattern turning at the sum of the rates. Only the agree part does that. On it, turning A alone and turning B alone give the same result (likeness +1.0000). On the differ part they give opposite results (−1.0000).
- Equal energies, each member a quarter turn, the pair against an undelayed alternative:

| arrangement | likeness |
|---|---|
| agree part only | −1.0000 (reversed, as result 136 requires) |
| differ part only | +1.0000 (unchanged) |
| the whole four dimensions | 0.0000 (half of it reversed) |

- With unequal energies the same holds: the rival turns at the difference, 2 against the required 4.

**139. The rival, and what excludes it.** *(Deduction)*
- **Rival 1, the differ part:** turning one member forward acts on the pair as turning the other backward. With equal energies the pair then does not turn at all; with unequal energies it turns at the difference.
- **Rival 2, all four dimensions:** every pair pattern holds a sum-rate half and a difference-rate half. Its fringe against a common delay shows two rates (0.50 at rate 2 and 0.50 at rate 4, for member rates 1 and 3) where the agree part shows one (1.00 at rate 4).
- **Excluded by rules already on trial:** R30 (a rate of turning is an energy) with R32 (turning adds for components sharing a route), given that the energies of independent things add. A pair with energy 4 cannot turn at rate 2.
- Not excluded by: adding, grouping, reversal, smoothness, or the multiplying of odds for independent things. Both rivals respect all of those.

**140. What comes out without having been put in.** *(Calculation)*
- On the agree part the pair's arrow is, in coordinates, the product of the two members' arrows read as numbers with one angle each: (0.755989, −0.008248) both ways. On the differ part it is the same product with one member reflected.
- So the usual multiplication of contributions for independent things was not assumed. It is what is left when the difference-rate part is excluded.
- Check not used to choose it: the size of the pair's arrow squared is the product of the members' (0.571588 = 0.571588). Odds of independent things multiply.
- Bears on Q71: one quarter-turn does serve a pair of independent things. Sums of such products (R17, things that are "the same in everything") lie in the agree part too.

**141. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Assumptions:
  1. arrows for routes add in the ordinary way (provisional, at Allen's direction);
  2. R59 (a), (b), (c);
  3. energies of independent things add (given by Allen for this case);
  4. a rate of turning is an energy, for a pair as for one thing (R30, R32);
  5. both energies positive, so that "forward" means the same for each member. **This is where a common sense of turning enters.** Allen has left the common sense open in general. For two independent things with positive energies that add, it is forced.
  6. each member has one rate. For several rates, apply part by part.
- **Things that are bound.** Their energies do not simply add: there is a cross term (result 121). Then the pair has no single rate from the sum, and this argument does not apply as it stands. Not examined.
- **If one member had negative energy** the conclusion would flip to the differ part. Excluded only by assumption 5.
- **Is result 136 observed?** Composite things do show waves set by their total mass, and pairs of light quanta show fringes at half the spacing. *From memory; not checked.* A test of the sum rate, not used to choose anything here.
- **Identical things.** Not considered.
- **R59 (b)** is independence again, the same form as R6 and R57b, assumed a third time in a third place.
- Verdict: not broken. The quarter turns must agree, conditionally on the list above.

**142. A relationship neither member has separately.** *(Calculation)*
- Allen's case (exchange 32): two independent patterns, two routes each. Four joint alternatives: 00, 01, 10, 11. Start with all four contributions equal, then reverse just one (11).
- It keeps everything asked for: the total turning rate is unchanged, the quarter-turn is shared, and the odds of the four alternatives are ¼ each, the product of ½ and ½.
- **Yes:** it nevertheless holds a relationship neither member has. Measure of it (0 for a product, 1 at most): 0 before, 1 after.

**143. Recombining one member's routes.** *(Calculation)*
- Local devices unchanged. Recombine A's two routes.

| pattern | A exits +, B on route 0 | +, 1 | −, 0 | −, 1 | A's fringe |
|---|---|---|---|---|---|
| product | 0.5 | 0.5 | 0 | 0 | 1.0 |
| one alternative reversed | 0.5 | 0 | 0 | 0.5 | 0.0 |

- In the product, A always leaves by the + exit, whatever B does.
- With one alternative reversed, A leaves by either exit with even odds: **A's fringe is gone.** And which exit A takes goes exactly with which route B is on.
- This is the faint record of exchange 5 over again, complete: B's routes act as a record of A's.
- *Made precise in exchange 33 (result 149).* It is B's route that goes with A's **exit.** A's **route** is recorded in the relationship between B's two possibilities, not in which route B is on.
- Nothing done to B changes A's own odds (worst change 10⁻¹⁶ over 2,000 trials). And no pair of local devices makes or unmakes the relationship (measure stays 1, or stays 0, to 10⁻¹⁶).

**144. What excludes it for completely independent patterns.** *(Deduction)*
- Not the turning rate. Not the shared quarter-turn. Not odds multiplying for the route alternatives. It respects all three.
- What excludes it: **independence itself,** properly stated (R60): the odds must multiply for every choice of local devices. After A's recombination they do not: 0.5, 0, 0, 0.5 against ¼ each.
- In terms of contributions (R59 a, b): for independent patterns the contribution for alternative ij is A's for i times B's for j. Then (00) × (11) = (01) × (10). Reversing one breaks that. To reverse 11 alone, A's contribution on route 1 would have to depend on which route B took.
- So the rule is R59 (b), which has the form of R6: a member's contribution along its route does not depend on the other member. Nothing about energy excludes it. For completely independent patterns the relationship is absent by what "independent" means, not by a law.

**145. A weak interaction: which part creates the relationship.** *(Calculation)*
- Let the two patterns interact weakly, with an energy that depends on the joint alternative. Each alternative then turns at its own rate (R30, R31).
- Any such energy splits into four parts: one the same for all alternatives; one depending on A's route only; one depending on B's route only; and what is left, the **cross part** k = (00) + (11) − (01) − (10).

| interaction energy | cross part | A's fringe | relationship |
|---|---|---|---|
| same for all | 0 | 1.000 | 0 |
| depends on A's route only | 0 | 1.000 | 0 |
| depends on B's route only | 0 | 1.000 | 0 |
| sum of those | 0 | 1.000 | 0 |
| cross part only, k = 1 | 1 | 0.878 | 0.479 |
| general, k = 1.6 | 1.6 | 0.697 | 0.717 |

- The first turns the whole pattern. The second and third are delays on one member's routes, which that member can undo with a delay of its own. **Only the cross part creates a relationship that neither member can undo alone.**
- A's fringe falls as the cosine of half the cross part times the time (0.8776 computed and predicted).
- The cross part is the energy that belongs to neither member alone. It is the cross term of result 121, which there was binding. The same kind of term that binds also relates.

**146. Without settling anything.** *(Calculation + Deduction)*
- Followed in time with cross part 1:

| time | odds of 00, 01, 10, 11 | A's fringe | relationship |
|---|---|---|---|
| 0 | ¼ ¼ ¼ ¼ | 1.000 | 0 |
| π/2 | ¼ ¼ ¼ ¼ | 0.707 | 0.707 |
| π | ¼ ¼ ¼ ¼ | 0.000 | 1.000 |
| 3π/2 | ¼ ¼ ¼ ¼ | 0.707 | 0.707 |
| 2π | ¼ ¼ ¼ ¼ | 1.000 | 0 |

- At time π the pattern is exactly the "one alternative reversed" pattern of result 142.
- **Yes, it happens without settling which alternatives occurred.** The odds of all four never change. All four remain. The relationship comes and goes and is fully undone at 2π. This is change without anything becoming actual (result 43), now for a pair.
- It fits Allen's sentence from exchange 23: "A pattern influencing another pattern doesn't necessarily settle anything." Here one pattern influences another, a relationship forms, A's fringe disappears, and nothing has been settled.
- So loss of a fringe is not evidence of a commitment. Result 21 said so for a faint record; this is the same for two patterns interacting.

**147. Bearing on gravity before commitment.** *(Deduction; a connection, not a result)*
- Allen supposes gravity responds to patterned possibility before commitment (Q55). Take two masses, each on two routes. If gravity acts between the patterns, the gravitational energy differs between the four joint alternatives, because the separations differ. Its cross part is not zero.
- Then by result 145 a relationship forms between the two masses that neither can undo alone, with nothing settled.
- That is what the proposed experiments recorded under Q55 would look for. So Allen's supposition, with the rules on trial, makes a definite statement about them: the relationship forms. The alternative answer to Q55 (gravity answers only to what is actual) says it does not.
- Not performed. Nothing is claimed about the outcome.

**148. What is assumed and what follows; attempts to break.** *(Accounting + Deduction)*
- Assumed: R59 (on trial); R60 (definition); arrows adding (provisional); the interaction energy depends on the joint alternative and is too weak to move a pattern from one route to another; each alternative turns at its own rate (R30, R31); devices as in R58.
- Follows: the product form for independent patterns; that reversing one alternative is beyond local devices; the four-part split; that only the cross part relates; the cosine; that nothing is settled; reversibility.
- **Could a cleverer local device undo it?** 2,000 random pairs of local devices: none changes the measure.
- **Could B signal to A through it?** A's own odds do not change with anything done to B. Consistent with locality (R24).
- **A stronger interaction** would move patterns between routes. Not covered.
- **Is "relationship" the right word?** Allen's ruling in exchange 26: "Patterned possibility already has relationships before commitment." This is one, with a measure, made by an energy and not by a commitment.
- **What a later commitment does.** If B's route is then settled, A's exit after recombination "necessarily follows" in the sense of R20. Whether that reaches back is the open retroactivity question. Not pursued.
- **Many alternatives.** Only two routes each were tried.
- Verdict: not broken.

**149. What exactly B records about A.** *(Calculation)*
- Allen asked (exchange 33): is it B's route that records A's route, or the relationship between B's possibilities?
- **The relationship between B's possibilities.**

| A's | against B's | odds of the four pairings |
|---|---|---|
| route | route | ¼ ¼ ¼ ¼ |
| route | exit after recombination | ½ 0 0 ½ |
| exit | route | ½ 0 0 ½ |
| exit | exit | ¼ ¼ ¼ ¼ |

- A's route and B's route are unrelated. If A is on route 0, B's two routes contribute alike; if A is on route 1, B's two routes contribute oppositely. Either way B is as likely on one route as the other. What differs is the relation between B's two possibilities, which shows only if B's routes are recombined.
- Conversely B's route goes with A's exit. The pattern is the same seen from either side.
- So a record need not be a settled alternative of the recorder. It can be a relationship among the recorder's possibilities.

**150. A commits to a route.** *(Calculation + Deduction)*
- **Has become a fact:** that A was on that route. Nothing else has occurred anywhere.
- **Remains open:** B's route. Even odds, as before.
- **Certain about B:** which exit B would leave by if its routes were recombined. A on route 0, B exits +; A on route 1, B exits −.
- B's possibilities now have a definite relationship to each other, which before they had only jointly with A.

**151. A commits to an exit after recombination.** *(Calculation + Deduction)*
- **Has become a fact:** that A left by that exit.
- **Remains open:** which exit B would take if recombined. Even odds.
- **Certain about B:** B's route. A exits +, B is on route 0; A exits −, B on route 1.
- The two cases are mirror images. What A commits *to* decides which question about B becomes certain and which stays open.

**152. Open and certain are not mutually exclusive. And if B never meets anything.** *(Deduction)*
- "What remains open" and "what can be predicted with certainty" are about **different questions** concerning B, so both hold at once. After A commits to a route, B's route is open and B's exit is certain. No pattern of B makes both certain.
- And "certain" is not "actual." Three things are distinct:
  1. a **fact:** something that became actual (A's route);
  2. a **definite pattern:** possibility whose form is settled (B's two routes now stand in a definite relation);
  3. a **certain prediction:** what would become actual if a particular thing were done (recombine B, and something responds to its exit).
- By R20 a commitment settles "what became actual and whatever necessarily follows." What necessarily follows here is item 2. Item 3 is a consequence of item 2. Neither is an event at B.
- **If B never encounters anything that would settle the predicted alternative:** then nothing ever becomes actual about it. The prediction is never borne out or refuted. If B's route is settled instead, it comes out either way with even odds, and the certain prediction concerned something that never happened. No contradiction, because the prediction was conditional. This fits R22: the alternatives a commitment picks from are those the surroundings would respond to differently, and at B nothing has responded.
- Whether "a definite pattern at B" should be called a fact about B is a matter of words so long as it makes no difference to any odds. It makes none (result 154).

**153. The order reversed.** *(Calculation)*
- B commits to a route: A's exit becomes certain, A's route stays open. B commits to an exit: A's route becomes certain, A's exit stays open. Mirror image of results 150, 151.
- Joint odds of (A's route, B's exit), reckoned A first: ½ 0 0 ½. Reckoned B first: ½ 0 0 ½. From the joint totals directly: ½ 0 0 ½.
- The zero entries need no rule about commitment at all. The joint alternative "A on route 1 and B exits +" has two contributions that cancel. An alternative whose total is nothing has no odds (R7, R13): the oldest rule in the record. The certainty of results 150–151 is that cancellation.

**154. Does "nothing local changes the other's observations" force the rule?** *(Calculation + Deduction)*
- Four candidate rules for what A's commitment does to the rest. Standard measurement theory not assumed.

| rule | B's unconditioned odds unchanged: product pattern | related pattern | odds of the cancelled alternative |
|---|---|---|---|
| keep the surviving part exactly as it is | yes | yes | 0 |
| also settle, or scramble, B's routes | **no** | yes | 0.25 |
| nothing follows for the rest | yes | yes | **0.25** |
| reset the rest to a fixed pattern | yes | **no** | 0.5 |

- **Allen's requirement alone does not force the rule.** "Nothing follows for the rest" satisfies it completely. It fails for another reason: it lets the cancelled alternative occur a quarter of the time.
- The requirement does exclude rules that do **more** than necessary to the rest: settling or scrambling B's routes changes B's own fringe in the product case, so A could signal by choosing to commit.
- What forces the rule: the odds of joint alternatives come from their totals, whichever commitment is reckoned first (R61). That fixes B's odds for every device given A's outcome. A pattern is fixed by its odds for every device. So the rest is left as **the part of the joint pattern consistent with the fact, relationships intact.**
- Then Allen's requirement follows from it; it does not have to be added.
- This is the rule reached in exchange 5 (a commitment settles only what became actual), now with reasons, and it answers R21: surviving relationships stay intact.

**155. Surviving relationships with a third thing.** *(Calculation)*
- A chain: A related to B, B related to C. A commits to a route. The relationship between B and C is whole after either outcome (measure 1 and 1).
- A independent of a related pair B–C. A commits. Keeping the surviving part: B and C together are unchanged. Scrambling B's routes: B and C together are changed, by something done only to A. Excluded by Allen's requirement applied to B and C jointly.

**156. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- From existing rules: zero total, zero odds (R7, R13); the square rule (R16); R20; R22; R59; R60.
- Added: R61 (order of reckoning does not matter); R62 (Allen's requirement); that a pattern is fixed by its odds for every device.
- **"Fixed by its odds for every device."** If two different patterns gave the same odds for everything, the rule would be undetermined between them and nothing could tell. Then the difference is not physical in this picture.
- **Is the definite pattern at B a fact?** If it were a fact it would be a commitment with no local cause, against locality (R24). Reading it as a definite pattern avoids that. But "necessarily follows" in R20 then has to include changes in possibility far away. Is that a change at B? No odds at B change unless A's outcome is used. This is the retroactivity and locality question in another form, and it is not settled here.
- **Only two routes each, one kind of relationship.** Not general.
- **Mixed descriptions.** After A commits and before A's outcome is known at B, B is described by odds over two patterns. That is ignorance of a fact, not an open possibility. The two are kept distinct.
- **R61 takes time order for granted** and says it does not matter. For commitments far apart, which is first may not be a fact at all. Not examined.
- Verdict: not broken. The update rule is conditionally derived. Allen's requirement is necessary and not sufficient.

**157. A commitment that leaves two alternatives open.** *(Calculation)*
- Allen's case (exchange 34): the pair has three joint alternatives, 00, 11, 22. A's commitment settles only whether A is on route 2 or among routes 0 and 1.
- Suppose "among 0 and 1." Three devices compared, plus one rival rule:

| device or rule | B alone: route odds | B's own fringe | pair, both recombined: exits agree |
|---|---|---|---|
| leaves the two untouched | ½, ½ | none | always |
| half-turn in one of them | ½, ½ | none | never |
| secretly records which route | ½, ½ | none | half the time |

- **B alone can distinguish nothing.** B shows even odds and no fringe in all three, because A's route already goes with B's route. B alone cannot even tell that A committed.
- **Only the pair examined together distinguishes them:** exits always agree, never agree, or agree half the time.

**158. What protects the surviving relationship.** *(Deduction)*
- The relationship between 00 and 11 is kept when, and to the extent that, **nothing responds differently to route 0 and route 1.**
- By R22 the alternatives a commitment picks from are those the surroundings would respond to differently. The device responds differently to "2" and "not 2." If it responds identically to 0 and 1, no distinction between them exists anywhere, and there is nothing to act on their relationship.
- The three devices are three degrees of responding differently:
  - no difference: relationship untouched;
  - a difference of delay only, leaving no trace: the relationship is altered in a known way and A can undo it with a delay. Nothing is lost;
  - a difference that leaves a trace: a record. The relationship is no longer in the pair. It is in the pair together with the record (the faint record, result 21).
- Note that B already holds a full record of A's route, and the relationship between 00 and 11 survives all the same. A record held by a member of the relationship is part of it. A record held by something outside removes it from the pair.

**159. What the commitment itself must preserve.** *(Deduction + Calculation)*
- Separate the device's action (delays, records) from the bare settling of "2 or not 2." What must the bare settling preserve?
- Two tests, with unequal contributions (0.5, 0.3, 0.2) so that sizes can be seen:

| rule | B's unconditioned odds unchanged (R62) | same as settling A's exit directly (R63) |
|---|---|---|
| untouched | yes | yes |
| half-turn in one | yes | **no** |
| secret record | yes | **no** |
| sizes evened out | **no** | no |

- **Relative sizes** of the survivors are protected by Allen's requirement: evening them out changes B's route odds, with nothing done to B.
- **The relationship** between the survivors (their relative angle) is not protected by Allen's requirement: a half-turn or a hidden record passes it. It is protected by settling-in-stages (R63).
- So the bare commitment preserves, among the alternatives it leaves open: their relative sizes, their relationship to each other, and their relationships to other things. It removes the alternatives excluded by the fact and nothing else.
- Any half-turn or record is the device's doing and can be accounted for separately.

**160. When the other member is unrelated.** *(Calculation)*
- With B unrelated to A, B can test nothing, and only A's own later fringe tells: A's exit odds are (1, 0) untouched, (0, 1) with a half-turn, (½, ½) with a secret record.
- So the protection of the relationship does not depend on there being a partner. R63 does the work alone.

**161. What follows from existing rules, and what was added.** *(Accounting)*
- Existing: R20 ("What remains possible stays open"), R22, zero total zero odds, the square rule, R59, R61, the faint record.
- Added: R63 (settling in stages). R62 (Allen's requirement) used.
- R20 said the remaining possibilities stay open. It did not say in what form. R62 and R63 fix the form.

**162. Trying to break it.** *(Deduction)*
- **Can the pair tell a hidden record that has committed from one that has not?** No. Both give agreement half the time. Only an examination that includes the record could tell, and that is the question of where commitment happens, which remains the central gap.
- **Is "bare commitment" ever realised?** Every device does something. The claim is only that what a device does beyond settling can be stated separately, as delays and records, and that what is then left preserves the survivors. If some device's action could not be so separated, this would fail. Not shown impossible.
- **R63 may be too strong.** It forbids the commitment from doing anything not required. That is Allen's R20 made sharp, but it is an assumption about commitment, and commitment has no accepted rule (X6–X14). It should be read as: *if* commitment does only what R20 says.
- **Equal contributions hide the size test.** With equal sizes, "evening out" passes both tests. The unequal case is needed.
- **Three joint alternatives of one special form.** Not general.
- Verdict: not broken, conditional on R63.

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

**175. What binding means.** *(Definition, R67)*
- Bound: with no outside confinement, the separation stays confined for all time, while the whole is free to travel and spread.
- Related (result 142): the pair's pattern is not a product; odds do not multiply for every choice of local devices.
- These are defined independently. The questions are whether either implies the other.

**176. For independent patterns the centre and the separation are tied.** *(Deduction + Calculation)*
- If two patterns are independent, the spreads of their positions add. Then the spread of the centre and the spread of the separation are both made of the same two numbers, and
  (smaller mass share)² × spread of separation ≤ spread of centre ≤ (larger mass share)² × spread of separation.
  ("Spread" here is the variance.)
- Equal masses: the centre's spread must be **exactly a quarter** of the separation's. Masses 1 : 3: between 0.0625 and 0.5625. Masses 1 : 1836: up to 0.9989.
- In every case: an independent pair's centre is placed more sharply than its separation.
- Uses only: independence (R60) and that spreads of independent things add.

**177. Bound and completely independent: only for an instant.** *(Calculation)*
- A bound pair, equal masses, no outside confinement. The centre is free, so it spreads (R30, R52). The separation is held. Centre started with exactly the quarter that independence needs:

| time | spread of centre | spread of separation | relationship |
|---|---|---|---|
| 0 | 0.25 | 1.00 | 0.000 |
| 1 | 0.50 | 1.00 | 0.106 |
| 2 | 1.25 | 1.00 | 0.293 |
| 4 | 4.25 | 1.00 | 0.553 |
| 8 | 16.25 | 1.00 | 0.758 |

- Started with any other spread of the centre, the pair is related from the start: 0.255 (centre sharper), 0.200, 0.529 (broader).
- **Answer to Allen's first question: no,** not for any length of time. A separation that stays confined while the whole is free to spread forces a relationship: wherever one is found, the other is near. Independence holds at most at one instant, for one particular spread of the centre.
- Why, in a sentence: the attraction acts on the separation, the separation belongs to neither member, and the centre is free. The only way for both members to spread while their separation does not is for their positions to go together.
- The attraction's energy has a cross part (it depends on the separation, not on each position singly), so result 145 already says it creates a relationship. This is that result for positions.

**178. With outside confinement, independence is possible.** *(Deduction)*
- Two patterns held in one outside trap, not acting on each other, are each confined, so their separation is confined, and they are a product. Bound-looking and independent.
- That is why Allen excluded outside confinement. The confinement there belongs to each member separately. It is not binding in the sense of R67.

**179. Related and entirely unbound.** *(Calculation)*
- Two free independent packets: separation spreads (1, 5, 65); relationship 0 throughout. Unbound and unrelated.
- The bound pair of result 177 at time 4, with the attraction then removed. Each member moves freely by itself:

| time after removal | spread of separation | relationship |
|---|---|---|
| 0 | 1 | 0.5528 |
| 1 | 2 | 0.5528 |
| 2 | 5 | 0.5528 |
| 4 | 17 | 0.5528 |

- **Answer to Allen's second question: yes.** The separation grows without limit and the relationship does not change at all. Free motion of each member is a local device, and local devices neither make nor unmake a relationship (result 143).
- So a relationship outlives the binding that made it. This is history-independence at work (R65): the past interaction is over, and what it can still influence is carried in the present pattern.

**180. What distinguishes a relationship that merely exists from one that holds.** *(Deduction + Calculation)*
- **Not the amount of relationship.** A bound pair can have none at an instant (result 177, time 0); an unbound pair can have a great deal (result 179).
- **The energy's answer to stretching** (R51). Stretch every separation by a factor k:

| k | bound: energy | bound: pull part of stress | after removal: energy | pull part |
|---|---|---|---|---|
| 0.8 | 0.551 | −0.32 | 0.391 | 0 |
| 1.0 | 0.500 | −0.50 | 0.250 | 0 |
| 1.25 | 0.551 | −0.78 | 0.160 | 0 |

- Bound: the energy is least at the pair's own size and rises either way. There is a pull, balanced by the push of the members' motion (result 103). Stretching costs energy, and energy is conserved (R48), so the pair cannot come apart unaided.
- After removal: the energy only falls as the pair spreads. Nothing pulls. Nothing resists.
- **So the existing rules supply the distinction:** a relationship that holds is one accompanied by a present energy that depends on the separation and rises when it is stretched. A relationship that merely exists is carried by the pattern alone, with no energy answering to it.
- In Allen's terms (exchange 25): binding is a quality of the relationships between patterns. Here: the *relationship* is in the pattern of possibility; the *holding* is in how energy answers when that relationship is stretched. They are two things, and they can come apart.
- A third mark, from the turning rules: the separation part of a bound pair turns at one rate and does not change (R31). The separation part of an unbound pair holds many rates and spreads.

**181. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Assumptions: R60 (independence), R67 (binding); spreads of independent things add (mathematics); a free pattern spreads (R30, R52); the attraction depends only on the separation; R48; R51; R65; space taken for granted; one dimension, equal masses, one form of attraction in the computations.
- **Heavy bodies.** The centre of a heavy pair spreads extremely slowly (the rate goes inversely as the mass). Two orbiting stars are bound and, for all practical purposes, not related in this sense for an immense time. The claim is about the pattern left alone for long enough. In practice the surroundings keep settling where a heavy pair is.
- **A commitment that places the centre.** If something settles the pair's position more sharply than the quarter, the members become related the other way (result 177, first row of the second table). So settling the centre does not restore independence either, except at the one value.
- **Ignorance is not relationship.** Not knowing where a bound pair is gives positions that go together, without any relationship in the present sense. The measure used here is nil for that case. Kept distinct.
- **Unequal masses.** Result 176 loosens: a heavy member with a light one can be independent over a range of centre spreads. A freely spreading centre still leaves the range in time.
- **Identical patterns** excluded by Allen's statement of the case.
- **More than two.** Not tried.
- Verdict: not broken. Binding without outside confinement implies relationship over time; relationship does not imply binding; what distinguishes holding is the energy's response to stretching.

**182. An energy valley is not sufficient for binding.** *(Calculation; a correction to result 180)*
- Allen asked (exchange 38): with a finite-depth attraction, can a pattern whose average energy is at a minimum under stretching still contain possibilities that escape? **Yes.**

| attraction, pattern | valley | average energy there | part held | odds of separation beyond 12, later |
|---|---|---|---|---|
| depth 2, plain hump | at k = 0.85 | −1.179 | 0.9957 | 0.0042 |
| depth 0.6, plain hump | at k = 1.45 | −0.222 | 0.9862 | 0.0119 |
| depth 2, two-lobed | at k = 1.35 | −0.011 | 0.8846 | 0.1188 |

- Each pattern sits at a true minimum of its average energy under stretching, with the average below the energy of being apart. Each still has a part that leaves: 0.4%, 1.2%, 12%.
- Why: the valley concerns the **average** energy of one family of shapes. A pattern is a sum of parts turning at different rates (R31). Each part keeps its own energy. Parts with more energy than it takes to be apart leave, whatever the average.
- So result 180 gave a necessary mark of holding, not a sufficient condition for being bound. What is sufficient: **every part** of the separation's pattern has less energy than being apart requires. A single-rate pattern below that energy is the clean case.
- Binding then comes in degrees: a pattern is held to the extent of its held part.

**183. Deliberate stretching and free spreading.** *(Deduction)*
- **Stretching** (R51) is done to a pattern: every separation is changed in proportion, slowly, with the pattern's counts kept, and the energy that must be supplied or is given up is the stress. It is a question put to the pattern.
- **Free spreading** is what a pattern does when left: its parts turn at their different rates and it changes shape. No energy is supplied or released. Each part keeps its energy.
- A pattern can sit at the bottom of the valley for stretching and still spread freely (result 182). A free centre spreads with no energy change at all. Conversely a single-rate bound pattern does not spread and still answers to stretching.
- Result 180's table was about stretching. Result 177's growth of the centre was free spreading. They should not have been set side by side without saying so.

**184. What "confined over time" requires.** *(Deduction)*
- With Allen's proviso (the separation itself remains confined over time): R67 is met exactly only by a pattern all of whose parts are held. For others, part of the possibility is of a bound pair and part is of two things apart, and nothing is settled between them unless something commits.

**185. How slowly a free centre spreads.** *(Calculation)*
- Time for the centre's spread to double: 2 × mass × spread² ÷ ħ.

| thing, placed to within | time to double |
|---|---|
| electron, 1 nm | 1.7 × 10⁻¹⁴ s |
| large molecule, 1 nm | 1.9 × 10⁻⁸ s |
| dust grain of 10⁻¹⁵ kg, 1 nm | 19 s |
| the same grain, 1 micron | 1.9 × 10⁷ s (seven months) |
| one gram, 1 micron | 1.9 × 10¹⁹ s (600 billion years) |

- From the budget rule alone. A heavy thing that is once narrowly placed stays so. That is not being located by a fact. It is slowness.

**186. The whole on two routes: internal relationships identical on both.** *(Deduction)*
- The pattern is (route L + route R) × (the internal pattern). A product. The internal activity, however vigorous, does nothing to the routes. Recombine them and the fringe is whole, at all times.
- By R22 the alternatives a commitment picks from are those something would respond to differently. Here nothing responds differently to the two routes. So the routes are not even alternatives for a commitment. **No commitment between them is possible from within.**

**187. Some internal relationship responds differently on the two routes.** *(Calculation)*
- One internal relationship turning at a different rate on each route: the fringe of the centre goes 1.000, 0.878, 0.540, 0.000, 0.416, 1.000. It vanishes and comes back. The odds of the two routes are ½ and ½ throughout.
- Many internal relationships, each with its own difference:

| number | fringe at time 1 | at time 3 | largest return later |
|---|---|---|---|
| 3 | 0.486 | 0.018 | 0.997 |
| 10 | 0.224 | 6 × 10⁻⁸ | 0.52 |
| 30 | 0.006 | 4 × 10⁻¹⁹ | 3 × 10⁻⁴ |
| 100 | 0.000 | 10⁻⁵⁹ | 2 × 10⁻¹⁸ |

- The thing's own insides become a record of which route it took (the faint record, held inside). With many internal relationships the fringe goes and, for practical purposes, never returns.
- A physical instance from our own rules: turning is slower nearer a mass (R36). A thing on two routes at different heights has every internal rate slightly different on the two. Its own internal activity then removes its centre's fringe. *This has been proposed in the literature; from memory, not checked.*

**188. Can either produce commitment without anything external responding?** *(Deduction)*
- **Identical on both routes:** no. Not even the alternatives exist.
- **Responding differently:** the alternatives now exist (R22), and a complete record exists inside the thing. But no rule on trial makes a record a fact. "A record is what commits" was retired (X6). "Commits once the distinction multiplies by its own interactions" was retired (X12), on the evidence of a chain whose fringe returned. So by the existing rules: **no.** Everything short of commitment happens; commitment does not follow.
- It is not shown impossible either. R27 (commitment carrier by carrier, by chance) is left open with no rate. If it held, internal carriers could commit, and an isolated thing could locate itself. Nothing in the record decides this.
- "External" is relative. The internal relationships are internal to the thing and external to its location. Result 158 found that a record held within a relationship does not disturb it; here the record is within the thing and outside the relationship between its two routes.
- A test in principle: if nothing has committed, the fringe can be brought back by undoing the internal differences, or by examining centre and insides together (result 146). If something has committed, it cannot. For three internal relationships that is a feasible distinction; for 10²³ it is not.

**189. Three things kept distinct; and attempts to break.** *(Deduction)*
- **Spreading very slowly** (result 185): the pattern is narrow and stays narrow. Nothing lost, nothing settled. Both routes were never present.
- **Losing observable interference** (result 187): both routes are present with even odds. The centre alone shows no fringe. Centre and insides together would. Reversible in principle. Nothing is a fact.
- **Becoming located:** one route became actual. The other is no longer possible. A fact (R18, R20), independent of what happens later (R26).
- The second is indistinguishable from the third by looking at the centre alone, and for large things by any practicable means. By the rules it is still not the third.
- **Break: does the second become the third "for all practical purposes"?** If no examination that could tell them apart is ever possible, is the difference physical? R65 says everything the past can influence is carried by the present; in the second case the present still holds both routes. So in this picture the difference is real even when untestable. That is a commitment of the picture, and a cost.
- **Break: result 186 assumes perfect identity** of internal evolution on the two routes. Any real pair of routes differs slightly (result 187's instance), so the first situation is an idealisation.
- **Break: a thing is never isolated.** True, and outside Allen's question. With surroundings, the second case happens faster and the same gap remains.
- Verdict: the existing rules do not let an isolated bound thing make its own location a fact. They let it lose its own interference. Where commitment happens is still open, and this is the plainest form of the question so far.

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

**197. If an opportunity passes without commitment, must the pattern remain unchanged?** *(Calculation + Deduction)*
- Allen's question (exchange 40). **No. It must change,** whenever the components had different chances.
- A pattern with two turning rates, 1 and 3, each component linked to a distant partner's alternative. Under Allen's supposition the faster component commits three times as readily. The partner's odds, not sorted:

| time the interaction is present | if the pattern is left unchanged | if the faster component is made less likely |
|---|---|---|
| 0 | 0.5, 0.5 | 0.5, 0.5 |
| 2 | 0.459, 0.541 | 0.5, 0.5 |
| 6 | 0.416, 0.584 | 0.5, 0.5 |

- Left unchanged, the faster component gets extra chances every time nothing happens, and its total odds grow. The partner's odds shift with how long the interaction was present at the object. The object's side could signal by switching the interaction on.
- **So: yes, the faster component becoming less likely to survive an unsuccessful opportunity is exactly what prevents signalling.** Nothing happening is itself informative: the readier component would more probably have committed by now.
- From existing rules: conserved total odds for each alternative (R14) and no signalling (R62).

**198. Has every dependence on the pattern been excluded? No.** *(Calculation + Deduction; a correction)*
- Allen: "You've excluded dependence on how distinguishable the record is under the tested rules. Have you excluded every dependence on the pattern?"
- Test: a distant partner leaves a marker in one of several pairs of patterns, all with the same unsorted odds. A chance that depends on the pattern is safe only if its average over the partner's two answers is the same for every reading.

| the chance depends on | averages for three readings | signal |
|---|---|---|
| the odds that the marker is "0" | 0.5, 0.5, 0.5 | none |
| the odds of "alike" | 0.5, 0.5, 0.5 | none |
| the average turning rate | 2, 2, 2 | none |
| the degree of record under a flip | 1, 0, 0.70 | **yes** |
| the square of the odds of "0" | 0.5, 0.25, 0.37 | **yes** |
| how definite the marker is | 1, 0, 0.70 | **yes** |

- **What survives:** a chance that is itself the odds of some fixed alternative (or a fixed combination of such odds, like an average rate). **What fails:** anything that is not the odds of an alternative.
- Why: the partner can produce the same unsorted description from different pairs of patterns. Odds average the same way whatever the pair. Other features do not.
- So the pattern may determine the chance, in just the way it determines every other odds in the picture (R13, R16). Exchange 39's conclusion was too broad and is corrected. What the interaction supplies is the alternative and the rate; what the pattern supplies is the odds.

**199. Dividing one opportunity into two.** *(Calculation)*
- Allen's requirement: one opportunity of length t and two of length t/2 give the same predictions.
- For the chance that a component has committed:

| law | one interval | two halves | same |
|---|---|---|---|
| proportional to the time | 0.20, 0.60 | 0.19, 0.51 | **no** |
| a waiting law, 1 − exp(−rate × t) | 0.181, 0.451 | 0.181, 0.451 | yes |

- **Forced:** the waiting law. "Proportional to turning rate per unit time" has to mean a rate, with the chance of having committed rising as 1 − exp(−rate × time). The rate cannot depend on how much of the pattern the component is, or the halves would not compose.

**200. What an unsuccessful opportunity does to the relationship between components.** *(Calculation + Deduction)*
- Three candidates, with the relationship left between the two components in the unsorted description, for one, two and eight intervals:

| rule | 1 | 2 | 8 | component odds kept |
|---|---|---|---|---|
| survivors re-weighted, relationship kept | 0.6703 | 0.6703 | 0.6703 | yes |
| survivors re-weighted, relationship scrambled | 0 | 0 | 0 | yes |
| pattern left unchanged | 0.684 | 0.672 | 0.661 | **no** |

- "Left unchanged" fails twice: odds not conserved, and it depends on how the interval is divided.
- "Scrambled" keeps the odds and is the same however divided, but an opportunity of no length at all destroys the relationship. That contradicts smooth change (R10): doing nothing for no time must change nothing. It amounts to a hidden record, which is a device's doing, not the bare opportunity's (result 158).
- "Re-weighted, relationship kept" passes all three. The relationship between two components then fades in the unsorted description as exp(−(rate₁ + rate₂) × t ÷ 2): 0.6703 computed and expected.
- Note this fading occurs even for equal rates. It is not the unsuccessful opportunities that cause it but the successful ones.

**201. Allen's turning supposition, tested.** *(Deduction)*
- "Each component has a chance of commitment proportional to its turning rate per unit time, while an interaction is present."
- **Signalling:** passes. The chance of some commitment is then the pattern's average turning rate times a constant, which is of the allowed form (result 198, third row).
- **With result 197:** the faster-turning component is the readier to commit, and fades from the surviving pattern when nothing happens.
- **With result 199:** the rate is constant × turning rate, the law a waiting law.
- **Consequences, none adjusted:**
  - turning at rest is mass (R33), so heavier things have proportionally more chances. A proton turns 1.4 × 10²⁴ times a second, an electron 7.8 × 10²⁰, a 10⁻¹⁵ kg grain 8.5 × 10³⁵;
  - a moving thing turns more slowly by its speed (R30), so it has fewer chances per second, by the same factor that lengthens a fast particle's life (result 47); *(Withdrawn in exchange 41 for commitments to a place: result 209. Speed is not a property of a place, so it cannot set the rate of settling one.)*
  - light does not turn along its route (R34), so it has no chance of its own. It would commit only where something that turns meets it.
- These are consequences of the supposition, not confirmations. The first has the right direction for large things being located. The constant is unknown and must be extremely small (result 194).

**202. What the supposition leaves undetermined.** *(Deduction)*
- "Each component" means each single-rate part. When two parts turn at the same rate (an object on two routes of equal energy), the division into components is not unique: the two routes, or "both alike" and "both opposed," are equally good divisions. The supposition does not say which is committed to. The predictions differ: commitment to a route spoils the fringe; commitment to alike-or-opposed does not.
- So turning can set the **rate.** It cannot set the **alternatives.** Those have to come from the interaction, as R22 already says.
- A combined form, offered and not adopted: while an interaction capable of telling certain alternatives apart is present, the pattern commits to one of them at a rate proportional to its turning.

**203. From existing rules, and every addition.** *(Accounting)*
- From existing rules: no signalling (R62), order (R61), history-independence (R65), conserved odds (R14), smooth change (R10), what a commitment leaves (results 154, 171), the turning rules (R30, R33, R34).
- Results that follow: a chance may depend on the pattern only as odds do (R68); an unsuccessful opportunity re-weights the survivors (R69).
- Additions:
  1. an interaction supplies the opportunity (R27b, on trial);
  2. dividing an opportunity changes nothing (R70, Allen's requirement);
  3. the chance is proportional to turning (R71, Allen's supposition);
  4. the bare opportunity does nothing beyond what its chances require (in R69);
  5. a distant partner is available in principle (R66 a);
  6. an unknown constant of proportion.

**204. Trying to break it.** *(Deduction; partly from memory)*
- **Does re-weighting let the partner signal the other way?** No. The object's unsorted description changes in a way that does not depend on what the partner does.
- **Energy.** Each component's total odds are conserved, so the average energy is. But a given run that ends in commitment to the faster component has more energy than the pattern's average, and one that ends in the slower has less. Conservation holds on average, not run by run. Whether that is acceptable under R48 is not examined.
- **"While an interaction is present."** What counts as present, and whether the constant depends on the interaction's strength, is open.
- **Rates this large.** With turning rates of 10²⁰ to 10³⁵ per second, the constant must be tiny for interference to be seen at all. Known proposals of this general kind use about one event per 10¹⁶ seconds per heavy particle. *From memory; not checked.* That would make the constant of order 10⁻⁴⁰.
- **A pattern of one rate.** It commits to itself, which changes nothing (R64). So a single-rate thing alone has nothing to lose. Consistent.
- **Is result 198 the whole truth?** It was shown for one marker and three readings, and argued in general. The general argument needs the partner to be able to realise every pair of patterns with the same unsorted description. Assumed.
- Verdict: not broken. Allen's objection stands: the pattern is not excluded. His turning supposition survives the tests applied and fixes the rate but not the alternatives.

**205. Two connected places: the test.** *(Setup, as Allen specified in exchange 41)*
- Two places a thing can pass between. The agreeing pattern (both places alike) and the opposing pattern (both places opposed) each have even odds for the two places. They turn at different rates, the agreeing one slower: 9 and 11 in the computation.
- An interaction settles location: the outcome is "found at place 1" or "found at place 2."
- Question: can the faster pattern commit more often, with no signalling and never finding the thing at an empty place?

**206. No. Three ways of trying, each failing differently.** *(Calculation + Deduction)*
- **Version 1: the chance has the form of odds, and the total rate is proportional to the pattern's turning.** No signalling, by result 198. The form then forces what each outcome responds to: "found at place 1" must respond mostly to place 1 and slightly, in the opposite sense, to place 2.

| pattern | found at 1 | found at 2 | total |
|---|---|---|---|
| agreeing (rate 9) | 0.0450 | 0.0450 | 0.090 |
| opposing (rate 11) | 0.0550 | 0.0550 | 0.110 |
| wholly at place 1 | 0.0997 | **0.00025** | 0.100 |
| wholly at place 2 | **0.00025** | 0.0997 | 0.100 |

  The totals and the individual outcomes for the two spread patterns are as wanted. But **a thing wholly at one place is sometimes found at the other, where it had no odds of being.** The rate of that is the chance constant × (difference of rates)² ÷ (16 × mean rate). It breaks the oldest rule: no total, no odds (R7, R13).
- **Version 2: never find the thing at an empty place.** Then each outcome's rate must be a fixed number times the odds of that place, and nothing else. The agreeing and opposing patterns have the same location odds, so they **commit equally often.** Turning has no say.
- **Version 3: the rate is the pattern's own turning rate, and the place is chosen by the pattern's location odds.** Individual outcomes are right and no empty place is chosen. But the chance is no longer the odds of anything, and **a distant partner can signal:** leaving the thing as (agreeing or opposing), or as (at 1 or at 2), gives odds of then finding "agreeing" of 0.5050 against 0.5000. The signal is chance constant × difference of rates × time ÷ 4.
- So: no signalling, no empty place, and faster-commits-more cannot all hold. Any two can.

**207. Exactly where it breaks.** *(Deduction)*
- The supposition worked in result 201 because there the alternatives committed to were the single-rate components themselves. Each alternative had its own rate, and the rate could be attached to it.
- Here the alternatives are places, and a place has no turning rate of its own: a thing at one place is a sum of the slower and the faster pattern. The rate belongs to the pattern and the outcome belongs to the place, and the two do not fit together.
- General statement: **turning and the interaction can independently fix the rate and the alternatives only when each alternative has a definite turning rate.** Otherwise a rate that differs between patterns cannot be attached to outcomes without one of the three failures.
- Result 202 said turning cannot set the alternatives. This is stronger: when the interaction sets alternatives that are not single-rate, the pattern's turning cannot set the rate either.

**208. The energy cost of settling location.** *(Calculation)*
- Start with the lowest-energy pattern, the agreeing one. Settle its location. Found at place 1 or at place 2, its energy has risen by **half the difference** between the two rates, every time.
- For the opposing pattern the energy falls by the same amount, every time.
- So this is not a matter of conservation holding on average (result 204). For the lowest pattern every single settlement costs energy, and there is no run in which it is repaid. If energy is locally conserved (R48), something must supply it: the responder, or the interaction.
- The same in open space: a thing placed to within a spread s gains at least ħ² ÷ (8 m s²), because less room forces more travel (result 103).

| thing | placed to 10⁻⁷ m | placed to 10⁻⁹ m |
|---|---|---|
| electron | 10⁻⁶ eV | 0.0095 eV |
| proton | 5 × 10⁻¹⁰ eV | 5 × 10⁻⁶ eV |

- Small, never zero, and always the same sign for a thing at its lowest. A rule of commitment that settles location must say where this comes from.
- A second consequence: once settled at one place, the thing is no longer in a single-rate pattern. It begins to pass to the other place and back. The fact that it was found there stands (R26); its being there does not last.

**209. Whose turning should count?** *(Calculation + Deduction)*
- Tested against the requirement of result 206, version 2 (outcomes are places; never an empty place):

| whose turning sets the rate | compatible | agreeing and opposing commit |
|---|---|---|
| the pattern's own (differences between patterns) | **no** | at different rates |
| the thing's turning at rest, its mass, the same for every pattern | yes | equally |
| the responder's | yes | equally |
| the interaction's own energy at each place | yes | equally |

- **The pattern being settled:** only the part of its turning that is common to all its patterns can count. That is its mass. Differences of turning between patterns cannot. Speed is such a difference (a moving and a resting pattern turn differently, R30), so "moving things get fewer chances" is withdrawn for commitments to a place.
- **The responder:** its turning is a fixed number as far as the settled thing is concerned, so it is compatible. The same restriction then applies on its side: only what is common to the alternatives of the responder that are settled.
- **Something belonging to their interaction:** the interaction's energy is a function of the alternatives themselves (which place, which condition of the responder). It is attached to the outcomes by construction. It can differ from place to place without harm. It is not steerable from a distance. And it is where the energy of result 208 could come from.
- Not chosen among. All three compatible candidates are recorded. Nothing has been added to save the supposition.

**210. From existing rules, and what is assumed.** *(Accounting)*
- From existing rules: no total, no odds (R7, R13); the form a chance may take (R68); no signalling (R62); local conservation (R48); R30, R33.
- Assumed for the test: the outcomes are places; the settled thing is left at the place found (kept as it is); a distant partner is available (R66 a).
- Nothing new.

**211. Trying to break the break.** *(Deduction)*
- **Outcomes that are not sharp places.** If "found at 1" meant "mostly at 1," version 1's small admixture might be read as that. But the admixture has the opposite sense, and it is fixed by the thing's rates, not by the interaction. It would make what counts as a place depend on the pattern's energies. Not pursued.
- **Disconnected places.** If nothing passes between the places, the two patterns turn at the same rate and there is nothing to test. The break needs the connection.
- **A tiny effect.** The empty-place rate goes as the square of the rate difference over the mean rate. With rest turning in the mean it is minute. It is still a thing found where it could not be.
- **Could version 3's signal be undetectable?** It is proportional to the chance constant. Any non-zero constant gives a signal.
- **Is the mass version empty?** It makes the rate the same for every pattern of a thing, which is what version 2 requires. It still distinguishes things: heavier ones commit more readily. That much of result 201 survives.
- Verdict: the supposition breaks as stated, at a definite point. What survives is narrower.

**212. The energy of an interaction, and the energy available for a commitment.** *(Definition + Calculation)*
- **The energy of an interaction:** the part of the total energy that depends on both things together. It can be large, and it is negative when the two are bound.
- **The energy available:** how far the present pattern lies above the lowest pattern the same things could have. It is what could be given up. In the lowest pattern it is nothing, by definition.
- They are different quantities. Object and a two-level responder in their lowest joint pattern:

| interaction strength | energy of the interaction | energy available | settling location would raise the energy by |
|---|---|---|---|
| 0 | 0 | 0 | +0.500 |
| 0.5 | −0.121 | 0 | +0.485 |
| 2 | −1.414 | 0 | +0.354 |

- A stronger interaction has more energy in it and no more to give.

**213. In the lowest joint pattern neither can supply the energy.** *(Deduction + Calculation)*
- Settling location changes the pattern. Every pattern other than the lowest has more energy than the lowest. So settling location from the lowest joint pattern raises the energy, whichever place is found (table above), and the pair has nothing to pay with.
- If energy is conserved in every run (R72): the pair's energy is definite before and must be the same after, and the lowest pattern is the only one with that energy. So **nothing can change. No commitment to location is possible,** however strong the interaction and however plainly it tells the places apart.
- The opportunity is there (R27b). It cannot be used.

**214. With stored energy: an interaction that conserves energy exactly.** *(Calculation)*
- Responder: a ladder of closely spaced levels, holding energy. Object in its lower pattern. An interaction built so that the object can pass between its lower and higher patterns only by handing the difference to the responder or taking it back. Total energy is conserved by every outcome (checked exactly).
- Outcomes: "found at 1," "found at 2," and "opportunity unused." They exhaust the odds.

| responder | unused | found at 1 | found at 2 | object really at the place found |
|---|---|---|---|---|
| at its floor | 1.000 | 0 | 0 | — |
| definite energy, well above the floor | 0 | 0.5 | 0.5 | **0.500** |
| energy indefinite by 2 (cost 2) | 0 | 0.5 | 0.5 | 0.803 |
| indefinite by 8 | 0 | 0.5 | 0.5 | 0.985 |
| indefinite by 40 | 0 | 0.5 | 0.5 | 0.9994 |

- Energy accounts for the last row: total 298.0000 before and after, both outcomes; the object gains 2.0000 (half the difference of its rates); the responder gives up exactly 2.0000.
- **Yes:** with stored energy the same interaction produces a commitment to location with energy conserved in every run and with no signalling (the chances are odds of fixed alternatives).

**215. But stored energy alone is not enough. It must also be indefinite.** *(Calculation + Deduction)*
- Second row of the table: a responder with a definite amount of stored energy, far above its floor. The opportunity is always used, an outcome is announced, and the object is at the announced place only half the time. It has not been located at all.
- Why: with a definite energy to start with, how much the responder has afterwards records whether the object ended in its lower or its higher pattern. Being at one place *is* a definite relation between those two patterns. A record of which one destroys it (the faint record). The location has passed into a relationship between object and responder.
- The object is really located only so far as the responder cannot tell, from its own energy, whether it gave the cost or not. That needs its energy to be indefinite by much more than the cost.
- **Selecting an empty place:** a thing wholly at place 2 is "found at 1" with odds 0.5 (definite energy), 0.197, 0.015, 0.0006 as the indefiniteness grows. In each case this equals (1 − likeness of the responder's pattern to itself shifted by the cost) ÷ 2, computed both ways.
- So conservation in every run, no signalling, and never selecting an empty place hold together **only in the limit** of a responder whose energy is indefinite far beyond the cost. For any finite responder the third is approximate. With a responder of definite energy it fails completely.
- *Corrected in exchange 43 (results 221, 222).* "Only in the limit" holds if the responder must always give an answer. If it may sometimes give none, three levels suffice for an exact location. And "indefinite" was the wrong word: the responder's levels must stand in a definite relation to one another. Uncertainty about its energy, without that relation, gives nothing.
- Standard physics by this route: a sharp settling of something that does not go with a conserved quantity needs a large reference holding that quantity indefinitely. *From memory.*

**216. Unsuccessful opportunities.** *(Calculation)*
- A responder partly within the cost of its floor, object in its lower pattern: the opportunity goes unused with odds 0.5837. That is exactly the odds that the responder is within the cost of its floor.
- After an unused opportunity, the responder is within the cost of its floor with certainty, and the object is still in its lower pattern.
- So the unused opportunity leaves the part of the pattern that **could not pay.** This is result 197 again (an unsuccessful opportunity re-weights the survivors toward the component less able to commit), with the reason supplied: that component lacked the energy.
- The chance of use is the odds of a fixed alternative ("energy is available"). By result 198 it permits no signalling.

**217. Allen's question.** *(Assessment; not adopted)*
- "I'm wondering whether an interaction supplies the opportunity, but the availability of energy determines whether that opportunity can be used."
- In this arrangement, with conservation in every run, that is what happens:
  - the interaction supplies the opportunity, the same whatever the patterns;
  - the opportunity is used with a chance equal to the odds that the energy is available;
  - in a lowest joint pattern it is never used;
  - an unused opportunity leaves the part that could not pay.
- Two qualifications: availability is necessary, not sufficient (result 215); and "used" produces a located thing only as far as the responder's energy is indefinite.
- It also bears on result 188: an isolated bound thing in its lowest pattern cannot settle its own location, and this gives a reason. It has nothing to pay with.
- One worked arrangement. Kept as a question.

**218. What is assumed, and what follows.** *(Accounting)*
- Assumed: conservation in every run (R72); the opportunity from the interaction (R27b); chances as odds (R68); what a commitment leaves (results 154, 171); a responder with a ladder of levels; the particular energy-conserving interaction used.
- Follows: no commitment in the lowest joint pattern; the responder must hold energy and hold it indefinitely; the chance of use equals the odds of availability; unused opportunities leave what could not pay; the object gains half the difference and the responder loses it.
- The three candidates of result 209 remain open at Allen's direction. This result favours none of them directly: here the *rate* was not examined, only whether an opportunity can be used.

**219. Trying to break it.** *(Deduction)*
- **Conservation only on average.** Then result 213 fails: commitments in the lowest pattern would be allowed, with energy appearing from nowhere each time. R72 is doing the work, and it is an assumption.
- *Wrong; corrected by Allen in exchange 43 (result 220).* Conservation on average is enough for result 213. Every outcome from the lowest pattern has at least the lowest energy, so none can fall below to offset another's rise.
- **A different energy-conserving interaction.** Only one was built. Another might use an unavailable-energy component differently. The impossibility in the lowest pattern (result 213) does not depend on the construction; the detailed odds do.
- **A responder with a definite large energy** was expected to work and does not. The failure is instructive, not a flaw: it is the first place where "holds a great deal of energy" and "can settle a location" come apart.
- **Does indefinite energy in the responder require an earlier commitment to prepare it?** Not examined. If so there is a regress.
- **The location, once settled, does not last** (result 208). The object then holds more energy than its lowest and begins passing between the places.
- **Is "energy available" steerable from a distance?** It is the odds of a fixed alternative, so no.
- Verdict: not broken. Allen's question is answered yes in this arrangement, with two qualifications, and not adopted.

**220. The lowest-pattern result needs only conservation on average.** *(Deduction; Allen's correction)*
- Allen (exchange 43): "Conservation on average should suffice, since nothing can fall below the minimum to compensate."
- Right. From the lowest joint pattern every possible outcome has at least the lowest energy. If the average over outcomes must stay at the lowest, each outcome must be at the lowest, and the lowest pattern is the only one there. So nothing changes.
- Result 219 said the opposite and is corrected. Result 213 stands on the weaker assumption.

**221. The three-level responder.** *(Calculation)*
- Allen reported a construction by GPT: a three-level responder that gives an exact location two-thirds of the time, never selects an empty place, and gives no answer otherwise. Claude did not see it and rebuilt one from those properties.
- Responder levels 0, 1, 2, spaced by the object's rate difference, **all three related and alike.** Outcomes: found at 1, found at 2, no answer.
- Checked: the outcomes exhaust the odds; each keeps every total-energy sector to itself (R72 a, exactly).

| object | no answer | found at 1 | found at 2 | then really at the place found |
|---|---|---|---|---|
| lower pattern | ⅓ | ⅓ | ⅓ | 1.0000 |
| wholly at place 1 | ⅓ | ⅔ | **0** | 1.0000 |
| wholly at place 2 | ⅓ | **0** | ⅔ | 1.0000 |

- **The calculation is correct.** Exact location, never an empty place, no answer a third of the time, no signalling (fixed alternatives), sector-by-sector conservation.
- It corrects result 215: exactness does not need a large responder if "no answer" is allowed.
- **Conditional averages are not preserved** (R72 b). Object in its lower pattern, average energy before +0.5: after a success +1.0, after no answer −0.5. The successes are the runs that had the energy. Sector by sector nothing is created; outcome by outcome the averages differ.

**222. Where it can be broken: uncertainty of energy is not relation between energies.** *(Calculation)*
- **Same uncertainty, no relation.** Responder at level 0, 1 or 2 with odds ⅓ each. Everything fails. An object wholly at place 2 is "found at 1" a third of the time. After any answer the object is no better placed than before (0.5 for the lower pattern). The answers mean nothing.
- **Relation weakened by a factor c:**

| c | empty place selected | at the place announced |
|---|---|---|
| 1 | 0 | 1.00 |
| 0.9 | 0.033 | 0.95 |
| 0.5 | 0.167 | 0.75 |
| 0 | 0.333 | 0.50 |

- **Related but out of step** with the object, by an angle per level: empty place selected 0, 0.015, 0.333, 0.667 for angles 0, 0.3, a quarter turn, a half turn. At a half turn the answers are exactly reversed.
- **Used a second time.** After a success the responder is at level 1 exactly: its relation is spent. On a second use it answers "1" or "2" at random, and an object wholly at place 2 is "found at 1" half the time.
- So the construction's properties belong to **that preparation of the responder,** not to the interaction. "Never selects an empty place" holds while the responder's levels are related, in step with the object, and unused.
- What the responder supplies is therefore not uncertain energy but a **definite relation between its different energies.** A pattern holding several rates in a definite relation is one that changes (R31): a clock. And "in step with the object" is a matter of timing, since the object's lower and higher patterns drift in relation at their rate difference. To say where a thing is, one needs something that says when.
- Claude's wording in exchange 42 ("indefinite," "an uncounted heap of coins") suggested ignorance of the amount. That was wrong. The ladder responder there was also a related one. The remark that "large warm things have it" is withdrawn: warmth is uncertainty without relation.

**223. What remains unbroken, and what is owed.** *(Deduction)*
- Not broken: the arithmetic, the conservation, the absence of signalling. Preparing the responder in one of three related patterns, or in one of its three levels, leaves the same unsorted description, and the odds of each answer are the same (⅓) either way. Only the *meaning* of the answers differs.
- Owed: where the responder's related pattern came from. It is itself a pattern of the same kind as "the object at a place": a definite relation between different energies. Settling one such relation consumes another. That is the regress of Q96 in exact form.
- *Allen, exchange 45:* "Don't assume a chronological first relationship when time itself is supposed to arise from becoming." The word "regress," and "came from," assume an order in time. Read instead: every settled relationship presupposes others. Whether that needs a beginning is not to be assumed. Time is being taken for granted wherever "earlier" appears in results 223 and 234.

**224. Is an unsuccessful opportunity a commitment?** *(Deduction + Calculation)*
- Two readings. **(i) A commitment to "no answer":** something became actual, namely that this opportunity failed. **(ii) Nothing became actual:** the pattern simply holds, among its possibilities, one in which the responder ended at level 0 or 2.
- **They can be distinguished physically.** Leave the reading untaken, undo the interaction, and ask for the starting pattern back:

| what became actual | odds of recovering the start |
|---|---|
| nothing | 1.0000 |
| "answered or not," with the place left open | 0.5556 |
| everything | 0.3333 (lower pattern), 0.5556 (object at a place) |

- So interference between success and failure can be restored if and only if nothing became actual. The test is definite.

**225. Success and failure stand or fall together.** *(Deduction)*
- If a success, when it occurs, is a fact, then a failure cannot be restored to interfere with it: there is nothing for it to interfere with in the runs where success did not occur. The alternative that was settled is "answered or not," and it has two sides.
- If a failure leaves nothing actual and can be restored, then at that stage a success was not actual either.
- So one cannot hold that successes are commitments while failures are nothing. **An unsuccessful opportunity is a commitment to the unsuccessful outcome exactly when a successful one is a commitment.**
- *Allen's ruling, exchange 44:* "Accept that failure is a fact when the distinction between success and failure has itself been settled. Leave the more general claim open." Accepted in that form: failure is a fact when the distinction between success and failure has been settled. The stronger statement above, that success being a fact always makes failure one, is left open.
- This agrees with result 197: for the partner to be undisturbed, the pattern after an unused opportunity must be the re-weighted one. A pattern that has changed because something did not happen has registered that it did not happen.
- And it separates two things that exchange 42 ran together: the **interaction acting** (which divides the pattern into "answer" and "no answer" possibilities and settles nothing), and a **commitment among them.** "The opportunity was used" should mean the second.

**226. From existing rules, and what is added.** *(Accounting)*
- From existing rules: conserved odds (R14); no signalling (R62); a fact is not undone (R26); the faint record and its undoing (results 21, 146); unequal turning is change (R31).
- Added: R72 in form (a); that an interaction can in principle be undone with no reading taken.
- Not settled: when "answered or not" becomes a fact. That is the commitment question, unchanged.

**227. Trying to break the conclusions.** *(Deduction)*
- **The construction was rebuilt, not seen.** If GPT's differs in detail, results 221–222 are about Claude's rebuilding. The properties Allen reported are reproduced exactly.
- **Is two-thirds the best?** Not examined. A four-level version built the same way gave at most one half, so more levels is not simply better.
- **Undoing the interaction** needs the responder and object brought back together untouched. For three levels that is conceivable. For a large responder it is not practicable. The distinction of result 224 is then real and untestable, as in result 189.
- **"A clock."** The link between a related responder and timing is an interpretation of result 222, not a calculation.
- Verdict: the three-level calculation survives. Claude's claims in exchange 42 about "only in the limit" and "indefinite energy" do not.

**228. The answer depends only on how object and responder stand to each other.** *(Calculation)*
- A pattern "at phase t" is the pattern left to turn for a time t. Object at place 1 with a responder in step, both at phase 0: answers (no answer, at 1, at 2) = ⅓, ⅔, 0.
- Both advanced together by any amount: the same.
- The object advanced by half a turn and the responder not: ⅓, 0, ⅔. Reversed.
- So only the difference between them matters. A common advance of both changes nothing, as R58's proviso requires (shifting the whole experiment in time shifts nothing in its response).

**229. Neither needs a definite phase. The joint pattern can be stationary.** *(Calculation; confirms the result Allen reported from GPT)*
- Let the common phase be not definite at all: every value equally, object and responder always in step. Then:
  - the answers are still ⅓, ⅔, 0;
  - the object alone has no relation between its lower and higher patterns (even odds, nothing else). Alone it is at neither place;
  - the responder alone has no relation between its levels;
  - the joint pattern does not change with time.
- Sharper still: one joint pattern of a single total energy, "(higher, level 0) agreeing with (lower, level 1)." Answer: "at 1" with certainty. The opposing combination: "at 2" with certainty. The object alone, in both: even odds and no relation.
- **So settling where does not require settling when.** It requires a definite relationship between two patterns and nothing more. No phase of either, and no common time, is ever made definite.
- This also refines result 222: the responder's relation between its levels need not be its own. It can be held jointly with the object.

**230. What is then settled.** *(Deduction)*
- In the stationary case the alternatives are "agreeing" and "opposing" between object and responder. The answer "at 1" settles that they agree. That is the whole content of "the object is at place 1" there.
- Afterwards, in the stationary case, the object alone still has no relation between its patterns, and the responder sits at one level. Nothing is left "at a place" in any sense that does not mention a partner.
- With a responder at a definite phase (result 221) the object is left at a place. But "definite phase" there meant definite relative to whatever prepared the responder. The location inherited that reference. It was relative all along, one step removed.

**231. A second responder.** *(Calculation)*
- Three things: object, first responder, second responder. The first answers "at 1" (odds ⅔). The second is then asked.

| second responder | its answers (none, at 1, at 2) |
|---|---|
| in step with the other two; common phase not definite | ⅓, ⅔, 0 |
| unrelated to them, with a phase of its own | ⅓, ⅓, ⅓ |
| in step but half a turn off | ⅓, 0, ⅔ |
| all three at one definite phase | ⅓, ⅔, 0 |

- **Yes: a second responder can confirm the location without sharing the first one's clock,** in the sense that none of the three has a definite phase and there is no clock anywhere. What it must share is the relationship: it must be in step with the object and the first responder.
- A responder with a perfectly good definite phase of its own, unrelated to the others, confirms nothing. One that is in step but half a turn off contradicts the first every time.
- After the first answer, in the first case, the object alone still shows even odds and no relation. The second responder nevertheless finds it "at 1." The location is in the three-way relationship, not in the object.

**232. Relative to something, and in preexisting space.** *(Deduction)*
- **Establishing a location relative to something:** settling how the object's pattern stands to another pattern. Shown possible, with energy conserved, with nothing else definite. Confirmable by anything that shares the relationship, and by nothing that does not.
- **Establishing a location in preexisting space:** settling something about the object alone that every responder whatever would confirm. In this arrangement there is no such thing. No answer depends on the object's pattern alone; with an unrelated responder the answers are noise (result 222).
- What would look like preexisting space from inside: a very large company of things all in step with one another, so that any responder one is likely to meet already shares the relationship. Then every confirmation succeeds and the reference goes unnoticed. *A suggestion, not a result.* It is Allen's G8 seen from this side.
- **What is still taken for granted:** the two places. "Place 1" and "place 2," and an interaction that treats them differently, were put in. The result is that *which of two given places* is relational. It does not show that places arise from relationships.

**233. Available energy and the relationship between levels: two jobs.** *(Deduction)*
- Allen: "They appear to do different jobs." They do, on the evidence so far:
  - **available energy** (G13): whether the opportunity can be used at all. None in a lowest pattern (results 213, 220). The chance of use is the odds that the energy is there (result 216);
  - **the relationship** (G14): whether an answer, when given, means anything. Without it the same energy is spent and the answers are noise (result 222).
- They can be had separately. A responder at one high level has energy and no relationship. In the stationary agreeing pattern of result 229 the relationship is complete and the pair need have little to spare.
- Kept as two candidates.

**234. Trying to break it.** *(Deduction)*
- **"In step" is itself a relationship that had to be established.** Yes. The regress of result 223 is not removed; it is restated. Each settled relationship draws on an earlier one. Whether there is a first is open.
- **The first responder is spent** after answering (result 222). So the second cannot be compared with it afterwards; it must have been in step beforehand. A reference that survives use needs many levels (result 214).
- **Does a stationary joint pattern contradict "a responder is a clock"?** It corrects it. No clock is needed. What exchange 43 read as a clock was a relationship seen from one side.
- **Unknown common phase, or none?** Result 229 treated the common phase as every value equally, and also gave a single pattern of definite total energy in which no phase exists to be unknown. The second is the stronger case.
- **Three levels, two places, one arrangement.** As before.
- Verdict: not broken. GPT's reported result is confirmed. Where needs a relationship, not a when.

**235. With two alternatives and one thing, a place and an internal state cannot be told apart.** *(Deduction)*
- Allen (exchange 45): remove the assumption that the two alternatives are places. "They might equally be internal states."
- Two alternatives between which possibility can pass directly: the energy is the same table of numbers whether they are called places or internal states. Lower and higher patterns, passing back and forth, the cost of settling, the responder, results 205–234: all unchanged.
- So nothing so far has used the fact that the alternatives were places. R73 is really "which alternative is a relationship."

**236. What the relationships of direct passage do distinguish: nearness.** *(Calculation)*
- Many alternatives, one thing, started wholly on one of them.
- **Passage only between neighbours** (a chain). Odds of being found k steps away:

| time | k = 1 | k = 5 | k = 10 | k = 20 |
|---|---|---|---|---|
| 1 | 0.498 | 0.0001 | 0 | 0 |
| 3 | 0.026 | 0.242 | 0.0001 | 0 |
| 6 | 0.001 | 0.059 | 0.246 | 0 |
| 12 | 0 | 0.001 | 0.009 | 0.157 |

  The possibility arrives at k = 5, 10, 20 at times 1.85, 4.25, 9.15: in proportion to the number of steps. There is a nearer and a farther, and a limiting speed.
  *Corrected in exchange 46 (result 242), at Allen's prompting:* not a limiting speed. The zeros in the table are rounded. The odds far ahead are extremely small and not nil. There is a front with a characteristic speed, and no strict limit.
- **Passage from every alternative to every other.** At every time all the other alternatives have the same odds. No nearer or farther. No speed.
- So the pattern of which alternatives pass possibility directly to which **does** carry something: whether there is distance at all. Distance is the number of steps, and it agrees with distance as travel time (R39).
- But this does not tell a place from an internal state. A thing's internal levels, connected only each to the next, pass this test exactly as a row of places does.

**237. What a second thing adds: which label is shared.** *(Calculation)*
- Two things, each with two labels, a and b, two values each. Possibility passes in a and in b at comparable rates. For one thing alone the two labels are on the same footing.

| the two things act on each other | their a's become dependent | their b's | relationship between them |
|---|---|---|---|
| not at all | 0 | 0 | 0 |
| only when their a's are equal | 0.322 | 0 | 0.236 |
| only when their b's are equal | 0 | 0.366 | 0.226 |
| when a's are equal, and when b's are equal | 0.322 | 0.366 | 0.393 |
| according to one thing's b alone | 0 | 0 | 0 |

- The label on which their acting on each other depends is the label in which they come to be related. That label is functioning as "where they meet." The other is private.
- So what marks a label as place-like, for a pair, is in how they act on each other: an energy with a cross part (result 145) that depends on whether their labels coincide.

**238. Trying to break the distinction: give internal states selective interactions too.** *(Calculation + Deduction)*
- Done in the fourth row above: let the things also act on each other when their b's are equal. Then b behaves exactly as a does. Both labels are "where."
- And a row of internal levels with neighbour-only passage already has distance (result 236).
- So an internal label with (1) neighbour-only passage, (2) the same label carried by other things, and (3) interactions that depend on coincidence in it, is a place by every test available here. **The distinction does not survive as a distinction of kind.**
- What survives is a distinction of structure: a label can have all three properties, or some, or none, and for all things or for a few. "Internal" means: private to one thing, or ignored by the interactions.
- Two things on one row of alternatives, acting only where they coincide, started d steps apart. Relationship soon after: 0.345, 0.103, 0.055, 0.008, 0.0004 for d = 0, 2, 4, 6, 8. Nearness in the label governs who can become related to whom, and how soon.

**239. Can the relationships of passage distinguish a place from an internal state? Summary.** *(Deduction)*
- Passage alone, for one thing: it distinguishes labels with distance from labels without. It does not distinguish place from internal state.
- Passage together with how things act on each other: it distinguishes shared, meeting-governing labels from private ones. That is the nearest thing to "place" that the relationships supply.
- Candidate statement (G16), not adopted: a family of alternatives is spatial to the extent that passage is between neighbours, the family is shared by all things, and acting on one another depends on nearness in it.
- In Allen's words space "may consist of the relationships through which possibility can pass." This adds: and through which things can act on one another. Passage alone is not enough.

**240. What is assumed, and what is still taken for granted.** *(Accounting)*
- Assumed: the energy table says which alternatives pass possibility directly to which, and how things act on each other (R23, R30 extended); relationship forms through a cross part (result 145).
- Taken for granted: the labels themselves; that two things can carry "the same" label at all; time, in all the evolutions; three dimensions (not addressed).
- Not derived: why any family of alternatives has the three properties. They were put into the energy tables and their consequences read off.

**241. Trying to break it further.** *(Deduction)*
- **Is sharedness doing all the work?** If every thing carried a private copy of a label and no interaction compared them, there would be no "same place" for two things, however neighbourly the passage. Yes: without (2) and (3) there is distance for each thing and no common space.
- **Could acting on each other depend on nearness in one label while passage is neighbourly in another?** Then "near enough to act" and "near enough to reach" would differ, and it is not clear either would deserve the name space. Not examined. Listed as open in G16.
- **Universality.** In the world, as far as is known, every thing and every interaction respects one and the same three-dimensional nearness. A label respected by only some would look like an internal property with a selection rule. Whether "space" is just the universal case is the natural reading and is not shown.
- **Light.** Distance as light time (R39) uses light's passage. Result 236 uses a thing's passage step by step. They agree in a chain by construction. Not tested otherwise.
- Verdict: the distinction between place and internal state is broken as a distinction of kind and kept as one of structure.

**242. The "limiting speed" corrected.** *(Calculation; Allen's correction)*
- Allen (exchange 46): "The distant probabilities appear extremely small but nonzero." They are. Exact odds for a thing started at the end of a long row with neighbour-only passage:

| time | 5 steps | 10 steps | 20 steps | 40 steps |
|---|---|---|---|---|
| 0.5 | 6 × 10⁻⁸ | 7 × 10⁻²⁰ | 2 × 10⁻⁴⁹ | 10⁻¹²⁰ |
| 1 | 5 × 10⁻⁵ | 6 × 10⁻¹⁴ | 2 × 10⁻³⁷ | 10⁻⁹⁶ |
| 3 | 0.242 | 6 × 10⁻⁵ | 9 × 10⁻¹⁹ | 10⁻⁵⁸ |
| 6 | 0.059 | 0.246 | 8 × 10⁻⁸ | 5 × 10⁻³⁵ |

- At no time after the start are any of them exactly nil. What neighbour-only passage gives is a **front** that advances at a characteristic speed, with odds ahead of it falling off faster than any power. Result 236's "limiting speed" was wrong; its table showed rounded zeros.
- Consequence: in such a model nothing is ever strictly out of reach of anything else. A strict limit, such as the budget rule's c (R30) and light counting only along routes covered at c (R34), is a further thing. Neighbourly passage does not supply it.
- So "separated things that cannot influence one another" (the scope of R61 and R62) is exact only where there is a strict limit. With neighbour-only passage alone it is approximate, to many decimal places.

**243. Passage and interaction were separated artificially.** *(Deduction)*
- Exchange 45 wrote two tables: one for which alternatives pass possibility to which, and a separate one for how two things act on each other. Nothing connected them.
- But in the picture built so far, acting on one another is not a separate primitive:
  - a charge acts on another through a field that **passes through** the relationships of space, with its energy belonging to places (R46, G11);
  - energy and momentum are locally conserved: "What leaves one place arrives next door" (R48);
  - light delivers its source's angle only along routes actually covered (R34).
- For one pattern to influence another, something has to be exchanged: energy, momentum, or a relationship made by an energy's cross part (result 145). If what leaves a place arrives next door, the exchange goes link by link.
- **So: can one pattern influence another without possibility passing between them? Not under R48.** Either the two meet, or something that passes carries the influence.
- *Broken in exchange 47 (results 249–250).* R48 concerns energy and momentum. An interaction that changes only relative turning moves neither and still lets one pattern alter another's interference. R48 does not prohibit it.

**244. Does the passage rule already constrain which things can interact?** *(Deduction)*
- Yes. With R48, "next door" means where possibility can pass directly. So influence can only travel along the links of passage. Two things can act on each other only if their possibilities can reach one another, or a third pattern's can reach both.
- Then property 3 of G16 (acting on one another depends on nearness) is not an extra property. It follows from property 1 (neighbourly passage) and property 2 (the family is shared), given R48.
- And passage and interaction **must** respect the same nearness, because interaction is carried by passage.

**245. The chessboard.** *(Calculation)*
- Allen's counterexample: passage between neighbouring squares, interaction anywhere along a shared row or column. Board 7 × 7. B at one end of a row. A six steps away, either on B's row or just off it.

| time | acting only on the same square: change in B's odds from A's choice | acting along rows and columns: the same | B's own energy, A on its row | odds that A and B are within one step |
|---|---|---|---|---|
| 0.1 | 4 × 10⁻¹⁶ | 3 × 10⁻⁵ | +0.039 | 2 × 10⁻¹² |
| 0.3 | 5 × 10⁻¹³ | 0.0024 | +0.286 | 7 × 10⁻⁸ |
| 0.6 | 3 × 10⁻⁹ | 0.026 | +0.598 | 3 × 10⁻⁵ |
| 1.0 | 1 × 10⁻⁶ | 0.082 | +0.590 | 0.003 |

- **Along rows and columns:** where A is placed shows in B's own odds at once, ten orders of magnitude sooner than anything could pass between them. And B's own energy has risen by 0.286 at a time when the odds of the two being within a step of each other are 7 in a hundred million. Energy has appeared at B without passing through anywhere.
- **Only on the same square:** A's choice shows in B only through what passes, by amounts that track the tails of result 242.
- *Qualified in exchange 47 (result 253):* the exclusion below reads "next door" as "where a thing can step." If a direct influence is itself counted as a link, the row-and-column interaction makes rook-neighbours next door, and R48 is not broken. What remains is that the board has two systems of links.
- The chessboard is a consistent set of numbers. It is not consistent with our rules:
  - **R48:** energy leaves A's neighbourhood and arrives at B's without arriving next door first;
  - **R62 as scoped:** something done locally to A changes B's unsorted odds, when by passage they are separated;
  - **two nearnesses:** A and B are six steps apart for passage and adjacent for interaction. "Separated" has no single meaning, and R61's scope cannot be stated.

**246. Do the earlier rules require one geometry?** *(Deduction)*
- **Required:** that interaction respect the nearness of passage. This is R48 applied, not a new assumption. The chessboard's second nearness is excluded.
- **Not required by anything shown:** that all kinds of thing pass through the *same* links. One kind of pattern might have links another lacks. Influence would then travel by whichever links exist, and the effective nearness would be that of all links taken together.
- **Assumed already, elsewhere:** one limiting speed for everything (R30, a measured input), and distance as light time (R39). Those presuppose a common geometry. They do not derive it.
- So the earlier rules require **one nearness for passage and interaction.** They assume, and do not show, **one geometry for all things.**

**247. What is assumed, and what follows.** *(Accounting)*
- Assumed: R48 with "next door" read as "where possibility can pass directly"; that to influence is to exchange something conserved or to form a relationship through an energy's cross part.
- Follows: no influence without passage; interaction constrained to the links of passage; G16's third property is not independent; the chessboard is excluded.
- Taken for granted: time; a common set of places for "next door" to refer to; the strict limit (not supplied by neighbourly passage).

**248. Trying to break it.** *(Deduction)*
- **A related pair at a distance.** Two things can be related without anything passing between them now (result 179). Is that influence without passage? No. Nothing done to one changes the other's unsorted odds (result 143). A relationship is not an influence. The relationship was made where they could reach each other.
- **A still field between charges** looks like action at a distance: two plates pull on each other across a gap. In the picture the field is in the gap, with its energy and stress there (result 106). The pull is passed through the gap. If the field's energy were not located (R53 c is borrowed), this defence would fail.
- **Gravity.** R46 calls a tide a pattern *of* the relationships, not something passing through them. Does a mass influence a distant thing without possibility passing? The rules so far do not say how a pattern of the relationships is carried from place to place. A gravitational wave travels (exchange 22), which suggests step by step. Not examined. A gap.
- **"Next door" presupposes places.** R48 is stated with places. If places are what G16 is trying to account for, using R48 to derive G16's third property is partly circular: it shows the three properties hang together, not where they come from.
- Verdict: the chessboard is excluded by rules already on trial. One nearness is required; one universal geometry is assumed.

**249. A turning-only interaction between distant patterns.** *(Calculation; confirms the result Allen reported from GPT)*
- Two patterns, each with two steady alternatives. An interaction that adds turning according to whether their alternatives agree, and does nothing else.

| A prepared on | B's odds at a chosen exit, time 0 | time 1 | time 2 | A's own energy | B's own energy |
|---|---|---|---|---|---|
| alternative 0 | 0.500 | 0.141 | 0.0002 | 0.35 throughout | 0 throughout |
| alternative 1 | 0.500 | 0.859 | 0.9998 | −0.35 throughout | 0 throughout |
| both, alike | 0.500 | 0.500 | 0.500 | 0 throughout | 0 throughout |

- **Confirmed.** How A is prepared decides what B's interference shows, completely by time 2. Both own energies are unchanged, exactly: each is kept separately by the interaction, and so is the interaction's energy. Nothing is transferred.
- With A on both alternatives, B's fringe is lost: a relationship has formed (result 145).
- For contrast, an interaction that lets energy pass: both own energies change.

**250. Which existing rule prohibits it? None outright.** *(Deduction; a correction to results 243–244)*
- **Not R48.** No energy or momentum arrives anywhere. Local conservation is satisfied trivially. Claude's argument in exchange 46 ran "to influence is to exchange something conserved." That premise is false: turning can be altered with nothing exchanged.
- **Not R62 or R61, without circularity.** They are on trial for "separated local operations that cannot influence one another." Whether these two patterns can influence one another is the very question. If R62 is read without that scope it forbids all interaction, including contact.
- **Not R24.** Locality there concerns what determines a commitment.
- **Conditionally, R26.** If no state of motion is singled out (the form of the budget rule suggests it; it is not a stated rule), an influence that acts at once across a distance could be arranged so that a fact depends on a later event, against R26. That would prohibit it. The premise about states of motion would have to be put on the list.
- So the conclusion of results 243–244 does not stand on existing rules. Claude's "one nearness is required by R48" is withdrawn.

**251. Must every contribution to turning belong to a place or an adjoining relationship?** *(Accounting)*
- Not established. What the rules contain:
  - turning along a thing's own route (R30): belongs to where the thing goes;
  - slower turning nearer a mass (R36): belongs to the place;
  - a field's energy at places: borrowed (R53 c) or a candidate (G11);
  - the cross part of an interaction energy (result 145): introduced with no restriction on how far apart the two things are.
- The last is the gap. Result 145 let any energy depend on a joint alternative. Nothing confined it to things that are near.
- So "every contribution to turning belongs to a place or to an adjoining relationship" **would be a new assumption** (G17). It is what the turning-only interaction violates, and nothing else is.

**252. Is a direct influence a link by definition?** *(Deduction)*
- In Allen's picture space consists of the relationships through which possibility passes. If A's alternative directly alters B's turning, there is a relationship between A and B through which something passes: a dependence, and with it the power to signal.
- Taking that as what a link **is** (G18): A and B are then near. The case "distant patterns, directly influencing" does not arise. No rule is needed to prohibit it.
- Gains: "separated" means joined by no chain of links, which is not circular. One nearness for influence holds by the meaning of the word.
- What is lost: the prohibition had content only if distance was fixed some other way. With G18, distance is whatever the links say.
- What a turning-only link passes: no odds move between A and B and no energy moves. What passes is dependence. Whether that counts as "possibility passing" in Allen's sense is for Allen.

**253. What then remains to be explained.** *(Deduction)*
- With G18 the real question is no longer whether influence respects nearness, but whether there is **one system of links.**
- The chessboard again: stepping uses links between neighbouring squares; the row-and-column interaction uses links between any two squares in line. If both are links, nothing is violated, and the board has two geometries: six steps apart for stepping, adjacent for influence. Result 245's "excluded by R48" depended on reading "next door" as "where a thing can step," and is qualified.
- Likewise a turning-only link between patterns far apart for passage would be a short cut in one system of links and not in the other.
- So: **one universal geometry is not required by any rule on trial, and is not delivered by either candidate.** G17 would deliver it by fiat (all turning is local to one system of places). G18 leaves it open.
- What would derive it: a reason why every kind of link, for stepping, for energy, for turning alone, must run between the same pairs. Not found. Allen's direction: derive if possible.

**254. Trying to break it.** *(Deduction)*
- **Is the turning-only interaction physically realised between distant things?** In established physics, not directly: interactions are carried by fields that travel. But that is the thing to be accounted for, not a rule of ours.
- **Does it need a common time?** Yes: "A's alternative now alters B's turning now." Time is taken for granted, and "now" at a distance is a further assumption. This is where R26 might bite (result 250).
- **Is the interaction's energy somewhere?** It belongs to the pair and to no place. R48 as stated says nothing about such energy. If all energy must be at places (G11 part 3), the interaction is excluded, which is G17 again.
- **Could result 249 be signalling in the sense already forbidden?** It is signalling through an interaction, not through a commitment. Results 154–171 forbade the second for things with no interaction between them. They do not reach this.
- Verdict: Claude's conclusion of exchange 46 is broken. No existing rule prohibits the interaction. Two candidates would handle it, differently.

**255. Does the budget, as it stood, exclude a preferred state of motion? No.** *(Deduction)*
- The budget rule (R30) was stated for a thing with a rate of turning at rest. For free things it treats all states of motion alike.
- It said nothing about how two things act on each other. So a counterexample of the kind Allen reports from GPT is open: every free pattern obeys the budget, and the strength of an interaction depends on absolute motion. Claude has not seen GPT's construction and built one with those properties.
- So "no state of motion is singled out" was not already in the rules. Exchange 47 was right to list it as unstated.

**256. Apply the budget to the pair as one pattern.** *(Calculation)*
- Allen: "an interacting pair is itself one pattern. Apply the budget to the whole arrangement, including its interaction energy."
- Two things bound together, with binding that depends on the pair's absolute speed. The pair's rate of turning is compared with a free pattern travelling beside it.

| absolute speed | pair's turning per turn of the free pattern beside it | pair's energy² − momentum² | energy needed to reach that speed ÷ what the budget gives |
|---|---|---|---|
| 0 | 2.3000 | 5.290 | — |
| 0.3 | 2.2910 | 5.249 | 0.915 |
| 0.6 | 2.2640 | 5.126 | 0.922 |
| 0.9 | 2.2190 | 4.924 | 0.938 |

- With the interaction the same at every speed: 2.3000, 5.290, 1.000 throughout.
- So in the counterexample **the pair does not obey the budget.** Its rate of turning at rest is not one number: it falls by 3.5% between rest and 0.9. And that is exactly how the absolute motion would be revealed: a bound pair runs differently from a free pattern beside it, by an amount that depends on how fast both are going.
- The counterexample keeps the budget for free patterns and breaks it for composite ones.

**257. Can an interaction reveal absolute motion while every pattern obeys the same budget?** *(Deduction)*
- **Not through any rate of turning.** Under R75 every arrangement, taken whole, has one rate of turning at rest, interaction energy included, whatever its motion. Binding energies, the spacing of an arrangement's levels, the rate of any clock made of interacting parts, the mass of any composite: all are rates of turning at rest of some arrangement. None can depend on absolute motion.
- In this picture an interaction *is* an energy that depends on a joint alternative (result 145). Any dependence of an interaction on absolute motion is a dependence of some arrangement's energy on it.
- So the answer is **no,** with one qualification in result 259.

**258. Was the answer assumed in specifying the composite's rest energy?** *(Deduction)*
- Allen's caution. The danger: writing "the pair's rest energy is the two masses plus the binding energy" and taking the binding energy to be the same in every state of motion. That would assume what is to be shown.
- Avoided as follows:
  - "at rest" for the pair means at rest **relative to a free pattern beside it.** That is a relation between two patterns and needs no absolute rest;
  - the free pattern obeys the budget by hypothesis, so its own turning serves as the clock;
  - the pair's rate of turning at rest is then **whatever it is found to be** by that clock. In result 256 it is found to vary. Nothing was assumed constant.
- The budget for composites (R75) is then a requirement that this found quantity not vary. It is an added rule, not a consequence of the budget for free things. If it were dropped, the counterexample stands.

**259. A dependence on motion that changes no energy.** *(Calculation + Deduction)*
- Let the interaction pair A's alternatives with B's in a way that turns with an angle depending on absolute motion.
- With nothing else acting on B: the arrangement's energies are −0.4, −0.4, 0.4, 0.4 at every angle. No rate of turning changes. And nothing reveals the angle: with no other energy to say which of B's alternatives is which, turning them is a relabelling.
- With B having an energy of its own: the energies are −0.75, −0.05, 0.05, 0.75 at angle 0; −0.717, −0.227, 0.227, 0.717 at 0.6; −0.620, −0.426, 0.426, 0.620 at 1.2. Now the angle shows, **and** the arrangement's rates of turning at rest depend on motion, so R75 is broken.
- In this example: wherever the dependence could be observed, it changed some arrangement's rate of turning. Where it changed none, it was unobservable.
- Whether that holds for every possible dependence is argued, not proved. The argument: everything observed is odds; odds come from sizes and angles of contributions; angles come from turning; and sizes are changed only by interactions, which are energies. A dependence on motion that altered no arrangement's energies, devices included, would alter nothing observable.
- *Refuted as stated, exchange 49 (result 261).* Three places in a ring, with the sense of going round reversed, have identical rates of turning and opposite passage. The argument above is false without a further condition; with it, result 263 gives what survives.

**260. What this does and does not establish; attempts to break.** *(Deduction; partly from memory)*
- **Does establish, given R75:** absolute motion cannot be revealed. The budget, applied to everything, forbids it.
- **Does not establish** that there is no preferred state of motion in the description. A description with one, in which every interaction depends on it in just the way that leaves every arrangement obeying the budget, predicts the same. That was a historical position (an undetectable ether). *From memory.* The picture has no reason to keep such a thing, and nothing here forbids writing it down.
- **R75 is an extension.** It is what does the work. It should not be counted as following from R30.
- **Bearing on exchange 47:** with no revealable state of motion, an influence acting at once across a distance could be arranged so that a fact depends on a later event (R26). Under R74 such an influence is a link and the two are near, so the case is reclassified, not prohibited. Whether links may join things that are far apart for every other purpose is the universal-geometry question, kept open.
- **Time and "speed"** are taken for granted throughout.
- **Result 259** is one example. A general proof would need a statement of everything that can be observed.
- Verdict: not broken. The counterexample survives the budget for free patterns and fails the budget for composites.

**261. Identical turning rates, opposite passage.** *(Calculation; confirms the counterexample Allen reported from GPT)*
- Three places in a ring. Going once round adds an angle to a contribution: +1.2 in one arrangement, −1.2 in the other. (Rebuilt by Claude from Allen's description.)
- Rates of turning: −1.8421, 0.2466, 1.5956 in both. Identical.
- Started at place 1, odds of places (1, 2, 3):

| time | with +1.2 | with −1.2 |
|---|---|---|
| 0.4 | 0.716, 0.195, 0.089 | 0.716, 0.089, 0.195 |
| 0.8 | 0.211, 0.682, 0.107 | 0.211, 0.107, 0.682 |
| 1.2 | 0.021, 0.956, 0.023 | 0.021, 0.023, 0.956 |

- One goes round one way, the other the other way. Opposite observable passage with the same rates of turning.
- So Claude's general claim in result 259 (what changes no rate of turning cannot be observed) is false as stated. Rates of turning do not fix which alternatives pass to which.

**262. What separately adjustable energies can and cannot detect.** *(Calculation)*
- Suppose each alternative's energy can be raised or lowered by its own fixed amount, and the budget (R75) is required of every arrangement so adjusted. Four places, a random arrangement, three altered versions:

| altered version | same energies | same energies after adjusting | same passage odds |
|---|---|---|---|
| each alternative's contribution turned by its own angle | yes | yes | yes |
| alternatives mixed together | yes | **no** | no |
| every round trip reversed (the mirror arrangement) | yes | yes | **no** |

- Adjusting exposes any mixing of the alternatives: the adjusted energies come out different. It leaves two things undetected: turning each alternative's contribution by its own angle, which changes no passage odds and is a relabelling; and the mirror arrangement, which changes them.
- The three-place counterexample is the mirror case. With adjustments (0.3, −0.5, 0.9) its two versions still have identical energies.

**263. Continuous change cannot alter passage odds.** *(Deduction, borrowed theorem; confirms the conditional proof Allen reported)*
- Given: every arrangement obeys the budget in every state of motion (R75), including with each alternative's energy separately adjusted. Then every quantity built from the arrangement's energy table that those spectra can see is the same in every state of motion.
- Borrowed mathematics: two energy tables that agree in all of those are related either by turning each alternative's contribution by its own angle, or by that together with reversing every round trip. *From memory for the general case; evident for three places, where the tables' sizes and the cosine of the round-trip angle are fixed and only its sign is free.*
- The mirror arrangement cannot be reached continuously without passing through arrangements that differ. From +1.2 to −1.2 through 0.6, 0, −0.6 the adjusted energies change on the way (0.453, 0.756, 0.900, 0.756, 0.453 for the middle one).
- Motion changes continuously (R10). So the arrangement in any state of motion is the original with each alternative's contribution turned by its own angle. Passage odds between alternatives are unchanged.
- **So: no reversible process reveals absolute motion,** given the condition. What is left possible is a mirror difference, which continuous change of motion cannot produce.

**264. Can our existing rules justify the condition?** *(Deduction)*
- The condition: every alternative's energy can be independently adjusted by a fixed amount.
- **R8** (exchange 2): a delay can be put on one route. A delay on one route is an added turning on that alternative alone. It is the oldest device in the record, and every interference result since has used it.
- **R22:** the alternatives are those something is capable of responding to differently. An alternative that nothing could respond to by itself would not be one. A response to one alternative alone is an energy belonging to it alone.
- **"By a fixed amount":** the adjustment must itself be the same in every state of motion, or the argument is circular. Close off the other alternatives (as one closes a slit). The thing held at one alternative, with and without the adjustment, is a pair of arrangements whose rates of turning at rest differ by the adjustment. By R75 that difference does not depend on motion.
- So: **yes, conditionally.** R8 and R22 supply independent adjustment; R75 makes the amount fixed; R10 supplies continuity. One thing is used that is not a numbered rule: that an alternative can be closed off from the others.
- A gap: R8 was *fitted* to the two-slit experiment, and R22 says "capable." Neither proves that for every alternative of every arrangement a suitable adjustment exists in practice.

**265. Commitment: a separate question.** *(Deduction + Calculation)*
- Allen: "Could the frequency of commitment reveal absolute motion even if every reversible process obeys the budget? Keep those two questions distinct."
- **Yes, it could.** The budget, for free and composite patterns, is about turning. Turning is reversible. Nothing in it speaks of how often something becomes actual. R27b puts the opportunity in the interaction and leaves the chance open.
- Illustration. A thing that commits once per thousand of its own turns when at rest:

| speed | commitments per own turn, if the rate is reckoned in its own time | if reckoned in an outside time |
|---|---|---|
| 0 | 0.001000 | 0.001000 |
| 0.6 | 0.001000 | 0.001250 |
| 0.9 | 0.001000 | 0.002294 |
| 0.99 | 0.001000 | 0.007089 |

- If the rate is so many per unit of a time belonging to no pattern, a moving thing commits more often per turn of its own than a resting one. Counting commitments against one's own turns would reveal the motion. Every reversible process could obey the budget perfectly and this would still show.
- **What prevents it:** the frequency being a number per turn of something involved (G19). Then it slows with motion as everything else does.
- **No existing rule requires that.** But every candidate we have for what sets the rate is of that kind: the thing's mass, the responder's turning, the interaction's energy (result 209), each a rate of turning. So is Allen's "Perhaps turning determines how frequently something can commit." A rate tied to turning cannot reveal absolute motion. That is a reason for such candidates that was not used in proposing them.
- The **alternatives** committed to are a different matter from the frequency. Whether a preferred time ordering of distant commitments could show is already covered: joint odds do not depend on which is counted first (R61).

**266. The two questions kept apart.** *(Summary)*

| | reversible processes | commitment |
|---|---|---|
| what could reveal absolute motion | rates of turning; which alternative passes to which | how often commitments occur |
| excluded by | R75, with R8, R22, R10 (result 263) | nothing on trial |
| what would exclude it | — | the frequency reckoned in own turning (G19) |
| remaining loophole | a mirror difference, not reachable continuously | the chance itself is still open |

**267. Trying to break it.** *(Deduction)*
- **The borrowed theorem** in result 263 has exceptions for special tables, for instance where some alternatives do not pass to each other at all. Then more than a relabelling or a mirror may be hidden. Not examined. The three-place case is safe.
- **A mirror difference tied to motion.** Could reversing the direction of motion reverse every round trip? Passing through rest it would have to pass through arrangements with no sense of going round, whose adjusted energies differ. So only if the arrangement at rest has none.
- **Devices.** Passage odds are between alternatives. Odds at a device's exits depend on the device too. The device is an interaction and part of a larger arrangement, to which the same argument applies. Asserted, not checked.
- **Commitment costs energy** (result 208). Could the cost depend on motion? It is a difference of rates of turning of arrangements, so R75 covers it.
- **G19 with a rate per own turn is still a new constant.** It does not reveal motion. It is still unexplained.
- Verdict: for reversible processes, the conditional proof stands and its condition is supplied by existing rules, with gaps noted. For commitment, absolute motion could be revealed unless the frequency is tied to turning.

**268. The shorter proof: closing off alternatives.** *(Calculation; confirms the proof Allen reported from GPT)*
- Requirement: alternatives can be closed off leaving the survivors' turning contributions and relationships unchanged (R76), and every arrangement so obtained obeys the budget in every state of motion (R75).
- Then, for every way of closing off, the survivors' rates of turning are the same in every state of motion. Compared with a random four-place arrangement:

| altered version | same rates for every way of closing off |
|---|---|
| each alternative turned by its own angle | yes |
| alternatives mixed (same rates with all open) | **no** |
| the mirror arrangement | yes |

- The same three outcomes as with adjustable energies (result 262), with nothing adjusted. One place alone gives each alternative's own contribution; two give the size of each relationship; three give the cosine of each round-trip angle, and so on.
- The mirror again escapes (ring +1.2 against −1.2: identical for every closing off) and again cannot be reached continuously (ring +0.6: different). The rest of the argument is result 263's.
- So independently adjustable energies are not needed. Closing off suffices.

**269. Does closing off follow from what is on trial?** *(Calculation + Deduction)*
- Two ways of closing off place 3 of the ring, leaving places 1 and 2. Unchanged survivors would have rates −0.9612 and 1.0612.
- **(a) A wall:** a large energy on the closed place. Survivors' rates: −1.083, 0.998 with a wall of 10; −0.9746, 1.0548 with 100; −0.9625, 1.0606 with 1,000; −0.9613, 1.0611 with 10,000. They approach the unchanged values as the wall grows. This uses an adjustment of the *closed* place only, and a crude one.
- **(b) Repeated ideal commitments** to "among the survivors or not," each leaving the survivors as they are:

| commitments in a fixed time | odds of still being among the survivors | distance from unchanged-survivor evolution |
|---|---|---|
| 4 | 0.575 | 0.606 |
| 64 | 0.965 | 0.049 |
| 1,024 | 0.998 | 0.003 |

  As the commitments become frequent the pattern stays among the survivors and evolves exactly as the survivors alone would. (This is the confinement by repeated settling of result 35, now put to use.)
- **So yes, conditionally:** what an ideal commitment leaves (the consistent part, relationships intact; results 159, 171, resting on R64, R61, R62, R65) gives closing off, in the limit of frequent commitments. No new assumption beyond taking that limit.

**270. What it has in common with what commitment preserves.** *(Deduction)*
- Result 159: an ideal commitment that excludes some alternatives leaves the survivors' relative sizes and their relationship as they were. That is about the **pattern.**
- R76: closing off some alternatives leaves the survivors' turning contributions and relationships as they were. That is about the **arrangement,** what governs how patterns change.
- The same principle at two levels: excluding alternatives does nothing to what holds among the rest. Result 158 gave the reason for the first: nothing responds differently to the survivors, so nothing among them is disturbed. The same reason serves for the second.
- And the first, repeated, produces the second (result 269 b). They are not two assumptions.
- A caution: (b) uses commitments, which are not reversible, to define an arrangement to which the budget for reversible patterns is then applied. In the limit the commitments always give the same answer and change nothing (R64), so nothing irreversible remains. That step is the delicate one.

**271. What would absolute motion be relative to?** *(Deduction)*
- If space consists entirely of relationships and time arises from becoming, there is no stage for a thing to move against. Motion can only be relative to other patterns, or to the web of relationships.
- So "absolute motion" could mean only one of:
  1. motion relative to the **web itself,** if the web has features that stay put;
  2. motion relative to the **totality of other patterns;**
  3. motion relative to the **accumulating facts,** if becoming picks out an order.
- Each was tried as a construction.

**272. Construction 1: a web with a grain.** *(Calculation)*
- Let the relationships be links between places one unit apart. A pattern with a rate of turning at rest of 0.1:

| turns per unit distance | energy on the web | by the budget | energy² − momentum² (budget: 0.0100) | speed on the web | by the budget |
|---|---|---|---|---|---|
| 0.01 | 0.10050 | 0.10050 | 0.01000 | 0.0995 | 0.0995 |
| 0.1 | 0.14139 | 0.14142 | 0.00999 | 0.706 | 0.707 |
| 0.5 | 0.5048 | 0.5099 | 0.0048 | 0.950 | 0.981 |
| 1 | 0.964 | 1.005 | −0.071 | 0.873 | 0.995 |
| 3 | 1.997 | 3.002 | −5.01 | 0.071 | 0.999 |

- **A preferred state of motion does arise.** Rest is rest relative to the links. For patterns long compared with the spacing the budget holds to many places and the grain is invisible. For patterns comparable to the spacing the budget fails: energy² − momentum² is no longer constant, and a pattern given more momentum eventually goes slower.
- So a web of fixed links is a construction of absolute motion out of relationships alone. It is revealed only near the grain. And it breaks the budget (R30, R75) there.
- This is also the source of the "front, not a limit" of result 242: a web with a grain has no strict limiting speed.

**273. Construction 2: the totality of other patterns.** *(Deduction)*
- A very large company of patterns has, taken together, a state of motion: the one in which their momenta balance. Any thing has a motion relative to that.
- **This too is a preferred state of motion arising from relationships,** and it breaks nothing. No interaction's strength depends on it. Every pattern obeys the budget. It is revealed the ordinary way, by meeting the other patterns (their light arrives bluer ahead and redder behind).
- It is a feature of what exists, not of the rules. A different company would have a different state of rest. And it is motion relative to something, so it is not absolute in the sense that R75 forbids.
- Standard physics has exactly this: a state of rest defined by the bulk of matter and radiation. *From memory.*

**274. Construction 3: from becoming.** *(Deduction)*
- If time arises from becoming, one might take "now" to be the set of facts so far, and a state of rest to be one in which that set advances evenly.
- On trial against it: for separated commitments the joint odds do not depend on which is counted first, and "There needn't be a physically meaningful first commitment" (R61, Allen). So becoming, as on trial, gives each thing a succession of its own and no common "so far." No preferred state of motion comes from it.
- It could be constructed by dropping R61: let the order of distant commitments matter. Then facts would carry a preferred ordering, and with it a preferred state of motion. Results 153–154 would fail with it.
- Also: if commitment opportunities are reckoned in own turning (G19a) but the chance per turn depended on motion (against G19b), commitment would single out a state of rest. That is why Allen keeps G19b separate.

**275. Summary, and attempts to break.** *(Deduction)*

| construction | preferred motion arises | revealed how | conflicts with |
|---|---|---|---|
| a web with a grain | yes | only near the grain | the budget (R30, R75), there |
| the totality of patterns | yes | by meeting them | nothing |
| an order of becoming | only if R61 is dropped | by the order of distant facts | R61, results 153–154 |
| chance per turn depending on motion | yes | by counting commitments against turns | G19b only |

- **So a preferred state of motion can arise from relationships.** It was not impossible to construct. Whether it is "absolute" depends on the case: relative to the totality it is ordinary relative motion; relative to a grain it is as absolute as a relational picture allows, and it costs the exactness of the budget.
- **Bearing on R75:** if R75 is exact, the web of relationships can have no grain that stays put. Either there is no smallest spacing, or the web is arranged so that no state of motion is singled out by it. A proposal of the second kind exists in the literature (places scattered at random with no regular spacing). *From memory; not checked.*
- **Break: is the budget known to be exact?** No measurement shows a grain. Measurement cannot show there is none. R75 on trial asserts exactness; that is its risk.
- **Break: construction 2 smuggles in a stage?** "The state in which their momenta balance" uses momentum, hence the budget and some reckoning of time. Within the picture that is relational reckoning by clocks and light (R39). Time is taken for granted.
- **Break: is rest relative to the totality really harmless?** If the chance of commitment depended on motion relative to the totality (through how often responders are met), that is still relative motion and still within the rules.
- Verdict: constructed three ways. One is harmless, one is excluded by rules on trial, one is allowed only as an approximation to the budget.

**276. A detectable preferred state of motion, and an underlying order of becoming.** *(Distinction)*
- **A detectable preferred state of motion:** some observation comes out differently according to how fast one is going, with nothing else to be going relative to. On trial against it for reversible processes: the exact budget for every pattern (R75, results 263, 268).
- **An underlying order of becoming with no detectable preference:** facts come to be in some one order, but every odds is the same whichever of two separated commitments is counted first (R61). Nothing observable depends on the order. Such an order is neither required nor forbidden by anything on trial. Allen: "There needn't be a physically meaningful first commitment." Needn't be; nothing shows there isn't.
- The two are different claims. The second can hold without the first. It stays hidden only as long as nothing exposes it.

**277. Two distant links can make a fact depend on its own future.** *(Calculation)*
- Suppose two things, distant by every other relationship, share a direct link (R74): what is done to one alters the other's possibilities at once, "at once" being reckoned by the pair itself.
- Two such pairs. A and B at rest, L apart. C and D moving together at speed v along the line from A to B. A sends at time 0; B receives at once; B hands to C as they pass; C sends to D at once *for C and D*; D is beside A when it receives.

| L | v | D receives, by A's clock |
|---|---|---|
| 1 | 0.1 | −0.1 |
| 1 | 0.5 | −0.5 |
| 1 | 0.9 | −0.9 |
| 10 | 0.5 | −5 |
| 1,000,000 | 0.001 | −1,000 |

- A's message is back with A before A sends it, by v × L. A could then decide not to send. A fact would depend on its own future, against R26.
- The same with links that are fast and not at once, speed w each in its own pair's terms: the loop closes when v exceeds 2w ÷ (1 + w²). For w = 10, v above 0.198; for w = 1,000, v above 0.002. Any influence faster than the limit will do, with a large enough relative speed.
- With one link, or with both pairs at rest together, D receives at time 0 and nothing precedes its cause.
- Standard physics by this route.

**278. Exactly what the contradiction requires.** *(Deduction)*
- Not that every link can be reproduced at will in every state of motion. It requires:
  1. **two** distant links (or one usable twice) whose "at once" differ: two pairs in relative motion along the line joining them;
  2. each link's "at once" being its own pair's, not a common one;
  3. the pairs so placed that one member of each meets a member of the other at each end, so that the message can be handed on by ordinary passage;
  4. a relative speed above the threshold, which is zero for links that act at once.
- So the assumption Allen warned against is stronger than needed. Two suitably moving and suitably placed links suffice. Conversely, if such a pair of links never occurs, there is no contradiction.

**279. The ways out, and what each costs.** *(Deduction)*
- **(i) No distant links.** A direct link joins only things that some passage, at up to the limit, could also join. Cost: none of the rules on trial. Gain: one nearness for every kind of link (result 280).
- **(ii) Distant links, all with one common "at once."** No loop: every message goes forward in that common order. Cost: the common order is then **detectable.** Anyone can use a link to learn which distant events are "at once," and so their own motion relative to it. That is a detectable preferred state of motion. The underlying order of result 276 would no longer be hidden.
  - Would the exact budget forbid this? As worded (R75), it concerns rates of turning. A turning-only link between steady alternatives has the same rates whatever its "at once" is. So R75's wording does not catch it. The stronger statement, that no experiment whatever distinguishes states of motion, would. That stronger statement is not on trial.
  - The common order could be that of the totality of patterns (result 273). Then it is relative, not absolute, and nothing is contradicted. It would still be a second nearness.
- **(iii) Distant links that happen never to form a loop.** Few of them, or all moving alike, or never suitably placed. Cost: an unexplained restriction on what can exist. This is the case Allen asked not to rule out by assumption. It is not ruled out.

**280. One nearness for all links, conditionally derived.** *(Deduction)*
- Given: a fact does not depend on its own future (R26); each link acts in its own pair's terms, with no common order showing (the stronger reading of exactness); and at least two links in suitable relative motion can occur.
- Then no direct link joins things that passage at up to the limit could not join. Every kind of link, for stepping, for energy, for turning alone, respects one limit.
- This is the universal geometry Allen asked to have derived if possible, in the form: **one limiting reach for all influence.** It is conditional on the three things above. The second is not on trial, and the third is the assumption result 278 isolates.
- It does not give the shape or dimension of space. Only that there is one cone of reach for everything.

**281. Random scattering, and the trouble with finitely many neighbours.** *(Calculation + Deduction; partly from memory)*
- If the budget is exact, the web has no grain that stays put (result 275). A regular array of places is out. Places scattered at random single out no state of rest. *From memory.*
- But then "the nearest places" cannot mean those within a small distance, since distance in whose reckoning? The only reckoning all states of motion share is the interval: time² − distance². Places a small interval away include ones arbitrarily far off in any one reckoning, close to the lines along which light travels.
- Counted in a scattering with one place per unit of space-time (one space dimension), later places within interval² < 0.25:

| region examined, out to distance | found | expected |
|---|---|---|
| 10 | 1.15 | 1.05 |
| 100 | 1.85 | 1.62 |
| 1,000 | 2.20 | 2.20 |
| 10,000 | 2.42 | 2.77 |

  The number grows without limit as more of the web is examined. In three space dimensions it grows faster. **A place has no finite set of nearest neighbours.**
- So "possibility passes only between neighbours" (property 1 of G16) and "exact budget" cannot both hold with finitely many neighbours per place. Either the neighbours are infinitely many, most of them far away along the light lines; or the budget is not exact; or the web is not made of separate places at all.
- This bears on distant links. "Distant by every other relationship" has to mean: outside the reach of anything travelling at up to the limit. Things far apart but joined by light are not distant in that sense. They are among each other's near neighbours. The forbidden links of result 280 are only those outside the cone.
- Allen: "If exactness produces a contradiction, we'll have learned something." This is the first tension exactness has produced. It is a tension with G16, a candidate, not with a rule on trial.

**282. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Assumed: R26; R74; that messages can be handed on where things meet; that "at once for a pair" has a meaning (their own clocks and light, R39); time and motion taken for granted throughout.
- **Could the handing-on fail?** If B could not pass anything to C, the loop is cut. But B and C meet, and things that meet can influence each other.
- **Could a link carry no message?** A link that produced only a relationship, with nothing done to one end changing the other's unsorted odds, makes no loop. That is the related pair of result 143. It is not an influence, and by R74 not a link. So "link" here means something that can signal.
- **The hidden order.** Way (ii) with a common order that no one can use is just way (i): a link no one can use to signal is not a link.
- **Does the loop need facts?** Yes. "A decides not to send" requires that receiving and sending be facts. With no commitments anywhere a loop of pure possibility is a consistency condition on patterns, not a contradiction. R26 is about facts, so the contradiction needs at least one commitment in the loop.
- **Finitely many neighbours.** The count in result 281 is of places within a small interval, not of places with nothing in between. The second count also grows without limit. *From memory.*
- Verdict: the contradiction is real and needs less than Allen feared: two links in relative motion, suitably placed. Three ways out, at different costs. One nearness for all influence is conditionally derived.

**283. The number of relationships, and the total passing through them.** *(Calculation)*
- Allen (exchange 52): "distinguish the number of possible relationships from the total possibility passing through them."
- Places scattered at random, so that no state of rest is singled out. A pattern at rest, turning at its rate. Sum the contributions arriving from all near earlier places, out to distance X, with no weighting:

| X | places counted | sum (average over webs) | scatter from one web to another |
|---|---|---|---|
| 10 | 21 | 5.9 − 7.7i | 4.5 |
| 100 | 32 | 6.1 − 7.3i | 5.6 |
| 1,000 | 43 | 6.7 − 7.6i | 6.4 |
| 10,000 | 55 | 5.6 − 7.4i | 7.3 |

- The **number** of relationships grows without limit. The **average total** settles: contributions from far along the light lines arrive at ever-changing angles and cancel. That cancellation is the pattern's own turning at work.
- But in any one web the total does not settle. Its scatter grows with the count. With separate places the cancellation is only on average.
- So the two are distinct, as Allen said. Infinitely many relationships with a finite average total is possible with no weighting at all. A finite total in an actual web needs more.

**284. Weighting by the pattern's own motion.** *(Calculation; confirms the convergent example Allen reported from GPT)*
- Give each relationship a weight that falls off with the **pattern's own time** across it. Far along the light lines a pattern's own time across the separation is long, so those relationships count for little.

| pattern's motion (rapidity) | total | scatter between webs |
|---|---|---|
| 0 | 6.24 − 7.10i (± 0.09) | 3.8 |
| 1.5 | 6.30 − 7.04i (± 0.09) | 3.9 |

- **Finite, and the same for both motions within error.** Each pattern brings its own standard of nearness. No universal state of rest enters.
- Weight instead by time in one universal state of rest: 6.13 − 7.04i for the pattern at rest, 6.16 − 6.49i for the moving one. Different by 0.56, about five times the sampling error. The universal rest shows.
- So **yes:** infinitely many relationships can be available while a pattern's own properties fix a finite total through them, with no universal state of rest.

**285. Does such a rule keep adding, conserved odds, and the relation between two patterns?** *(Calculation + Deduction)*
- **Adding.** The weight depends on which pattern is passing. For a sum of two patterns of different motion, adding is kept only if each part is weighted by its own motion. Weighted by any other motion a part's total changes (result 284, second half). A direct comparison for motions 0 and 1.5 weighted by their joint motion gave a difference of 0.18 ± 0.20: too small to resolve here, though result 284 shows it cannot be nil in general.
  - Consequence: the rule cannot be a rule about places alone. Applied to a mixed pattern it must first be told the pattern's parts by motion. Sorting a pattern into its motions is itself something done over a whole region.
- **Conserved odds.** On average every pattern of a given rest rate, in any motion, gets the same total. So a mixture's parts are all multiplied alike, and total odds are kept provided that common factor has size one. That is a condition on the weights, not automatic.
- **The relation between two patterns.** On average kept, for the same reason. In one particular web the totals for motions 0 and 1.5 differ by about 4.6 against a size of 9.3: the relation is disturbed. The disturbance falls as places become more numerous: scatter ÷ total is 0.41, 0.13, 0.04 for densities 20, 200, 2,000. Roughly as one over the square root of the number of places a pattern's wavelength spans.
- So: **kept on average and in the limit of many places per wavelength. Not kept exactly in a web of separate places.** If adding and conserved odds are exact (R14, R15, R19), this is a second tension with separate places.
- *Premature; corrected in exchange 53 (results 290–292).* The calculation above looked at what arrives at **one destination.** Conserved odds and relations between patterns are statements about **all destinations together** in one web. Tested that way, the relation between two patterns is kept far better than the single-destination scatter suggests, and an exactly conserving rule exists for any given web. No conflict with separate places is established.

**286. Light.** *(Calculation + Deduction)*
- Light has no rest and no own time. The only thing of its own it brings to a separation is the angle it would turn across it.
- Weighting by that angle:

| X | total | places along its own route still counting fully |
|---|---|---|
| 10 | 12.0 − 3.9i | 7.6 |
| 100 | 18.3 − 3.7i | 14 |
| 1,000 | 23.1 − 3.6i | 19 |
| 10,000 | 29.7 − 3.7i | 24 |

- **The total grows without limit.** Along the light's own route the angle is nil: nothing cancels and nothing is cut off. Every place back along the route counts in full, and there are unboundedly many. In three space dimensions the growth is faster.
- *Corrected in exchange 53 (result 293).* The growth came from giving the light no origin: a wave filling all of the past. Light from a finite emission has no places on its route before the emission. The count between source and receiver is finite.
- So the device that works for things with a rest rate fails for light. Light's own properties do not determine a finite total.
- This is R34 again from another side: light does not turn along its own route. That is why a route can be picked for it only by comparing neighbouring routes (result 52), and why here it has nothing with which to discount distant places.

**287. What could make light finite.** *(Deduction; suggestions, not results)*
- **(a) Its source.** Light always has a source, and "carries its source's angle" (R34). The source has a state of motion and an own time. If relationships along the light's route are weighted by the *source's* own time, the total is finite and no universal rest is used. Light would then never be a free-standing pattern passing from place to place. It would be a relationship between a source and whatever receives it.
- **(b) The places on its route are exactly its possible receivers.** Result 281 found that things joined by light are near neighbours, however far apart. Then the unboundedly many places along the route are not intermediate steps to be summed. Each is something the source is directly related to. The total is finite because, and to the extent that, there are finitely many receivers actually there.
- **(c) A universal state of rest.** Excluded by R80.
- Either (a) or (b) makes light a relationship between things with rest rates, and not a thing travelling. That fits R46's language (a pattern passing through the relationships) less well than it fits R74 (an influence is a link). Left for Allen.

**288. Finite neighbours, questioned first.** *(Summary)*
- With the exact budget and separate places on trial, "finitely many neighbours" is what gives. A place has unboundedly many relationships.
- For a thing with a rest rate that is harmless: its own motion decides how much each carries, and the total is finite and the same in every state of motion.
- The costs: the rule must act on a pattern's parts by motion; adding, conserved odds and relations between patterns hold only on average, improving with the number of places; and light is not covered.

**289. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Assumed: places scattered at random with no preferred rest (from memory that such a scattering has none; consistent with result 284); one space dimension in the numbers; a particular form of "near" and of weight; that a pattern's motion is available to weight by.
- **Is the equality in result 284 a real test?** The scattering is the same in law for every state of motion, and the weight uses only the pattern's own time, so equality is expected. The numbers confirm that the code respects it. The universal-rest case is the real contrast.
- **Three dimensions.** The count of near places grows as the square of the distance examined, not the logarithm. The unweighted scatter is then far worse, and the need for a weighting stronger. Not computed.
- **A cleverer unweighted rule** with contributions of alternating sign from successive layers can make the average exact. *From memory.* It does not cure the scatter.
- **Light with a receiver's motion in place of the source's.** Equally possible. Not distinguished.
- Verdict: Allen's distinction holds and GPT's example is confirmed. The rule does not preserve adding and conserved odds exactly in a web of separate places. Light breaks it.

**290. One web, all destinations.** *(Calculation; a correction prompted by GPT's review, relayed by Allen)*
- The criticism: exchange 52 measured contributions arriving at one destination. Whether total odds and relationships are preserved is a question about all destinations in a single web.
- Tested. One web: earlier places and later places scattered round a ring. Each later place receives from the earlier places near it after the travel. Two overlapping patterns of slightly different wavelength.

| places in each layer | total odds after ÷ before (pattern 1, pattern 2) | size of the relation between them, before → after | change of its angle |
|---|---|---|---|
| 400 | 1.057, 1.059 | 0.844 → 0.831 | −0.054 |
| 400 | 1.089, 1.092 | 0.871 → 0.894 | +0.006 |
| 4,000 | 0.984, 0.984 | 0.866 → 0.862 | −0.008 |
| 4,000 | 1.078, 1.078 | 0.875 → 0.876 | +0.007 |
| 40,000 | 0.999, 0.999 | 0.867 → 0.864 | −0.009 |
| 40,000 | 0.983, 0.983 | 0.868 → 0.865 | −0.006 |

  (Three webs were run at each size; two shown. The rule's own smoothing of short wavelengths, a fixed known factor, is removed.)
- For comparison, the scatter at **one** destination is 0.53, 0.17 and 0.05 of the total there, for the three sizes.
- **Total odds across all destinations:** off by a few per cent in a given web, shrinking as the pattern covers more places. And the factor is almost exactly the **same for both patterns** in the same web (1.057 and 1.059; 0.983 and 0.983). It reflects how many places that stretch of web happens to have. It is not a loss that differs between patterns.
- **The relation between the two patterns:** kept to about 1% at 4,000 places and better at 40,000, in size and in angle. Far better than the single-destination scatter.
- So the scatter at one destination mostly averages away over destinations. Claude's "second tension" of exchange 52 was premature.

**291. Can a rule keep odds exactly in one web?** *(Calculation)*
- The simple rule, where each relationship's weight depends on that relationship alone, is not exactly conserving: some earlier places happen to have no later place near them, and what was there is lost (smallest stretching factor 10⁻¹⁶; largest 5.1).
- Rescaled on the web as a whole, it conserves exactly: total odds after ÷ before = 1.000000000000, and the relation between the two patterns is kept exactly.
- The cost: the weight between two places at the same separation then varies by 42% from pair to pair, where under the simple rule it varies by 0.1%. The weight carried by a relationship depends on the rest of the web.
- So **exact conservation and separate places are compatible.** What cannot all hold is: exact conservation, separate places, and each relationship's weight fixed by that relationship alone.
- *Corrected in exchange 54 (result 296), after GPT rebuilt this web.* The rescaled rule does more than re-weight the permitted links. It puts a sixth to a third of its weight on pairs of places that are not linked at all. It conserves odds by opening routes that the web does not have. On the permitted links alone, exact conservation is impossible in this web: groups of earlier places share too few destinations.

**292. What is and is not established.** *(Deduction)*
- Not established: a conflict between exact conservation (R14, on trial) and separate places (R78, on trial). Withdrawn.
- Established for the simple rule: deviations of total odds at the level of one over the square root of the number of places a pattern covers, mostly common to all patterns in that region; relations between patterns kept better still.
- Established: an exactly conserving rule exists for any given web, at the price of weights that depend on the whole.
- Not tested: whether the exactly conserving rule also singles out no state of rest; many successive steps; three dimensions.

**293. Light from a finite emission.** *(Calculation + Deduction)*
- Allen: "Why are we summing contributions from indefinitely many earlier places when the pattern has a particular origin?" There was no good reason. Exchange 52 treated light as a wave filling the whole past.
- With an emission at one event, places on the route exist only between the source and the receiver:

| distance from source to receiver | places on the route |
|---|---|
| 10 | 7.6 |
| 100 | 13.6 |
| 1,000 | 19.1 |
| 10,000 | 25.2 |

- Finite at every distance. It grows slowly with distance, so a rule that simply added a contribution from every place on the route would make light stronger the farther it went. A rule for light must weight or chain these so that it does not. That is a condition on the rule, not a divergence.
- *Corrected in exchange 54 (result 300).* These counts took places near the receiver's side of the route without requiring that the emission could reach them. With both requirements the count is about 2 at every distance and does not grow.
- Kept open, as Allen directs: whether light is a pattern passing from place to place along the route, or a relationship between the emission and each possible reception with nothing summed in between. Both are finite once there is an origin.

**294. Passage set by the source's motion, against history-independence.** *(Calculation + Deduction)*
- Exchange 52 suggested weighting light's passage by its source's own time. Allen: "Two identical present patterns should behave identically regardless of their preparation."
- Two beams identical now, in frequency and direction. One came from a source at rest. One came from a source that was moving, and emitted at a frequency that arrives the same. With passage weighted by the source's own time:

| source's motion (rapidity) | total at a destination |
|---|---|
| 0 | 10.54 − 3.56i (± 0.19) |
| 1.5 | 13.98 − 3.35i (± 0.18) |

- Different. Two identical present patterns behave differently because of how they were prepared. **Against history-independence (R65).**
- So if light is a free-standing pattern in passage, its passage cannot depend on its source's motion. Suggestion (a) of result 287 is excluded for that reading.
- It survives only on the other reading. If light is a relationship between an emission and a possible reception, the source is one end of a relationship that exists now. Allen's statement of R65 says the present carries "existing relationships, records and consequences." Then the two beams are not identical present patterns: they are relationships with different sources.
- So history-independence does not decide between the two readings. It says: either light's passage ignores its source, or light is not separable from its source.
- The weighting of result 284, by a massive pattern's own motion, is not touched: a pattern's motion is a present property of the pattern.

**295. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- The all-destinations test used a simplified web: two layers of places on a ring, travel in one direction, a fixed window. It is not the randomly scattered space-time web of results 283–286 and singles out a state of rest. It tests the statistical point (one destination against all), not invariance.
- **Is the common factor a real violation?** In a stretch of web with more places than average, more arrives. If odds are counted per place it is a violation of a few per cent for the simple rule. The rescaled rule removes it.
- **Does the rescaled rule signal or single out rest?** Not examined. Its weights depend on the whole web, which is at least not local.
- **Light's count growing with distance** (result 293) is in one space dimension. In three it grows faster, and light also spreads. Not computed.
- **Result 294** used the eternal-wave sum of exchange 52 with a source-dependent weight, as the quickest way to show a difference. With a finite emission the difference would remain, since the cut-off still depends on the source.
- Verdict: no conflict between exact conservation and separate places is established. Light's divergence was an artefact. Source-dependent passage is excluded for light as a free-standing pattern.

**296. The 400-place web again: permitted links are too few, and the whole-web rule opens routes.** *(Calculation; confirms GPT's finding relayed by Allen)*
- Allen: "GPT reconstructed your exact 400-place web. It found 88 earlier places sharing only 64 permitted destinations. Your whole-web correction conserves odds but opens additional routes."
- Rebuilt here from the same random seed. How many of the 400 earlier places can each be given a later place of their own among those they are linked to:

| links permitted within | can be given their own destination | example of a group with too few | weight the whole-web rule puts on unlinked pairs |
|---|---|---|---|
| 1.0 | 328 of 400 | 4 places sharing 3 | 29.8% |
| 1.5 | 351 | 5 sharing 4 | 22.8% |
| 2.5 | 370 | 8 sharing 7 | 16.5% |

- Claude's count is not GPT's 88 and 64 (the cut-off GPT used is not known here), but the finding is the same: 30 to 72 earlier places have nowhere of their own to go. With one possibility per place and only permitted links, exact conservation is **impossible** in this web. Distinct earlier possibilities would have to end up the same.
- And the whole-web rule of result 291 conserves odds by sending a sixth to a third of its weight between places that are not linked. It is not a re-weighting of the web. It is a different web. Result 291's conclusion is withdrawn.

**297. Arrival channels, one step.** *(Calculation; confirms GPT's demonstration)*
- Let each earlier place split its possibility among its own links, and let a later place keep apart what arrives by different links.
- Total odds after ÷ before: 1.000000000000. The relation between two patterns: kept exactly. Using permitted links only, and a rule local to each place.
- The possibilities are then the **links,** not the places: 400 places before, 2,413 links after.
- So yes: the different ways of arriving at a place supply the additional possibilities that exact conservation requires, for one step.

**298. Through successive layers.** *(Calculation)*
- At a place in a later layer, so many links arrive and so many leave. To pass every arrival on, kept distinct, by a rule at that place, at least as many must leave as arrive.

| in a randomly scattered layered web | |
|---|---|
| links arriving at a place, on average | 5.89 |
| links leaving, on average | 6.04 |
| places with fewer leaving than arriving | 40.0% |
| arrivals that cannot be passed on separately | 551 of 2,357 |

- On average they balance. Place by place they do not. At four places in ten something has to give: possibility is lost, or two arrivals are merged (not conserving), or the excess is held at the place. A place here is a point in space and time and has no later at which to release what it holds.
- The alternative, keeping every arrival apart for ever, needs one possibility per **route:** 2,376; 13,920; 82,560; … 1.07 × 10⁸ after seven layers. That accumulates without limit, which is what Allen asked to avoid.
- So in a web of places scattered at random and linked to whatever is near, arrival channels give exact conservation for one step and not indefinitely.

**299. When the relationships themselves supply the alternatives.** *(Calculation + Deduction)*
- The mismatch comes from treating a link as a relation between two places and nothing more. Suppose instead a relationship **continues:** a thread that passes through the places it meets. Then a place is where threads cross, and each thread that arrives also leaves. Arrivals and departures balance at every place by construction.
- Computed: 30 threads leaning one way and 30 the other; each crossing mixes the two threads that meet. After 2,000 crossings: total odds 1.000000000000 for each of two patterns, their relation kept exactly, and 60 possibilities throughout. Nothing accumulates.
- Here the alternatives are not internal states added to places. "Which thread I came along" and "which thread I leave along" are the relationships themselves. This is the possibility Allen asked to be examined.
- What it requires: that relationships are continuing things and not merely pairings of nearby places. That is a different picture of the web from the one in results 281 and 283, where a place is related to everything a small interval away.
- **Not examined:** whether a web of threads singles out a state of rest. In one space dimension the threads lean two ways, and a change of motion thins one family and thickens the other. If only the product of their densities matters to what is observed, no rest shows; if the densities matter separately, it does. Open.
- Standard physics has a construction of this kind for one space dimension. *From memory.*

**300. Light, corrected.** *(Calculation)*
- Allen: require "every intermediate place to be reachable from the emission and capable of reaching the receiver."
- Emission at one event; a receiver a distance r away and within a small interval of the emission (interval² = 0.2).

| r | places meeting both conditions | places near the receiver's side only, as counted before |
|---|---|---|
| 10 | 2.06 | 7.9 |
| 100 | 1.98 | 13.6 |
| 1,000 | 1.99 | 19.2 |
| 10,000 | 1.88 | 24.5 |

- With both conditions the count is about 2 at every distance: density × interval² ÷ 2, as geometry requires. **It does not grow with distance.** The growth in result 293 came from counting places the emission could not have reached.
- *Completed in exchange 55 (result 307):* that is for a receiver at a small interval from the emission. At exactly zero interval the count is nil.
- So between an emission and a receiver joined by light there are only a handful of intermediate places, however far apart the two are in anyone's reckoning. This is result 281 seen from the other side: things joined by light are near.
- It removes the pressure toward either reading of light. A pattern passing from place to place has only a few places to pass through. A relationship between emission and reception has almost nothing in between. Kept open as Allen directed.

**301. What stands after the corrections.** *(Summary)*
- With one possibility per place and permitted links only: exact conservation is impossible in a randomly scattered web (result 296).
- With the whole web consulted: conservation is exact only by using links that do not exist (result 296). Not acceptable as it stands.
- With arrival channels: exact for one step (result 297); not indefinitely in a randomly linked web (result 298).
- With relationships as continuing threads: exact indefinitely, nothing accumulating (result 299). The price is a different picture of what the web is.
- Light between emission and reception meets only a few places (result 300).

**302. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- The webs in results 296–298 are layers on a ring with travel one way. They test counting, not invariance.
- **Could mixing at a place be an exact rule when more arrive than leave, by holding the excess?** Only if a place persists. Places here are events. If places persisted, that would be a thread through time, which is result 299's picture.
- **Threads and neighbours.** A web of threads gives each place finitely many next places. Result 281 said an exact budget with separate places allows no finite set of nearest neighbours, taking "near" as "a small interval away." On a thread the next place is at no interval at all if the thread is a light line. So the two may not conflict. Not examined.
- **What is a thread?** Possibly a line of light; possibly the route of a thing. Nothing here says.
- **Result 299's crossings were taken in a random order.** Any order consistent with the threads gives the same conservation, since each crossing is exact by itself.
- Verdict: GPT's two corrections stand. Arrival channels work when, and only when, the relationships continue through places.

**303. A web of light-like threads singles out a state of rest.** *(Calculation; confirms the finding Allen reported from GPT)*
- Threads of two families, leaning each way, at random positions. In the web's own rest the families are equally dense. For an observer moving relative to it, one family is thinned and the other thickened by the same factor, and the density of crossings is unchanged.
- The observer releases a pattern at one place, equally to right and left, and asks for the odds of the earliest possible arrival at equal distances either side:

| observer's motion relative to the web (factor) | earliest arrival, right | earliest arrival, left | mean position later |
|---|---|---|---|
| 1 (at rest in the web) | 0.132 | 0.133 | −0.003 |
| 1.5 | 0.067 | 0.204 | −0.186 |
| 2 | 0.034 | 0.255 | −0.337 |
| 0.5 (moving the other way) | 0.255 | 0.034 | +0.336 |

- **Confirmed.** Unequal odds of earliest arrival in opposite directions, and a drift of the whole pattern toward the web's rest, though the average density of crossings is the same in every case. Total odds are exactly 1 throughout: conservation is not what fails.
- Why: something going right meets only left-going threads, and something going left meets only right-going ones. The two families are unequally dense for a moving observer. The chance of staying on one's thread falls with each crossing met.

**304. Can an observer built from the same relationships detect it?** *(Deduction + Calculation)*
- Allen: "Include the observer's clocks, distances and detection interactions. Don't give the observer an independent external ruler or clock."
- **Distances.** Light time along threads. A thread is exactly a light line, so the observer's distances by light and clock are well defined and the two detectors can be set at equal distance.
- **Clock.** A pattern passing back and forth between the families. Its rate depends on the mixing angle and on the **product** of the two densities: 5.98 for every state of motion in the computed case. So the observer's clock runs the same whatever its motion relative to the web. It cannot hide or compensate anything.
  *GPT's review, relayed by Allen in exchange 56: this rate was computed from an assumed formula, not measured, and the detectors were described, not constructed. Both are right. Measured and constructed in results 309–312.*
- **Detection.** An interaction at a shared place: the arriving thread meets a thread the detector's pattern is on. A detector at rest with the observer is equally on both families, so it is as ready for an arrival from the right as from the left.
- **The comparison** is between two counts, right and left, at detectors set equally far by the observer's own light and clock. A ratio of counts needs no external unit. For factor 2 it is 0.034 against 0.255.
- **So yes.** An observer made entirely of the same threads detects its motion relative to the web. Nothing in its clocks, distances or detectors is distorted in a compensating way, because each of those averages the two families, and the effect is the difference between them.
- The size of the effect: it goes as the mixing per crossing. If the threads are made denser with the clock rate held fixed, the mixing per crossing falls and the asymmetry goes to nothing. It is an effect of the web's grain.

**305. What this does to the candidate.** *(Deduction)*
- G20 (possibility carried on continuing relationships) gave exact conservation with nothing accumulating (result 299). In the form of a fixed family of light-like threads it now conflicts with R80, on trial: no experiment distinguishes states of motion.
- It is construction 1 of result 272 again: a web with features that stay put has a state of rest, and it shows near the grain.
- What produced the preferred rest was specific:
  1. the threads are a **fixed family** with definite densities;
  2. each thread **keeps its identity,** so that "staying on one's thread" has a meaning and can be counted;
  3. the mixing at a crossing is the **same** whatever the densities.
- Allen keeps open whether individual threads have persistent identities. Dropping item 2 is the natural place to look. If a relationship continues through a place without being "the same thread" in any countable sense, there may be no family to be dense or thin. Not examined, and not obviously possible.
- Changing item 3 (letting the mixing at a crossing depend on the local densities so as to compensate) would be a rule made to hide the rest. That is the compensated ether of result 260. Not pursued.

**306. Exact conservation and no preferred rest, so far.** *(Summary)*

| web | exact conservation | no detectable rest |
|---|---|---|
| places scattered at random, one possibility per place | no (result 296) | yes |
| the same, with arrival channels | one step only (result 298) | yes |
| fixed light-like threads | yes (result 299) | **no** (result 303) |

- No web tried so far has both. That is the state of the question, not a proof that none can.

**307. Light at exactly zero interval.** *(Deduction + Calculation)*
- Result 300 took a receiver at a small interval from the emission and found about two intermediate places, whatever the distance. Allen: "reconsider the light calculation at exactly zero interval."
- **Between the two:** the places both reachable from the emission and able to reach the receiver fill a region whose extent is the interval² ÷ 2. At exactly zero interval that region has no extent. The expected number of intermediate places is nil. There is nothing in between.
- **In a scattered web:** the chance that any place lies at exactly zero interval from a given place is also nil. So no two scattered places are ever joined by light exactly. Every pair is either able to be joined by something slower, with a few places between, or not joinable. "Light exactly along the light line" does not occur between places of such a web.
- **In a web of light-like threads:** places at exactly zero interval exist. They are the places on one thread. Between two of them lie exactly the crossings on that thread, a definite count. That count is the same for every state of motion. But the count per unit of an observer's distance is not: it is the density of the other family, which depends on the observer's motion. This is the quantity result 303 detected.
- So at exactly zero interval the two pictures of light come apart cleanly:
  - with scattered places, light is at most a relationship between an emission and a reception with nothing between, and strictly it joins no two places exactly;
  - with threads, light is passage along a thread through a countable succession of places, and that countability is what reveals the web's rest.
- Kept open, as Allen directed, which reading holds. What this adds: a count of places along a light line is exactly the kind of thing that singles out a state of rest.

**308. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Assumed: one space dimension; threads placed at random with fixed densities; one fixed mixing at every crossing; the observer's frame represented by unequal densities (legitimate because the web's only feature is those densities, and the observer's clock rate was checked to be the same).
- **Could the observer's detectors be less ready on one side?** A detector at rest with the observer has equal odds on the two families (the condition for being at rest). Its readiness for arrivals is symmetric.
- **Is "earliest possible arrival" something a real detector resolves?** It needs timing finer than the spread of later arrivals. The drift of the mean position (−0.34) needs no such timing, and shows the same thing.
- **Does the drift contradict the budget?** A pattern released symmetrically that drifts is a pattern whose motion depends on the web. In the limit of dense threads the drift vanishes. At finite density it is a departure from the exact budget, as R75 on trial would forbid.
- **Three dimensions.** Light-like threads in three dimensions have a direction as well. A random family would have to be equally dense in all directions for every observer. Not examined.
- **Threads without identity.** Not constructed.
- Verdict: GPT's finding stands. An internal observer can detect motion relative to a web of fixed light-like threads.

**309. The clock, measured.** *(Calculation; answering GPT's review)*
- A clock built in the web: a pattern spread evenly over the right-going threads, at rest in the observer's reckoning. Its share going right swings over to the left family and back. Timed in the simulation, not taken from a formula:

| observer's motion (factor) | first swing to the left at | swing back at | share going right on return |
|---|---|---|---|
| 1 | 0.26 | 0.53 | 0.69 |
| 1.5 | 0.25 | 0.54 | 0.66 |
| 2 | 0.25 | 0.52 | 0.65 |

- The period is the same within the timing step (0.01), and agrees with the formula used before (0.263 for the half swing). So the claim of result 304 stands, now on a measurement.
- New: the swing does not come back in full. The clock fades, and slightly faster for a moving observer (0.69, 0.66, 0.65). A difference of that size between 40 webs each may or may not be real. Not relied on.

**310. Echo from the web itself, at the observer's own place.** *(Calculation)*
- The simplest procedure: no distant instruments at all. The observer releases a pattern one way and registers, at its own place, what the web sends back. Uses additions (b) and (c) of R81.

| observer's motion (factor) | released right: returned within 1.0 | released left: returned within 1.0 | ratio |
|---|---|---|---|
| 1 | 0.120 | 0.122 | 0.99 |
| 1.5 | 0.172 | 0.078 | 2.22 |
| 2 | 0.238 | 0.057 | 4.19 |

- **A round trip, registered in one place, with one clock, and strongly direction-dependent:** the ratio is close to the square of the factor.
- Why: something released to the right can turn back only onto a left-going thread. For the moving observer those are thick on the ground. Released to the left, it needs right-going threads, which are thin. The number of places at which it can turn back differs, though each return path, once taken, is attenuated alike.
- No synchronising of distant clocks is involved, and no one-way timing.

**311. Echo from a mirror.** *(Calculation; confirms GPT's finding)*
- A mirror (addition (d)) set at distance 1.0 either side, by the observer's own light time. Strength of the direct return:

| observer's motion (factor) | mirror to the right | mirror to the left | ratio to the value at rest (predicted) |
|---|---|---|---|
| 1 | 0.117 | 0.116 | 1 |
| 1.5 | 0.100 | 0.099 | 0.85 (0.86) |
| 2 | 0.076 | 0.070 | 0.63 (0.64) |

- **GPT's finding confirmed:** the two direct round trips are equal, right and left. Out by one family and back by the other, each crosses both. And their common strength falls as the observer moves relative to the web, as predicted.
- (The absolute values are below the simple prediction by a fixed factor, because the mirror sits at the first crossing beyond the mark. The ratios agree.)
- So with mirrors alone the observer finds no left-right difference. It finds a round-trip strength that depends on its state of motion. To call that "motion relative to the web" it must compare with another state of motion, or know the value at rest.

**312. Can anything entirely inside the web establish that it is moving relative to the web?** *(Deduction)*
- **Yes, given the instruments of R81.** Three procedures, in order of directness:
  1. the web's own echo at the observer's place: unequal for the two directions of release (0.238 against 0.057). A left-right difference found in one place with one clock;
  2. a mirror echo: equal in the two directions, but weaker in clock units for a moving observer (0.076 against 0.117);
  3. one-way earliest arrivals at two detectors (result 303): unequal, and needs two distant detectors and their records brought together.
- The first needs the least. It does not use distant synchronisation, mirrors, or comparison of distant records.
- **What it rests on that is not in the web:** a detector, which is an interaction and a commitment; a source; and a body that stays where the observer is. None was built from threads. The clock was.
- So the answer is conditional. If instruments of that kind can exist in the web at all, an observer can establish its motion relative to it. Whether such instruments can be made from threads and mixing alone is not shown, and is doubtful for the body: patterns moving relative to the web drift toward its rest (result 303).

**313. A possibility this raises.** *(Deduction; not a result)*
- If everything made of the web drifts toward the web's rest, an observer cannot **stay** in motion relative to it. Then "an observer moving relative to the web" would be a passing condition, and the web's rest would be the state all things settle into. That would be a preferred state of motion of the harmless kind (result 273, rest relative to the totality), reached by a kind of friction.
- Against it: the budget says free motion persists. A drift toward the web's rest is a departure from the budget, which is on trial as exact.
- Not examined further. Recorded because it changes what the question means.

**314. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Assumed: R81 (a) to (e); one space dimension; random thread positions with fixed densities; fixed mixing; the observer's reckoning represented by unequal densities.
- **Is the echo asymmetry an artefact of the detector removing what it registers?** The asymmetry is in the first returns. Removal affects only later ones. Returned by 1.0 and by 3.0 differ little (0.238, 0.242).
- **Does releasing "one way" presuppose the asymmetry?** A source that puts a pattern on a right-going thread and one that puts it on a left-going thread are mirror images in the observer's reckoning. The threads they use are not, and that is the effect.
- **Could a real detector be less ready for arrivals from one side?** A detector is a pattern too. If its readiness depended on the densities in a compensating way the asymmetry could be hidden. That would need its coupling to scale inversely with the density of threads arriving. Nothing in the web requires that, and it is the compensating arrangement of result 260.
- **Threads without identity** remain unexamined (Allen keeps this open). Every effect here counts crossings along a thread, which presupposes that a thread is the same thread from one crossing to the next.
- Verdict: GPT's two criticisms are met and its round-trip finding confirmed. The web's rest is detectable from inside, conditionally on instruments that were added and not built.

---

## Stepping back: CO and the thread model (exchange 57)

**315. What belonged only to the thread construction.** *(Accounting)*
- Two families of exactly light-like threads at fixed positions; one fixed mixing at every crossing; one space dimension.
- All the numbers of results 300–311: the echo ratios, the clock period and its fading, the drift toward the web's rest, the count of about 2 for light.
- The reading of a thread as light.
- The possibility of result 313.
- None of these is a conclusion about CO. The construction is kept as a paused candidate (G20), with its successes and failures.

**316. What survives if the threads are discarded.** *(Deduction; each item cites where it was shown without threads)*

*Relationships and places*
- What makes an alternative a place and not an internal state is the structure of what can pass to what, not its kind (results 235–241).
- Location can be a relationship between two patterns, with neither located in a prior space (results 228–234; shown for one arrangement).
- One pattern can influence another with no energy or odds passing (results 249–254). So "what can influence what" is wider than "where energy can go". By Allen's ruling a direct influence is a link (R74).
- Passage between neighbours at a steady rate gives a front, not a strict limit (result 242).
- A regular arrangement of places has a state of rest that can be found from inside (results 268–275).

*Conservation*
- With odds conserved and contributions adding, a place needs as many independent ways out as ways in. This is counting, and holds for any web (results 290, 296–297).
  *Qualified in exchange 58 (results 321–323): this treated each layer of places as a complete set of mutually exclusive alternatives. Intermediate places need not be that. The requirement applies only to sets among which a commitment could settle.*
- Places scattered at random do not have that balance (40% mismatch in the case computed). Restoring it over the whole web opens routes that the links do not permit (result 296).
- So exact conservation requires either balance at each place or something beyond one possibility per place.

*Internal alternatives*
- The different ways of arriving at a place can serve as the extra alternatives (result 297). They need not be put in as a separate kind of thing. This was shown exactly for one step without threads. That it continues indefinitely was shown only with threads.

*Relativity*
- The budget for free patterns does not by itself exclude a preferred motion. It does for interactions only when applied to composites (results 255–260), and for passage only with closing off (results 268–270). "No experiment distinguishes states of motion" (R80) is an addition, not derived.
- Two faster-than-limit links available in every state of motion make a fact depend on its own future (results 276–279).
- With R80 and separate places, a place has no finite set of nearest neighbours (result 280).

**317. The general lesson of the thread failure.** *(Deduction; the second part is reasoning not checked)*
- The effect detected was a **count per length along a light line**. Different observers disagree about that count, by exactly the factor of their relative motion. The only count they agree on is the **number of places in a region of space and time**.
- So the failure did not come from the particular mixing. Any web whose description includes a finite count of anything per unit length, in any direction, offers the same handle.
- A count of continuing lines is always per something less than a full region. In one space dimension it is certain that no density of light-like lines looks the same to every observer. For lines slower than light, the only family that looks the same to all is one with every speed equally represented, which puts infinitely many through any region. For three space dimensions I believe the same holds but have not checked it.
- If right, moving from places to continuing relationships does not escape the difficulty of result 280. It restates it.

**318. Where that leaves the question.** *(Deduction; a statement of the difficulty, not a proof)*

| requirement | what it asks of a web |
|---|---|
| exact conservation, adding contributions | equal ways in and out at each place: continuing carriers, finitely many *("finitely many" withdrawn in exchange 58, result 321: GPT's challenge is right)* |
| no detectable rest | nothing finite counted per length: only places counted per region |

- These pull apart in every web tried. No proof that they must.
- Three ways out are visible, none examined: conservation holds only for the web as a whole; the balance is among infinitely many ways with finite total weight (result 283 gave a convergent single-destination example); or R80 holds only on scales large against the grain.

**319. The smallest addition I can identify.** *(Proposal; G21 and G22)*
- **Order (G21):** possible passage is orderly. What can pass on to something that passes on has itself passed on; and nothing returns to its own past. Half of this is already held (R79).
- **Number (G22):** the amount of space and time between two events is the number of places between them.
- Neither says how possibility passes, so neither is a web. Together they are the starting point of an existing programme (causal sets), so anything obtained is standard physics by another route unless CO's own rules add to it.
- If only one is taken, order is the smaller. It gives which places can influence which. It gives no amounts.

**320. A first test of order and number, on something not used to choose them.** *(Calculation; space and time taken for granted, see below)*
- Places scattered at 400 per unit region. Between two events, count the places between (N) and the longest succession of places each reachable from the last (L). Compare with the budget's √(Δt² − Δx²).

| speed | time by the scatterer | budget | N | L |
|---|---|---|---|---|
| 0 | 1.00 | 1 | 200.5 | 24.7 |
| 0.6 | 1.25 | 1 | 201.7 | 24.8 |
| 0.9 | 2.29 | 1 | 199.9 | 24.5 |
| 0.99 | 7.09 | 1 | 199.2 | 24.4 |
| 0 | 2.00 | 2 | 805.9 | 52.0 |
| 0.8 | 3.33 | 2 | 795.0 | 51.7 |

- Both counts depend on the two events only through the budget's quantity. N goes as its square; L nearly in proportion (24.7 per unit at 1, 26.0 at 2: the proportion is reached only as the counts grow).
- A route with a turn has a shorter longest succession than the direct one: ratios 0.77 and 0.37 against the budget's 0.80 and 0.44 at speeds 0.6 and 0.9. Right direction, 5–15% short at this density.
- So the budget's quantity can be read as a count: the turning of a free pattern goes as the greatest number of places it could pass through in succession. The direct route has the most.
- **What this is not.** The places were scattered into a flat space and time whose intervals already are the budget's quantity. So this shows agreement, not derivation. **Space and time are being taken for granted here.** The longest-succession result is known mathematics (from memory).
- **Credit:** none claimed for the budget. What is gained is a way to state it with no ruler or clock.

---

## Alternatives and counting (exchange 58)

**321. "Finitely many carriers" withdrawn.** *(Correction; GPT's challenge, relayed by Allen)*
- Results 317–318 said exact conservation asks for finitely many continuing carriers. Wrong. Infinitely many alternatives can conserve odds exactly; nothing in the counting argument needs the number to be finite. What it needs is balance.
- GPT's second point accepted: odds that total one, spread over the future destinations of an empty scattered web that looks the same to every observer, must favour some direction. The destinations at a given interval stretch away without limit in both directions with equal standing, and a total of one cannot be shared equally among them. So the direction has to come from somewhere else. In result 283 it came from the pattern's own motion.
- What is left of result 318: the pull is between **normalised odds** and **an empty web with no direction of its own**, and it is eased if the pattern supplies the direction. It is not between finite and infinite.

**322. Intermediate places are not mutually exclusive outcomes.** *(Deduction from rules held since exchanges 1–9)*
- Contributions by different routes are added before squaring (R19, with the square rule of exchanges 2–4). An intermediate place is something a route goes by way of. It is an outcome only if something there settles it (R20: commitment settles what became actual; R27b: an interaction supplies the opportunity).
- **Exclusive** means: if one is found, the others are not. A place and a later place reachable from it are not exclusive. The pattern can be at one and then the other.
- So odds must total one only over a set that is (a) mutually exclusive: none reachable from another; and (b) complete: every way of going on passes through exactly one.
- *Check.* A chain of 41 places with nothing committing. Total of odds over all places at one time: 1.000000. Over every (place, time) pair at 4, 16, 64 times: 4, 16, 64. At the single middle place over 64 times: 14.4. Totals over places along the way mean nothing.
- **Why one at all, if nothing commits?** Because "one" is a statement about a commitment that could be made: exactly one thing would become actual. Where no commitment could be made, nothing is required. What is required of an uncommitted pattern is only that the total would be one **whichever** complete exclusive set were asked about, since the choice of what to ask elsewhere or later cannot alter what has happened (R61, R62).
- **This is standard physics by another route:** odds are conserved from one complete set of alternatives to another, not at points in between.

**323. What this does to the conservation argument.** *(Deduction; qualifies results 290–297, 316)*
- The argument "as many ways out of a place as in" treated successive layers of the web as complete exclusive sets. In a regular web they are. In a scattered one the layers were my construction.
- *Check.* Scattered places; take the last places before a dividing moment (no member can reach another). Of the direct relationships from before to after, the share that **jump over** this set without passing through it: 0.63, 0.76, 0.81 at densities 100, 267, 533. It grows with density.
- So in a scattered web a set of mutually unreachable places is exclusive but **not complete**: most routes miss it. No set of places is a complete set of alternatives.
  *Corrected in exchange 59 (results 329–331): too strong. The first steps from a single emission are a complete exclusive set, for that emission (GPT's finding). And "mutually unreachable" was wrongly run together with "mutually exclusive".*
- Consequences:
  - the failure of exact conservation "at each layer" (result 290) was a failure of a requirement that need not hold;
  - the requirement that does hold needs a complete exclusive set, and a scattered web supplies none made of places alone. A complete set would have to include the relationships that jump over, in mid-passage. That is result 297's arrival channels again, reached from a different side;
  - or else completeness is supplied not by the web but by the responder: the alternatives are whatever an actual interaction distinguishes (R27b), plus "none of these".
- Not decided. Recorded as two candidates.

**324. Reachability and odds.** *(Deduction; R82)*
- Reachable: at least one succession of compatible passages. Arriving with odds: the contributions by all such successions do not cancel.
- So the order is the wider relation. A place can be reachable and never arrived at. The order cannot be read off from where things are found, only bounded by it.
- "Compatible" has content where passages carry more than a place: a way of arriving that the next passage cannot take up does not continue (result 297).

**325. Counting possible events or actual commitments: the two readings.** *(Deduction)*

| | places counted are **possible events** | places counted are **actual commitments** |
|---|---|---|
| what a place is | somewhere a commitment could occur: part of patterned possibility | a fact |
| volume of a region where nothing has happened | has one | none |
| elapsed time for a pattern that commits nowhere on its way | has one | none of its own; only what facts around it supply |
| time comes from becoming? | the order and the amounts are there before anything becomes actual. Becoming would supply only which is actual, and so past against future | literally: time is the accumulation of facts. "History accumulates." |
| fits Allen's "patterned possibility already has relationships before commitment" | yes | not obviously: the relationships would have no amounts until facts occur |

**326. What we already hold that bears on the choice.** *(Deduction from existing rules and results; one observation)*
- **The budget acts on uncommitted patterns.** In interference, each route's turning depends on the budget's quantity along that route (R30, the matter wavelength), and nothing commits along either route, or there would be no interference (R17, the faint record). So the amount entering the budget is not a count of that pattern's own commitments. This follows from rules on trial.
- That leaves, for the second reading, a count of **other** things' commitments in the region. Then a pattern's turning between two events would depend on how much else has become actual nearby. *Observation, from memory:* clocks and interference are not found to depend on how eventful their surroundings are, apart from gravity. For the second reading to survive, facts would have to occur at one fixed density everywhere, empty space included. That is a new and large assumption about what commits where nothing is.
- **Circularity in the second reading:** commitment opportunities reckoned in turning (G19a, a candidate) with turning reckoned in commitments.
- **A cost of the first reading:** it does not obtain time from becoming. It obtains the amounts from possibility and leaves becoming to explain direction and the present. Allen's supposition would be narrowed, not confirmed.
  *Withdrawn as premature in exchange 59. Allen: "Don't narrow my supposition about time yet. Time coming from becoming doesn't necessarily mean counting commitments." I had assumed that if time comes from becoming, its amount must be a count of commitments. That was my assumption, not his.*
- So: existing rules weigh against counting only the pattern's own commitments. They do not decide between possible events and a universal density of facts.

**327. A third reading, as a suggestion.** *(Conjecture)*
- Maybe the two counts are one count seen from two sides: the number of possible events in a region is the number of commitments that region **could** hold, and the amount of time is capacity for becoming, whether or not used. Then time comes from becoming in the sense that its measure is a measure of becoming, while empty regions still have extent.
- This keeps the budget for uncommitted patterns. It would need a reason why capacity is the same everywhere.
- It is close to a restatement. Recorded as a maybe, not as a result.

**328. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Used: R19, R17, R20, R27b, R30, R61, R62, R82. The checks take a space and time for granted.
- **Is "exclusive" circular, defined by reachability which is defined by passage?** It rests on R82 only. No odds are used.
- **Could a pattern be at two mutually unreachable places?** A commitment at one excludes finding it at the other (odds of joint finding are nil for one pattern). Holds for a single pattern; for many, the alternatives are joint.
- **Does result 323 depend on the particular exclusive set chosen?** One kind was tried. Others (thicker sets) would catch more routes; a set thick enough to catch all is no longer exclusive. Known difficulty in the causal-set literature (from memory).
- **Does result 326 assume interference survives with facts nearby?** Yes: that facts elsewhere which do not distinguish the routes leave it intact (R17, R22).

---

## Completeness, and routes from order and number (exchange 59)

**329. Completeness is relative to an origin.** *(Deduction + Calculation; GPT's finding confirmed)*
- The places reachable from an emission O by one direct step: no one of them can reach another (if it could, the second would not be a direct step), and every succession of direct steps from O begins with exactly one. So they are an exclusive and complete set **for what comes from O**.
- *Check.* A scattered web: O has 7 first steps; no pair related. Of 378 places in the common future of O and a neighbouring origin O', the number reachable while avoiding O's first steps: from O, 0; from O', all 378.
- So the same set is complete for O and no barrier at all for O'. Result 323's "no set of places is complete" asked for a set complete for every origin at once. That was the wrong demand for a pattern with a particular origin (Allen's point about light in exchange 53, here for conservation).
- Limits: in a web that looks the same to every observer the first steps are infinitely many, and sharing odds among them from the empty web alone has the preferred-direction problem (result 321). And this is the first step only.

**330. Mutually exclusive outcomes are not the same as mutually unreachable places.** *(Deduction + Calculation; corrects results 322–323)*
- **Unreachable** is a relation between places. **Exclusive** is a relation between outcomes: what would be settled if a commitment occurred.
- *Exclusive outcomes at reachable places.* "The succession from O first passes the dividing moment at y." One such outcome per succession, so they are exclusive and complete for O. *Check:* 257 such places, and 6053 pairs among them with one reachable from the other.
- *Unreachable places that are not exclusive outcomes.* For two patterns, or one pattern linked to another, being found at two mutually unreachable places is not excluded. And "found at y" excludes "found later at z" only if finding removes or stops the pattern.
- So result 322(a) is corrected: exclusivity belongs to a set of outcomes, fixed by the question and by what commitment does. Unreachability is neither necessary nor sufficient for it.
- What a complete exclusive set is, in general: **one outcome per succession from the origin.** First steps and first passages are two examples. Each is defined by the origin and a rule for where to stop, not by a layer of places.

**331. What this does to exact conservation.** *(Deduction)*
- Exact conservation is on trial. What it requires is now narrower: for a pattern from a given origin, odds total one over any set of outcomes that takes one per succession.
- It does not require balance of ways in and out at each place, and it does not require any set of places complete for all origins.
- Whether a scattered web can meet the narrower requirement is not tested. Results 290–297 tested the stronger one.
  *Allen, exchange 60: "Remember that successions can interfere, so one outcome per succession doesn't by itself establish how odds must be assigned." Accepted. One outcome per succession says which sets are complete and exclusive. It does not give the odds: those come from contributions added over successions and then squared. Investigation held at Allen's direction.*

**332. Which function of number adds.** *(Calculation; no formula used)*
- Take O and P, and the middle place M of the longest succession between them. Compare the number of places between O and M, and between M and P, with the number between O and P.

| density | N(O,P) | N(O,M)/N(O,P) | N(M,P)/N(O,P) | power that makes the two parts add to the whole |
|---|---|---|---|---|
| 1,000 | 2,007 | 0.252 | 0.242 | 0.495 ± 0.004 |
| 10,000 | 20,037 | 0.253 | 0.244 | 0.498 ± 0.001 |
| 100,000 | 200,053 | 0.250 | 0.248 | 0.499 |

- Half the succession holds a quarter of the places. So the quantity that adds along a succession is the **square root** of the number. The power is found from the web. (In more dimensions it would be a different power; the same procedure would find it.)

**333. Two routes, recovered.** *(Calculation; the budget used only as the answer)*
- Route 1 direct from O to P. Route 2 by way of a turning place W. Duration of each leg by R83. Ratio of route 2 to route 1:

| W (time, place) | by longest succession, density 10³ / 10⁴ / 10⁵ / 4×10⁵ | by number, 10³ / 10⁴ / 10⁵ / 4×10⁵ | budget |
|---|---|---|---|
| (1.0, 0.6) | 0.737 / 0.778 / 0.787 / 0.797 | 0.794 / 0.800 / 0.799 / 0.800 | 0.800 |
| (1.0, 0.9) | 0.402 / 0.408 / 0.420 / 0.428 | 0.432 / 0.435 / 0.436 / 0.436 | 0.436 |
| (0.5, 0.4) | 0.837 / 0.845 / 0.864 / 0.862 | 0.870 / 0.872 / 0.872 / 0.872 | 0.873 |

- Two bent routes against each other, neither direct: 0.620 by longest succession, 0.629 by number, budget 0.629.
- **By number: agreement to three figures.** By longest succession alone: right order, approaching slowly from below (2% short at the highest density).
- So yes: order and number recover the difference in duration between two routes, and with R30's turning in proportion to duration, the difference in turning.

**334. How much of that was put in.** *(Accounting)*
- **Put in:** the places were scattered evenly into a flat space and time. In such a scatter the number of places between two events is fixed by the interval between them. So agreement "by number" is that geometry returned. It is a consistency check, not a derivation of the budget.
- **Not put in:** the budget formula; the power (found in result 332); the rule that a route's duration is the sum over its legs; the longest-succession measure, which uses order only and no number.
- **What is gained:** the budget's quantity has a statement with no ruler, clock or state of motion in it: the additive function of the number of possible events between. The direct route is longest because it has the most between.
- **Credit:** none toward explaining the budget. Standard result of the causal-set programme by the same route (from memory).
- **Space and time are taken for granted here**, in the scattering.

**335. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Used: R82, G22 (possible events), R83 (a)–(c), R30 for turning.
- **Light-like leg.** Few or no places between its ends; duration nil. Agrees.
- **Does the answer depend on the observer?** No. Both counts are of places and of order.
- **Is "greatest" forced?** Least is one step regardless of separation, so it cannot be duration. Typical is not examined. So not forced.
- **A route given by one turning place is hardly a route.** True. With many places given it becomes a sum over many short legs, and by longest succession each short leg carries the shortfall. So the order-only measure worsens for finely specified routes at fixed density. The number measure does not.
  *Wrong, and the wrong way round. Broken by GPT, verified in exchange 60 (result 336): for a succession described ever more finely, counting steps stays exactly right and the number measure goes to zero.*
- **A pattern is not on one succession.** An uncommitted pattern goes by all. This calculation gives durations of routes, not how a pattern weighs them. That needs a rule of passage, deliberately left out.
- **The unevenly scattered case** (gravity) is not tried.

---

## Describing a route more finely; adding over all successions (exchange 60)

**336. GPT's break of result 335, verified.** *(Calculation; correction)*
- One web, 199,771 places between O and P; a longest succession of 883 direct steps. The same succession described in k segments, cut at places on it:

| segments | by number (sum of square roots, relative) | by steps (relative) |
|---|---|---|
| 1 | 1.000 | 1.000 |
| 10 | 0.989 | 1.000 |
| 100 | 1.001 | 1.000 |
| 400 | 1.067 | 1.000 |
| 883 (every step) | 0.000 | 1.000 |

- GPT's figures on its web: 1.000, 0.990, 0.993, 1.049, 0. Same behaviour.
- Why: between the two ends of a direct step there are no places, by definition. The square root of nothing is nothing. And for short segments the square root of a small count over- or under-shoots.
- **Result 335's claim is withdrawn.** The number measure is not independent of description. Counting steps is, exactly.
- Result 333's ratios stand (GPT reproduced them). They were for routes described by one turning place, where both measures work.

**337. What independence of description establishes.** *(Deduction, given R84)*
- Require: the duration of a given route is the same however finely it is described. With R84 (duration adds over the parts):
  1. The finest description of a route is a succession of direct steps. Nothing lies between the ends of a direct step. So the route's duration is a **sum of contributions, one per direct step**.
  2. Any measure that is a curved function of the number of places between the ends of each segment fails: it cannot survive to the finest description (result 336).
  3. If order is all there is, nothing distinguishes one direct step from another, and the duration of a fully specified route is its **number of steps**. If steps can differ, something beyond order must say how. Not assumed either way.
- So number of places is not the fundamental measure of a route's duration. It is a coarse stand-in that works when segments are long. This revises how G22 enters: number may still give volume; along a route, steps do the work.

**338. Does it favour greatest?** *(Calculation + Deduction)*
- A coarse description, "from O to P" with nothing said between, does not say which succession. A rule is needed. The description test asks: when the rule's own succession is described more finely, does the answer stay the same?

| rule | whole | refined at a place on a greatest succession | refined at a place on a least succession |
|---|---|---|---|
| greatest | 73 | 27 + 46 = **73** | 1 + 62 = 63 |
| least | 4 | 4 + 4 = 8 | 1 + 3 = **4** |
| mean over all successions | 45.19 | 17.55 + 28.78 = 46.33 | 1.00 + 38.85 = 39.85 |

- **Greatest and least both pass exactly**, each along its own succession: part of a greatest succession is a greatest succession, and likewise for least. **Mean does not pass**: no place refines it exactly.
- So independence of description does **not** favour greatest over least. It removes averages.
  *The last sentence and the verdict on the mean are wrong. Corrected in exchange 61 (results 344–345), on GPT's finding: naming a place B kept only the 8.58% of successions that pass through it. That is a different set of successions, not the same ones described more finely.*
- What separates greatest from least is only the check against the budget:

| duration | density | least | mean | greatest |
|---|---|---|---|---|
| 1 | 750 | 4.5 | 22.8 | 35.7 |
| 2 | 750 | 4.8 | 45.3 | 74.3 |
| 1 | 3000 | 5.5 | 45.0 | 72.7 |
| 2 | 187.5 | 5.0 | 21.9 | 34.8 |

- Least barely moves when the duration doubles. Greatest doubles. (Mean doubles too, at about 0.61 of greatest.)
- **So "greatest" is chosen by agreement with the answer, not by a principle we hold.** That is a fit, and is recorded as one.

**339. Under greatest, saying more can only shorten.** *(Deduction)*
- With greatest, naming a further place the route passes never lengthens it, and leaves it unchanged exactly when the place is on a greatest succession. With least, naming a place never shortens it.
- The budget has the first property: the direct route is longest. This restates the choice. It does not justify it.

**340. Adding over all successions, with every succession alike.** *(Calculation; kept separate from 337–339)*
- Let every succession of direct steps from O to P contribute with equal weight and a small fixed turn per step. The net turn of the sum, expressed as a number of steps: 22.42 and 45.19 for durations 1 and 2. These are the **means** (22.42, 45.19), as they must be for small turns.
- Share of successions within two steps of the greatest: 1 in 100,000 at duration 1; 7 in 100 billion at duration 2.
- So nothing like stationary travel time operates here. For light, routes near the stationary one agree with it and add up. Here the greatest successions are a vanishing few among 10¹⁰ to 10²¹, and the many in the middle decide.
- **No reason for greatest from this.**

**341. Adding over all successions, with borrowed weights.** *(Calculation; borrowed, from memory)*
- Weights from the causal-set literature (Johnston, from memory; one space dimension): every succession of places, direct steps or not, contributes ½ per step and −m²/density per place passed.
- Sum from O to a place at rest a duration τ later, m = 4:

| τ | sum over successions | ½ J₀(mτ) |
|---|---|---|
| 0.30 | 0.341 ± 0.007 | 0.336 |
| 0.60 | 0.015 ± 0.006 | 0.001 |
| 0.90 | −0.193 ± 0.003 | −0.196 |
| 1.20 | −0.138 ± 0.009 | −0.120 |
| 1.38 | −0.009 ± 0.009 | 0.000 |
| 1.60 | 0.126 ± 0.009 | 0.122 |
| 2.00 | 0.090 ± 0.005 | 0.086 |

- The sum swings through zero and back at the rate m per unit of the budget's duration. That is the known spreading of a pattern of rest rate m from a point: standard physics by another route.
- **No succession is singled out.** The turning comes from how many successions there are of each length, and that is fixed by the number of places between. The successions that matter have about mτ/2 steps, whatever the density: far fewer than the greatest.
- Each succession contributes a plain positive or negative number. **A single succession carries no turning at all.** The turning exists only in the sum.

**342. What the two investigations say, kept apart.** *(Deduction)*
- *Description (337–339):* duration of a specified route is a sum over its steps. Greatest and least survive; averages do not. Greatest is then a fit.
- *All successions (340–341):* gives no reason for greatest. With suitable weights it gives the budget's turning with no route's duration used at all.
- **They pull in different directions about what is basic.** The first makes a route's duration basic and needs a rule to pick the route. The second makes the sum basic and has no use for a route's duration.
  *Allen, exchange 61: "I don't accept the choice between a route's duration and the sum over all successions. Keep both available." Both kept. The question of which is basic is not pressed.*
- A tension with R84 worth stating: under result 341, "turning along a given route" is not defined for a single succession. R84 would then be about coarse routes only, where many successions lie within each leg. Result 333's three-figure agreement was in that regime.
- The weights of result 341 are borrowed, contain the rest rate m by hand, and are for one space dimension. Nothing in CO supplies them yet.

**343. Assumptions, and attempts to break.** *(Accounting + Deduction)*
- Used: R82, R84, even scatter as test arrangement, possible events.
- **Is the description test fair to number?** Number could be kept by forbidding descriptions finer than some grain. That is a rule made to save it. Not adopted.
- **Does "mean" fail by much?** 46.33 against 45.19 (2.5%) at a place on a greatest succession. Small, but not exact, and exactness is what the requirement asks.
- **Could least be right and the budget recovered otherwise?** Least does not grow with duration. No.
- **Is result 341 an accident of one dimension?** Not checked. From memory the three-dimensional version uses direct steps only and different weights.
- **Space and time are taken for granted** in every scatter here.

---

## What independence of description excludes; what the borrowed rule supplies (exchange 61)

**344. GPT's finding on the mean, verified.** *(Calculation; correction to result 338)*
- The web of exchange 60, rebuilt: 3.868 × 10²⁰ successions of direct steps from O to P. Share passing through my chosen B: **8.58%**, as GPT found. (Through the B on a least succession: 0.09%.)
- Every succession kept, each divided where it crosses the halfway time: mean steps before 21.0871, after 24.0983, sum 45.1854. Mean of the whole: 45.1854. **Exact.**
- So the mean passes. What I had done in result 338 was to compare all successions with the few through one place. Naming a place the route passes makes it a different, narrower route.

**345. What independence of description actually excludes.** *(Deduction; replaces the conclusion of result 338)*
- Two different things were run together:
  - **describing the same successions more finely**: cutting each where it stands. Any measure that is a sum over each succession's steps is unchanged, whatever is then done over the set: greatest, least, mean, or anything else.
  - **saying more about the route**: naming a place it passes. That removes successions. The answer may properly change.
- What the requirement excludes: measures that are **not sums over steps**, such as the square root of the number of places between segment ends (result 336). Nothing else.
- It does not choose among greatest, least and mean, and it does not exclude averages. Result 337 stands. Result 339 (under greatest, saying more can only shorten) is a statement about the second thing and stands as that.
- Allen's caution recorded: steps need not count alike. A sum over steps with unequal contributions passes equally.
- G23 (greatest) is neither helped nor hurt. It remains a fit to the budget.

**346. The borrowed rule: contributions add.** *(Calculation)*
- Sort every succession from O to P by where it was last before the halfway time, into two classes. Three webs:

| class 1 | class 2 | sum | all successions |
|---|---|---|---|
| 0.262501 | −0.126059 | 0.136441 | 0.136441 |
| 0.255006 | −0.104697 | 0.150309 | 0.150309 |
| 0.250219 | −0.128841 | 0.121378 | 0.121378 |

- Exact. And the classes can have opposite signs, so they can cancel.
- Supplied, then: contributions by different ways add (R19), opposites exist (R7), and with the square rule added, no part of the odds involves three ways at once (the three-route rule), since the odds are the square of a plain sum.
- Also supplied (result 341): dependence on the two ends only through the budget's duration, and turning at the rest rate, given the even scatter.

**347. What a contribution is, under the borrowed rule.** *(Deduction)*
- A single number, positive or negative. Not an arrow with a direction in a plane. "Opposite" is available. "A quarter turn" is not: there is nothing for a quarter turn to turn into.
- This is the situation of exchange 30: arrows of one dimension. The earliest results needed two (one angle).

**348. A lone route, delayed.** *(Calculation; the first failure)*
- Earliest result: a delay turns a contribution and, alone, leaves its odds unchanged (R8, the delay device). Under the borrowed rule, lengthen one route's duration and square its contribution:

| delay (quarter turns) | contribution | its square | square + square a quarter turn later |
|---|---|---|---|
| 0 | −0.194 | 0.0375 | 0.0376 |
| 0.5 | −0.126 | 0.0160 | 0.0296 |
| 1 | 0.012 | 0.0001 | 0.0221 |
| 1.5 | 0.117 | 0.0137 | 0.0203 |
| 2 | 0.148 | 0.0219 | 0.0220 |
| 3 | −0.008 | 0.0001 | 0.0146 |

- **The route's own odds swing between a peak and nothing as it is delayed.** That contradicts the earliest results.
- The last column falls smoothly (as it should for something spreading from a point) without swinging. So the contribution and the same contribution a quarter turn later behave together as the two components of one arrow. The rule has one component. The other is missing.

**349. Two routes, one delayed a quarter turn.** *(Calculation; the second failure)*
- Two routes of equal duration, each contributing −0.194: together 0.1499. Arrows agree (0.1499).
- Delay one by a quarter turn. Earliest result: the cross part vanishes and the odds are the sum of each route's own, 0.0749. Borrowed rule: the delayed contribution becomes 0.012, and the odds are 0.0331.
- So the relationship between two contributions comes out right when they are in step or opposite, and wrong in between.

**350. What must be added, and whether we already hold it.** *(Deduction + Calculation)*
1. **Squaring** (the square rule, R13 and R16). Held.
2. **The second component.** *Check (the same sum in its smooth form, no web):* a source at rest turning steadily, receiver at a distance. Take the source's two parts a quarter turn apart.

| receiver's time (quarter turns of the source) | first part | second part | sum of squares |
|---|---|---|---|
| 0 | 0.1087 | −0.0265 | 0.01252 |
| 1 | −0.0265 | −0.1087 | 0.01252 |
| 2 | −0.1087 | 0.0265 | 0.01252 |
| 3 | 0.0265 | 0.1087 | 0.01252 |

   *Corrected in exchange 62 (result 352): a persisting source is sufficient, not necessary. GPT's construction gets the pair from one sharp emission by keeping the response's rate of change.*
   A delay now turns the pair and leaves its length exactly unchanged. So what is needed is **a source that persists and turns steadily**, which is what exchange 34 used to obtain the quarter turn (a device that acts the same whenever used, R58; single-rate parts turn in planes). On trial already. But note: I put the two parts into the source. The rule passes them on; it does not create them.
3. **A common sense of turning.** A single emission at one event contains both senses equally, which is why its contribution is a plain number. A steady source picks one. *(Corrected in exchange 62, result 356: the pair of value and rate of change turns in one sense for every frequency, because the second is the rate of change of the first. No source is needed to pick it.)* Left open in exchange 34; conditionally derived for independent patterns of positive energy in exchange 35.
4. **Something that stops possibility.** Under this rule every pair of places in order is joined, so leaving places out of a region blocks nothing: successions step over it. A slit or a closed route (R76) needs a responder there. Not in the rule.
5. **By hand:** the rest rate; the even scatter. And an emission "at one event" is a sharp fact, which a steady source is not.

**351. Summary, and attempts to break.** *(Accounting + Deduction)*

| earliest result | borrowed rule alone | with additions 1–3 |
|---|---|---|
| contributions add before squaring | adds; no squaring | yes |
| opposites cancel | yes | yes |
| no three-way part | yes, once squared | yes |
| a delay turns a contribution, leaving its own odds | **no** | yes |
| quarter-turn delay removes the cross part | **no** | yes |
| a closed route contributes nothing | no means of closing | needs a responder |

- **So the borrowed rule supplies the adding and the dependence on duration. It does not supply the angle.** The angle comes from persistence in time, as it did in our own exchanges 33–34.
- **Is the failure in result 348 an artefact of treating "longer duration" as "delay"?** A delay device in exchange 2 was anything lengthening one route. Here that is all a delay can be.
- **Could different weights give the angle?** The contribution is the same function of m² whatever its value, real or not; a different m changes the rate and the fall-off, not the number of components. Believed; not proved here.
- **Is the smooth-form check of 350 fair?** It uses ½J₀, the limit the web sum approaches (result 341), not the web. And the exact constancy follows from the source's steadiness alone, so it shows the principle, not a property peculiar to this rule.
- Scope kept to Allen's question. The weights are not derived.

---

## Value and rate of change (exchange 62)

**352. GPT's construction, verified.** *(Calculation; from the borrowed rule's smooth limit; corrects result 350)*
- One sharp emission. For a spatial frequency k, add the response over places with that frequency to get a value V, and take its rate of change R. With w = √(k² + m²):

| k | time | wV | R | (wV)² + R² | angle of the pair, against wt |
|---|---|---|---|---|---|
| 0 | 0.4 | 0.9996 | −0.0292 | 1.0000 | 1.6000, 1.6000 |
| 0 | 1.2 | −0.9962 | 0.0875 | 1.0000 | 4.8000, 4.8000 |
| 3 | 0.8 | −0.7568 | −0.6536 | 1.0000 | 4.0000, 4.0000 |
| 3 | 2.0 | −0.5440 | −0.8391 | 1.0000 | 3.7168, 3.7168 |
| 7 | 1.2 | −0.2473 | −0.9689 | 1.0000 | 3.3915, 3.3915 |

- The pair has constant length and turns at the rate w, from the instant of emission. **No persisting source.** Computed independently, by summing the smooth response over places and differencing in time.
- So result 350's "a source that persists and turns" was sufficient but not necessary. What supplies the second component is the response's own rate of change.
- This used the smooth limit of the borrowed rule, not a web.

**353. Identical present values, different futures.** *(Calculation; borrowed rule)*
- Three patterns with exactly the same value at every place now, and nothing feeding them. They differ only in present rates of change.

| rates of change now | mean place at time 0, 2, 4 | value at place +3 at time 4 |
|---|---|---|
| as for a pattern going right | 0, 1.66, 3.32 | −0.174 |
| as for a pattern going left | 0, −1.66, −3.32 | −0.006 |
| all zero | 0, 0, 0 | −0.090 |

- **Yes.** Identical present values everywhere, sources gone, different later behaviour.
- In a web the same thing appears without any rate of change: values at the places of one moment do not determine what follows, because successions step over those places (result 323: 63–81% of direct relationships jump over). What is missing from "the values now" is what is in passage across now.

**354. What history-independence then requires.** *(Deduction: R65 with result 353)*
- R65 (Allen): "everything the past can still influence is carried by the present." Two patterns that will behave differently are therefore different now.
- So under the borrowed rule the present pattern is not the values alone. It includes whatever further distinguishes those three: in the smooth description, **how the values are changing**; in a web, the contributions in passage.
- **What follows from CO:** that the present must be complete (R65). CO alone does not say the values are incomplete. With arrows (exchanges 30–35) the present arrows already determine what follows.
- **What follows from the borrowed rule:** that one number per place is not complete, and that value with rate of change is.
- **Together:** at each place the present pattern has two quantities. That is the two-ness the earliest results needed (one angle), reached by a second way. Exchange 34 reached it from a device acting the same whenever used. Not counted twice: one explanation is enough, and which is basic is open.
- *A caution.* "How it is changing" presupposes time. The web's version, what is in passage, does not. If time is to come from becoming, the second wording is the safer.

**355. Does conservation fix how the two combine?** *(Deduction + Calculation)*
- For one frequency, value V and rate R evolve freely. Take any total built from squares and products: aV² + 2bVR + cR².

| a, b, c | at times 0, 0.3, 0.6, 0.9 |
|---|---|
| w², 0, 1 | 29.000, 29.000, 29.000, 29.000 |
| 1, 0, 1 | 5.000, 23.704, 8.084, 20.308 |
| w², 1, 1 | 33.000, 24.447, 34.014, 23.625 |
| w², 0, 2 | 33.000, 52.484, 36.212, 48.946 |

- Requiring the total not to change forces b = 0 and a = w²c. **The only conserved combination is (wV)² + R², up to an overall factor.** (The rate of change of the general total is 2(a − cw²)VR + 2b(R² − w²V²), which vanishes for all V, R only then.)
- So, for each frequency: **yes.** Conservation determines that value and rate combine as the two components of one arrow, (wV, R), with the value weighted by the turning rate. The arrow has constant length and turns at rate w.
- Values alone are not conserved in general:

| pattern with rates all zero | times 0, 0.1, 0.2, 0.3, 0.4 |
|---|---|
| total of value squared | 1.77, 1.00, 0.03, 0.56, 1.64 |
| total of rate squared | 0, 40.5, 90.7, 62.6, 6.6 |
| each frequency's (wV)² + R², summed | 92.389 throughout |

**356. One sense of turning.** *(Deduction)*
- The pair (wV, R) turns the same way for every frequency, because R is the rate of change of V. Reversing the sense would mean R is minus the rate of change.
- So the common sense of turning, left open in exchange 34, comes here from what "rate of change" means. It is tied to the direction of time. Whether that is an explanation or a relabelling depends on where the direction of time comes from. Open.

**357. What conservation does not fix.** *(Deduction + Calculation)*
- **The weighting between frequencies.** Any factor depending on the frequency may multiply each (wV)² + R², and the total is still conserved. Two examples, both constant in the check: the factor 1 (92.389, the energy) and the factor 1/w (12.786).
- Which of these is "the odds" is not settled by conservation. Believed, from memory: only the 1/w weighting gives a total that every observer agrees on, so R80 would select it. Not checked.
- **The arrow at a place.** The pair at a place is (value, rate), local. The arrow whose square is the odds weights each frequency differently, so at a place it is not simply (value, rate) there. For slow patterns, where every w is close to m, it is: (m × value, rate), turning at the rest rate. That is R71's surviving part.
- **The splitting into frequencies** itself needs a present and places all alike (R86 a, b).

**358. Kept separate, as asked; and attempts to break.** *(Accounting + Deduction)*

| | follows from CO | follows from the borrowed rule | needs adding |
|---|---|---|---|
| the present must determine what follows | R65 | | |
| values alone do not | | result 353 | |
| value and rate together do | | result 352 | a present; "rate" (time) |
| they form one arrow per frequency | adding and squares (R19, the square rule); conservation (on trial) | free evolution of each frequency | splitting into frequencies |
| one sense of turning | | from rate of change | a direction of time |
| weighting between frequencies | perhaps R80 | | not fixed by conservation |
| the rest rate | | | by hand |

- **Is result 353 only a feature of this rule?** Yes. A rule giving arrows directly would not have it. It is the borrowed rule's own gap, and R65 says how to fill it.
- **Could a third quantity be needed too?** Not under this rule: value and rate at one moment fix everything after (result 352, and the free evolution used in 353).
- **Is "conserved quadratic" assumed?** Yes (R86 c). A conserved total not built from squares and products is not excluded by anything here.
- **Does a sharp emission remain available?** Yes (Allen). It supplies the pair.
- The weights are not derived, and the stopping of possibility is not taken up, as directed.

**359. Correction of rule citations in results 322–358.** *(Correction, exchange 63)*
- In several recent results and in R83, R85, R86 I cited early rules by wrong numbers (R2, R4, R5, R6, R9, R36 where R19, the square rule, R20, R17, R8, R34 were meant). Found while reviewing the programme. The citations are corrected in place. No conclusion depended on the numbers.

---

## Commitment, history and time (exchange 64)

Allen's suppositions are recorded as R87–R90 with their uncertainties. Plain statement first in each result.

**360. Four things called time, and where each is found in our results.** *(Accounting)*

| | what it is | where found | has a direction? |
|---|---|---|---|
| **change** | a pattern's alternatives mixing | uncommitted patterns (R14) | no: every change can run the other way |
| **duration** | how much turning | uncommitted patterns: the budget acts along routes where nothing commits (result 326) | no |
| **order** | what can be reached from what | relationships of possible passage (R82) | an orientation is written into R82, not obtained |
| **direction** | the difference between past and future | facts lie on one side only (R26) | this is the direction |

- They come apart in results we already have:
  - change and duration with no events: free turning, interference;
  - events with no change: frequent commitments hold a pattern still (results 268–270);
  - order with no amounts: reachability alone gives no durations (result 319);
  - events with no order: separated commitments have no first (R61).
- So they need not have one origin, and in our results they do not.

**361. Does reversible possibility against accumulating commitments account for the direction of time?** *(Calculation + Deduction)*
- *Check.* Commit to one question, let the pattern change, commit to a second. Compare with the reverse: second question, the change undone, first question.
  - Nothing settled beforehand: the two sets of odds agree exactly (difference 0.0000).
  - A fact beforehand: they differ (0.39).
- So **the commitment rule we derived has no direction of its own.** The direction comes entirely from there being a fact on one side and none on the other.
  *Sharpened in exchange 65 (result 378), on GPT's point: the second sentence is too loose. A definite preparation also gives symmetric odds when the conditions at the two ends are exchanged along with the order. The asymmetry I found came from keeping the definite pattern at the start of both experiments.*
- That fits Allen's picture: direction belongs to the world of commitments, through where the facts are, not to the patterns and not to the rule.
- **Where the thing to be explained is assumed:**
  1. "Accumulate" already means later sets of facts contain earlier ones. The direction is the premise, not a consequence.
  2. R26 (a fact does not depend on future events) and the orientation of R82 each state a direction. Nothing yet shows they must agree with each other. They were tied only by excluding loops (R79).
  3. "Consequences cascade" needs a beginning with few facts. If history begins empty, that is supplied. Then the beginning does the work.
- **What the account does give:** several asymmetries become one. Chances are reckoned from earlier patterns and not later ones; there are records of the past and none of the future; waiting laws run one way (result 203's exponential). All are "facts on one side only". That is economy, not derivation.

**362. Can change be completely reversed while history stays irreversible?** *(Deduction)*
- Between commitments: yes, by the rules. Nothing has happened, so there is no history to contradict.
- After a commitment, suppose everything physical were restored, every consequence included. By history-independence (R65) the present would then be exactly as if nothing had happened, and nothing later could depend on it. "It happened" would be true and without any effect.
- So the two are consistent in only two ways:
  - **(i)** whatever can be completely reversed was never a commitment. This is what results 224–227 found: where interference between success and failure can be restored, nothing had become actual. Irreversibility is then part of the meaning of commitment;
  - **(ii)** a commitment can be wholly reversed, and its having happened is a truth with no physical content.
- Allen's R87 and R88 choose (i). Under (i) the rules are consistent. But (i) does not say what makes a reversal impossible and not merely hard. **That is the missing commitment rule, seen from another side.**
- Allen's "a perfect physical reversal … would itself be a further event" has a counterpart in result 225: an attempt to undo a reading succeeded only with certain odds, and its success or failure was itself settled.

**363. Can two histories arrive at the same present?** *(Calculation)*
- An object and its responder after fact A, and after fact B: perfectly distinguishable.
- Ask each a question whose answer was fully open. Odds of the four new outcomes: 0.25 each after A, 0.25 each after B, and the resulting patterns are the same. Nothing in the present distinguishes A from B.
- If only the object is asked and the responder left alone, the histories remain distinguishable.
- So **the existing rules allow consequences to converge.** What prevents it in practice is that a distinction spreads to many carriers (R25) and every one would have to be asked crosswise. That is a matter of number. No rule forbids it.

**364. What that means for "every commitment continues to have consequences".** *(Deduction)*
- If "consequence" means a lasting physical difference between the histories: not guaranteed by the rules. It would need a new rule: no complete crosswise overwriting.
- If it means descent, that each later fact arose from a pattern the earlier one helped shape: always true, and not a constraint.
- Allen's wording ("needn't constitute recognizable or recoverable records") fits the second. The first is stronger than the rules.
  *Exchange 65: a third reading lies between them (results 373–377).*
- So: different histories need **not** remain distinguishable forever.

**365. "Possibility returns. History accumulates."** *(Calculation + Deduction)*
- In the same check, after the crosswise question the original question is open again: odds 0.5 and 0.5. The earlier answer is no longer available; the alternatives are.
- That is a literal instance of the phrase. A fact was added; what it had closed is open again.
- It also shows the cost. What returned is the openness of the first question. What was lost is the trace of its answer. If possibility returning is general, traces do not all last, which is result 364 again.

**366. Is history-independence compatible, and is a separate store of history needed?** *(Calculation + Deduction)*
- Compatible. R65 needs only that whatever of the past can still matter is in the present. Results 363–364 say some of the past can cease to matter. No store is needed for anything physical.
- What is then not in the present: which of two converged histories occurred; and **how many commitments have occurred.** *Check:* the same question asked once and asked twice leaves exactly the same pattern.
- Consequence: a time reckoned by counting commitments could influence nothing, unless the count is carried in some pattern. That agrees with result 326 (the budget's duration is not a count of commitments) and with Allen's revised picture, in which duration belongs to possibility.
- A point for Allen: is asking a question whose answer is already certain a commitment at all? He said earlier, "A certain prediction isn't an actual event." If it is not, a fact occurs only where something open is closed, and the count of facts is a count of closings.

**367. What we have already met that bears on this.** *(Accounting)*

*Supports*
- Duration without commitments (result 326).
- Patterns reverse: the same present values go right or left according to how they are changing (result 353).
- Interference restored means nothing had happened (results 224–227).
- The derived rule is symmetric; facts give the direction (result 361).
- Separated commitments have no first (R61): accumulation is not in a single file.

*Constrains*
- History does not accumulate in one sequence. There is no "now" across everything along which it grows. "As long as becoming continues" cannot mean a universal moment.
- The count of facts is not carried (result 366).
- Traces can be overwritten (result 363).

*In tension*
- "One sense of turning" was traced to the direction of time (result 356). If patterns have no direction, the sense of turning must come from the commitments that prepared them, or be conventional. Not settled.
- Gravity answering to uncommitted patterns (R46, Allen) gives possibility lasting physical effects with no fact involved. Then not all consequences are consequences of commitments.

**368. Attempts to break it.** *(Deduction)*
- **"Accumulation" without order.** If separated commitments have no order, what accumulates is a set with a partial order. Survives, with that restriction.
- **A world with no commitments.** The patterns would still change and have durations but no direction and no facts. The picture says so. It cannot be broken by this; it is what it asserts.
- **Perfect reversal.** Handled only by definition (result 362). This is the weakest point.
- **Convergence against R88.** The strong reading fails under existing rules (result 363).
- **Is the direction merely the direction of reckoning odds?** One could reckon odds backward from later facts. The rule permits it (result 361). Then what is special about earlier facts is only that they exist. That is the premise again.
- **Verdict.** The distinction is meaningful and economical. It locates the direction of time; it does not derive it. Its content depends on the unsupplied rule for what makes a commitment.

---

## Consolidation 1: the principles about commitment in pairs (exchange 64)

**369. The statements, in plain words.** *(Accounting)*
- **Order independence (R61):** for separated commitments the joint odds are the same whichever is counted first.
- **No signalling (R62):** nothing done to one thing changes the other's own odds.
- **Locality (R24):** a commitment is determined by local conditions.
- **History-independence (R65):** identical present patterns behave identically.
- **What commitment preserves:** R20 (settles only what became actual), R64 (a certain answer changes nothing), R21 (relationships among the rest stay intact), R63 (stages).
- **Supporting:** R26 (a fact does not depend on the future), R66 (a distant partner can prepare any mixture), R59–R60 (how pairs are built).

**370. What implies what.** *(Deduction + Calculation)*

| statement | standing |
|---|---|
| R20, settles only what became actual | **independent.** Allen's premise |
| R64, a certain answer changes nothing | follows from R20: if nothing new becomes actual, nothing is settled. Also serves to define the ideal commitment apart from a device's other effects *(Reasoning corrected in exchange 65, result 380: this assumed a certain answer does not become actual, which Allen keeps open. R64 follows from R20 either way.)* |
| R61, order independence | **independent** here. Might follow from order as reachability (see 372) |
| R26, no dependence on the future | **independent** |
| R62, no signalling by choice of commitment | **follows** from R61 with R26: B's own odds with B first cannot depend on what A does later, and by R61 they are the same with A first |
| R24, locality | read as "the chance is fixed locally": the **same statement** as R62. Read as "the outcome is fixed locally": false for linked pairs, whose answers agree |
| R65 for single definite patterns | **independent** |
| R65 for mixtures | **follows** from R62 with R66 and R65 for definite patterns (results 169–174) |
| R21, R63, and the full update rule | **follow** from R61, R64, R65, R66 (results 163–174) |
| R68, chance depends on the pattern only as odds do | **follows** (result 198) |

- *Checks of independence.*
  - **No signalling does not give order independence.** Rival: if B commits first, A's answer is drawn afresh from A's own odds. Joint odds 0.7, 0, 0, 0.3 one way and 0.49, 0.21, 0.21, 0.09 the other; each one's own odds 0.7, 0.3 both ways.
  - **Order independence, no signalling and history-independence do not give "a certain answer changes nothing".** Rival: the derived rule followed by a fixed scrambling of the member that committed. Joint odds unchanged; asked again, the same answer recurs with odds 0.5.
  - **History-independence is needed.** The rival of results 169–174 (a half turn only when the answer was uncertain, depending on preparation) meets the others.

**371. The reduced core.** *(Deduction)*
- Five independent statements: **R20, R61, R26, R65 (for definite patterns), R66**, with the pair structure R59–R60.
- From them: R64, R62, R24 in its true reading, R65 for mixtures, R21, R63, the update rule, R68, and the exclusion of record-dependent chance (X16).
- Eleven entries in RULES become five plus consequences. Statuses are Allen's to change; proposals are in OPEN_QUESTIONS.
- **How much they explain together:** everything established about commitment in pairs. **What still has to be supplied:** when a commitment occurs, with what chance in time, and what makes it irreversible. None of the five touches those.

**372. Two possible further reductions.** *(Conjecture)*
- **Order independence from order.** If two commitments are such that neither can reach the other (R82), there is no order between them for a rule to depend on. Then R61 would follow from R82 together with "odds depend only on the order that exists". This would join the pair rules to the account of space.
- **R26 and the orientation of R82** may be one statement (result 361).
- If both held, the core would be: R20, R65, R66, and order with its orientation.
- Not shown. Recorded as the most promising unification found in this consolidation.

---

## The occurrence of a commitment; boundary conditions; the core tested (exchange 65)

**373. GPT's third case, verified.** *(Calculation)*
- Two linked members, pattern (00 + 11)/√2. Ask each the crosswise question. The answers agree with odds 1.00 if there was no earlier commitment, 0.50 after commitment to 00, 0.50 after commitment to 11.
- So, as Allen puts it: "which answer became actual can cease to matter while whether something became actual continues to matter."
- Three readings of "continuing consequences", then:
  1. **descent**: later facts arose from what the earlier one left. Always true;
  2. **occurrence**: that a commitment took place makes a physical difference, whichever answer it gave;
  3. **the particular answer**: which one it gave makes a lasting difference.
- Result 363 showed the third can end. The question now is the second.

**374. Restoring a pattern is not making the event not have happened.** *(Deduction)*
- *Restoring an earlier pattern*: bringing the things concerned back to the pattern they had. A statement about the present.
- *Making the event never have happened*: not possible on any reading; the event is in the past (R87). Not a statement about the present at all.
- What can be asked physically is a third thing: **can the whole present, every responder included, become exactly what it would have been had the commitment not occurred?** If so, by history-independence nothing later can depend on the occurrence.

**375. No reversible change can do it.** *(Deduction + Calculation; follows from rules held)*
- Take the pair and the responder that took part. The three presents, "no commitment", "committed 00", "committed 11", are perfectly distinguishable from one another: overlaps 0.00, 0.00, 0.00.
- A change that can be run backward keeps every overlap. *Check with an arbitrary one:* 0.00, 0.00, 0.00 after.
- So no device, however elaborate, brings a committed history to the present of the uncommitted one, or two committed histories to one present. Enlarging the system to include more responders does not help; the same argument applies to the whole.
- **Only a further commitment can.** This is Allen's "a perfect physical reversal … would itself be a further event", obtained from the rules for this case.

**376. With further commitments: by chance, yes; with certainty, no.** *(Calculation + Deduction)*
- *By chance.* Ask the responder a question whose "yes" pattern is equally near its three states, and ask the pair "are you the linked pattern?" Odds that both say yes: 0.333 with no earlier commitment, 0.167 after 00, 0.167 after 11. When both say yes, the whole present is the same in all three histories: pair, responder and both askers.
  So in an individual case the consequences of the occurrence can vanish completely from the present.
- *With certainty, for the pair.* Ask the pair which of two linked patterns it is in, and give one member a half turn if the answer is "minus". The pair is the original linked pattern every time, in every history.
  But the asker's answer was certain ("plus", 1.00) without the earlier commitment and is 0.50, 0.50 with it. The settledness has moved from the pair to the asker.
- *In general.* A commitment that had two open answers leaves one question closed that was open. Reversible change cannot reopen it (result 375). A further commitment can move it to a new carrier, or by chance land on the answer that would have been certain anyway. Nothing removes it with certainty, because every commitment that could do so leaves its own asker holding an answer that depends on chance.
- **So: the consequences of the occurrence can disappear in a single case, never reliably.** Across many cases the difference always shows in the odds.
  *Wrong. Withdrawn in exchange 66 (result 385), on GPT's counterexample: a fixed procedure removes the whole statistical distinction, new records included. What I had shown is narrower: no procedure restores a predetermined state of everything.*

**377. What this says about R88.** *(Deduction)*
- The second reading (occurrence) is stronger than descent and weaker than lasting distinguishability of the answer. Under the rules it holds in this form: **the occurrence of a commitment with open answers leaves something that can be handed on indefinitely and cannot be reliably removed.** *(Withdrawn in exchange 66, result 386. The rules do not give this.)*
- That is close to "every commitment continues to have consequences for as long as becoming continues" and to "those consequences needn't constitute recognizable or recoverable records": the carrier changes and the particular answer is lost, but a settled question persists.
- It is not a guarantee in each case (result 376, by chance). If Allen's supposition is meant without exception, a rule would have to be added. If it is meant as what cannot be undone by design, it follows.
- One caution: whether the lucky case counts as "disappeared" depends on whether the later askers' answers, which would have been certain otherwise, are themselves events. Allen keeps that open. If they are, the histories differ in what happened though not in the present.

**378. Result 361 reconsidered: prior facts, or boundary conditions?** *(Calculation; correction)*

| forward experiment | reverse experiment | greatest difference in odds |
|---|---|---|
| definite pattern at the start, nothing required at the end | the same definite pattern again at its start | 0.4174 |
| the same | nothing settled at its start, the definite pattern **required at its end** | 0.0000 |
| prepare a, change, ask b | prepare b, undo the change, ask a | 0.3180 and 0.3180 |

- **GPT is right.** A definite preparation does give symmetric odds, provided the conditions at the ends are exchanged when the order is. My asymmetry came from reversing the order and not the conditions.
- So the correct statement: **the rule is symmetric under complete reversal, conditions included. What is not symmetric is which end carries the condition.** In practice the condition is at the earlier end: we can arrange what is given, and we cannot require what will be found without discarding the cases where it is not.
  *(Exchange 70, result 435: "only what has happened can serve as a condition", below, is too strong. Conditional possibilities exist within wholly uncommitted patterns.)*
- Is that "the existence of prior facts"? Nearly, but it is better said as: **facts can serve as conditions; only what has already happened is available to serve.** A later fact used as a condition does the same mathematical job as an earlier one. The direction lies in availability, not in the rule and not in definiteness as such.
- This leaves result 361's conclusion standing (the account locates the direction and assumes it in "accumulate") and corrects its wording.

**379. Certainty and actuality.** *(Recorded; Allen)*
- Allen: "Keep open whether an event that was already certain can become actual. Certainty and actuality have always been distinct in my picture."
- Kept open. Consequences for earlier results:
  - result 366's suggestion that a fact occurs only where something open is closed is **not** adopted;
  - result 370's reason for R64 is corrected (result 380);
  - in result 376, the lucky case may differ from the uncommitted history in what has happened while agreeing in its present.

---

## Consolidation 1, continued: each of the five tested against the other four

**380. R20 and R64.** *(Deduction)*
- R20: a commitment settles what became actual and what necessarily follows; what remains possible stays open.
- If the answer was already certain, then what became actual was already the whole pattern. Settling it changes nothing in the pattern, **whether or not we say an event occurred.** So R64 follows from R20 without deciding Allen's open question.
- In the derivations only R64 is used. So R20 enters the core through R64, and the rest of what R20 suggests (relationships among the remainder staying intact) is derived, as Allen anticipated when he called that "a separate question".

**381. The test: for each, a rule that keeps the other four and breaks it.** *(Deduction + Calculation)*

| principle | rival keeping the other four | what the rival does | independent? |
|---|---|---|---|
| **R20/R64** a certain answer changes nothing | the derived rule followed by a fixed scrambling of the member that committed | joint odds, order, history-independence all as before; the same question asked again repeats with odds 0.50 | **yes** |
| **R61** order independence | if B commits first, A's answer is drawn afresh from A's own odds | each one's own odds 0.7, 0.3 either way; joint odds 0.7, 0, 0, 0.3 against 0.49, 0.21, 0.21, 0.09; a certain answer still unchanged; depends only on the present | **yes** |
| **R26** a fact does not depend on the future | A's answer equals the question B chooses | the joint odds are one table whichever is counted first, so R61 holds; when A is first its fact depends on B's later choice | **yes** |
| **R65** history-independence (definite patterns) | a half turn after commitment when the answer was uncertain, but only for patterns prepared directly, not for those prepared by a distant partner | meets the others; signals only if identical patterns must behave alike (results 169–174: 0.7873 against 0.0127) | **yes** |
| **R66** a partner can prepare any mixture | the same half-turn rule, in a world where the needed linked pairs cannot be made | no way to expose it | **yes**, as an assumption about what exists |

- **All five are independent of one another.** Result 371's count stands. Its justification is now a test and not an assertion.
- What the test also shows:
  - **R61 without R26 does not give no signalling.** The third rival has order-free joint odds and signals. So no signalling needs both, as result 370 said. *(Wrong against R61's complete wording. Corrected in exchange 66, results 389–391.)*
  - **R66 is of a different kind.** The other four say how commitment behaves. R66 says the world is rich enough to show it. Dropping it does not change the rule; it removes our means of establishing the rule.
  - The rival for R65 is artificial: it needs a pattern to carry a mark of how it was prepared, which is to say a hidden part of the present. So R65 can be read as "there is no such hidden part". That is Allen's wording: everything the past can still influence is carried by the present.

**382. What remains derived.** *(Accounting)*
- From R20/R64, R61, R26, R65, R66 and the pair structure: no signalling (R62); locality of chance (R24 in its true reading); history-independence for mixtures; relationships among the rest intact (R21); stages (R63); the update rule; chance depending on the pattern only as odds do (R68); record-dependent chance excluded (X16).
- Statuses are not changed (Allen, exchange 65).

**383. Where the two halves of this exchange meet.** *(Deduction)*
- Result 375 used only that reversible change keeps overlaps, and result 376 only the update rule. Both come from the core.
- So the core already implies: commitment cannot be undone by reversible means, and its occurrence cannot be reliably erased. **Part of Allen's picture of history (R87, and R88 in its middle reading) is a consequence of the five, not an addition.**
  *Half withdrawn in exchange 66 (result 388): "cannot be undone by reversible means" stands. "Cannot be reliably erased" does not, and R88 in its middle reading is not a consequence.*
- What is still added: that commitments occur at all, when, and with what chance in time.

**384. Attempts to break.** *(Deduction)*
- **Is result 375 circular?** It assumes the three presents are perfectly distinguishable, which holds if the responder's states for "ready", "saw 0", "saw 1" are. A responder that responds only faintly gives presents that overlap, and then reversible change can bring them partly together. So the strength of the conclusion is the completeness of the response. A faint response is a faint commitment, or none (R17). Consistent, and it ties irreversibility to how fully the responder responded.
- **Could the whole be reversed from outside?** By something acting on pair and all responders at once. Result 375 covers any reversible change on the whole. What it does not cover is the possibility that no commitment occurred and everything, responders included, was pattern. Then all is reversible and nothing happened. Whether that is ever the true description is the commitment problem.
- *(The next item is withdrawn in exchange 66. Allen: "Don't replace it with 'settledness by chance' yet." And the claim it rests on is false, result 385.)*
- **Is "cannot be reliably removed" just conservation of chance?** Yes, in effect: a commitment introduces an outcome settled by chance, and reversible change neither creates nor destroys such settledness. That is a plain way to say what accumulates.
- **Does result 378 undo result 361's economy?** No. The several one-way features still reduce to one. The one is now "only what has happened can serve as a condition".

---

## Removing distinctions; the core rechecked; the commitment specification (exchange 66)

**385. A fixed procedure removes every present distinction between the three histories.** *(Calculation; GPT's counterexample to results 376, 377, 383)*
- *Source.* Allen relayed that GPT has such a construction, in an attached note. The note did not reach this session. What follows is a construction rebuilt from Allen's description. It may differ from GPT's in detail.
- Histories: no earlier commitment (pair linked, responder ready); committed 00 (responder "saw 0"); committed 11 (responder "saw 1").
- Procedure, the same whichever history: ask one member a crosswise question, ask the other member a **different** crosswise question (crosswise to the first as well), and ask the responder a three-way question crosswise to its three states.
- Odds of each of the twelve triples of answers: 0.0833 in every history. Greatest difference between histories: 4 × 10⁻¹⁷. After each triple the patterns are the ones the answers name, the same in every history. The askers' records are the answers, with the same odds.
- **So the whole present afterwards, as a list of possible presents with their odds, is identical for all three histories. No outcomes were selected.**
- Why my earlier procedure failed to do this: asking both members the *same* crosswise question leaves their agreement (1.00 against 0.50) as a mark of the occurrence. Two different crosswise questions leave none.

**386. Three things kept distinct.** *(Deduction; Allen's distinctions)*

| | possible under the rules? |
|---|---|
| **Making something never have happened** | No. Not a statement about the present at all (R87). |
| **Removing every present physical distinction between histories** | **Yes**, by a fixed procedure of further commitments (result 385). Not by any reversible change (result 375). |
| **Restoring a particular predetermined physical state**, records included | **No.** A procedure whose answers are all certain changes nothing (R64) and so removes nothing. A procedure with an open answer leaves a present that depends on chance. A part can be restored (the pair, result 376); the whole cannot. |

- I had run the second and third together. Results 376, 377 and 383 claimed the second could not be done reliably; what I had shown was the third.

**387. What removal costs.** *(Deduction)*
- The procedure is a set of further commitments, and it is applied in every history compared. After it, something has become actual in the history where nothing had.
- So the distinction between "something became actual" and "nothing did" is removed by making something actual in both. Allen's "a perfect physical reversal … would itself be a further event" holds in that form.
- Whether that counts as the first commitment's consequences continuing is a question about descent, not about the present.

**388. What stands and what does not, for R88 and "history accumulates".** *(Accounting)*
- **Stands:** no reversible change removes the distinction (result 375); removal requires further commitments; no procedure returns everything to a predetermined state; in single cases and statistically, the present can cease to distinguish the histories.
- **Does not stand:** that the occurrence leaves something which cannot be reliably removed; that this follows from the core; "settledness by chance" as what accumulates.
- **Open, at Allen's direction:** whether "history accumulates" requires permanent physical distinguishability. The rules do not require it. If it is required, a rule must be added. If not, "history accumulates" is a statement about what has happened that is not fully readable from the present.

**389. The core rechecked against the complete wording of the rules.** *(Correction)*
- R61 as written says more than I tested: "the odds of the pair of outcomes are **fixed by the total contribution to that joint alternative** (R13, R16), and are the same whether one reckons A's commitment first or B's."
- My rival for R26 ("A's answer equals the question B chooses") does not keep that: its joint odds are not fixed by contributions. **That rival fails.**
- With the complete wording, no signalling by choice of commitment follows from R61 and R14 (devices conserve total odds) **alone**: B's own odds are the sum over A's alternatives of the joint odds, and that sum does not depend on which alternatives A uses. R26 is not needed for it. Results 370 and 381 said it was. Corrected.

**390. R61 and R20 against already-certain alternatives.** *(Deduction)*
- My rival for R61 ("if B commits first, A's answer is drawn afresh") was tested against R64 only. Against R20's complete wording it fails too: R20 settles "whatever necessarily follows", and Allen defined that as "whatever must be true given the fact that occurred". Once B's answer is 0 in a linked pair, A's answer to the same question is certain. A fresh draw can contradict it.
- But "must be true given the fact" is itself reckoned from the joint odds: the joint alternative has no contribution. So **R20's second clause presupposes the first half of R61.** They are not independent as worded.
- A rival that does keep R20 and R64 and breaks R61: joint odds going as the fourth power of the contribution, rescaled. Zeros stay zeros, so whatever "necessarily follows" still does, and certain answers are unchanged. It breaks the square rule for the pair as a whole.
- So R61 is independent of R20, R26, R65 and R66. It is **not** independent of the earlier rules R13, R16 and R17 (the square rule; a pattern belongs to the whole arrangement). Its own content, beyond those, is one thing: **two separated commitments count as one commitment to the joint alternative.** Order independence then comes with it at no extra cost.

**391. The corrected dependency table.** *(Deduction)*

| statement | standing, against the complete wording |
|---|---|
| R13, R16, R17, R14 (square rule, whole arrangement, devices conserve odds) | earlier rules, used |
| **R61\***: separated commitments count as one joint commitment | **independent**. With the earlier rules it gives order independence and no signalling |
| R20, first clause: settles only what became actual | **independent**. Gives R64 |
| R20, second clause: and what necessarily follows | not independent: reckoned from R61\* |
| **R65**, history-independence for definite patterns | **independent**. Rival (a half turn only for directly prepared patterns with no partner holding a record) keeps the rest |
| **R66a**, a partner can prepare any definite pattern | **independent**, about what exists |
| **R66b**, a definite pattern is not an average of different ones | **independent**, borrowed |
| **R26**, a fact does not depend on the future | **independent** (rival: A's commitment is a fact only if B later commits too). **Not used** in deriving the pair results. Its work is in the specification below |
| R62 no signalling; R24 locality of chance; R21; R63; the update rule; R68 | **derived** |

- Result 371 said five. More exactly: **four principles about commitment (R61\*, R20's first clause, R65, R66) on top of the single-thing rules, and R26 alongside, independent and unused here.** R66 has two parts.
- One further remark on R64. A rival that scrambles after committing would, by Allen's ruling in exchange 34, be classed as the device's own action, "accounted for separately". So R64 partly defines what is called the commitment. Its physical content is that a commitment with no further action is possible.

---

## The commitment specification

What a commitment must, may and cannot do under the rules as they stand. Each line cites its ground. "Must" and "cannot" are only as firm as the rules cited, most of which are on trial.

**392. What a commitment must accomplish.** *(Accounting)*
1. **Make one alternative actual.** The alternatives are ones the surroundings are capable of responding to differently (R22a).
2. **Be occasioned by a physical interaction** (R27b). Distinguishable alternatives alone do not occasion it.
3. **Give each outcome a chance that is the odds of an alternative in the present pattern**, times a factor fixed by the interaction (R13, R16, R68).
4. **Leave the pattern as the rule derived says**: the actual alternative and what must be true given it; among whatever remains open, relative sizes and relationships as they were (R20, results 157–174). *(Audit, result 398: R20 does not give the second half. It is a conditional result.)* If the answer was certain, no change (R64).
5. **Count, with a separated commitment, as one joint commitment** (R61\*).
6. **Depend on the present pattern only** (R65), and on nothing later (R26).
7. **If the opportunity passes unused, reweight the pattern** accordingly (R69), and **follow a waiting law** with a rate that does not depend on how much of the pattern a component is (R70, result 199).
8. **Keep each total-energy part of the pattern at its energy** (R72a). For a commitment to a place this requires a responder with a relationship between its energy levels (results 221–222).
9. **Settle success and failure together or not at all** (results 224–227).
10. **Show no state of motion** in how often it occurs (R80, G19b; on trial and candidate).

**393. What a commitment may accomplish.** *(Accounting)*
- **Leave several alternatives open** (partial commitment).
- **Leave a distant partner as patterned possibility with a settled form**, nothing having happened there (Allen, exchange 34).
- **Occur with no record resulting anywhere** (R27b's cost).
- **Settle a relation between two patterns** without settling a location in a prior space (R73).
- **Be equivalent to commitments made in stages** (derived; X15).
- **Change the average energy of each outcome** while conserving each part (R72b not required).
- **Have its answer's traces overwritten later**, and have every present distinction from other histories removed by further commitments (results 363, 385).
- **Have a rate reckoned in the turning of something involved, or depending on available energy** (G19a, G13; candidates, none adopted).
- **Have an answer that was already certain**: whether that is an event is open (Allen).

**394. What a commitment cannot accomplish.** *(Accounting)*
- **Depend on whether a record is held**, how distinguishable it is, how definite or how related the pattern is (X16, R68).
- **Settle everything about the pattern** (X8), **be the forming of a record** (X6), **wait on what comes after** (X10, X13, R26), **turn on a sharp count** (X14).
- **Change a distant thing's own odds**, or make one of two separated commitments the first (R62, R61\*).
- **Select an empty place** (results 205–211).
- **Settle a place from the lowest joint pattern** with nothing to supply energy (results 213, 220).
- **Have a chance simply proportional to turning**, as first stated (R71, broken).
- **Be undone by any reversible change**, when the response was complete (result 375).
- **Be followed by a return of everything, records included, to a predetermined state** (result 386).
- **Be counted from the present**: how many have occurred is not carried (result 366). *(Overstated; corrected in result 405: the present need not carry the count.)*

**395. What the specification leaves unspecified.** *(Accounting)*
- **The occasion.** Which interactions, and when. R27b says an interaction supplies the opportunity; nothing says which do, or how fully.
- **The rate.** Left open at Allen's direction since exchange 12. Three candidates kept open (rest rate, responder's turning, interaction energy).
- **Complete against faint.** Irreversibility (result 375) needs a complete response. Fading is smooth (R17). Nothing says where, or whether, a response becomes complete.
- **The alternatives in full.** R22a gives their kind, not the list.
- **Its relation to gravity**, which by Allen's supposition answers to patterns before commitment.
- **Whether it leaves anything permanent** (result 388; open).

**396. What the specification shows.** *(Deduction)*
- **The "how" is nearly fixed and the "when" is not touched.** Items 3 to 7 of result 392 determine what a commitment does to a pattern almost completely, from four principles. Nothing in the list determines that one occurs.
- **Two requirements pull against each other.** R27b with item 3 means commitments happen in interactions whether or not any record results, so every such interaction costs some interference; observation bounds the rate from above. Irreversibility needs complete responses; everyday facts need commitments to be common. A rate low enough for the first and high enough for the second is what any mechanism must deliver. This is the same squeeze that known spontaneous-collapse proposals face (from memory).
- **A mechanism must add exactly three things:** an occasion, a rate, and a criterion of completeness. Anything else it adds is either already fixed or forbidden.
- **Attempts to break the specification.** (i) Items 4 and 6 assume ideal commitments with a device's other action set aside; a real one may do more, and then R64 is not testable on it alone. (ii) Item 8 was shown for one arrangement. (iii) Item 10 rests on R80, an addition. (iv) "Cannot be undone" rests on complete response, which is unspecified; so the firmest-looking prohibition depends on the least-specified term.

---

## Audit of the commitment specification (exchange 67)

GPT confirmed the reconstruction of result 385; its own construction has eight outcomes (relayed by Allen). Only order-from-reachability is held. Permanent physical distinguishability stays open.

Four grounds are distinguished throughout, as Allen asked:
**P** follows from Allen's premise · **T** follows from additional rules on trial · **C** holds only under the conditions of a particular calculation · **I** is a requirement we imposed.

**397. What the premise alone gives.** *(Accounting)*
- The premise, in Allen's words across R1–R3, R20, R87: possibility becomes actual through commitment; a commitment is a fact, "a consequence that can itself have consequences"; it "settles what became actual and whatever necessarily follows from it. What remains possible stays open"; it cannot be made never to have happened.
- From that alone:
  1. something becomes actual, one alternative among several that were possible;
  2. its having happened stands;
  3. it is capable of consequences;
  4. it settles that alternative and what must be true given it;
  5. what else was possible is still possible.
- **Nothing else in results 392–394 follows from the premise alone.** In particular the premise does not say: with what chance; among exactly which alternatives; in what form the rest stays open; whether anything must occasion it; that it is local; that energy is conserved through it.

**398. Does "what remains possible stays open" preserve relative sizes and relationships? Did we strengthen the wording?** *(Deduction)*
- **No, it does not; and yes, the specification did.** Result 392 item 4 cited R20 for "relative sizes and relationships as they were". R20 does not say that. Allen said so at the time: "Whether the remaining relationships stay intact is a separate question." Result 161 recorded it correctly: "R20 said the remaining possibilities stay open. It did not say in what form." I lost that in the specification.
- Three rivals, each of which leaves every remaining alternative possible (results 157–159):
  - the survivors' sizes evened out: open, sizes changed;
  - a half turn in one survivor: open, relationship changed;
  - a hidden record of which survivor: open, relationship no longer in the pair.
- What does preserve them:
  - **relative sizes**: no signalling (result 159), which follows from the joint-commitment rule R61\*. **T.**
  - **relationships**: settling in stages, now obtained from R61\*, R64, R65 and R66a (results 164–174). **T**, and **C** in one respect: shown for patterns of the forms tried, with result 168 noting it was "not shown to terminate in general" when the partner's commitment is itself partial.
  - both: **only for the bare commitment**, with whatever else a device does "accounted for separately". That such a separation can always be made was "not shown impossible" (result 162). **I**: it is how we defined the ideal commitment.
- So item 4 divides: the premise gives "settles the actual alternative and what must be true given it; the rest stays possible". The form in which the rest survives is a conditional result.

**399. An unused opportunity, an actual failure, and an interaction that never offered one.** *(Deduction, from results 190–204, 212–227)*

| | what it is | changes the pattern? | a fact? |
|---|---|---|---|
| **no opportunity offered** | an interaction that only changes patterns and can be run backward | yes, reversibly; it may link object and responder | no |
| **opportunity unused** | a commitment could have occurred in this interval and did not | only if "did not" is itself settled. Then the pattern is what is left given that answer: components readier to commit are now less likely (result 197) *(Exchange 68, result 410: the part of the pattern with no response is re-weighted already, with nothing settled. What settling adds is the loss of the other part.)* | if and only if the difference between used and unused is settled |
| **actual failure** | a responder gives the answer "none" as one of its alternatives (the three-level responder, results 221–227) | yes, as for any answer | yes, when settled; and then so is success (result 226) |

- **The second and third are one thing.** "Not yet" is an answer. Where it is settled, it is a commitment that leaves everything else open, and result 197's re-weighting is the ordinary rule for what a commitment leaves. So R69 is not a separate rule. Where "not yet" is not settled, nothing has happened, and there is nothing to condition on: the pattern, responder included, goes on reversibly, and interference between used and unused can be restored (results 224–227).
- **What distinguishes the first from the second is not in the pattern.** It is whether the interaction is of a kind that can occasion a commitment, and at what rate. That is the unspecified occasion. An interaction that never offers an opportunity is, as far as the rules go, an opportunity with rate nil.
- The waiting law (result 199) treats every passing moment as a settled "not yet". That is a strong reading: a continuous run of facts that nothing has happened. Under the weaker reading the unsorted odds are the same; only descriptions sorted by a later fact differ. The rules do not choose.
  *Corrected in exchange 68 (results 413–414): the waiting law does not need settled "not yet" at all, and frequent settling changes the law. The two readings do not give the same odds in general.*
- Allen accepted the limited form in exchange 44: failure is a fact "when the distinction between success and failure has itself been settled", the general claim left open. That remains the position.

**400. Does the record-dependent signalling result exclude every such mechanism?** *(Calculation + Deduction; a narrowing of X16 and R68)*
- **No. Only those with the unsuccessful branch we tested.** In result 191, when no fact occurred the pattern was left as it was.
- A mechanism not excluded. The interaction leaves, with chance p, a complete record of the route in a further carrier that is never recombined. A fact occurs only on top of such a record, with chance equal to the degree of record g that the partner arranged.

| g | tested mechanism: exit odds | this mechanism: exit odds | chance of a fact |
|---|---|---|---|
| 1 | 0.850, 0.150 | 0.850, 0.150 | 0.300 |
| 0.707 | 0.894, 0.106 | 0.850, 0.150 | 0.212 |
| 0 | 1.000, 0.000 | 0.850, 0.150 | 0.000 |

- The chance of a fact depends on the record exactly as before, and the partner cannot signal. The interference was already gone, by a record, whether or not a fact followed.
- **What the signalling argument actually constrains:** the whole change to the pattern, fact or no fact, must not depend on what a distant partner can steer. It does not constrain which part of that change is a fact.
- **The price.** If the further record can after all be undone before the routes recombine, a fact that has occurred blocks the recovery and a mere record does not. Exit odds then: 0.850, 0.894, 1.000 for the three values of g. Signalling again.
- So: **a chance of commitment may depend on a record, or on anything, wherever a record that can never be undone already exists.** Where interference is still recoverable, it may not.
  *Narrowed in exchange 68 (result 415): I had checked the object's exit odds only. Examined together with the further carrier, the arrangement shows the partner's choice. The exception holds only where that joint examination is impossible, not merely not made.* This is result 162 again ("Can the pair tell a hidden record that has committed from one that has not? No."), now seen to limit what X16 and R68 exclude.
- It also returns the matter to the same unspecified term as before: what makes a record one that can never be undone.

**401. Is conservation of each total-energy part derived or imposed?** *(Accounting)*
- **Imposed.** R72 entered in exchange 42 as "the reading of conservation under which Allen's question about energy was tested". Allen put it on trial in exchange 43 with two forms distinguished. No rule on trial yields form (a).
- What was derived needs less than R72:
  - no settling of a place from the lowest joint pattern: needs only conservation **on average** (Allen's correction, result 220). **T**, from R48.
  - a responder must be able to give up energy, and with a definite relationship between its levels: **C**. Shown for two connected places with a ladder and with a three-level responder.
- Could form (a) be derived? A commitment that changed how much of the pattern has each total energy would change the odds for the total energy of everything involved. If anything distant answers to that total (gravity, by R47), that would be a change made at a distance. So R61\* together with gravity answering to energy might give it. Not shown. Recorded as a possible derivation, not claimed.

**402. Does every commitment require an interaction?** *(Accounting)*
- **Adopted, not established.** Its grounds:
  - the premise, as read in R22a: the alternatives are ones the surroundings are *capable* of responding to differently. That requires something capable of responding. It does not require that an interaction is taking place, still less that one occasions the commitment;
  - the record test (result 193): of two kinds of opportunity, one supplied by the interaction survived and one supplied by distinguishable alternatives failed. By result 400 that failure is now conditional;
  - the cases examined (two places; the energy-conserving responders), all of which were built with an interaction.
- Against: R27 itself notes that an isolated carrier committing to a place "by itself" is not excluded, only bounded by long-lived interference (result 36). Conservation on average excludes it from a lowest pattern (result 213). Nothing excludes it otherwise.
- Allen's own wording (exchange 40) was "Put the interaction supplying an opportunity on trial." On trial is what it is.

**403. Are the four principles independent, including both clauses of R66?** *(Deduction)*
- **R66b is not independent.** "A definite pattern is not an average of two different ones." Every definite pattern answers some question with certainty. If an average of two patterns answers it with certainty, each of the two does. By the square rule, a pattern that answers that question with certainty is that pattern. So R66b follows from the rules for a single thing. It was listed as borrowed; it need not be.
- **R66a is independent**, and of another kind: it says that for any definite pattern a linked pair can exist from which a distant partner can prepare it. It concerns what interactions can make. Results 142–148 and 169 show such pairs can be built from a weak interaction and recombining devices, in the cases tried. **T** with **C**.
- **R64 and the premise.** R64 follows from the premise's first clause (result 380). The rival that breaks it (a scrambling after commitment) is excluded by how we divided commitment from a device's other action. So R64's independence is partly that of a convention. Its physical content is that the division can be made.
- **R65**: independent. Its rival needs a pattern to carry a mark of how it was prepared that no present test reveals.
- **R61\***: independent of the other commitment principles; not independent of the square rule for the whole arrangement (result 390).
- **So, precisely:** on top of the premise and the rules for a single thing, three independent additions carry the pair results: **R61\*** (separated commitments count as one joint commitment), **R65** (the present has no hidden part), **R66a** (the needed linked pairs can exist). And one convention with physical content: the bare commitment can be separated from a device's other action.

**404. Every must, classified.** *(Accounting; numbering of result 392)*

| must | ground |
|---|---|
| 1. makes one alternative actual | **P** |
| 1. the alternatives are ones the surroundings could respond to differently (R22a) | **T**: Claude's reading of "a consequence that can itself have consequences", on trial |
| 2. occasioned by an interaction | **T**, adopted from cases (result 402) |
| 3. chances are odds in the present pattern | **T**: the square rule (itself part fit, R12, R16) |
| 3. and depend on the pattern in no other way | **T** + **C**: only where the commitment itself removes recoverable interference (result 400) |
| 4. settles the actual alternative and what must be true given it; the rest stays possible | **P** |
| 4. the rest keeps its relative sizes | **T** (R61\*) |
| 4. the rest keeps its relationships | **T** (R61\*, R64, R65, R66a) + **I** (bare commitment separated) |
| 4. a certain answer changes nothing | **P** for the pattern, given the same separation |
| 5. counts with a separated commitment as one joint commitment | **T** |
| 6. depends on the present only | **T** (R65) |
| 6. on nothing later | **I**: Allen's working requirement (R26) |
| 7. re-weights when an opportunity passes unused | not separate: item 4 applied to "not yet", when that is settled (result 399) |
| 7. follows a waiting law | **I**: divisibility (R70) is a requirement Allen set, on trial |
| 8. conserves each total-energy part | **I** (R72a) |
| 8. responder needs a relationship between its levels | **C** |
| 9. success and failure settled together or not at all | **C**, accepted by Allen in limited form |
| 10. shows no state of motion | **I**: R80 is an addition; G19b a candidate |

**405. Every cannot, classified.** *(Accounting; order of result 394)*

| cannot | ground |
|---|---|
| depend on whether a record is held, or on how definite or related the pattern is | **T** + **C**: only where the commitment itself removes recoverable interference (result 400) |
| settle everything about the pattern | **P** (Allen's wording) with observation: erasure |
| be the forming of a record | observation (erasure restores interference), with the meaning of commitment (R18) |
| wait on what comes after | **I** (R26) |
| turn on a sharp count | consistency: the count contradicts itself for three alternatives (X14). Holds for that form only |
| change a distant thing's own odds; be "first" | **T** (R61\*) |
| select an empty place | **T**: no contribution, no odds (R7, R13) |
| settle a place from the lowest joint pattern unaided | **T**: conservation on average (R48) |
| have a chance simply proportional to turning | **C**: two connected places, with the three conditions of result 206 |
| be undone by reversible change, if the response was complete | follows from the rules for a single thing; but "complete" makes it close to a definition (result 384) |
| be followed by a return of everything to a predetermined state | **T** (R64 and that reversible change keeps distinctions) |
| be counted from the present | **overstated.** Shown only that asking the same question twice leaves the same pattern (result 366). Two histories with different numbers of commitments *can* give different presents. Corrected to: the present need not carry the count |

**406. The smallest defensible specification.** *(Summary)*

*Universal: from the premise alone*
- U1. One alternative, among several possible, becomes actual.
- U2. That it happened stands.
- U3. It can have consequences.
- U4. It settles that alternative and whatever must be true given it.
- U5. Whatever else was possible remains possible. (In what form: not said.) *(Reworded at Allen's direction, result 419: what remains possible given the commitment stays open; what is preserved about it is not stipulated.)*

*Conditional: each holds if the stated rule on trial holds*
- **If the square rule and adding hold for the whole arrangement:** an alternative with no contribution is never the one that becomes actual; chances are odds.
- **If separated commitments count as one joint commitment (R61\*):** no distant thing's own odds change; no commitment is "first"; the alternatives left open keep their relative sizes.
- **If also the present has no hidden part (R65), the needed linked pairs can exist (R66a), and a bare commitment can be separated from a device's other action:** the alternatives left open keep their relationships; a certain answer changes nothing; commitments in stages equal one.
- **If the commitment is itself what removes recoverable interference:** its chance depends on the pattern only as odds do, and not on any record held.
- **If a fact does not depend on the future (R26):** no rule in the future tense.
- **If dividing an opportunity changes nothing (R70) and "not yet" is settled moment by moment:** a waiting law with a rate that ignores how large a component is.
- **If energy is conserved on average (R48):** no settling of a place from a lowest joint pattern unaided. **If in each part (R72a):** each total-energy part is kept.
- **If no experiment distinguishes states of motion (R80):** how often it occurs shows none.
- **If a response is complete:** no reversible change brings the histories together.

*Shown only in particular arrangements*
- a responder needs a definite relationship between its energy levels to settle a place exactly;
- success and failure are settled together or not at all;
- chance simply proportional to turning fails for two connected places.

*Not established at all*
- that a commitment requires an interaction;
- that anything permanent is left;
- when, how often, and what makes a response complete.

**407. What the audit changes.** *(Deduction)*
- Result 396 said "the how is nearly fixed". More carefully: **the how is fixed given three additions and one convention; the premise by itself fixes very little of it.** Five lines are universal. Everything sharp is conditional.
- The specification had strengthened Allen's premise in three places: the form in which the rest stays open; that an interaction is required; that a record cannot matter. All three are now marked conditional.
- The central unspecified term appears three times over: "a record that can never be undone" (result 400), "a complete response" (result 384), and "settled" (result 399). They look like one question.

**408. The original question, kept in view.** *(Assessment)*
- The question: granted possibility and commitment, how much of the observed structure can be accounted for without independently specifying it?
- For commitment itself: the premise supplies five statements. To reach the rule physics uses for what a measurement leaves, three further principles were specified independently (R61\*, R65, R66a), on top of the rules for a single thing, which were themselves part fit. What came out that was not put in: the form of what is left (sizes and relationships), settling in stages, no signalling, and the limit on what a chance may depend on.
- That is a real gain in economy: four or five things from three. It is not an account from the premise alone.
- Nothing about when commitments occur has been accounted for or specified.

**409. Attempts to break the audit.** *(Deduction)*
- **Is "P" too generous?** U4's "what must be true given it" is reckoned with the joint odds for linked things (result 390). For a single thing it needs nothing more. For pairs it leans on R61\*. Marked.
- **Is the mechanism of result 400 legitimate in CO's terms?** It uses a record without a fact. CO distinguishes those (losing interference is not becoming actual: results 182–189). So yes.
- **Does result 400 undo X16?** It narrows it. X16 as tested stays retired.
- **Is R66b really derived?** It uses that each definite pattern answers some question with certainty, which is R12/R15 territory (a device exists for it). If such a device need not exist, R66b stands as an assumption.
- **Have I now under-claimed?** Possibly for R64, which Allen's premise does give for the pattern. Kept as stated.

---

## The unused opportunity; waiting; settled, complete, irreversible (exchange 68)

Allen accepts the smaller specification provisionally, with qualifications recorded below. No mechanism is proposed. Order-from-reachability held.

**410. Two equally likely alternatives, one readier to produce a response. Nothing commits.** *(Calculation)*
- Alternatives 0 and 1, even odds. The interaction moves a responder from "ready" toward "responded" with odds 0.2 under alternative 0 and 0.6 under alternative 1. It can be run backward.
- The whole pattern, responder not looked at: alternatives 0.5, 0.5. Unchanged.
- **The part of the pattern in which no response has occurred:** 0.600 of the whole. Within it the alternatives stand as 0.667 to 0.333.
- **So yes: that part is already re-weighted, and nothing has become actual.** The re-weighting is not something a commitment does. It is what the no-response part looks like once the interaction has gone on. It is a relationship between the alternatives and the responder's condition.

**411. Can the entire interaction still be reversed?** *(Calculation)*
- **Yes.** Run backward, the whole returns to even alternatives with the responder ready: odds 1.000000.
- If instead "no response yet" had become a fact, the pattern would be the no-response part alone. Running the interaction backward then gives even alternatives with a ready responder with odds only 0.600, and finds the responder "responded" with odds 0.333, though it had not responded.
- So the re-weighting within a part and the reversibility of the whole are compatible. The part is re-weighted; the whole is untouched.

**412. What distinguishes the possibility that nothing has happened yet from the fact that nothing has happened yet.** *(Deduction)*
- **Whether the other part still counts.** As a possibility, "no response yet" is one part of a pattern whose other part ("responded") is still there and can be brought back together with it. As a fact, the other part is gone.
- The physical test is the one of result 411: anything that brings the two parts together again. The odds differ (1.000 against 0.600).
- This is the same distinction as between going by one of two routes as a possibility and as a fact. Nothing about it is special to "not yet".
- Without such a test, the two cannot be told apart by what the no-response part does afterwards by itself: it is the same pattern in both cases.
- Correction to result 399's table: the re-weighting does not wait on anything being settled. What settling adds is the loss of the other part.

**413. Does a waiting law need repeated commitments to "not yet"?** *(Calculation)*
- One alternative and its responder. Survival = odds that no response has occurred by a time T.

| responder | survival, reversible throughout | with "not yet" settled 2, 8, 32, 128, 512 times |
|---|---|---|
| one "responded" state | 0.346 (and it swings back) | 0.042, 0.542, 0.860, 0.963, 0.991 |
| very many "responded" states | 0.1356 | 0.139, 0.161, 0.393, 0.781, 0.940 |

  A waiting law of rate 1 gives 0.1353.
- **No.** With a responder that has very many ways of having responded, the waiting law appears **entirely within patterned possibility**, with nothing settled at any time: 0.1356 against 0.1353. What has gone into the responded part does not come back, and that is all the law needs.
- **And repeated settling is not harmless.** Settling "not yet" often enough slows the response, and in the limit stops it (0.94 and 0.99 at 512 times). This is closing off again (results 268–270). With a wider responder it takes more frequent settling to show, but it always shows, because every response that can be run backward begins gradually (R10).
- So result 399's remark that the waiting law "treats every passing moment as a settled not yet" is wrong. A continuous run of settled "not yet" would prevent the response it is waiting for.

**414. Divisibility, memory and constant conditions, separated.** *(Deduction)*
- **Divisibility** (R70: one opportunity of length t and two of length t/2 give the same predictions). For any change that can be run backward this holds by itself: the change over T is the change over T/2 done twice. It says nothing about the form of the law. The first responder above is divisible and has no waiting law.
- **No memory:** at the start of each part of the interval, the only thing carried over is the part that has not responded. What has responded does not return. This is what makes survival over T equal to survival over T/2 squared. *(Wrong as stated. No return is necessary, not sufficient. Corrected in exchange 69, result 423, on GPT's point.)* True of the many-state responder (0.1356 against 0.1391), false of the one-state responder (0.346 against 0.042).
- **Constant conditions:** the interaction is the same at all times (R58).
- **The waiting law = no memory + constant conditions.** Result 199 obtained it from "divisibility" by assuming, without saying so, that each sub-interval begins afresh. That was the no-memory assumption.
- No memory can come about in two ways: within possibility, when the responder is large enough that nothing comes back; or by the responded part becoming a fact. The rules do not say which, and the unsorted odds do not tell.
- The requirement in the specification is corrected accordingly (result 420).

**415. The record-dependent mechanism, examined as a complete arrangement.** *(Calculation; narrows result 400)*
- Result 400 showed the object's exit odds unchanged. Allen: "Have you established no signalling for every possible examination of the complete resulting arrangement?" **No.**
- Object and the further carrier examined together, with a joint question that asks whether they are in the linked pattern:

| degree of record the partner arranged | object's own route odds | joint question: odds of "yes" |
|---|---|---|
| 1 | 0.500, 0.500 | 0.150 |
| 0.707 | 0.500, 0.500 | 0.194 |
| 0 | 0.500, 0.500 | 0.300 |

- The object alone shows nothing. Object and carrier together show the partner's choice. **The mechanism signals,** because a fact and a mere record differ for a joint examination, and the share of facts is what the partner controls.
- **"Never recombined" against "cannot be recombined".** If the further carrier simply is never examined with the object, the signal is there to be found and the mechanism breaks no signalling as a principle (R62 speaks of "anything observed of B alone, or of B with other things"). Only if the joint examination is **impossible** does the mechanism stand.
- And if it is impossible, then by every possible examination a fact on top of that record is indistinguishable from the record without a fact. The mechanism escapes only where it makes no difference that anything could find.
- So X16 is nearly restored: **a chance of commitment that depends on a steerable record signals, for some possible examination, unless the commitment makes no difference to any possible examination.**

**416. Settled, complete response, irreversible response: the three kept apart.** *(Definitions, following Allen)*
- **Settled:** one alternative has become actual. A term of the premise.
- **Complete response:** the responder's conditions for the different alternatives are fully distinguishable. A feature of the pattern. It can be present with nothing settled.
- **Irreversible response:** no possible change brings responder and object back together so that the alternatives can again contribute jointly. A statement about what changes are possible.
- Commitment is not defined by any of these (Allen: "Do not define commitment through irreversibility."). R18, which did so as a working meaning, is marked accordingly.

**417. Does any of the three imply another, under existing rules?** *(Deduction)*

| | implies settled? | implies complete response? | implies irreversible response? |
|---|---|---|---|
| **settled** | | **no.** A commitment may leave no record anywhere (result 194), and may be partial | **in one limited form, yes**: see below |
| **complete response** | **no.** A complete record can be undone and interference returns (results 12, 190) | | **no.** Same cases |
| **irreversible response** | **not by the rules.** But no possible examination then tells it from settled (results 162, 415) | **no.** A faint record that cannot be undone is irreversible and incomplete | |

- **Settled and irreversible.** If one alternative has become actual, the pattern is what is left given it (on the conditional rule for what a commitment leaves). Two different answers leave fully distinguishable patterns, with or without any responder. No single change that can be run backward takes both to one pattern (result 375's argument). So: **settled implies that no one reversible change undoes it whichever answer occurred.** This is a consequence, not a definition, and it needs the conditional rule.
- It is limited in three ways: a change chosen *according to the answer* can restore the earlier pattern of the thing; further commitments can remove every present distinction (result 385); and it says nothing of a commitment whose answer was already certain.
- **Irreversible and settled.** The rules do not say an irreversible response is a fact. They do say that nothing could show it is not. So the rules leave a gap exactly here: being settled has, under them, no sign that an irreversible complete response lacks.
- **None of the three implies either of the others outright.** One limited implication (settled to irreversible, in the sense stated) and one indistinguishability (irreversible and complete against settled).

**418. What being settled adds, if the rules cannot see it.** *(Deduction)*
- In a single case: that there is one answer, and which. The rules speak of odds and cannot express this.
- For later odds: nothing beyond what an irreversible complete response gives.
- So under existing rules "settled" is not definable by, and not detectable apart from, irreversibility with completeness. *(Too strong as a statement about signs. Corrected in exchange 69, result 422: wherever the response could otherwise be undone, being settled has a potential physical sign, the failure of recovery.)* Allen's direction not to define commitment so is consistent with the rules. It means commitment stays a primitive whose occurrence the present rules neither require nor exclude in any particular case.
- This is the plainest form of the gap the review named: the rules fix what a commitment does to a pattern if it occurs, and do not contain anything that makes one occur.

**419. The fifth statement of the premise, as qualified.** *(Recorded; Allen)*
- Allen: "What remains possible given the commitment stays open. I have not yet stipulated precisely what must be preserved about those possibilities."
- U5 is reworded: **what remains possible given the commitment stays open; what is preserved about it is not stipulated.**
- "Given the commitment" matters. What was possible before and is excluded by the fact does not remain. What is possible given the fact does. The statement is about the second.
- Results 398 and 410 fit this: sizes and relationships among what remains are additions; and a part of a pattern can be re-weighted with nothing settled.

**420. The specification, as amended.** *(Summary; amends result 406)*
- U5 reworded as in result 419.
- Conditional line replaced. Was: "If dividing an opportunity changes nothing (R70) and 'not yet' is settled moment by moment: a waiting law." Now: **"If what has responded does not come back and conditions stay the same: a waiting law. This can hold within patterned possibility, with nothing settled."**
- Conditional line replaced. Was: "If the commitment is itself what removes recoverable interference: its chance depends on the pattern only as odds do." Now: **"If the commitment makes a difference to any possible examination: its chance depends on the pattern only as odds do, and not on a steerable record."**
- Conditional line replaced. Was: "If a response is complete: no reversible change brings the histories together." Now: **"If something is settled, and what it leaves is as the conditional rule says: no one reversible change undoes it whichever answer occurred."** Completeness of a response is not needed for this.
- Added under "not established": **that an irreversible complete response is a commitment; that a commitment must be irreversible in any stronger sense than the one above.**

**421. Attempts to break.** *(Deduction)*
- **Is the re-weighting of result 410 "real" if the whole is unchanged?** It is as real as a route: it can be exhibited by asking the responder whether it has responded and sorting. Unsorted, nothing shows.
- **Does the many-state responder truly run backward?** In principle yes; in the computation the change is exactly reversible. In practice the responded part never returns unaided. "Does not come back" is therefore "does not unaided", which is weaker than "cannot".
- **Is result 413's freezing an artefact of a finite responder?** The width sets how frequent the settling must be. The gradual beginning is general for change that can be run backward (R10). A law that is proportional to time from the very start would escape, and would not be such a change.
- **Does result 415 assume the joint question can be asked?** Yes, and that is the point at issue between "never" and "cannot".
- **Result 417's one implication** rests on the conditional rule for what a commitment leaves, which rests on three additions. If that rule fails, so does the implication.

---

## What a fact can do that a possibility cannot (exchange 69)

Allen: "I am not yet requiring that commitment have a detectable signature in every individual case." Recorded. No mechanism is introduced.

**422. Does being settled have a sign of its own? GPT's figure verified; my conclusion corrected.** *(Calculation + Deduction)*
- The responder example of result 410. Run the interaction backward and ask whether the original pattern is recovered:

| | recovery |
|---|---|
| nothing committed | 1.0000 |
| committed, answer "no response" (odds 0.60) | 0.6000 |
| committed, answer "responded" (odds 0.40) | 0.4000 |
| committed, answer unknown | **0.5200** |

- **GPT is right: 100% against 52%.** So being settled does have a potential physical sign, with no need to know the answer.
- Result 418 said the rules give "settled" no sign. That was too strong. Three things must be kept apart, as Allen asks:
  1. **Having a potential physical signature.** Yes: the failure of recovery, wherever the response could otherwise be undone.
  2. **Knowing when it should occur.** No. Nothing in the rules says in which interactions, or when, the recovery will fail.
  3. **Telling it from an unexamined relationship.** Not without examining everything. *Check:* no commitment, but a third thing holds a complete record of whether the responder responded, and is left out of the reversal: recovery 0.5200, the same. With the third thing included and its record undone first: 1.0000.
- So the sign of a commitment is: **recovery fails even when everything that could hold a relationship has been included.** Where that cannot be done, a commitment and an unexamined relationship look alike. Result 417's statement about an irreversible complete response stands as that special case.

**423. No return is not memorylessness.** *(Calculation; correction of result 414, on GPT's point)*
- Alternatives 0 and 1, response odds 0.2 and 0.6 per interval, nothing ever returning:

| intervals | survival | a memoryless law | within the surviving part |
|---|---|---|---|
| 1 | 0.600 | 0.600 | 0.667 : 0.333 |
| 2 | 0.400 | 0.360 | 0.800 : 0.200 |
| 3 | 0.288 | 0.216 | 0.889 : 0.111 |

- **GPT is right.** With no return at all, the whole is not memoryless.
- The accounting, corrected. Each alternative by itself is memoryless (0.8, 0.64, 0.512; and 0.4, 0.16, 0.064). The whole is a sum of two such laws, which is not one. **The memory is the re-weighting**: having survived, the pattern is no longer what it was, and its readiness to respond has changed.
- What actually supplies memorylessness of the whole:
  1. what has responded does not return;
  2. conditions stay the same;
  3. the responder meets each moment afresh (it is not altered by not having responded);
  4. **not having responded tells nothing about the pattern**: all its components are equally ready. *Check:* equal readiness 0.4 and 0.4 gives 0.60, 0.36, 0.216, and the surviving part stays 0.5 : 0.5.
- The fourth is the one I missed. It has the same form as "a certain answer changes nothing" (R64): where "not yet" does not distinguish the alternatives, asking it changes nothing.
- So a waiting law holds for each component with its own rate. A single law for the whole pattern holds only for a pattern whose components do not differ in readiness.

**424. How far does the influence of an uncommitted possibility go?** *(Deduction from existing rules)*
- By the rules, each part of a pattern goes on through every later interaction as it would by itself (whole routes add, R19; devices see only the total, R15). So, within its own part:
  - **Relationships.** A possibility becomes related to whatever it interacts with (results 142–148). There is no limit in the rules to how many things.
  - **Subsequent interactions.** Each thing it has affected affects others in turn, in the same way.
  - **Records.** It produces complete records, and records of records. A chain of responders each copying the last: every member holds a complete record of whether the first responded, and the whole still runs backward to the start (recovery 1.0000, as for one responder; the copying is exact, so this follows from result 422 and was not separately simulated).
  - **Occasioning commitments.** By R27b and R68 an interaction supplies an opportunity with chance equal to the odds of the alternative. A possibility has odds. So it can occasion a commitment. It need not first be a fact. (It could not be otherwise if reality begins with possibility.)
  - **Gravity.** By Allen's supposition (R46), patterns answer to patterned possibility before commitment.
- **Within the part where something is so, everything stands exactly as it would had it been a fact.** The rules contain no limit to this cascade.

**425. Is there anything a fact can accomplish that a possibility cannot?** *(Deduction)*
- Going through each heading Allen named:

| | a possibility, within its part | a fact | difference |
|---|---|---|---|
| relationships | forms them | forms them | none within the part |
| later interactions | takes part | takes part | none within the part |
| records | produces them | produces them | none within the part |
| occasioning commitments | can, with chance equal to its odds | can | none, except the point of result 426 |
| gravity | answers and is answered to | the same | none known |
| the alternatives that did not happen | remain, and can contribute again | **are gone** | **this one** |

- **Under the existing rules the exclusion of the alternatives that did not happen is the only distinction.** Every other thing a fact does, a possibility does within its own part.
- This is not a small matter for the programme. It means the rules as they stand never need a fact in order to produce anything except the absence of the other parts.

**426. One sharpening of Allen's definition that does follow.** *(Deduction from R20, result 21)*
- "A consequence that can itself have consequences." By result 424 a possibility fits those words too.
- But: a commitment settles "whatever necessarily follows", whatever must be true given it. If a possibility occasions a commitment downstream whose answer goes with it, then that it was so must be true given the answer. **A possibility cannot have an actual consequence and remain a possibility.** Where it is only partly tied to the answer, it is re-weighted to that extent.
- So a difference in kind, not in power: **a fact's consequences can become facts without anything further happening to it. A possibility's cannot.** *(Wrong as stated. Withdrawn in exchange 70, result 432, on GPT's challenge.)* Actuality, once anywhere along a chain of strict relationships, reaches the whole chain (*check, by the same structure:* a commitment of any one member of the chain brings recovery to 0.5200 for all).
- Whether that makes the earlier thing actual *at the earlier time* Allen has kept open (exchange 9). Unchanged.

**427. What the exclusion of alternatives itself makes possible.** *(Deduction)*
1. **Things with patterns of their own.** Possibility only ever adds relationship: after an interaction, neither thing has a pattern by itself. A fact at one gives the other a pattern of its own (Allen: "B remains patterned possibility with a settled form"). Without exclusion, everything that has ever interacted stays in one undivided pattern. With it, there are separate things.
2. **Particularity.** *Check:* a pattern spread evenly over six places, changing by a rule that treats all places alike: odds 0.167 at every place at every time. No reversible change can make one place differ. After a commitment to one place: 0.039, 0.295, 0.321, 0.295, 0.039, 0.010. **Possibility keeps every symmetry its rules have. Only exclusion makes this and not that.**
3. **Conditions.** Odds are given something. Only what has happened can be what they are given (result 378). Without facts there is nothing for odds to be the odds *of*, and nothing for them to be reckoned *from*.
4. **A direction.** Follows from 3 (results 361, 378).
5. **History.** A set of things that happened, partly ordered, single.
6. **Possibility returning.** After a fact the pattern is the simple one the fact leaves, and questions that were closed are open again (result 365). Without exclusion the parts only multiply.
7. **A bounded present.** Without exclusion, what the present must carry grows with every interaction. With it, history-independence can hold with a present of limited extent.
8. **Definite amounts in the single case.** Energy conserved in each part of the pattern becomes energy of one actual run.
- Not on the list: anything dynamical. Exclusion supplies no force, no speed, no rate, no form of law.
- *Each of the eight challenged in exchange 70 (results 433–442). Most do not survive as stated.*

**428. A division of labour this suggests.** *(Conjecture)*
- *Allen, exchange 71: this is a restatement of his original premise and is not to be counted as a result. So recorded.*
- **From patterned possibility:** the forms. How contributions add, turning and the budget, what answers to what, conservation, the waiting law for a component.
- **From commitment, through exclusion:** that there are separate things, that one particular arrangement exists and not every one, that odds have conditions, that time has a direction, that there is a history.
- This matches Allen's revised picture of time (R89) and extends it: duration and change from possibility, direction from commitment; likewise law from possibility, particular structure from commitment.
- It is close to the usual division between laws and what actually happened. CO's claim would be that the second has one source, exclusion, and not many.

**429. The original objective, in this light.** *(Assessment)*
- The question: how much of the observed structure can be accounted for without independently specifying it?
- Result 427 offers something the earlier review did not have: a list of structural features (separateness, particularity, conditions, direction, history) that follow from one act, the exclusion of alternatives, which is itself part of the premise (U1 with U4). Nothing further was specified to get them.
- What that does not yet do: say which particular arrangement, or why with these odds, or when. And none of the eight items has been tested against anything. They are consequences drawn from the rules, at the level of kind.
- It also makes a prediction about the programme: any account of the *forms* of physical law should come from the side of possibility, and commitment should not be asked for them.

**430. The strongest objection.** *(Deduction)*
- If exclusion is the only distinction, and within each part everything stands as if it were a fact, then someone may say the facts are not needed: the appearance of particularity, separateness and history arises within each part, with nothing excluded. The existing rules cannot refute this. Every odds they give is the same with or without exclusion, except where recovery can be tested (result 422).
- What would make commitment indispensable under some future rule: anything by which the parts act **jointly** on something, so that their presence or absence matters. Gravity answering to the whole pattern at once would be such a thing; gravity answering part by part would not. The rules do not yet say which Allen's supposition means.
- Allen's premise asserts commitment. The rules are compatible with it and, so far, indifferent to it except in one kind of test.

**431. Attempts to break.** *(Deduction)*
- **Is "within its part" hiding something?** It hides that the other parts are also there. That is the whole difference, and result 425 says so.
- **Can a possibility really occasion a commitment?** On R27b and R68, yes. If instead commitments could be occasioned only by facts, there could be no first one. R27b is on trial; the point stands with it.
- **Is item 2 of result 427 only about exactly symmetric patterns?** Yes. Any unevenness already in the pattern is kept and can grow. The claim is that possibility adds no particularity of its own.
- **Is item 7 real?** A present that grows without limit is not forbidden by any rule. It is a cost, not a contradiction.
- **Does result 426 give commitment a "reaching back"?** It gives "what must be true". Not when it became so.
- **The 52% sign** needs the reversal to be performable. For anything large it is not. So the only sign the rules provide is one that cannot be looked for where commitment is supposed to be commonest.

---

## The eight challenged (exchange 70)

Allen takes the division of labour as a working supposition (R91). Whether exclusion exhausts the meaning of becoming actual is kept open. Gravity's response to the whole pattern or to its parts is kept open. No mechanism.

**432. Contributing to a fact against being required by it.** *(Calculation + Deduction; GPT's challenge; withdraws result 426)*
- Two routes recombined, exits 1 and 2. Odds of an arrival at exit 1: route R only 0.50; route L only 0.50; both in step 1.00; both opposed 0.00.
- With the pattern "both, in step", each route contributes half of what makes the arrival certain. The arrival is a fact. **Neither route becomes actual.**
- **GPT is right.** "A possibility cannot have an actual consequence and remain a possibility" is false. I confused two things:
  - **contributing to a fact:** its contribution is part of the total that gave the fact its odds;
  - **being required by a fact:** the fact would have had no odds without it.
  A commitment settles "whatever must be true given the fact" (R20). That is the second. The routes are the first.
- **Can an uncommitted pattern have an actual consequence and remain uncommitted?** Yes: in all its alternatives (this case), or in some (when the fact requires one and not others), or with its alternatives re-weighted (when the fact favours some).
- **What precisely becomes actual here?** The arrival. And what must be true given it: only that the earlier pattern was not one for which exit 1 had no odds ("both, opposed"). A relationship between the routes is what is constrained. No route is.
- The routes are then past possibilities that contributed and were never settled. Whether there is any fact of which route is the question Allen kept open in exchange 9 (retroactive actuality). Under the rules there is none.
- What stands of result 426: where a fact does require an earlier alternative, that alternative is settled with it (result 21). What falls: that this marks a general difference between facts and possibilities.

**433. Challenge 1: does commitment supply separateness?** *(Calculation)*
- "Distance from a pattern of its own": 0 when a thing has one, 0.5 when it is wholly bound up in a relationship.

| | A | B | C |
|---|---|---|---|
| start, unrelated | 0 | 0 | 0 |
| A interacts with B | 0.5 | 0.5 | 0 |
| the interaction run backward | 0 | 0 | 0 |
| instead, B hands its relationship on to C | 0.5 | **0** | 0.5 |
| any reversible change applied to A alone | 0.5 | 0.5 | 0 |
| a commitment at B | **0** | 0 | 0 |

- **No, not in general.** Possibility creates relationships and removes them. A thing can be given a pattern of its own by running an interaction backward, or by handing its relationship to something else.
- What possibility cannot do: change how far a thing is from a pattern of its own by acting on that thing alone (fifth row). To free A, something must act on A together with what it is related to.
- **What commitment supplies beyond that:** a commitment at B gives A a pattern of its own with nothing done to A and nothing bringing them together (last row). Exactly: **separation at a distance.**
- So item 1 of result 427 was too broad. Separateness is available from possibility wherever the related things can be brought together. Commitment supplies it where they cannot, or are not.

**434. Challenge 2: exactly when does possibility keep a symmetry?** *(Calculation + Deduction)*
- Six places in a ring, odds after some time, nothing committed:

| start | rule | odds |
|---|---|---|
| even | treats all places alike | 0.167 at every place |
| one place 10% larger | alike | 0.150, 0.161, 0.183, 0.161, 0.183, 0.161 |
| wholly at one place | alike | 0.443, 0, 0.111, 0, 0.443, 0.003 |
| even | favours one place | 0.533, 0.176, 0.040, 0.035, 0.040, 0.176 |

- **Possibility keeps a symmetry exactly when both the pattern and the rule of change have it.** If either lacks it, an asymmetric pattern exists and persists with no commitment.
- So an uncommitted world can be as particular as its starting pattern and its rules are. What it cannot have is particularity that neither contains.
- **What commitment supplies beyond those conditions:** one alternative from a pattern, and under rules, that do not distinguish it. New particularity. Not particularity as such.
- How much of the world's particularity is new in that sense depends on how particular the beginning was. That is not settled by anything here. Allen leaves open how absolute possibility gives rise to patterned possibility.

**435. Challenge 3: why can only facts serve as conditions?** *(Deduction)*
- **They are not the only ones.** Result 410 already reckoned a conditional pattern with nothing settled: *given* that the responder has not responded, the alternatives stand 0.667 to 0.333. That is a condition within a wholly uncommitted pattern.
- Such a condition is **relative**: it holds in one part of the pattern, alongside the other part where it does not. Every relationship supplies conditions of this kind.
- What a fact supplies is a condition that is **not relative**: the part where it holds is the only part. That is exclusion said again, not a further consequence.
- So result 378's "only what has already happened is available to serve as a condition" is wrong as stated, and item 3 of result 427 is not separate from exclusion.
- One thing does remain from the premise: odds as the chances of what becomes actual. In a world where nothing becomes actual, the sizes of the parts are there, and nothing makes them chances.

**436. Challenge 4: does exclusion supply a direction of time?** *(Deduction + Calculation)*
- **No. We supplied it.** In three places:
  1. in the word: alternatives are excluded *after* the fact and were possible *before* it;
  2. in "accumulates" (result 361);
  3. in the start.
- Exclusion reaches both ways as to what is true: a fact also fixes what must have been so (result 432). And the odds are symmetric under complete reversal (result 378). Nothing in the rule for a commitment points one way.
- A world of pure possibility has a direction of the same borrowed kind. *Check:* a thing meeting fresh responders in turn, each taking a faint record, nothing committing. Its distance from a pattern of its own: 0, 0.095, 0.234, 0.439, 0.499 after 0, 1, 3, 10, 30. Relationship spreads one way. Run backward it retraces exactly. The one-way look comes from starting unrelated.
- So item 4 is not a consequence of exclusion. It is in the premise ("becoming", "history accumulates") together with a beginning.

**437. Challenge 5: does possibility returning follow from exclusion?** *(Deduction)*
- **No. From rules already supplied.** After a commitment to one question, a crosswise question is open. That is a property of patterns: every definite pattern leaves some questions open (the one angle, R12). It holds equally for a pattern that was never committed.
- What reopens the *first* question is a further change: a reversible one, or a crosswise commitment (result 365). Again the rules for patterns.
- Exclusion's part is only that something had been closed. In a world with no commitment nothing is ever closed, so possibility never has to return.
- And "without exclusion the parts only multiply" was wrong: reversible change can bring parts back together (result 433).

**438. Challenge 6: what establishes a present of limited extent?** *(Deduction)*
- **Nothing we have.** History-independence (R65) holds in a world of pure possibility just as well: there the present is the whole pattern, relationships and all.
- A commitment removes the excluded parts. It does not shorten the list of things related within the part that remains.
- "Extent" was not defined. And a present across separated places has no meaning in our rules (separated commitments have no first, R61).
- Item 7 of result 427 is **withdrawn.**

**439. The remaining two.** *(Deduction)*
- **History (item 5).** A history is the facts. That there is one is the premise. A world of pure possibility has, within each part, records that agree with one another as if there had been a single history. It does not have a single one.
- **Definite amounts in the single case (item 8).** That there is a single case is the premise. Within a part of definite energy a pure-possibility world has a definite amount too.
- Neither is a consequence of exclusion beyond the premise itself.

**440. Each of the eight, classified.** *(Accounting)*

| item | from exclusion alone | from exclusion with existing rules | already in the premise | conjectural or withdrawn |
|---|---|---|---|---|
| 1 separate things | | separation at a distance (result 433) | | "commitment supplies separateness" in general: withdrawn |
| 2 particularity | one alternative and not the others | breaks a symmetry that pattern and rule both have | becoming actual | that the world's particularity is mostly of this kind |
| 3 conditions | a condition that is not relative (= exclusion) | | odds as chances of what becomes actual | "only facts are conditions": withdrawn |
| 4 direction | none | | becoming; history accumulates | needs a beginning |
| 5 history | | | that there are facts, one set | |
| 6 possibility returning | | | | not from exclusion: from the rules for patterns |
| 7 bounded present | | | | withdrawn |
| 8 definite single-case amounts | | with conservation in each part | that there is a single case | |

**441. A world of entirely patterned possibility, item by item.** *(Deduction)*

| item | can it be accomplished without commitment? | where it fails, and why |
|---|---|---|
| 1 separate things | **yes**, by reversible change on related things together | fails for things that cannot be brought together: change on one thing alone cannot alter how far it is from a pattern of its own |
| 2 particularity | **yes**, as much as the start and the rules contain | fails to add any: a change that treats alternatives alike, on a pattern that treats them alike, cannot distinguish them |
| 3 conditions | **yes**, relative ones | cannot make any condition hold outright: the other part is still there |
| 4 direction | **yes**, of the borrowed kind, from an unrelated start | does not fail. Nothing happens in it, which is the premise's point, not a failure of direction |
| 5 history | the appearance, within each part | not single |
| 6 possibility returning | trivially | nothing was ever closed |
| 7 bounded present | no | neither does commitment |
| 8 definite amounts | within parts of definite amount | no single case |

- Every failure is the same failure: **the other parts are still there.**

**442. What is left of result 427, and of the supposition.** *(Deduction)*
- Eight items reduce to one: **this part and not the others.** Its three faces that survived the challenge: one alternative where pattern and rule distinguish none; a pattern of its own for a thing whose partner is elsewhere; a condition that is not relative.
- That is what Allen's second sentence says: "Commitment supplies the particularity of what does happen." The supposition passes this test in his wording, and fails in my longer list.
- Allen's first sentence gained: possibility supplies more than I had allowed. Separateness, asymmetry, conditional patterns, a direction of spreading, waiting laws (result 413) all belong to it.
- So the result of the challenge is a smaller and cleaner division: **everything structural is on the side of possibility; on the side of commitment is only which.** *(Not a result: a restatement of the premise, per Allen, exchange 71. And it overlooked something: see results 445–454. Which part is actual goes on to fix the arrangement that later possibility meets.)*

**443. The original objective, again.** *(Assessment)*
- This is sobering and useful. Result 429 had counted five structural features as following from the premise through exclusion. Four of them do not: they come from possibility and its rules, or from the premise directly.
- What is accounted for without further specification is therefore narrower: given that something becomes actual, there is particularity beyond what the start and the rules contain. Nothing else on the list.
- And it sharpens where the programme's weight must lie. If structure comes from possibility, then the account of observed structure has to be an account of patterned possibility: why these rules of adding, turning, and answering. That is where the earlier work (exchanges 1–36) was, and where the borrowed pieces were.
- Commitment's task is then small and exact: why one part and not the others, and when.

**444. Attempts to break.** *(Deduction)*
- **Does result 432 undermine "what must be true given it"?** No. It shows that what must be true can be a statement about a relationship and not about any one alternative.
- **Is "separation at a distance" real, or only a change of description?** For A's own later odds, unsorted, nothing changes (no signalling). Sorted by B's answer, A has a pattern of its own. In a single case, with a fact at B, A has one outright. So it is real exactly to the extent that a fact at B is.
- **Is new particularity distinguishable from inherited particularity hidden in the start?** Not by anything in the rules. A start with a hidden unevenness would do the same. History-independence forbids a hidden part of the present, but not an uneven start.
- **Does a pure-possibility world really have conditional patterns without someone to condition?** They are relationships. No one is needed.
- **Have I now conceded too much?** The one thing not conceded: that something becomes actual. That is Allen's premise, and he has not decided that exclusion exhausts its meaning.

---

## Commitment restructuring subsequent possibility (exchange 71)

Recorded from Allen: the division of labour is a restatement of his premise, not a result. No fact of which route is required: "The pattern can occupy both routes. The arrival becomes actual." Absolute possibility has no differentiation; patterned possibility has; the form of the first patterned possibility is open and not assumed symmetrical (R92). No mechanism. Gravity's response kept open.

Three things are kept separate throughout, as Allen asks: **the laws** governing possibility; **the particular pattern present**; **the history** that contributed to it. And each claim is compared with the same arrangement with no commitment.

**445. Can a commitment change the structure of subsequent possibility beyond narrowing?** *(Deduction)*
- Taken over everything at once: **no.** By the rule for what a commitment leaves, the pattern afterwards is the part of the earlier pattern consistent with the fact. Nothing is in it that was not in that part already. Each part goes on as it would have alone.
- Taken for a later thing by itself: **yes.** What that thing can do afterwards is fixed by what the fact was. Light meets this crater and not another. Its possibilities are a different set from the one it would have met otherwise, not a subset of some list it had before.
- Both statements are true and they do not conflict. The second is the first seen from the later thing's side.

**446. Narrowing earlier alternatives can open later ones.** *(Calculation)*
- Two routes in step, recombined. Odds of an arrival at exit 2:

| arrangement | odds at exit 2 |
|---|---|
| no interaction on the way | 0.00 |
| a responder takes a complete record of the route; nothing committed | 0.50 |
| the route is committed | 0.50 |

- So something with no odds acquires odds. **New alternatives do become available.**
- **But the interaction alone does it.** The second and third rows agree. As far as these odds go the commitment adds nothing to what the relationship already did. This is the caution Allen gave: not to credit commitment with what the interaction made.

**447. Can a commitment establish a new relationship?** *(Calculation)*
- A is linked to C1 and B to C2. A and B have never met. C1 and C2 are asked one joint question with four answers.

| | relatedness of A and B (0 none, 1 whole) |
|---|---|
| before | 0.00 |
| committed, given any one of the four answers | 1.00 |
| committed, answer not used | 0.00 |
| C1 and C2 interact reversibly, nothing committed, C's not looked at | 0.00 |

- **Yes, in one exact sense.** Given the answer, A and B are wholly related though they never met.
- **Compared with no commitment:** the same relationship is there, relative to each part of the C's. A and B are related *if* the C's are thus, and related otherwise *if* the C's are so. Taken over all parts, there is none.
- So the commitment does not create the relationship. The earlier links and the joint question did. The commitment makes one of the four hold outright.
- Standard physics by another route (a known effect; from memory).

**448. The pattern in results 445–447.** *(Deduction)*
- In each case there are three arrangements: no interaction; interaction with no commitment; interaction with commitment.
- **The interaction does the structuring.** It makes the later thing's possibilities depend on the earlier alternative. That is a law of possibility at work.
- **The commitment does the selecting.** It makes one of those dependent structures the one there is.
- Nothing a commitment does to later possibility was found that is not already present, relative to a part, without it.

**449. A succession of commitments from a featureless start.** *(Calculation; a test arrangement, not a claim about the universe)*
- Twelve places in a ring, all alike. One fixed rule: things pass between neighbouring places, and turn a little faster at a place for each mark already there. Each arriving thing starts spread evenly, changes for a fixed time, arrives at one place, and leaves a mark.

| arrival number | 1 | 2 | 3 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|---|---|
| unevenness of its odds, given the marks (0 even, 1 certain) | 0.000 | 0.024 | 0.051 | 0.102 | 0.174 | 0.154 | 0.112 |
| its odds with the marks not used: greatest departure from even | 0.000 | 0.004 | 0.006 | 0.005 | 0.008 | 0.008 | 0.006 |
| odds of arriving where a mark already is (0.083 if marks made no difference) | 0.083 | 0.172 | 0.183 | 0.190 | 0.180 | 0.143 | 0.120 |
| yes-or-no questions needed to give the history so far | 3.6 | 7.0 | 10.4 | 17.0 | 32.2 | 61.9 | 124.3 |

- **The first thing meets nothing particular.** Its odds are even. Its arrival is the first particular fact.
- **Later things meet an arrangement the earlier arrivals made.** Their odds are uneven, and shaped by where the marks are: a marked place is about twice as likely as it would otherwise be.
- **The laws and the start did not change.** The rule is the same few lines throughout. What grew is the history: 3.6 questions' worth after one arrival, 124 after forty.
- **Yes: a succession of commitments generates structured possibility from little initial structure.** With two qualifications from this case: the unevenness rose and then fell (0.174 at the tenth arrival, 0.112 at the fortieth), so "increasingly" is not guaranteed; and the structure is of one kind, a landscape of marks.

**450. The same arrangement with no commitment.** *(Calculation + Deduction)*
- If nothing commits, each arriving thing becomes related to the marks and the marks to it. The whole is a sum over every history of arrivals.
- Its odds for the fortieth thing, marks not looked at: even, within the scatter of the computation (second row of the table: departures of 0.004 to 0.008, which is what 400 runs give by chance). The whole keeps the evenness of the start and the rule.
- **Within each part of the whole, everything is as in result 449:** a particular landscape, later things shaped by it, further arrivals following from that.
- So the entire cascade Allen describes occurs within patterned possibility, part by part. What does not occur is that one landscape is the one there is.

**451. Which aspects can occur entirely within patterned possibility?** *(Accounting)*

| aspect of the cascade | within possibility alone? |
|---|---|
| an earlier alternative shaping what a later thing can do | yes: a relationship made by the interaction |
| new outcomes becoming available | yes (result 446) |
| relationships between things that never met | yes, relative to a part (result 447) |
| structure building on structure | yes, within each part (result 450) |
| further commitments being occasioned by the restructured pattern | the occasion, yes (result 424) |
| one particular structure existing, and not all of them | **no** |
| a later thing meeting a definite arrangement, with nothing relative about it | **no** |

- As before, what commitment supplies is which. What is new in this exchange is what "which" brings with it: **the which of one stage is the arrangement of the next.**

**452. The laws, the pattern present, and the history.** *(Deduction)*
- **The laws governing possibility:** how contributions add, how things turn, what answers to what. Unchanged by any commitment.
- **The particular pattern present:** what there is now, with its relationships. It is what the laws made of the start, narrowed by every fact so far.
- **The history:** the facts. Not all of it is in the present (results 363, 385).
- A later thing's possibilities are fixed by the first two together. So, for it, a fact behaves like part of the law: a crater is as fixed a feature of what light can do as the rule by which light adds. **An effective law for later things = the laws + the frozen facts.**
- This is what our own first assumption was. R4 took for granted "a source, distinct routes and a screen with spots". That arrangement is not law. It is history: things that happened and stayed.

**453. Could the particular structure of the universe be partly accumulated history?** *(Assessment; conjecture)*
- **Under our rules, yes, and nothing opposes it.** The rules allow unchanged laws to produce, through a succession of commitments, a particular arrangement that the laws and the start do not contain, and which later possibility then takes as given.
- What would be history on this view: that things are where they are; which particular things there are; every arrangement that later things meet as fixed.
- What it could extend to, as a suggestion only: some features now listed as law or as measured inputs might be frozen facts. The rules do not say which, if any.
- What it could not be: the laws themselves, if they do not change.
- No assumption is made about the start (R92). If the first patterned possibility was already particular, some observed structure is inherited, not accumulated. The rules cannot tell the two apart (result 444).

**454. Does this reduce how much structure must be independently specified?** *(Assessment)*
- **It moves structure from one column to another, and that is a real change, with limits.**
- *What is gained.* Particular arrangements need not be specified as law or as starting conditions. They can be left as what happened. For the programme, the arrangement taken for granted in R4 and after becomes something the premise can own: earlier commitments.
- *What is not gained.* A history is not derived. "It happened" accounts for a crater without explaining why that crater. The specification is not removed; it is reclassified as contingent.
- *Where a true reduction would be.* If the laws fix the **kind** of structure that a succession of commitments typically leaves, then the kind is accounted for with nothing specified, and only the instance is history. Result 449 shows a kind (marked places attract later arrivals). Whether anything like that holds for observed structure is not examined.
- *What it costs.* It needs commitments to occur and to stay. When, and what makes them stay, are unspecified (results 395, 418). And by result 450 the rules give the same account part by part with no commitment at all.

**455. The original objective.** *(Assessment)*
- Granted possibility and commitment, how much observed structure can be accounted for without specifying it?
- This exchange adds one thing to the answer, conditionally: **particular structure, of whatever amount, can be accumulated and need not be put in**, provided commitments occur. And it names where a stronger answer could come from: the typical kind of accumulated structure under given laws.
- It also corrects the smaller picture of result 442. "Only which" undersold it. Which, repeated, with each fact becoming part of what the next possibility meets, is a way for a world to acquire structure its laws do not state.

**456. Attempts to break.** *(Deduction)*
- **Is result 449's structure made by the commitments or by the rule about marks?** By both, and they can be told apart: the rule makes marks matter; the commitments make there be particular marks. With the rule and no commitment: even odds over all (result 450). With commitments and no such rule: marks that change nothing.
- **Does "leaves a mark" smuggle in a record that stays?** Yes. A mark is a responder's condition that is not afterwards undone. That facts stay is assumed, not shown (result 418).
- **Is the comparison with no commitment fair when the marks are never recombined?** The unsorted odds agree either way (no signalling). The difference is only whether one landscape is actual.
- **Does the decline after the tenth arrival undermine "increasingly structured"?** In this arrangement, yes: marks everywhere look even again. Other rules might differ. Not tried.
- **Is "effective law = laws + frozen facts" empty?** It says that what cannot be undone is, for everything later, indistinguishable from law. That has content only if some things cannot be undone.

---

## Constraint, coherence and occurrence; what N could measure (exchange 75)

Conceptual, at Allen's direction: "I want to understand the question before we start calculating answers." No new calculation was made. Everything below is drawn from results already in this file, cited. No threshold is assumed, nothing is fitted to the sodium experiment, and no mechanism is proposed. RULES is not changed: Allen's note asks that its ideas not be promoted without discussion.

**457. Three things that could be measured.** *(Definitions)*
1. **Constraint.** How narrow a pattern's possibilities are: which alternatives are available to it at all, and how unevenly the odds lie among them. A matter of degree.
2. **Coherence.** How far the available alternatives still stand in a relationship to one another within the thing's own pattern, so that they can contribute jointly. Measured by what would be seen on bringing them together. A matter of degree (fading is smooth, R17).
3. **Occurrence.** Whether something has become actual. Under the premise, not a matter of degree: it happened or it did not. *How much* a given occurrence settles can be coarse or fine (R20). That is a degree of what, not of whether.
- Constraint has two senses worth keeping apart: fewer alternatives available, and more uneven odds among those available. Both are "narrowness". Where it matters below, the first is meant.

**458. Are the three necessarily related under the existing rules? No. Each can vary with the others fixed.** *(Deduction from results cited)*

| | held fixed | varied | shown by |
|---|---|---|---|
| constraint without loss of coherence | coherence full, nothing actual | many routes, or only two | closing off alternatives leaves the turning and relationships among the survivors unchanged (R76, results 268–270). GPT's case: an electron narrowed to two routes with perfect interference |
| loss of coherence without constraint | the same routes, the same odds, nothing actual | coherence from full to none | the faint record: a marker changes what is seen on recombining and leaves each route's odds as they were (R17, result 21) |
| coherence lost with nothing actual | | | a complete record that can be undone (results 190, 410–411); internal relationships that distinguish the routes (results 182–189) |
| something actual with coherence remaining | | | a commitment that leaves several alternatives open keeps the relationships among them (results 157–174, conditional) |
| tight constraint with nothing actual | | | two coherent routes; in the limit, a certainty that has not happened (Allen keeps certainty and actuality distinct) |
| something actual with little constraint | | | a coarse commitment; and after a commitment to a place the thing spreads again (result 208) |

- **The links that do exist, and only these:**
  - when only one alternative is available there is nothing left to cohere;
  - a fact that distinguishes two alternatives removes one, and with it their coherence. Exclusion is a narrowing, but outright and not relative (results 425, 435);
  - by R22a (on trial) the alternatives a commitment can pick among are ones something is capable of responding to differently. So relationships that distinguish alternatives are **needed** for a commitment between them. Nothing makes them **sufficient**.
- So constraint and coherence are two independent continua, and occurrence is a third thing that is not a continuum. *("Independent" was established in one direction only. Corrected in exchange 76, results 469–470, on GPT's point: the row "something actual with coherence remaining" changed the constraint. What was shown is that constraint and coherence do not determine occurrence.)* Allen's section 8 separates a continuum of constraint from a definite occurrence. The rules support that, and add that "constraint" was two continua.

**459. Three kinds of relationship, by what they do.** *(Deduction)*
- **Binding relationships among the constituents.** They confine the constituents relative to one another (R67: the separation itself stays confined). They are the same whichever alternative the whole is in. Their effect on the whole: it goes as one thing, with one pattern for its centre, and the constituents' turning adds (R32).
- **Shared constraints on the whole.** Walls, slits, fields that act alike on every alternative left open. They fix which alternatives are available. They do not touch coherence among those.
- **Relationships that distinguish the alternatives.** Anything, inside or outside the thing, that stands differently according to which alternative. They take coherence out of the thing's own pattern and into a larger one (R17). They leave a record. And they are what makes those alternatives ones a commitment could settle (R22a).
- Allen's list in his note, section 5, maps onto these: "between the constituents" is the first; "constrain several alternatives equally" the second; "differ according to which alternative is considered" the third. His fifth item, relationships that "can themselves be reversed or rearranged", cuts across all three: results 433 and 410–411 show relationships of the third kind being undone.
- **The first two kinds and the third do opposite jobs and count for opposite quantities.** Constraint is made by what is shared. Coherence is removed by what differs.

**460. The five arrangements.** *(Deduction)*

| arrangement | constraint on the whole | coherence of the whole's alternatives | occurrence | which relationships are at work |
|---|---|---|---|---|
| isolated electron, many routes | slight | full | none required | none |
| electron confined to two coherent routes | strong | full | none required | shared constraints only |
| tightly bound molecule, centre free | constituents strongly; centre slightly | full for the centre | none required | binding only (results 175–181: the separation stays confined while the centre spreads) |
| molecule whose internal relationships respond differently by route | as above | reduced, to the degree the internal conditions differ | none required | binding, plus internal relationships that distinguish (results 182–189; Allen, exchange 38: internal relationships count as responders "when something physically distinguishes the alternatives") |
| spacecraft | constituents overwhelmingly; centre narrowly | none between well-separated places | very many | all three kinds, in enormous number |

- **Constraint is not one number for a thing.** The molecule is tightly constrained in its parts and hardly at all in its centre. It has to be asked about a particular set of alternatives.
- **Why the spacecraft's path is determinate,** under the existing rules, has three separate sources:
  1. *its mass.* A narrow pattern of a heavy thing stays narrow: the rate of spreading falls as the common turning rises (the budget, R30; result 182's spreading times). That is a law of possibility, and it needs the binding that makes the craft one thing;
  2. *relationships that distinguish its places.* Everything that meets it stands differently according to where it is;
  3. *facts.* That it is this craft, here, launched so. History.
- These bear on Allen's section 2. Determinacy as "an accumulated consequence of history" is the third source. The first is not history. The second could be either (result 450: the same relationships exist with nothing actual).

**461. Physical size and relational size.** *(Deduction)*
- "Relational size" has at least two meanings, by result 459, and they do different things:
  - **how much is bound together** (the first kind). This makes the whole heavier and its centre's pattern slower to spread. It does nothing to coherence;
  - **how much stands differently according to the alternative** (the third kind). This is what removes coherence. It need have nothing to do with how much is bound.
- So a thing can be relationally enormous in the first sense and slight in the third, and keep interference between alternatives for its centre. Nothing in the existing rules limits that. Equally, a single constituent with one relationship of the third kind, fully distinguishing, loses it completely.
- This is said without reference to any experiment and earns no credit from one. It is what the rules imply.

**462. What a count measured, and why the earlier ones failed.** *(Accounting)*
- The earlier counts (R25, and the retired X12–X14) counted carriers that hold the distinction: relationships of the third kind. So they measured coherence, or its loss, and were then asked to decide occurrence.
- They failed at that second step: a sharp count contradicts itself for three alternatives (X14; and the positivity argument in the paper's section 7); a chance of commitment tied to how well a record distinguishes permits signalling (X16, narrowed in results 400 and 415).
- Read as measures of coherence they are unobjectionable. The loss of coherence from many carriers is the product of their separate likenesses (result 436's 0.9 per responder). What matters is that product. How it is divided among carriers makes no difference to anything seen. *(True only of the thing's own coherence. Corrected in result 471: the number of carriers is a fourth quantity with effects of its own.)*
- So the failures were failures of one inference: **from a measure of coherence to a verdict on occurrence.** Result 458 says why that inference has no support: the two are independent.

**463. If N is a ratio, what could it meaningfully measure?** *(Deduction; candidates only, none selected)*
- Sorted by which of the three things it would be a measure of:

*A ratio for constraint.* Possibilities still open relative to possibilities the thing would have without its present relationships. Dimensionless; needs no absolute count; 1 for a free thing, small for a tightly constrained one. Must be asked of a stated set of alternatives (result 460). This is Allen's "constrained possibilities relative to available possibilities".

*A ratio for coherence.* Already available without invention: the likeness between the conditions of everything else under the two alternatives, from 1 (nothing distinguishes) to 0 (fully distinguished). It is a ratio in the plain sense of a share. It has no denominator of "shared relationships", because those do not enter.

*A ratio for what a responder can settle.* This one the existing results already contain. A responder with a ladder of energy levels can settle a place exactly in only a share of cases: two thirds with three levels (results 221–222); the paper gives (d − 1)/d for the label and 2r/(2r + 1) for leaving the thing there. That is a ratio of the responder's capacity to the demand of the question. It concerns what a commitment could accomplish, not whether one occurs. It is the nearest thing in our records to Allen's "capacity of an arrangement … relative to the demands placed upon it", though his phrase is about sustaining open alternatives and this is about settling them.

*A ratio of distinguishing relationships to shared ones.* Allen's third suggestion. By result 459 these are the two opposite classes. The rules give this ratio no role: coherence depends on the first class alone and constraint on the second. If it has a meaning, it is a new physical claim, that shared relationships change what distinguishing ones do. See result 464.

- **What would have to count,** whichever is meant: for constraint, only relationships that remove alternatives; for coherence, only relationships that differ by alternative, weighted by how far they differ.
- **What should make no difference,** on existing principles: names and labels; how a given total distinction is divided among carriers; for coherence, anything that stands the same under every alternative.

**464. Thousands of internal relationships, identical under both alternatives.** *(Deduction; Allen's particular question)*
- Should they increase, decrease or leave unchanged whatever N measures? **The existing principles answer for two of the three things and not for the third.**
- **Coherence: unchanged. Derived.** A relationship that stands the same under both alternatives distinguishes nothing. Its likeness is 1 and multiplies the total by 1. Even a commitment about such an internal matter leaves the relationship between the two alternatives as it was (the rule for what is left, results 157–174: nothing responds differently to them). This is "a certain answer changes nothing" (R64) in another setting: a question with the same answer under both alternatives cannot tell between them.
- **Constraint: unchanged for the two alternatives themselves; changed for the whole's later spreading.** Two alternatives remain two. But more bound into the whole means a larger common turning, a finer pattern and slower spreading (R30, R32). So the whole is more tightly held to a path thereafter. Derived.
- **Occurrence: not determined.** Such relationships cannot select between the two alternatives (same argument as for coherence). But the rules allow the *rate* at which something else settles them to depend on what is common to both, the mass for instance (result 209: only "the part of its turning that is common to all its patterns can count"). That is allowed, not required. So adding identical internal relationships might raise a rate of commitment, through the common turning, or might do nothing. Existing principles cannot say.
- So: if N is about coherence, they must make no difference. If N is about constraint of the whole, they increase it. If N is about the likelihood of commitment, the principles leave it open, and permit only a dependence that is the same for both alternatives.
- **A ratio with shared relationships in the denominator** would *fall* as they are added. For coherence that is wrong by the rules. For constraint it has the wrong sign. For the likelihood of commitment it would say tightly bound things are less apt to commit, which the rules permit and nothing supports.

**465. A continuum of constraint alongside a definite occurrence.** *(Deduction)*
- **They coexist under the existing rules, and always have:** R20 already says sharp commitments and smooth fading are two things. Result 458 adds that the smooth side is two continua.
- **The whole of the continuum can lie on the side of possibility.** Growing constraint and fading coherence both arise with nothing actual (results 433–436, 450). Within each part of such a pattern, things behave more and more as classical things do. So "more classical" need not mean "more actual". This is Allen's caution: "I do not want to assume that a continuum of classical behavior automatically constitutes a continuum of actuality." The rules agree with the caution.
- **Whether the degree of constraint occasions an occurrence** is exactly what the rules do not contain (results 395, 418). What they do contain is limits on any such link: not a sharp count (X14); not a trigger that follows a steerable record, wherever the commitment makes a difference (X16, result 415); whatever it is must show no state of motion (R80) and keep energy at least on average (R48).
- So the place for N, if it is to do new work, is narrow: either it is a name for one of the two continua, in which case it is well defined and explains classical behaviour but not occurrence; or it is a link from a continuum to occurrence, in which case it must pass those limits.

**466. What we would actually be measuring: the question, stated.** *(Summary)*
- Before any expression for N, three things have to be settled, and none is settled by the rules:
  1. **Of what is N a measure:** constraint, coherence, occurrence, or a link between them? Allen keeps open that it "measures something other than the likelihood of commitment". For constraint and coherence the rules already supply measures. For occurrence they supply none.
  2. **Of which alternatives?** Constraint and coherence are not properties of a thing. They belong to a thing with respect to a stated set of alternatives (result 460).
  3. **Which relationships count?** By result 459 the answer is opposite for constraint and for coherence. A single N that counts both kinds together measures neither.
- Allen's own warning in his note, section 7, is the test any answer must meet: "an independent way of determining which relationships count, how they count, and why". Results 459 and 464 give such a way for constraint and for coherence. For occurrence there is none yet.

**467. The original objective, and Allen's second formulation.** *(Assessment)*
- "How does a world that remains fundamentally open come to be so extraordinarily determinate, without ever entirely ceasing to be open?" (note, section 15.)
- On the existing rules the determinacy has three sources (result 460): a law of possibility (heavy things spread slowly), relationships that distinguish, and facts. Only the third is commitment's. The first two are available to possibility alone, and they are continua.
- So a good part of the answer to the second formulation may not involve commitment at all. That is not a loss for CO: it is the premise's first half doing work. What it leaves for commitment is what it left before: that one of the determinate-looking alternatives is the one there is.
- Nothing here reduces what must be specified. It sorts what is asked.

**468. Attempts to break.** *(Deduction)*
- **Are constraint and coherence really independent, or two readings of one pattern?** They are both features of the pattern. But different operations change them: closing off changes one, a record the other. Result 458's first two rows.
- **Is "shared" against "distinguishing" sharp?** No. A relationship can differ slightly between alternatives. It then counts for coherence to that slight degree. The classes are the ends of a scale, and the scale is the likeness.
- **Does binding really leave coherence alone?** Only while the internal conditions are the same under the alternatives. If the routes differ in anything the internals respond to, binding relationships become distinguishing ones (the fourth arrangement). So a large bound thing offers more ways for that to happen. That is a reason large things usually lose coherence, and it is not a threshold.
- **Have I assumed occurrence is not a matter of degree?** It is in the premise as Allen states it: "Something either happened or it did not." He leaves open "whether commitment itself admits degrees". Recorded as open.
- **Is result 464's "derived" too strong for occurrence between the alternatives?** It rests on R22a and on the conditional rule for what is left. Both on trial.

---

## Independence rechecked; multiplicity; how much is settled (exchange 76)

Allen keeps the original meaning of N open. Everything here is kept as questions. Conceptual, from existing results; no new calculation, mechanism, threshold or fitted number. RULES unchanged.

**469. Independent variation against insufficiency.** *(Deduction; GPT's first issue)*
- Two different claims:
  - **Insufficiency:** knowing A does not tell you B. Shown by two cases with the same A and different B.
  - **Independent variation:** each can be changed with the others held fixed, in either direction.
- Result 458 showed constraint and coherence changing with nothing actual. That establishes that **constraint and coherence, separately or together, are insufficient to determine occurrence.** It did not establish the reverse direction. **GPT is right:** my example for that direction, a commitment leaving several alternatives open, removes alternatives and so changes the constraint.

**470. Can occurrence differ with constraint and coherence both held fixed, same alternatives, same definitions?** *(Deduction)*
- Fix the definitions. For a thing and a stated set of alternatives: **constraint** is which of them are available and with what odds; **coherence** is how far they can contribute jointly when the thing alone is examined. Both taken for the single case, given whatever is actual.
- **An occurrence that selects among those alternatives: no.** If one of them becomes actual the others are excluded, and the constraint has changed by that very fact. So occurrence among a set of alternatives is not independent of constraint on that set. The dependence runs one way: **occurrence fixes constraint; constraint does not fix occurrence.**
- **Three cases where occurrence does differ with both held fixed:**
  1. *An occurrence that does not tell the alternatives apart.* Something becomes actual about the thing whose answer is the same under every alternative: an internal matter, or a fact about something unrelated. By the rule for what is left (results 157–174), the alternatives, their odds and their coherence are as they were.
  2. *An already-certain alternative.* Only one alternative is available. Constraint is complete and there is nothing to cohere. Whether it has happened is a further matter: Allen's "inevitable" against "history". The rules do not register the difference (R64: nothing in the pattern changes). His picture does.
  3. *Taken over many cases and not sorted by the answer.* A complete record with no commitment, against a commitment whose answer is not used: the same alternatives, the same odds, no coherence in the thing alone, in both. They differ in occurrence, and physically in whether the original can be recovered when the record is included (1.00 against 0.52, result 422).
- **So the accurate statement, replacing "independent":**
  - constraint and coherence are independent of each other, in both directions;
  - neither, nor both, determines occurrence;
  - occurrence determines constraint for the alternatives it selects among, and otherwise leaves both alone.
- The third case depends on whether coherence is reckoned for the thing alone or for the thing with everything related to it. That distinction is the subject of result 471.

**471. One perfect record against a billion: a fourth quantity.** *(Deduction; GPT's second issue)*
- One thing on two routes. In one arrangement a single carrier holds a perfect record of the route. In another a billion independent carriers each do. Nothing is actual in either.
- Identical in both: the routes available; their odds; the coherence of the thing alone (none); how well the routes can be told apart (perfectly).
- **Yes, it is a fourth quantity.** Call it **multiplicity**: how many separate things each hold the distinction by themselves. None of the first three registers it. Once one perfect record exists, constraint and the thing's own coherence cannot change further.
- Result 462 said of many carriers that "how it is divided among carriers makes no difference to anything seen". True for the thing's own coherence. **Not true in general.** Corrected here.

**472. What multiplicity does, with nothing actual.** *(Deduction from results cited)*
1. **What recovery takes.** *(Exchange 77, result 490: this effect belongs to the smallest whole needed for recovery, not to multiplicity. Effects 2 and 3 belong to multiplicity.)* To restore coherence, every carrier must be brought back together with the thing. Leave one out and recovery fails to the same extent as if a fact had occurred (result 422: 0.52 with one holder left out, 1.00 with it included). So the work of reversal grows with the number of carriers, though the possibility of it does not end.
2. **How available the distinction is.** Any one carrier suffices to learn the route. Many parties can each consult a different carrier, disturb nothing the others use, and agree. With one carrier, only one can.
3. **How robust it is.** Losing carriers, or asking some of them crosswise questions, leaves the distinction in the rest. To remove every present distinction between histories, every carrier must be asked crosswise (results 363, 385).
4. **The gap between "never" and "cannot".** Result 415 turned on whether a joint examination of a thing with a further carrier is impossible or merely not made. With a billion dispersed carriers the joint examination is as near to impossible as anything gets, without any rule making it so. Multiplicity is the scale along which "never recombined" approaches "cannot be recombined".
- So of the three notions Allen asked to be kept apart in exchange 68: a **complete response** is a matter of how well one carrier distinguishes; an **irreversible response** is, in degree, a matter of multiplicity and dispersal; **settled** is neither.
- All four effects are there with nothing actual. They are effects within patterned possibility.

**473. What multiplicity measured when it was tried as a trigger.** *(Accounting)*
- R25 counted carriers in order to decide when something becomes a fact. That failed (X12–X14).
- One reason for the failure is now plain: **multiplicity belongs to a pair of alternatives, not to a set.** The number of carriers telling A from B, A from C, and B from C can all differ. A single sharp number for three alternatives does not exist, which is what X14 and the paper's three-register example found.
- As a measure, with no verdict on occurrence asked of it, nothing is wrong with it. It measures **how far a distinction has been taken up by the rest of the world.**
- One consequence under a rule already on trial, noted and not proposed as a mechanism: if each interaction supplies its own opportunity (R27b), and one commitment anywhere among strictly tied carriers settles them all (result 21), then more carriers means more opportunities. That links multiplicity to the chance that something is settled without any threshold. It is what R27b already implies. Nothing is added.

**474. "More real" as "more is actual about it".** *(Deduction; GPT's third issue)*
- The suggestion: every commitment is definite, and what varies is **how much is settled about an arrangement, relative to how much could be.**
- **It is distinguishable from the other four:**

| | two routes, free | two routes, narrowed by walls | one perfect record | a billion records | one route committed |
|---|---|---|---|---|---|
| constraint | slight | strong | as before the record | as before | complete |
| coherence (thing alone) | full | full | none | none | moot |
| multiplicity | 0 | 0 | 1 | 10⁹ | any |
| an occurrence | no | no | no | no | yes |
| how much is settled about it | nothing | nothing | nothing | nothing | the route |

- In the first four columns nothing is settled, though constraint, coherence and multiplicity run across their whole ranges. So the fifth row is not any of the first three. And it is not the fourth: it is a running total of what the occurrences have left settled, not an event.
- It fits Allen's section 8 exactly: each occurrence definite, the extent a matter of degree.

**475. Can present constraint arise without previous commitments?** *(Deduction)*
- **Yes.** Walls and slits that narrow a thing to two routes, binding that makes one thing of many, mass that holds a pattern to a path: all constrain, and all are available to possibility alone (results 433, 434, 460). A particular starting pattern constrains too, and Allen leaves its form open (R92).
- So constraint is not a measure of how much has been settled.

**476. Can previous commitments accumulate without increasing present constraint?** *(Deduction)*
- **Yes, without limit.**
  - A thing asked one question and then a crosswise one, over and over: a fact each time, and at every moment exactly one question's worth is certain about it. The earlier answers no longer hold (result 365).
  - A thing committed to a place and left alone spreads again (result 208). The fact stands; the constraint relaxes.
  - In the ring of result 449 the history grew from 3.6 to 124 questions' worth while the unevenness of what came next rose and then fell.
- So history can grow without bound while what is presently settled stays within a fixed capacity. **How much has happened and how much is now settled are different quantities.**

**477. What would prevent "how much is settled relative to how much could be" from being well defined?** *(Deduction)*
1. **The denominator is not "everything".** Questions are crosswise to one another: settling one reopens another. What can be settled *together* about an arrangement is bounded, by the number of its alternatives. So "how much could be settled" has to mean the most that can be settled jointly. That is definable: a capacity.
2. **Certain against actual.** A pattern can make an answer certain without that answer having happened. Does it count as settled? If an answer must be true given the facts and the laws, R20 says the facts settle it ("whatever necessarily follows"). If it is certain only because of the starting pattern, no fact settles it. Allen keeps certainty and actuality distinct, so the numerator has to be: **what must now be true given what has actually happened.**
3. **It is then not readable from the present.** Two presents with the same pattern, one owing its definiteness to facts and one to the start, behave alike (R65). By Allen's own formulation, "The present may contain everything the past can still do, without containing everything the past was." So the quantity is well defined given the history, and not recoverable from the present pattern alone.
4. **"About an arrangement".** Which questions belong to it? The parts of a bound thing can be settled relative to one another while the whole is not (result 460). And separated commitments have no order (R61), so "so far" has no single meaning across an extended arrangement.
5. **Facts that no longer bear.** By result 476, what was settled can cease to be so. The numerator must be what is settled *now*, not what ever was.
- None of these makes it meaningless. They fix what it would have to be: **of the most that could be jointly true of an arrangement, the share that must be true now given what has happened.** With obstacle 3 standing: defined by the history, not by the present.

**478. The five quantities together.** *(Summary)*

| quantity | a feature of | a matter of degree | arises without any commitment | readable from the present |
|---|---|---|---|---|
| constraint | the present pattern, for stated alternatives | yes | yes | yes |
| coherence (thing alone) | the present pattern, for stated alternatives | yes | yes | yes |
| multiplicity | the present pattern, for a pair of alternatives | yes | yes | yes, in principle |
| an occurrence | history | no | no | not always |
| how much is settled | history, as it bears on the present | yes | no | no |

- The first three are the continuum Allen speaks of, now three-fold, and wholly on the side of possibility. The last two are on the side of commitment: one definite, one a degree.
- So there are **two** candidate continua for "more real" that do not involve degrees of actuality: how constrained, incoherent and widely recorded an arrangement is; and how much of it has been settled. They can come apart completely (result 474's table).

**479. What N might then be, kept as questions.** *(Questions; nothing selected)*
- Is N a measure of constraint? Then shared relationships count and it needs no commitment.
- Of coherence? Then only relationships that differ count, and only their total.
- Of multiplicity? Then it is how far a distinction has been taken up, it belongs to a pair of alternatives, and it bears on irreversibility in degree.
- Of how much is settled relative to how much could be? Then it is a ratio between nought and one by construction, it is owed to history, and it cannot be read from the present alone.
- Or a relation between two of these: for instance how much is settled relative to how much is merely constrained? That would measure how much of an arrangement's apparent determinacy is owed to facts. It is one way to put the question of Allen's section 2.
- Allen has not selected a meaning. None is selected here.

**480. Attempts to break.** *(Deduction)*
- **Is multiplicity just coherence reckoned for a larger whole?** For the thing with one carrier, coherence is intact; for the thing alone it is gone. With a billion carriers, coherence is intact only for the thing with all of them. So multiplicity is the size of the smallest whole in which coherence is still intact. That is a fair alternative reading, and a sharper one. *(Not equivalent. Tested in exchange 77, results 488–490: they separate in both directions.)*
- **Does result 472 need the carriers to be independent?** Yes. A billion carriers that are copies reachable through one handle behave as one.
- **Is "how much is settled" different from constraint once facts exist?** In a single case, what is settled is a constraint. The difference is in its source, and by obstacle 3 the source may not show.
- **Does case 2 of result 470 rest on something the rules cannot see?** Yes. It rests on Allen's distinction between certainty and actuality. Under the rules alone it is not a difference.
- **Could "how much could be settled" be unbounded for a thing with unboundedly many alternatives?** Then the ratio needs a stated set of alternatives, as constraint does.

---

## First investigation: capacity, and whether N can matter without breaking history-independence (exchange 77)

Kept distinct from the second investigation, at Allen's direction. Conceptual, from existing results. History-independence is not changed. No mechanism, threshold or constant; no meaning selected for N.

**481. Three quantities, kept distinct.** *(Definitions, following Allen)*
- **How much has happened:** the facts. Can only grow.
- **How much is presently settled:** what must be true now, given what has happened. Can rise and fall.
- **How much could simultaneously be settled:** the most that can be true of the arrangement together. A capacity, fixed by the arrangement's alternatives and not by its pattern.
- The second can never exceed the third. The first is not bounded by either.
- This bears on "History accumulates. Possibility returns" as Allen suggests: the first quantity is the one that accumulates; the second is the one that gives back (result 476).

**482. The tension, stated.** *(Deduction; GPT's point)*
- By result 477, how much is settled is fixed by the history and cannot be read from the present pattern. Two identical present patterns could differ in it.
- History-independence (R65): identical present patterns behave identically. "Everything the past can still influence is carried by the present."
- So if N is how much is settled, and N influences whether or when something commits, two identical presents would behave differently. **GPT is right. That contradicts R65 as it stands.**

**483. Can N be physically consequential without being a property of the present pattern, and without adding to the complete present?** *(Deduction)*
- **No.** Under R65, whatever makes a difference to later odds is a function of the complete present. A quantity that is not such a function makes no difference to later odds. There is no third way inside the rule.
- The ways the tension can be resolved, with R65 untouched, are therefore exactly these:
  1. **N is a property of the present pattern after all.** Then it is not "how much is owed to facts". It is "how much is presently definite, relative to capacity", whatever the source. Consequential; blind to whether the definiteness came from facts or from the start.
  2. **Every fact leaves a present mark.** Then how much is settled could be read from the present, and the two versions coincide. But that is the question Allen has kept open (whether "history accumulates" requires permanent physical distinguishability), answered yes. And our rules presently allow the marks to be removed (result 385). It would need a new rule.
  3. **N is owed to history and is inert.** True of the arrangement; makes no difference to anything later. It could still be what "more real" means, as a fact about the world that no later odds depend on. Allen does not require a commitment to have a detectable signature in every case; the same allowance would apply here.
- Not available: a hidden tally carried alongside the pattern. That is an addition to the complete present, and R65 read as "the present has no hidden part" (result 381) is the statement that there is none.

**484. A second limit, on the first resolution.** *(Deduction from result 198)*
- Take N as a property of the present: how definite the arrangement's own pattern is, given everything actual. May the chance of commitment depend on that?
- **Not where the commitment makes a difference.** Result 198 tested exactly this. A distant partner, by choosing its question, leaves a thing in patterns of different definiteness with the same unsorted description. A chance that follows "how definite the marker is" averaged to 1, 0, 0.70 for three choices: the partner can signal. Only a chance that is the odds of a fixed alternative survived.
- How definite a thing's own pattern is, is not the odds of any alternative. So even the present-definable N cannot set a chance of commitment, under the existing principles.
- So the tension GPT found is one of two. **By R65 a history-defined N cannot influence commitment. By the signalling result a definiteness-defined N cannot either.**

**485. What may influence commitment, then.** *(Deduction)*
- From results 198, 209, 464: a chance of commitment may depend on
  - the **odds of fixed alternatives** in the present pattern; and
  - **fixed properties of the things and of the interaction**, the same whatever the pattern: the mass, the interaction's own energy, and, it now appears, **capacities**.
- A capacity is of the second kind. It is a property of the arrangement (how many alternatives it has; how many levels a responder has), not of its pattern. No partner can steer it.
- So a ratio that may matter for commitment can be built from **capacities and odds**, and not from how much is presently settled or how definite the pattern is.
- Our records already hold one such ratio: what a responder with a ladder of levels can settle exactly is 2/3 with three levels, and rises with the number of levels (results 221–222). It is a ratio of the responder's capacity to what the question demands. It bounds what a commitment can accomplish. It does not say that one occurs.

**486. Allen's earlier thought: an arrangement exceeding a capacity and having to commit.** *(Deduction; kept as a question)*
- What is presently settled cannot exceed capacity, by definition. So if something is to "exceed a capacity", it must be something else: a **demand**.
- One candidate for what a capacity limits, from results 433 and 436: how much relationship a thing can carry. A thing with two alternatives can be bound up in relationships with other things only up to the point where it has no pattern of its own left (0.5 on the scale of result 433). Further interactions cannot take it beyond that. Its capacity is then shared out between what is definite about it alone and what it holds in relationship with others. A commitment elsewhere turns the second into the first (result 433, last row).
- Under the existing rules, reaching that limit forces nothing. A thing can sit at it indefinitely.
- So "exceeding a capacity compels a commitment" is not in the rules and not excluded by them, **provided** the capacity and the demand are both fixed properties of the arrangement and the interaction (result 485). If the demand is measured by the pattern's present definiteness or by its history, results 483 and 484 exclude it.
- This is a constraint on the idea, not a version of it. No such rule is proposed.

**487. What the first investigation leaves.** *(Summary)*
- N as "how much is settled relative to how much could be" is a well-formed description of an arrangement. As a *cause* of commitment it is excluded twice over.
- The denominator, capacity, is the part that survives as something commitment may depend on.
- So the two roles Allen's N has had, a description of how real an arrangement is and a condition for commitment, come apart under the rules: the description may use what is settled; the condition may not.
- Whether they should be one quantity is open. Nothing selected.

---

## Second investigation: multiplicity and the smallest whole needed to recover interference (exchange 77)

Kept distinct from the first. One small calculation, in `WORKSPACE/checks/smallest_whole.py`. Nothing commits anywhere in it.

**488. Three ways a distinction can be held, and three quantities.** *(Calculation)*
- A thing on two routes and five carriers whose conditions depend on the route:

| how the distinction is held | carriers that each hold a complete record alone | fewest carriers from which the route can be told | fewest carriers needed, with the thing, to recover its interference |
|---|---|---|---|
| (1) every carrier holds a complete record | 5 | 1 | **5** |
| (2) every carrier holds a faint record | 0 | none suffices; all five together tell it 0.81 of perfectly | **5** |
| (3) one complete record, held only by all five jointly | 0 | 5 | **1** |

- In every case the thing alone has lost coherence (0.59 in case 2; none in cases 1 and 3).
- So there are three quantities here, not one:
  - **multiplicity:** how many things each hold the distinction alone;
  - **the reading set:** the fewest things from which the distinction can be learned;
  - **the recovery whole:** the fewest things that must be taken together with the thing to recover its interference.

**489. Are multiplicity and the recovery whole equivalent? No.** *(Deduction from result 488)*
- **They agree in case 1.** Each of the carriers holds a complete record; all must be included to recover.
- **Case 2 separates them one way.** No carrier holds a record worth the name, so multiplicity is nil. Yet every one of them must be included to recover in full: leave one out and recovery falls to 0.9.
- **Case 3 separates them the other way, and more sharply.** No carrier, and no four carriers, hold any trace of the route. The route can be read only from all five. Yet interference is recovered with the thing and **any one** carrier.
- **Cases 1 and 3 are mirror images.** Where the distinction can be read from any one, recovery needs all. Where it can be read only from all, recovery needs one. What is easy to read is hard to undo, and the reverse.
- The only general relation: every carrier that holds a complete record alone must be in the recovery whole. So the recovery whole is at least as large as the multiplicity, and can exceed it without limit.
- So my suggestion in result 480, that multiplicity "may be better put as the size of the smallest whole in which coherence is still intact", is **wrong as an equivalence.** They are different quantities.

**490. Which effects belong to which.** *(Deduction; corrects result 472)*

| effect | belongs to |
|---|---|
| what recovery takes | the recovery whole |
| how near "never recombined" is to "cannot be recombined" | the recovery whole |
| how available the distinction is to many independently | multiplicity |
| how robust the distinction is to loss of carriers | multiplicity |
| whether the distinction can be learned at all, and from how little | the reading set |

- "A distinction distributed among many things with no individual holding a complete record" has two opposite meanings, which cases 2 and 3 show: many faint independent shares (hard to undo); or one record held only jointly (easy to undo, hard to read).

**491. Can the relevant whole grow while its constituents behave more and more classically? Yes.** *(Calculation)*
- Faint records, each carrier's two conditions 0.9 alike:

| carriers | 1 | 5 | 20 | 100 | 1000 |
|---|---|---|---|---|---|
| the thing alone: coherence between its routes | 0.900 | 0.590 | 0.122 | 0.000 | 0.000 |
| any one carrier: how well it tells the routes apart | 0.436 | 0.436 | 0.436 | 0.436 | 0.436 |
| all carriers together | 0.436 | 0.807 | 0.993 | 1.000 | 1.000 |
| recovery whole: the thing and | 1 | 5 | 20 | 100 | 1000 |

- The thing alone comes to behave as if it simply took one route or the other. No single carrier ever holds a record. And the arrangement in which the interference still lives is the thing with all thousand.
- **So the relevant whole grows without limit while every constituent, taken alone, looks less and less like anything with open alternatives.** The openness has not gone. It has moved to a whole too large to handle.
- This gives one definite meaning to Allen's "relational size", distinct from mass, number of constituents and extent: **the size of the recovery whole for a stated pair of alternatives.** A bound thing of thousands of constituents whose internals stand the same under both alternatives has a recovery whole of one: itself.

**492. What follows from our rules, and what is established physics.** *(Accounting)*
- **From our rules:** all of results 488–491. They use only that contributions add, that a relationship takes coherence out of a thing's own pattern (R17), and that reversible change can undo it. Nothing about commitment.
- **Established physics:** the loss of a thing's own coherence into a growing whole is the ordinary account of why large things show no interference. Many independent records of one distinction, readable by many, is also a studied idea. The mirror relation of cases 1 and 3 is the familiar complementarity between two ways of questioning the same linked arrangement (it is the same pair of questions as in result 385). All from memory; no literature was searched, at Allen's earlier direction.
- So this is standard physics by another route. What the route adds is the sorting into three quantities and the assignment of effects to each.

**493. What this contributes to the question of commitment itself.** *(Assessment)*
- **Directly, nothing.** Every number above is obtained with nothing actual. Allen's instruction in his note, "Do not identify decoherence with commitment", is borne out: a recovery whole of any size is still a whole in which nothing has happened.
- **Indirectly, three things:**
  1. *Where a commitment's sign can be looked for.* The one potential sign is failure of recovery with everything included (result 422). "Everything" is the recovery whole. So its size is the scale on which a commitment becomes indistinguishable, in practice, from an unexamined relationship.
  2. *What "a complete response" and "an irreversible response" are degrees of.* Completeness is how well the routes can be told from the reading set. Irreversibility, in degree, is the size of the recovery whole. Neither is being settled.
  3. *A caution for any N.* Multiplicity, reading set and recovery whole are all continua on the side of possibility. If N is one of them it describes how classical things look. By result 465 it does not then say that anything happened.
- And one observation, not a proposal: case 3 shows that a large number of things can be involved in a distinction that a single act on one of them undoes. So "many things are involved" does not by itself mean "hard to reverse". Any measure of relational size has to say which of the three it is.

**494. Attempts to break.** *(Deduction)*
- **Is "recovery whole" well defined when recovery is only partial?** In case 2 leaving out one carrier gives 0.9, two 0.81. So it needs a stated degree of recovery. For full recovery it is every carrier with any trace.
- **Does case 3 cheat by using a specially arranged joint record?** It is special. That is its use: it shows the quantities are separable in principle. Ordinary surroundings are like cases 1 and 2.
- **In case 3, is the interference "intact" with one carrier, or only recoverable?** Recoverable by a reversible act on the thing and that one carrier alone, with certainty. That is the sense of "recover" in Allen's question.
- **Does the recovery whole depend on which alternatives?** Yes. Like multiplicity, it belongs to a pair of alternatives.
- **Could the recovery whole shrink?** Yes: any reversible change that undoes part of the record shrinks it (result 433). It is not a one-way quantity.

---

## Capacity for unresolved possibility (exchange 78)

Allen supplied his own earlier wording as philosophical leads only: "if a place is over capacity with possibility it commits"; a pattern meeting a particle "achieves some limit of capacity and the pattern commits too"; "maintaining a relationship is itself an ongoing physical activity requiring possibility"; "The universe could lose its ability to maintain relationships before it actually runs out of possibility." The old rules and their mathematics are not imported, and the earlier repository was not consulted. On the history-independence tension he leans toward: "whatever continues to have physical consequences being represented in the present. That doesn't require every fact to leave a permanent distinguishable mark." R65 unchanged.

Conceptual, from existing results. No mechanism, threshold, constant or new model. It is **not** assumed that exceeding a capacity forces commitment.

**495. Two readings of capacity, kept distinct.** *(Definitions, following Allen)*
- **Capacity to be settled:** how much could simultaneously be true of an arrangement (result 481). The recent reading.
- **Capacity to sustain the unresolved:** "how much unresolved possibility an arrangement can sustain before something must become actual." Allen's original question.
- They face opposite ways. The first bounds what is closed. The second bounds what is open. Whether they are one number seen from two sides is result 503.

**496. Does sustaining an unresolved relationship require anything physically?** *(Deduction from existing results)*
- **Nothing is expended.** Under the rules a relationship between two things, once made, simply persists. Free patterns turn; total odds are kept (R14); no rule uses anything up. On this the rules do not support "an ongoing physical activity".
- **But three things are required, and each is finite:**
  1. **Something to hold the other end.** A relationship needs a partner with alternatives of its own to stand in it.
  2. **A share of each party's own capacity.** A thing bound up in a relationship has, to that extent, no pattern of its own (result 433: from 0 to 0.5 for a thing of two alternatives, and no further). What it holds in relationship it does not hold by itself.
  3. **That nothing further becomes related in a way that tells the alternatives apart.** Otherwise the relationship is no longer in the pair but in a larger whole (R17, result 491).
- **One distinction that matters for Allen's phrase.** A *relationship* in the sense of a link persists with no activity. A *binding* is an interaction that goes on: constituents keep passing possibility between them, with an energy (R67, result 212). By R27b an interaction that is present supplies opportunities for commitment for as long as it lasts. So **"maintaining a relationship is an ongoing activity" is false of links and true of bindings**, under our rules.

**497. Is there a finite capacity for sustaining unresolved possibilities or relationships?** *(Deduction)*
- **Yes, in several places in the existing results. They are all counts of independent alternatives.**

| what | its capacity | where in our results |
|---|---|---|
| a thing | how much it can hold in relationship: bounded by its own number of alternatives | result 433 (0.5 for two alternatives) |
| a carrier | how much of a distinction it can take up: one complete record for two conditions | results 471, 488 |
| a responder | what share of cases it can settle exactly: 2/3 with three levels | results 221–222 |
| a place, as where relationships meet | how many independent ways possibility can be carried on from it | results 296–297 (arrival channels; places with more ways in than out) |
| an interaction | how much relationship it can establish in a given time | result 242 (a front), result 145 |

- **One fact underlies them all:** change that can be run backward keeps every distinction (result 375). It cannot put distinguishable alternatives into fewer distinguishable conditions. So whatever is to carry a distinction onward, reversibly, must have at least as many independent conditions as there are alternatives to be kept apart.
- This is a counting fact, in the rules already. It is the nearest thing in them to a physical meaning for capacity.

**498. A capacity is shared out, not added to.** *(Deduction)*
- In result 433, when B hands its relationship with A on to C, B is left with a pattern of its own and A is as bound up as before. A's relationship moved; it did not double.
- So a thing's capacity for relationship is a fixed amount divided among its partners and itself. Being wholly bound up with one thing leaves nothing over to be bound up with another. (Established physics, from memory; here it follows from the hand-on.)
- This gives sense to "the universe could lose its ability to maintain relationships before it actually runs out of possibility". A thing wholly bound up in relationships has not run out of possibility: all its alternatives are still open. But it has nothing of its own left with which to enter a **new and independent** relationship. It can only pass on, or share out, what it already holds. Under the rules that is a coherent condition for a thing to be in.

**499. What happens when a capacity is reached?** *(Deduction)*
- **Under the existing rules, nothing is forced.** Each of Allen's alternatives is available:
  - **Redistribute.** A thing at its limit goes on interacting; its relationships are shared out or handed on, and the whole in which the pattern lives grows (results 433, 491).
  - **Cease interacting in that respect.** A carrier that already holds a complete record takes up nothing further from the same distinction.
  - **Change structure.** Where a place had more ways in than out, keeping the ways of arriving as further alternatives restored exact passage (result 297). The capacity was enlarged.
  - **Undo.** Reversible change can give back capacity (result 433, third row).
- **Nothing prevents further relationships being established** with other things. They go into larger wholes. The limit is on each party, not on the total.
- So the rules as they stand do not contain "over capacity, therefore commits".

**500. But the rules do contain what makes that intuition coherent.** *(Deduction)*
- Suppose more distinguishable possibility arrives somewhere than there are independent ways to carry it on, and suppose none of the four ways out of result 499 is open: nowhere to redistribute, no further structure, no undoing.
- Then by result 497 **no change that can be run backward is possible.** That is arithmetic, not an added rule.
- The rules contain exactly one kind of change that is not of that sort, and it does exactly what is needed: **a commitment reduces the number of alternatives.** It is the only process in our rules that fits more into less. *(Too quick. Challenged by GPT and examined in exchange 79, results 507–511: a commitment reduces the alternatives open in one case, not the number of possible outcomes across cases. It saves room only if which answer occurred is kept nowhere.)*
- So the intuition has this form under the existing rules: *where reversible continuation is impossible for want of room, the only change left is one that excludes alternatives.* Whether reversible continuation is ever impossible is what the rules do not say. In every case we have examined, a way out was available.
- This is a statement of what would have to be so. It is not a mechanism, and it does not establish that exceeding capacity forces commitment.

**501. Could the capacity of a place and the capacity involved in measurement be one limitation?** *(Deduction; conjecture)*
- **Conceivably, and the common element is visible:** both are the number of independent conditions available to carry distinctions onward without loss. A place carries on what arrives; a responder and its surroundings carry on what they are asked to distinguish.
- For them to be the same limitation, these would have to be true:
  1. **A place is nothing over and above where relationships meet,** with a definite number of independent ways in and out. (Allen's picture; candidate G20, paused.)
  2. **"Possibility arriving at a place" and "alternatives to be kept apart by a responder" are counted in the same currency:** distinguishable alternatives.
  3. **The capacity is a fixed property,** not a feature of the pattern, so that no distant choice can alter it (result 485).
  4. **The ways out of result 499 can fail.** If redistribution is always available, no limit is ever met.
  5. **It shows no state of motion** (R80). A count per region of space and time is agreed by all observers; a count per place at a moment is not (result 317). So the capacity would have to belong to a region of space-and-time, not to a place at a time.
- The fourth is the hard one. The fifth is a constraint we already paid for once.

**502. The extent of the recovery whole against the strength of its relationships.** *(Deduction)*
- Allen's case: a billion extremely faint carriers. Almost all interference is available without them, yet perfect recovery needs every one.
- Three different measures, all for a stated pair of alternatives:

| measure | one perfect carrier | a billion perfect carriers | a billion extremely faint carriers |
|---|---|---|---|
| **extent:** how many things hold any trace | 1 | a billion | a billion |
| **strength:** how much coherence the thing alone has lost | all | all | almost none |
| **occupancy:** how much of the thing's own capacity is held in relationship | full | full | almost none |

- Extent counts heads. Strength and occupancy weigh them. For independent carriers the losses multiply, so a natural strength adds carrier by carrier, and a perfect record counts as unlimited strength.
- **Occupancy is the bounded one.** Whether there is one perfect carrier or a billion, the thing is wholly bound up and no more. So of the three, only occupancy is a share of a capacity.
- "Relational size" as extent alone misleads in both directions: a billion faint carriers are large in extent and negligible in effect; one joint record is small for recovery and total in effect (result 488, third case). Result 491's candidate is qualified accordingly.

**503. How much possibility an arrangement contains, and how much is required to maintain its relationships.** *(Deduction)*
- **Yes, a meaningful distinction, in the terms already found.**
  - **Contains:** its alternatives. Its capacity. Fixed by what the arrangement is.
  - **Required for its relationships:** the share of that capacity held in relationship with other things (occupancy). This varies.
- What is left over is what the thing has as its own: a pattern of its own, which may be settled in some respects and open in others.
- So a thing's capacity is divided at any moment between **what it holds with others** and **what it holds by itself**. That is one number seen from two sides, which answers result 495: the capacity to be settled and the capacity to sustain the unresolved are the same capacity. What is unresolved and shared leaves that much less to be definite alone.
- **Conserved, expended, returned?** Allen keeps the words open. What the rules say in these terms:
  - capacity itself does not change;
  - nothing is expended;
  - occupancy rises when a relationship is made and falls when it is undone;
  - and **a commitment elsewhere frees it**: in result 433 a commitment at B gave A a pattern of its own, with nothing done to A.
- That last gives a second reading of "possibility returns", different from result 365's: **what a thing held in relationship comes back to it as its own when its partner's alternative becomes actual.** Offered as a reading. Not adopted.

**504. Allen's lean on history-independence, and capacity.** *(Deduction)*
- "Whatever continues to have physical consequences being represented in the present." That is the first way out of result 483, without requiring permanent marks. It means any N that matters is a property of the present.
- Occupancy is such a property: it is readable from the present pattern. So is capacity. So the quantities of this exchange are all on the permitted side of R65.
- The second limit still applies (result 484): a thing's occupancy, reckoned given everything actual, can be altered by a distant partner's commitment. So a chance of commitment cannot simply follow occupancy. Capacity itself, being fixed, is not open to that objection.
- So if capacity is to bear on commitment, it must do so through what is fixed (how much room there is) and through odds, and not through how full the room presently is as a distant partner could rearrange it. That is a sharp condition. It does not say what form such a rule would take, and none is proposed.

**505. What the existing rules do and do not contain.** *(Summary)*

| | in the rules? |
|---|---|
| a finite capacity for a thing, carrier, responder or place | **yes**, as a count of independent alternatives |
| that sustaining a relationship takes up capacity | **yes** |
| that sustaining a link is an ongoing activity | **no**; true of bindings |
| that anything is expended | **no** |
| that capacity is shared out among relationships | **yes** |
| that reaching capacity forces anything | **no**: redistribution, ceasing, restructuring and undoing are all available |
| that if none of those is available, reversible change is impossible | **yes**, by counting |
| that commitment is the one change that makes room | **yes** |
| that those ways out ever fail | **no** |
| one capacity for places and for measurement | **not stated**; conceivable on five conditions |

**506. Attempts to break.** *(Deduction)*
- **Is "capacity" here more than the number of alternatives under another name?** No, and that is the point: the rules give it that meaning and no other. Whether that meaning is rich enough for Allen's intuition is open.
- **Is result 500 an argument that commitment must occur?** No. It is conditional on reversible continuation being impossible, and the rules never make it so. An unlimited surrounding world always offers somewhere to redistribute.
- **Does that make the intuition empty?** It makes it depend on whether the room is finite: on a place having a definite number of ways onward and nowhere else to put what arrives. That is a claim about what space is, which we paused.
- **Is occupancy well defined for a thing whose partners are themselves bound up elsewhere?** It is defined for the thing against everything else taken together. How it divides among partners need not be unique.
- **Have the two readings of capacity really been shown to be one?** For a single thing with a fixed number of alternatives, yes (result 503). For a place, or for an arrangement whose alternatives are not fixed in number, not shown.

---

## Does commitment solve a shortage of room? Accessible capacity; the capacity of a place (exchange 79)

Allen: whether there is ever nowhere to put what arrives is "something I want to discover rather than assume." Not assumed here: that commitment resolves a shortage; that new places must be created; that reversible continuation ever becomes impossible. Old formalisation kept separate. No constants, no threshold.

### First challenge: does commitment actually solve the capacity problem?

**507. The case.** *(Setup, GPT's)*
- Three independent alternatives arrive where only two independent conditions are available to carry them on.
- No rule that can be run backward keeps all three apart in two conditions. That is counting (result 497).
- A commitment occurs and one alternative becomes actual. Where is "which of the three" then carried?

**508. Two numbers that must not be confused.** *(Deduction)*
- **Alternatives open in an individual case.** After the commitment: one (or, for a coarse commitment, those it leaves).
- **Possible resulting conditions across all cases.** Still three, one for each answer that might have occurred.
- A rule of continuation does not know which case it is in. It is one rule. If it is to be reversible it must keep apart every condition that might be handed to it. So **the commitment by itself leaves the requirement where it was**: three conditions that might arise still need three conditions' worth of room to be carried on reversibly.
- My statement in result 500 that commitment "fits more into less" ran the two numbers together. **GPT is right to challenge it.**

**509. Counted honestly.** *(Calculation)*
- Every condition of everything involved is counted: the two for continuation, and any responder, record or further thing.

| arrangement | room needed |
|---|---|
| (a) nothing commits; a further thing takes up which branch the arrival was in | 3 |
| (b) a commitment, and a responder keeps a record of the answer | 3 |
| (c) a commitment, and nothing keeps the answer | **2** |

- In (a) and (b) the requirement is **transferred**, not reduced. And they need the same room. So wherever there is room for a record of the answer, there was room to carry on reversibly with no commitment at all.
- In (c) every case ends somewhere among the two conditions. Three have gone into two.

**510. How case (c) works, and what it costs.** *(Calculation)*
- The commitment has two answers: "among alternatives 1 and 2" and "3". The first leaves two alternatives open, and they are carried into the two conditions with their relationship intact. The second is carried into one of the two conditions.
- The two answers exhaust the odds (checked: total 1.000 for every arriving pattern).
- **The same carrying-on with nothing settled first does not conserve odds:** 0.960, 1.018, 1.159, 0.522, 0.347 for five arriving patterns. So it is not available to possibility alone. It is available after the commitment because, in each individual case, only one branch is there to be carried, and on each branch alone odds are kept.
- **The cost:** which answer occurred cannot afterwards be recovered. What "3" leaves overlaps what alternatives 1 and 2 leave (likeness 0.64 and 0.76). The distinction between the answers is carried nowhere.
- So, exactly: **a commitment makes permissible a continuation that brings together alternatives which reversible change would have to keep apart. It does so by settling them apart first, and then not keeping the answer.**

**511. Can a commitment accomplish something with less total capacity than reversible continuation requires?** *(Deduction)*
- **Yes, under the rules we have, on one condition: that the answer is kept nowhere.** *(Too strong. Corrected in exchange 80, results 520–523, on GPT's counterexample: the condition is that the answer is not kept in the room that is short. It may be held elsewhere already.)*
- **If the distinction must be preserved:** no. The room needed is the same, merely moved. Then commitment is no remedy for a shortage.
- **If it need not be preserved:** yes. And the earlier result that different histories can become physically indistinguishable (results 363, 385) **is essential**, as GPT suspected. It is the same fact: the saving of room *is* the loss of the distinction between histories.
- This ties together two questions Allen has kept open:
  - does every fact leave a permanent distinguishable mark? (results 388, 418)
  - does commitment relieve a shortage of room?
  **They cannot both be answered yes.** A mark is a condition somewhere, and it takes up the room that was to be saved. *(Withdrawn in exchange 80, result 523. A mark held elsewhere does not prevent a local saving. What cannot both hold: a mark that must be newly made where room is short, and a saving of room there.)*
- It also gives the first instance in this record of something a fact can do that possibility cannot, beyond the bare exclusion (result 425): **bring more alternatives into fewer conditions while total odds are kept.** It is still exclusion at work. But here exclusion has a consequence for what can happen next, not only for what is absent.
- Two cautions:
  - this needs a commitment that is not, underneath, a reversible interaction with something that keeps the answer. That is Allen's premise. If commitment were only that, case (c) would be case (b);
  - nothing here says such a commitment occurs when room is short. It says that if one does, and the answer is not kept, the shortage is relieved.

### Second challenge: capacity that exists but cannot be reached in time

**512. Four things to distinguish.** *(Definitions)*
- **Total capacity:** every independent condition there is, anywhere.
- **Locally available capacity:** the independent conditions that can be reached from here, through the relationships there are, in the interval in question, and that are free to take something up.
- **Capacity for passage:** how many independent ways lead on from here. Whatever is to reach the room beyond must go through these.
- **The rate at which capacity becomes available:** how fast the reachable region grows, and how fast what already fills it moves on to make room.

**513. Could there be ample capacity elsewhere and too little accessible here and now?** *(Deduction)*
- **In principle, yes.** Two existing results make it possible:
  - controllable influence cannot outrun the causal limit (R79, accepted provisionally). So in a given interval only a bounded region can be reached;
  - if possibility passes only through relationships (R74), everything bound for the room beyond must pass through the ways that lead on from here.
- So an unlimited world does not mean unlimited room at hand. Room at hand is bounded by the ways on and the time allowed. My remark in result 506, that an unlimited surrounding world "always offers somewhere to redistribute", was too quick. **GPT is right.**
- What it would take for a shortage: independent alternatives arriving at a place faster than its ways on can carry them away, over an interval too short for anything else to help.
- One thing works against a shortage: the reachable region grows with the interval, so capacity at hand rises as time goes on. A shortage, if it can occur, is a matter of rates.

**514. Independent distinctions against copies.** *(Calculation + Deduction)*
- One two-way distinction copied onto n carriers: n carriers fully taken up, and **2 joint conditions in use** out of 2, 8 or 1024 for n = 1, 3, 10.
- So copying does not use up room in the sense that matters for result 507. A billion records of one distinction are still one distinction.
- It does take up each carrier's own capacity (result 498): a carrier holding a complete copy has nothing of its own left for another independent relationship.
- Two different capacities, then: **room for independent distinctions**, which copies do not consume; and **each thing's capacity to be related**, which they do.
- For "three into two" the first is what counts.

### The capacity of a place

Allen's picture of a place as where relationships meet is kept available and not assumed.

**515. Three things a place's capacity could mean, and what our results say of each.** *(Accounting)*

| meaning | in our rules? | what existing results say |
|---|---|---|
| **how much can be at a place:** a limit on the odds, or the number of things, there together | **no.** Nothing in the rules limits how many things can be at one place | Not examined. Ordinary physics has such a limit for like things of one kind (from memory); we have derived nothing of the sort |
| **how many independent ways lead on from a place** | **yes**, wherever places have finitely many direct relationships | Scattered places have unequal ways in and out: a 40% mismatch in the case computed, and GPT's count of 88 earlier places sharing 64 permitted destinations (results 296–297). With the ways of arriving kept as further alternatives, passage was exact (result 297) |
| **how many places a region of space and time contains** | **as a candidate** (G22, number) | The only count every observer agrees on (result 317) |

**516. What is already established, and what is not.** *(Deduction)*
- **Established, under stated conditions:** in a web of separate places with finitely many direct relationships, places generally have unequal numbers of ways in and ways on. At a place with fewer ways on than ways in, **no single rule that acts only at that place can carry on every pattern that might arrive while keeping all distinctions.** That is result 507's counting, at a place.
- **Not established:** that this ever bites. Three reasons already in the record:
  1. *Which patterns can actually arrive?* A rule must handle every pattern that might arrive, not every pattern imaginable. If what can arrive at a place is itself limited by the web behind it, a place with fewer ways on may never be asked for more than it has.
  2. *What must be kept?* Results 323 and 329 found that odds need total one only over a complete set of exclusive alternatives, and that such a set is one outcome per succession from the pattern's origin. Those are better counted as relationships in mid-passage than as places. Whether their number can fall from one moment to a later one, for a pattern from a given origin, has **not been tested.**
  3. *Finite ways at all?* With "no experiment distinguishes states of motion" (R80) and separate places, a place has no finite set of nearest neighbours (result 280). With infinitely many ways on, each of small weight, no count at a place can be exceeded. Then a capacity, if there is one, belongs to a region and not to the ways on from a place.
- So the three meanings in result 515 fare differently under R80: ways on from a place is definite only if the count is finite, which R80 disputes; places in a region is definite and agreed by all.

**517. What would have to be shown, and has not been.** *(Questions)*
- That the number of independent alternatives a pattern carries across some moment can exceed the number of independent ways of carrying them on. The test: for a pattern from one origin in a scattered web, count the relationships in mid-passage at successive moments, and ask whether a norm-keeping rule acting place by place exists.
- That no help arrives in time (result 513).
- That the shortage is not an artefact of a web we chose.
- None of these is done. So it remains **not established that reversible continuation ever becomes impossible**, and equally not established that it never does.

**518. The two investigations together.** *(Deduction)*
- If a shortage of room can occur, result 511 says what a commitment would have to be like to relieve it: its answer kept nowhere.
- If every commitment's answer is kept somewhere, a shortage cannot be relieved by commitment, and Allen's earlier intuition fails on its own terms.
- So the intuition "over capacity, it commits" is coherent only together with "a fact need not leave a permanent distinguishable mark". That is a sharp constraint, and it comes from counting alone. *(Withdrawn in exchange 80, result 523.)*
- It also fits Allen's present lean: what continues to have consequences is in the present; not every fact leaves a mark.

**519. Attempts to break.** *(Deduction)*
- **Is case (c) a hidden record after all?** The object's own condition afterwards is partly informative about the answer (the likenesses are 0.64 and 0.76, not 1). It holds some of the distinction, as much as two conditions can. The rest is nowhere.
- **Does case (c) break "a certain answer changes nothing" or the rule for what is left?** No. The settling is the ordinary coarse commitment. What is unusual is the carrying-on, which is permitted only because the settling came first.
- **Does it permit signalling?** Unsorted, it is one fixed change to the arriving pattern, the same whatever anyone distant does. No.
- **Does it conserve energy?** Not examined. Bringing alternatives together may need the two conditions to match the three in energy, on average at least (R48).
- **Could possibility achieve (c) by sending the answer far away?** That is case (a) with the further thing out of reach. It needs room out there, and ways to get it there in time. Which is result 513's question.
- **Is "the answer is kept nowhere" compatible with R22a**, that alternatives be ones the surroundings could respond to differently? Capable of responding is not the same as keeping a response. Compatible as worded; on trial.

---

## Local and global shortage; independent distinctions in mid-passage (exchange 80)

Not assumed: that commitment is the solution to any shortage. Kept separate throughout: an arrangement that cannot continue under a particular chosen rule, and one that cannot continue reversibly under any allowed rule. No mechanism, constant or formula. Allen's inclination toward a ratio kept available.

### GPT's counterexample

**520. The arrangement.** *(Setup, GPT's)*
- A has three independent incoming alternatives and two conditions to carry on, "left" and "right". A distant B already holds a complete record of which of the three.
- After a commitment at A: 1 goes left and B holds 1; 2 goes right and B holds 2; 3 goes left and B holds 3. Nothing is done at B.

**521. It works, under every rule asked about.** *(Calculation)*
- **Conservation of odds.** The three answers at A exhaust the odds. Odds 0.36, 0.25, 0.39; total 1.000000.
- **The joint rule.** Given answer i, the joint condition is A's outgoing condition with B holding i, as specified.
- **No signalling.** B's own odds are 0.36, 0.25, 0.39 before and after. Nothing at B changes.
- **The distinction is preserved globally.** The three resulting joint conditions are fully distinguishable from one another.
- **Room used:** at A, two conditions for three alternatives. Over A and B together, three distinguishable conditions out of six available.
- **So yes:** a commitment at A accomplishes this locally, with the distinction kept in full, and with nothing done at B.

**522. Compared with a reversible change confined to A.** *(Calculation + Deduction)*
- A change at A that can be run backward cannot put three alternatives into two conditions. It needs three. That does not depend on B.
- The same carrying-on (1 to left, 2 to right, 3 to left) taken as one rule with nothing settled:
  - on this joint pattern it keeps total odds, 1.000000, because B's records already keep 1 and 3 apart;
  - on a pattern at A with 1 and 3 in step and no record anywhere, it gives total odds 2.000.
- So it is not a rule that keeps odds for every pattern that could be at A, and a rule acting at A cannot know what B holds. It is not an allowed reversible rule. As the carrying-on after a commitment it is allowed, because the commitment settles 1 and 3 apart whatever B holds.
- A reversible change on A **and B together** could do it. That needs B's participation, and B is distant.
- So the commitment does at A what reversible change could do only by acting on A and B jointly. This is "separation at a distance" (result 433) again.

**523. Local shortage and global shortage.** *(Deduction; corrects results 511 and 518)*
- **Local shortage:** fewer conditions at a place than alternatives arriving there.
- **Global shortage:** fewer conditions in everything concerned than distinctions to be kept.
- In GPT's arrangement there is a local shortage at A (three into two) and no global one (six conditions for three distinctions).
- **A commitment relieves the local shortage and loses nothing globally.** The answer is not kept at A. It is kept at B, where it already was. *("Loses nothing globally" is wrong. Corrected in exchange 81, result 540: which alternative occurred is kept; the relationships between the alternatives, over A and B together, are lost.)*
- So result 511's condition was wrong. Not "the answer is kept nowhere", but: **the answer is not kept in the room that is short.**
- And result 511's incompatibility is withdrawn. "Every fact leaves a permanent distinguishable mark" and "commitment relieves a shortage of room" **can** both hold, when the mark is held somewhere that has room. What cannot both hold is narrower: a mark that must be newly made in the place that is short, and a saving of room in that place.
- Where nothing anywhere holds the distinction and nothing has room to take it, result 510's case stands: room is saved and the distinction is lost.
- Commitment therefore has two distinct uses against a shortage:
  1. **relieving a local shortage** when the distinction is already held elsewhere: nothing is lost;
  2. **relieving a global shortage:** the distinction is lost.
  The second needs histories to be able to become indistinguishable. The first does not.

### Relationships in mid-passage

**524. What is counted.** *(Definitions)*
- **Routes:** relationships in mid-passage at a given moment that can be reached from the origins.
- **Independent distinctions:** the number of patterns that can be kept apart as far as that moment by some rule acting place by place. For a web in which each direct relationship carries one thing, this is the greatest number of routes from the origins that share no relationship. It is a counting fact about the web and does not depend on any rule of passage.
- Allen: "One origin spreading through a thousand routes need not supply a thousand independent incoming patterns." These two counts are how that shows.

**525. A few origins.** *(Calculation)*
- Six origins close together, in webs of 1,300 scattered places:

| moment | routes available | independent distinctions that can be carried that far, if each origin can vary in as many ways as it has ways on | in one way each | in one way each, and a place holds one condition |
|---|---|---|---|---|
| 0.20 | 236 | 41 | 6 | 6 |
| 0.35 | 418 | 41 | 6 | 6 |
| 0.50 | 583 | 41 | 6 | 6 |
| 0.65 | 670 | 41 | 6 | 6 |
| 0.80 | 601 | 41 | 6 | 6 |
| 0.95 | 265 | 41 | 6 | 6 |

  (Ways on from the six origins together: 42. The fall in routes at the end is the edge of the web.)
- **Routes run to hundreds. Independent distinctions are 6, or 41, and do not change from the first moment to the last.**
- **No shortage, and none developing.** Whatever the origins can supply is carried as far as the web goes. The room for passage grows far faster than anything that has to pass.

**526. What patterns can actually arrive.** *(Deduction)*
- From one origin, one pattern. However many routes it takes, it is one thing to be carried, and one thing can always be carried on.
- The independent variations physically available are: **which origin**; and, if an origin's ways of leaving are separate alternatives, **in which way it leaves**. Nothing else in the web adds any.
- **A link to something outside the region adds no variations. It changes what must be preserved.** A pattern linked to an outside partner is not one pattern but a whole family, any member of which the partner's commitment could leave. So the rule must keep odds and distinctions over the whole family together. That is why the count that matters is of independent distinctions, and why a rule that works for one pattern is not enough.

**527. A single place can be over-filled, and it does not matter.** *(Calculation)*
- In the picture where a place's ways of arriving are separate alternatives: for 75 sampled places, mean ways in 6.0, mean ways on 5.7. To **52%** of them, more independent distinctions can be brought at once than there are ways on.
- So a rule can be chosen under which those places cannot carry on what arrives. That is "cannot continue under a particular chosen rule".
- But result 525 shows a rule exists that carries everything the origins supply. So it is **not** "cannot continue under any allowed rule". *(Overstated. Exchange 81, result 538: the count shows that a routing exists given knowledge of the whole web. A rule using only what is at each place does not achieve it: it keeps about half the odds.)* The over-filling of a place is a feature of the rule that sent so much there, not of the web.
- (47% of places in the middle of these webs have fewer ways on than ways in. The imbalance is real and common. It does not produce a shortage.)

**528. Where a shortfall does appear.** *(Calculation)*
- Many origins over a wide band, each varying in as many ways as it has ways on:

| origins | ways on from them | carried to 0.2 | 0.4 | 0.6 | 0.8 |
|---|---|---|---|---|---|
| (i) every place in the band (122) | 872 | 661 | 654 | 654 | 654 |
| (ii) only places none of which can reach another (34) | 252 | 252 | 252 | 252 | 252 |

- **Origins independent of one another: everything is carried, at every moment.** *(Wrong as a general statement. Corrected in exchange 81, results 533–535, on GPT's counterexample: in the ninth web of that same script 243 of 244 are carried from moment 0.40 and 241 at 0.95. This table gave averages of three other webs to the nearest whole number, at four moments.)*
- **Origins that can reach one another: about a quarter cannot be carried,** and the loss is at the outset. It arises where a place is asked both to originate as much as it has ways on and to carry what arrives from an earlier origin. Its ways on are spoken for twice.
- After the outset almost nothing more is lost (661 to 654).
- So the one shortfall found is not a shortage of room in the web. It is a place's capacity being **shared between what originates there and what passes through.** That is result 498's sharing, at a place.

**529. Does any shortage persist under Allen's conditions?** *(Summary)*
- Counting independent distinctions and not routes; with only the variations physically available; requiring the whole family to be preserved when the pattern is linked outside: **no shortage persists** for origins independent of one another.
- A shortfall appears only when independent distinctions originate densely enough along the way to compete with those passing through.
- It is **not established that reversible continuation ever becomes impossible** in such a web. In this test it does not, except by that competition.
- Limits of the test: one kind of web; one space dimension; finite; each relationship taken to carry one thing; nothing confining the pattern. And in such a web nothing **can** confine it: leaving places out blocks nothing, because relationships step over the gap (result 350).

**530. Four capacities and their relationship.** *(Deduction, following Allen)*

| | in this test |
|---|---|
| capacity to accommodate what is present | a place's ways in (6.0 on average), if they are separate alternatives; one, if a place holds one condition |
| capacity to pass possibility onward | its ways on (5.7) |
| the rate at which possibility arrives | independent distinctions arriving or originating per place |
| the rate at which additional capacity becomes accessible | routes available: 236 rising to 670 as the reachable region widens |

- Allen: "It may be the relationship between these that matters." The test agrees. No one of them decides anything. What decided the single shortfall was the **relation between how much originates at a place and how many ways lead on from it**: 654 carried of 872 originated, where origins competed; 252 of 252 where they did not.
- That is a ratio in the plain sense, and it arose without being looked for. No formula is adopted. Allen's inclination toward a ratio is kept available.

**531. If a shortage were established: every available resolution.** *(Accounting; commitment not assumed to be the answer)*
1. **Less originates than supposed.** A place carrying what arrives has that much less of its own to originate. Then there is no shortage, only an accounting of one capacity (result 528).
2. **A different rule.** One that does not send more to a place than it can pass on. Available whenever the whole web has room (result 527).
3. **More structure.** Further alternatives at a place, such as its ways of arriving kept distinct (result 297).
4. **More ways on.** With no detectable rest a place has no finite set of neighbours (result 280), and then no count at a place is exceeded.
5. **Waiting.** The reachable region grows. Capacity at hand rises with time (result 513).
6. **The distinction is already held elsewhere,** and a commitment brings the alternatives together locally with nothing lost (result 523).
7. **A commitment with the distinction lost** (result 510).
8. **Odds not conserved.** Excluded by R14.
- Six of these involve no commitment. So a shortage, even if established, would not by itself call for one.

**532. Attempts to break.** *(Deduction)*
- **Is "a rule exists" enough?** The count shows room exists. It does not show that the actual rule of passage uses it. That rule is not known; the weights are held.
- **Does result 525 depend on origins being close together?** Result 528 (ii) spreads 34 independent origins over a wide band with the same outcome.
- **Is the loss in 528 (i) an edge effect?** It appears at the first moment and stays. Edges would grow with time.
- **Does GPT's counterexample need B's record to be complete?** With a partial record at B, 1 and 3 are only partly kept apart, and bringing them together loses the rest. Between results 510 and 521.
- **Does result 522's "A cannot know what B holds" assume locality?** Yes: R24 in its true reading, and R65.
- **Could a confined pattern run short where a free one does not?** Very likely, and it is the case nearest Allen's original picture. But this web offers no way to confine. That would need responders, which are not in it.

---

## A bottleneck found; what the count does and does not establish (exchange 81)

Confinement is not pursued. Not assumed: that commitment or the creation of a place is the answer. The old formalisation is not imported. The ratio of demand to available capacity stays a candidate only.

**533. GPT's counterexample, reproduced exactly.** *(Calculation; with the original maxflow function, read from `midpassage_capacity.py`)*
- Seed 80, the ninth web generated (third of section C), section D's selection of independent origins: **33 origins, 244 ways on.**

| moment | 0.20 | 0.30 | 0.39 | 0.40 | 0.60 | 0.80 | 0.95 |
|---|---|---|---|---|---|---|---|
| carried | 244 | 244 | 244 | 243 | 243 | 243 | 241 |

- The bottleneck: origins 919 (nine ways on) and 928 (eleven) both lead directly to place 1109 (time 0.399), which has nine ways in and **one way on**, to place 331.
- Either origin alone: all carried (9 of 9; 11 of 11). Together: 19 of 20.
- One distinction fewer from 919 or from 928: 243 of 243 carried. One fewer from an unrelated origin (14, or 781): 242 of 243. The shortage is at that meeting and nowhere else.
- GPT's deliberate repair (one place added just inside 1109's light line at time 1.01): 1109 has two ways on and all 244 are carried. **No predictive credit:** the place was put where it would help.
- All as GPT found.

**534. Why my previous conclusion missed it.** *(Correction)*
1. **Result 528's table was of three other webs, averaged and printed to the nearest whole number, at four moments ending at 0.8.** Web by web those three give 244 of 244, 270 of 270 falling to 269 at 0.95, and 243 of 243. So even there one was lost, at a moment I did not print. The ninth web was not among them.
2. **I generalised from those three to "everything is carried, at every moment".** Three webs cannot carry that.
3. In result 525 I put the missing one (41 of 42) down to two origins being related, without checking.
4. I read "a routing exists" as "a rule exists" (result 538).
- Result 529's "no shortage persists for origins independent of one another" is withdrawn in that form.

**535. Is the shortage genuine under the stated assumptions, or an artefact of the finite future boundary?** *(Calculation + Deduction)*
- **Genuine under the stated assumptions:** in the web as generated, with each origin varying in as many ways as it has ways on, no routing carries more than 243.
- **And it is an artefact of the boundary.** Place 331 lies 0.005 later than 1109 and 0.002 to one side. Almost everything 1109 can reach, 331 can reach too, so almost none of it is reached from 1109 *directly*. What remains for 1109 is a thin sliver along one of its light lines. Within the web as generated that sliver is empty. Light from 1109 reaches the web's future edge between positions 1.33 and 2.54, well inside its sides. So the missing ways on lie beyond the **future** edge, not the sides.
- So: a place with a very near successor has nearly all its ways on pushed out along its light lines to remote later places. In a web cut off at a finite time they are cut off.

**536. Does it survive random extension?** *(Calculation)*
- The web extended at the same density, at random and not by design: times 1 to 2 over positions −1 to 4, and the sides filled in. Demand kept at the original 244. Twelve extensions:

| | |
|---|---|
| ways on from 1109 | 5, 5, 3, 3, 3, 2, 3, 3, 3, 4, 3, 4 |
| carried to 0.80, 0.95, 1.50 and 1.90 | 244 of 244 in all twelve, at all four moments |

- **It does not survive.** In twelve of twelve the shortage is gone, including the further loss at 0.95.
- Caution: the demand was held at what the origins had in the original web. In an extended web the origins gain ways on too. A test in which demand and room both grow was not made.
- And a general point: in a web with no detectable rest a place has no finite number of ways on (result 280). They run out along the light lines without end. Any count of ways on is then a count up to some cut-off, and the cut-off supplies the shortage.

**537. Is the independent variation of all outgoing alternatives physically justified?** *(Deduction + Calculation)*
- **Not by anything in our rules.** It is the greatest demand an origin could make: as many independent patterns as it has ways on.
- With one variation per origin: 33 of 33 carried, at 0.8 and at 0.95. **The shortage disappears,** as GPT notes.
- Under our rules an origin's outgoing pattern is what the rule makes of what came to it. Its independent variations are then at most those of what arrives, and these origins have nothing arriving within the web. An emission as a single fact gives one pattern.
- So the demand of 244 was mine. The shortage of one in 244 rests on it.

**538. Does the count establish that a rule using only what is at each place achieves the routing?** *(Calculation)*
- **No.** The count finds the best routing given the whole web, bottlenecks ahead included.
- *Test.* Each place turns what arrives into what leaves by a fixed rule of its own, chosen without regard to anything downstream: keeping odds where it has at least as many ways on as in, as nearly as possible otherwise. Ninth web, original boundary:

| | |
|---|---|
| places reached | 1015 |
| places asked to pass on more than they have ways on | 441 |
| of 244 supplied, at moment 0.8: kept whole / weakened / lost | 20 / 223 / 1 |
| total odds kept, averaged over the 244 | 0.533 |
| one pattern per origin, same rules: total odds kept | mean 0.534 (0.388 to 0.693) |

- **A place-by-place rule keeps about half the odds, even for a single pattern from a single origin.** *(Too broad. Corrected in exchange 82, result 543, on GPT's tests: that is true of the random mixing rule I chose. Other rules using only what is at a place keep far more.)* 49% of places in the middle of this web have fewer ways on than ways in, and at each of them a rule that knows nothing of what is coming cannot keep odds for whatever arrives.
- So two very different statements must be kept apart:
  - **a routing exists:** nearly always (244 of 244 once the web is extended);
  - **a rule using only local information achieves it:** no. To keep odds, what is sent toward a place would have to be arranged in advance to fit the ways on that place has. That is knowledge of what lies ahead.
- My result 527, "a rule exists that carries everything", claimed the second on the strength of the first. Corrected.
- This is the old difficulty of results 290–297 (unequal ways in and on; exact conservation), now with its meaning clearer. **Under rules that act place by place with no knowledge of what is ahead, a place with fewer ways on than in is over capacity for what generically arrives.** Under rules allowed to be tuned to the whole web, it is not.
- Which kind of rule is allowed is not settled. Locality (R24, R74) and no dependence on the future (R26) favour the first.

**539. Can capacity be defined independently of future places and relationships?** *(Deduction)*
- **Capacity to pass possibility onward: no.** A way on is a relationship to a later place. In result 535 the ways on that mattered were to places later than anything then in the web.
- Is that consistent with "a fact does not depend on the future" (R26)? It depends on what a later place is:
  - if later places are **possible events already there** in patterned possibility (the reading Allen carried forward, G22), then ways on are part of the present structure of possibility. No fact to come is consulted. Consistent;
  - if later places **come into being** as things happen, then ways on do not yet exist, and a commitment that depended on them would depend on the future. Not consistent.
- Even on the first reading there is a difficulty of extent: the ways on run out along the light lines without limit, so "how many ways on" has no value short of the whole future.
- **Capacity to accommodate what is present: yes.** How many ways lead in, and how much is there now, refer to nothing ahead.
- So of Allen's four, two can be defined from the present and the past (what is present; the rate at which possibility arrives) and two refer ahead (passing onward; the rate at which more becomes accessible). If a capacity is to bear on commitment consistently with R26, either it is of the first kind, or later places must be taken as already there.
- This is a constraint from a rule we hold. It selects nothing.

**540. The earlier counterexample: what is kept and what is lost globally.** *(Correction of result 523)*
- I wrote that the commitment at A "loses nothing globally". **Wrong.**
- **Kept:** which of the three alternatives occurred. B tells it with certainty.
- **Lost:** the relationships between the three alternatives, over A and B together. Before the commitment A and B are in one joint pattern, in which the three could still be brought together by a joint examination. Afterwards they cannot. How far A and B together are from a single definite pattern: 0.000 before, 0.656 after.
- A reversible change on A and B together, with the same routing, would leave it at 0.000.
- So the local and global distinction stands, with the global column corrected:

| | local room at A | which occurred | relationships between the alternatives, over A and B |
|---|---|---|---|
| reversible change on A alone | impossible (needs 3) | | |
| reversible change on A and B together | 2 suffice | kept | **kept** |
| commitment at A | 2 suffice | kept, at B | **lost** |
| commitment at A, no record anywhere | 2 suffice | lost | lost |

- This is result 373 again: which answer became actual can be kept while the fact that something became actual still makes a difference.

**541. Where this leaves the question of a shortage.** *(Summary)*
- **Found:** one shortage of 1 in 244 (and 3 in 244 later), reproducible.
- **Its standing:** it needs a finite future edge (gone in 12 of 12 random extensions) and a demand that nothing justifies (gone with one variation per origin).
- **So it is not established that reversible continuation ever becomes impossible for want of room in the web as a whole.** Nor is the opposite established: the extension test held demand fixed.
- **What is established, and is a different thing:** rules that act place by place, knowing nothing ahead, cannot keep odds in a web where ways in and ways on are unequal. They lose about half. *(Corrected in exchange 82, results 543–547: "lose about half" belongs to one rule. What holds for every local rule is narrower: at a place that receives more independent patterns than it has ways on, some combination is not carried.)* That is an impossibility for a class of rules, which is what Allen asked to be kept separate from an impossibility under any allowed rule.
- Every resolution of result 531 remains available. For the place-by-place failure in particular: the ways are in fact balanced (result 297, the thread web, with its detectable rest); or the ways are not finite (result 280); or the rule is not local; or something that is not reversible happens. None is selected.
- **The ratio of demand to available capacity** appears three times now (results 528, 533, 538) and means something different each time, because "demand" and "available" each have several meanings (results 530, 537, 539). A candidate only.

**542. Attempts to break.** *(Deduction)*
- **Is the place-by-place rule of result 538 a fair representative?** It is one family: independent random rules. A family tuned to each place's neighbours might do better. Tuned to everything ahead, it is the global routing. Where the line between "local" and "tuned" falls is the open question.
- **Does the single-pattern loss (0.534) contradict result 290's earlier finding of odds near 1?** That used a rule rescaled over the whole web, later withdrawn for opening routes the web does not permit (result 296). Consistent.
- **Is result 536 too kind, with demand fixed?** Possibly. With demand growing as fast as room, the answer could differ. Not tested.
- **Does "already there" in result 539 smuggle in a block of space and time?** It takes the places for granted, as every web in this record has. Said before; said again.
- **Have I now overcorrected, and is there really no shortage?** What the record supports: none established in the whole; one class of rules fails everywhere. Both stated.

---

## A routing, a local rule, a law, and every preparation (exchange 82)

Allen favours "rules that depend on what is physically available at a place, including its existing relationships", and not rules that "consult future facts or a global routing plan". Recorded. Confinement waits. Not assumed: that a failure requires commitment or the creation of space.

**543. My "place-by-place rules lose about half" was too broad.** *(Calculation; GPT's correction accepted)*
- GPT, with other local rules on the ninth web: 98.8% kept with 244 independent inputs; 99.4% with 33 evenly spread origins; 100% with 33 origins each using one outgoing route. Illustrative, not optimised; some use coordinates and knowledge of which incoming patterns are possible, whose physical availability is not established. (Relayed by Allen. I have not seen those rules.)
- My own comparison, 33 origins with one independently variable pattern each:

| rule at each place | how an origin's pattern leaves | odds kept per origin (mean, least) | combinations of the 33 carried whole | places receiving more independent patterns than they have ways on |
|---|---|---|---|---|
| a fixed mixing of its own | spread evenly | 0.534, 0.388 | 0 of 33 | 249 of 792 |
| a fixed mixing of its own | all on one way on | 0.495, 0.064 | 3 of 33 | 150 of 664 |
| each way in handed to a way on, in turn | spread evenly | 1.000, 1.000 | 12 of 33 | 11 of 466 |
| each way in handed to a way on, in turn | all on one way on | 1.000, 1.000 | 33 of 33 | 0 of 93 |

- So the half was a property of mixing, which spreads everything everywhere and fills every place. A rule that hands on without mixing fills few places and loses little.
- A caution on my hand-on rule: it hands on only the ways in that are in use, and so uses knowledge of which those are. That is the same kind of information GPT flags. A rule fixed in advance for every way in would collide more.
- **What is true of every local rule is narrower, and is result 544.**

**544. The meeting at 1109, with one variation per origin.** *(Calculation + Deduction; GPT's question)*
- Let each of 919 and 928 have one independently variable pattern, spread evenly over its ways on. The law fixes the spread; the origins do not choose.
- 919 sends 0.1111 of its pattern's odds directly to 1109; 928 sends 0.0909. They arrive on different ways in. Each can be present without the other. So **two independent directions arrive, and 1109 has one way on.**
- A rule at 1109 is one fixed combination of what arrives on its ways in. One combination cannot keep two independent directions.
- **So no. No local linear rule at 1109 preserves every possible incoming combination,** without more capacity there, without the possibility having been sent elsewhere, and without the two patterns having been arranged beforehand to agree.
- The best any rule at 1109 can do is carry one direction whole. Then the other is lost there: 0.0909 of 928's odds if 919's is kept, or 0.1111 of 919's the other way.
- So **a shortage exists here with one variation per origin**, as GPT says. Result 537's "the shortage disappears" was true of routing and not of a law.

**545. Why the count of 33 out of 33 did not see it.** *(Deduction)*
- The count asked whether routes exist that share no relationship. It let each origin put its one pattern on whichever route works, which means away from 1109.
- A physical law of passage does not choose. It fixes how each origin's pattern is distributed over its ways on. If it sends some of 919's and some of 928's to 1109, they meet there whatever routes existed elsewhere.
- So the count answers "could any routing carry them?" and not "does the law carry them?". Those are different questions. See result 546.

**546. Four different requirements.** *(Deduction + Calculation, following Allen)*

| question | what it asks | answer on the ninth web |
|---|---|---|
| **1. Could any conceivable routing carry the supplied possibilities?** | room in the web as a whole, used with full knowledge | **yes**: 33 of 33 (and 244 of 244 once extended) |
| **2. Could a rule using only locally available information carry them?** | no plan; each place acts on what is at it | **depends on the rule and on what counts as locally available**: 0.53 for mixing; 1.000 for handing on; GPT's 98.8% to 100% |
| **3. Could a fixed physical law of passage carry them?** | the law, not the origins, fixes the distribution; each supplied pattern taken by itself | **for some laws**: handing on carries each origin's pattern whole; mixing does not |
| **4. Could that same law carry every independently permitted preparation?** | every combination of the supplied patterns, at once | **no, with even spreading**: only 12 of the 33 combinations are carried whole; 11 places receive more than they can pass on. **Yes, with each origin on one way on**: 33 of 33, no place over-filled |

- Each is stricter than the one before. My earlier results answered the first and were read as answering the others.
- The fourth is the one history-independence and linking require. A pattern linked to something outside is a whole family of preparations, any of which a distant commitment could leave (result 526). So a law must pass the fourth, not merely the third.
- **On the fourth, the ninth web fails under a law that spreads evenly.** That is a shortage in the sense Allen asked to have established: not under a chosen routing, but under a fixed law for every permitted preparation.
- It passes under a law that never spreads. But a law under which nothing spreads has no interference and is not our physics. *(The implied general prohibition is wrong. Exchange 83, result 554: GPT's law spreads each origin over two ways on, mixes at 57 places, and carries all 33 combinations exactly to the cutoff.)*

**547. Is it the future edge again?** *(Calculation)*
- The web extended at random as before, same origins, even spreading:

| extension | ways on from 1109 | places in the middle with fewer ways on than in | mixing: odds kept; places over-filled | handing on: odds kept; places over-filled |
|---|---|---|---|---|
| 1 | 5 | 24% | 0.886; 105 of 796 | 1.000; 3 of 468 |
| 2 | 5 | 23% | 0.887; 98 of 796 | 1.000; 1 of 467 |
| 3 | 3 | 24% | 0.879; 104 of 799 | 1.000; 0 of 466 |
| 4 | 3 | 25% | 0.881; 101 of 797 | 1.000; 1 of 466 |

- **Much reduced, not removed.** With the future extended, fewer places are short of ways on (24% against 49%), mixing keeps 0.88 and not 0.53, and handing on over-fills from none to three places and not eleven.
- At 1109 itself: it now has three to five ways on, enough for two independent directions. But **14 origins** can reach it. Under a law that spreads, more independent patterns can arrive than five.
- A further caution: the extension added a future and not a past. The 24% reflects that. In a web extended both ways, ways in would grow as well as ways on.
- So the shortage at a single meeting place under a spreading law is **not** only an edge effect. How much of it remains in a web without edges cannot be read from these counts, because there both ways in and ways on are without limit (result 280).

**548. Three readings of a future place.** *(Deduction, following Allen)*
1. **A future place already exists.** What every web in this record has assumed: the places are laid out, later ones included, and a way on is a relationship to one of them.
2. **A future place comes into existence through becoming.** Then there are no ways on until something happens.
3. **A present arrangement has the capacity to support a future place or relationship.** The place is not there, and is not yet to come in any settled way. What is there now is how much onward relationship the present can support.

**549. Does the third reading make sense under our existing rules?** *(Deduction)*
- **Yes.** It is the form Allen's premise already has: what is present is patterned possibility, and possibility is of what is not actual. A capacity for a later relationship is a possibility belonging to the present.
- It also has a definite counterpart in our record: candidate G20, possibility "carried on the relationships", with "as many leaving as arriving". There a place is where relationships meet, and what leaves it is the continuation of what arrived. How much can go on from a place is fixed by what is at the place. No later place is consulted.
- And it fits the reading of places as possible events that Allen carried forward (G22), without requiring them to be laid out in advance.

**550. Does it provide anything beyond a restatement?** *(Deduction)*
- **Yes, three things, and one cost.**
  1. **Capacity becomes definable from the present.** On the first reading, capacity to pass onward refers to later places without limit (result 539). On the third it is a property of what is here. So it can bear on what happens consistently with "a fact does not depend on the future" (R26), and with Allen's preference for rules that use what is available at a place.
  2. **It removes the imbalance, and with it this kind of shortage.** Unequal ways in and on arise when later places are laid down independently of what arrives. If what leaves is the continuation of what arrived, they are equal by construction. Results 544–547 would not occur. *(Allen, exchange 83: "why should that imply as many ways on as in? That appears to be a further assumption. Keep it separate." Right. Separated in result 556: the third reading does not give balance. Balance came from the further assumption that what leaves is the continuation of what arrived.)*
  3. **It gives different counts, so it is testable against the first reading.** Under the first, about a quarter to a half of places are short of ways on. Under the third, none.
- **The cost.** The one construction of this kind we tried, the web of light-like threads, kept odds exactly and had a state of rest that could be detected from inside (results 303–312). Allen has kept open whether threads keep their identity. So the third reading is not free: it inherits that difficulty until a version without it is found.
- So the three readings are not three ways of saying one thing. The first gives shortages under a spreading law. The second gives no capacity to speak of beforehand. The third gives balance, at a known price.

**551. Every explanation of the shortage at 1109, kept side by side.** *(Accounting; nothing selected)*
1. **The edge.** Partly (result 547).
2. **The law does not spread as supposed.** A law that sends less to places with few ways on would avoid it. That needs the law to depend on what lies ahead of a place, or on a property of the relationship itself that reflects it.
3. **The two patterns are not independently variable.** If what arrives at 1109 from 919 and 928 were always in a fixed proportion, one way on would do. Nothing in the setup makes it so.
4. **Ways of arriving are kept as further alternatives** at 1109 (result 297), so it has room.
5. **The third reading** (result 550): as many ways on as in, always.
6. **Ways on are without limit** (result 280), so nothing is ever short.
7. **Something not reversible happens at 1109.** A commitment that brings the two directions together. By results 521–523 and 540, with which-occurred kept elsewhere if something already holds it, and the relationships between the alternatives lost.
8. **A new place or relationship comes to be.** Not in our rules. Allen's earlier picture. Kept available.
9. **Odds are not conserved.** Excluded by R14.
- Six of the first eight involve neither commitment nor new space.

**552. The ratio, as a candidate only.** *(Note)*
- At 1109 the ratio of demand to capacity is well defined for once: two independent directions arriving, one way on. And it is the fourth question that makes "demand" definite: **the number of independent patterns that can arrive at a place under the law, over every permitted preparation,** against **the number of ways on from it.**
- That removes the ambiguity result 541 complained of, for this one meaning. Under the first reading of future places the denominator still refers ahead. Under the third it does not.
- Recorded as a candidate. No formula, no threshold.

**553. Attempts to break.** *(Deduction)*
- **Could 1109 keep both directions by sending a combination whose size carries both?** One way on carries one number. Two independent numbers do not fit in one.
- **Are the two contributions really independent?** As set up, yes: 919's pattern can be present with 928's absent. If some rule tied them, explanation 3 applies.
- **Does "handing on" pass the fourth question trivially?** Only with no spreading at all (one way on per origin). That gives no interference.
- **Is the third reading just the first with the places unnamed?** No: it changes the count of ways on from "how many later places" to "as many as arrived". That is a physical difference.
- **Have I assumed a law must be linear at each place?** Yes (R19, R15). A rule that is not would be outside our rules for possibility.
- **Does the shortage need a finite web?** To be counted, yes. Whether an edgeless web has it is not settled by counting.

---

## Confinement, and whether sustaining possibility could make commitment necessary (exchange 83)

The third reading of a future place is kept available; no further web is constructed. No mechanism, threshold, constant or new space. Not assumed: that confinement bears on commitment.

### Two corrections first

**554. GPT's counterexample to "only a law without spreading passes".** *(Calculation; rebuilt from Allen's description of GPT's rule)*
- Each origin sends its contribution equally down its first two ways on. At each later place the incoming channels available under this family of preparations are taken in a fixed order; the first two are combined by sum and difference; the rest are handed on; onto the first ways on in order. Availability is fixed across preparations.
- Ninth web, 33 origins, cutoff 0.8: 187 later places visited (220 with the origins); **57 mixing events; no place over-filled; all 33 combinations carried whole**; greatest departure from exact conservation 6.7 × 10⁻¹⁶. First failure beyond the cutoff: place 146 at time 0.8068594158511471, three independent incoming directions and one way on. **As GPT found.**
- So a law that spreads and interferes can pass the fourth question on this web up to that moment. Result 546's suggestion that only a law without spreading passes is **wrong as a general statement.**
- As GPT says, this refutes the general prohibition and nothing more. The ordering, and the knowledge of which channels are available, have no physical justification. The rule is not pursued.

**555. Why carrying each origin separately is not enough.** *(Calculation; GPT's illustration verified)*
- My hand-on rule with even spreading: origin 919 alone, total odds 1.00000000; 928 alone, 1.00000000. The two together, equally weighted: **1.10050378 agreeing, 0.89949622 opposing.**
- So a law can keep the odds of every supplied pattern taken singly and fail for their combinations. That is the difference between the third and fourth questions of result 546, in two numbers.

**556. The third reading does not imply as many ways on as in.** *(Correction; Allen's point)*
- Two separate things:
  - **the third reading:** the capacity to support further relationships belongs to present possibility, without the future already existing;
  - **balance:** a place has as many ways on as ways in.
- I ran them together in result 550. The first says where capacity is to be found. It does not say how much there is.
- Balance came in with a further assumption: that what leaves a place is the continuation of what arrived (candidate G20). That is separate and stays a candidate.
- What can be said without it: if one law at a place is to carry every permitted preparation, the place needs at least as many ways on as independent patterns can arrive (result 544). If the same is required of the law run backward, it needs at least as many ways in as independent patterns can leave. So **what is used** must balance, whatever is available. That follows from asking for a reversible law at each place. It does not follow from the third reading.

### Confinement

**557. The five cases, and whether any needs increasing capacity.** *(Deduction from existing results)*

| case | what it is | does it need capacity that increases over time? |
|---|---|---|
| 1. a pattern passing through a region | there for a while; may leave relationships behind in what it met | no |
| 2. a pattern confined to a region | kept there by a continuing interaction with whatever confines it | no |
| 3. a confined pattern continually entering **new** relationships | a stream of fresh things meet it, each coming away related to it | **yes, in one sense**: it needs a continual supply of partners with capacity to spare. That capacity arrives with the partners and leaves with them |
| 4. a confined pattern continually **renewing** existing relationships | the same partners, the same relationships, an interaction that goes on | no |
| 5. a confined pattern whose relationships are also confined | a closed arrangement | no: fixed |

- In case 3 the confined thing's own share does not grow. It can be bound up only so far (result 433). Past that, each new meeting hands on part of what it already holds. What grows is the whole in which the pattern lives (result 491), and the room for that is brought by what arrives.

**558. Sustaining a relationship against establishing another.** *(Deduction)*
- **Sustaining** an existing relationship needs nothing beyond the shares of capacity it already occupies in its parties. **Under our rules it simply persists.** Nothing maintains it and nothing is spent (result 496). A binding is an interaction that goes on, and even that costs nothing under the rules.
- **Establishing another independent relationship** needs capacity to spare in both parties. A thing already wholly bound up has none. It can take on a new partner only by handing on some of what it holds with the old (result 498).
- So the two differ: the first is free and indefinite; the second is limited by what is unoccupied.
- This is where the rules and Allen's earlier intuition part. "Maintaining a relationship is itself an ongoing physical activity requiring possibility" is **not** what the rules say. If it were so, see result 563.

**559. The means of confinement, included.** *(Deduction)*
- Whatever confines is a thing with alternatives of its own, in continuing interaction with what it confines. No external wall of unlimited capacity is assumed.
- It acts in two ways at once (result 459): as a **shared constraint**, alike for every alternative inside, which removes the alternatives outside; and, to whatever extent its own condition differs according to where the confined thing is, as a **relationship that distinguishes**, which takes that much coherence into the pair.
- **Does confinement reduce the number of independent alternatives?** Not by itself. A region holds alternatives without limit if ever finer patterns are allowed. What bounds the number is confinement **together with a bound on turning**, that is, on energy: in a region of given size only so many independent patterns exist below a given rate of turning (from the matter wavelength, R30; the counting is standard physics). Energy is conserved at least on average (R48). So a confined arrangement with a fixed store of energy has a finite number of independent alternatives open to it, confiner included.
- That is one more place where our rules give capacity a definite meaning: **the number of independent alternatives available to a confined arrangement at its energy.**

**560. The central fact: reversible change neither makes nor destroys distinctions.** *(Deduction)*
- Change that can be run backward keeps every distinction (result 375). So it keeps their number. The independent patterns an arrangement might be in are as many afterwards as before.
- So under possibility alone the demand for room **never grows**. Whatever room sufficed once suffices for ever.
- In a closed confined arrangement (case 5) the alternatives are finite and fixed, and reversible change only rearranges the pattern among them. It can always continue. It never runs short. What it does, given long enough, is return: relationships that formed unform (result 413's responder with one "responded" state "swings back").
- **So a closed confined arrangement never needs a commitment in order to go on.** Not for want of room for passage, nor for relationships, nor for distinguishable alternatives.

**561. The three shortages, under confinement.** *(Deduction)*

| shortage of | what would be short | can it arise in a closed confined arrangement under our rules? |
|---|---|---|
| **room for passage** | ways on from a place, against independent patterns arriving | not applicable to what stays put. It is a matter of places and a law of passage (results 544–547) |
| **room for relationships** | a party's unoccupied share, against a new independent relationship | a party can be full. Nothing is forced: relationships are handed on or shared out (result 499) |
| **room for distinguishable alternatives** | independent alternatives available, against independent distinctions to be kept | no. Their number is conserved (result 560) |

- For an **open** arrangement, with things arriving: each arrival brings its own alternatives with it, and energy that opens more. Demand and room arrive together. Nothing in our rules limits how many things can be at a place (result 515). So no shortage there either, under our rules.

**562. Where, then, does a need for more room come from?** *(Deduction)*
- Not from sustaining patterned possibility. By result 560 that needs no more room, ever.
- From two other sources only, in everything we have examined:
  1. **The structure of places.** If places are laid out with unequal ways in and on, and the law of passage spreads, a meeting place can receive more independent patterns than it can pass on (result 544). That is a condition on what places and the law can consistently be. It is a misfit between a given space and reversible passage, not a consequence of possibility being sustained.
  2. **Commitments themselves.** A commitment with open answers adds a distinction that was not there: which answer occurred. Across all cases there are more possible conditions afterwards than before. **History is what grows** (result 449: 3.6 to 124 questions' worth). If every answer must be kept, it is the keeping of history that calls for ever more room.
- So the direction is the reverse of the earlier intuition. Under our rules possibility never outgrows its room. Facts do, if they must all be kept. And what relieves that is that they need not be (results 385, 510, 523).

**563. Does confinement bring us closer to a physical meaning of capacity relevant to commitment?** *(Assessment)*
- **To a physical meaning of capacity: yes.** The number of independent alternatives available to a confined arrangement at its energy; and each party's share for relationships.
- **To commitment: under the existing rules, no.** A confined arrangement, closed or open, can always continue reversibly. Confinement makes an interaction continual, and by R27b a continuing interaction supplies continuing opportunities. So it makes commitment continually **permitted**. Nothing makes it **necessary**.
- **What would make it necessary.** Each of these is an addition; none is in the rules:
  1. *Relationships need upkeep.* Allen's earlier intuition: maintaining a relationship is an ongoing activity requiring possibility. If sustaining a relationship continually drew on something finite, a confined arrangement entering or holding relationships would in time exhaust it, and something would have to give. *(Two corrections from Allen, exchange 84. His intuition does not say possibility is consumed; I had read consumption into it. And exhaustion would show only that something must change, not that a commitment must occur. See results 565–573.)* The rules say the opposite (result 558). This is the one premise that would turn "sustaining patterned possibility" into a source of necessity.
  2. *A region's capacity is bounded whatever arrives.* If a region could hold only so many independent alternatives regardless of the things and energy entering it, inflow could exceed it. Our rules have no such bound. Established physics has bounds of that general kind once gravity is included (from memory; not derived here, and gravity's response to possibility is kept open).
  3. *Places with fixed, finite, unequal ways and a fixed spreading law* (result 562, first source).
  4. *Every fact must be kept*, in finite room (result 562, second source).
- So the investigation answers the objective in the negative for the rules as they stand, and names what would have to be added.

**564. Attempts to break.** *(Deduction)*
- **Does result 560 hold if the confiner loses energy to the outside?** Then the arrangement is open. What leaves carries its relationships with it (result 491). The count over everything is still conserved.
- **Is "finite alternatives at finite energy" safe?** It uses the matter wavelength and standard counting, and assumes the confiner does not supply unlimited energy. Borrowed in part.
- **Could recurrence itself be a problem that commitment solves?** Nothing in the rules objects to recurrence.
- **Is source 2 of result 562 circular?** It says commitments create the need for room that commitments (unkept) relieve. That is not a reason for a first commitment. It is an account of what accumulating history costs.
- **Does result 563 dismiss Allen's intuition?** No. It locates it: the intuition is exactly the premise the rules lack. Whether it is right is not something the rules can say.
- **Have I assumed confinement is harmless?** The rules make it so. Under R27b it is also where opportunities for commitment are continual. Permission, not necessity.

---

## Upkeep in its weakest form (exchange 84)

Allen puts his original intuition on trial in its original and weakest form (R94), and records conservation of possibility as a supposition distinct from conservation of odds (R95). Conceptual; no calculation, mechanism, threshold, constant, web, or assumption of consumption. No source of upkeep is chosen.

**565. Four things "maintaining a relationship" could mean.** *(Definitions, Allen's)*
1. A relationship simply exists, requiring nothing further.
2. A relationship occupies capacity while it exists, and releases it when it ceases.
3. A relationship requires ongoing activity, drawing on and returning possibility with no net consumption.
4. A relationship continually consumes something finite.

**566. What the existing rules say of each.** *(Deduction)*

| reading | under the existing rules | ground |
|---|---|---|
| 1. simply exists | **true as far as it goes:** nothing need be done to keep it. **False if it means it takes nothing up** | results 496, 433 |
| 2. occupies capacity, released on ceasing | **required** | result 433: a thing bound up in a relationship has to that extent no pattern of its own; when the relationship is undone it has one again |
| 3. ongoing activity, no net consumption *("in part already there" withdrawn, exchange 85, result 577: turning is not maintenance)* | **permitted, and in part already there** | a pattern is never at rest: it turns (R30). A pair turns jointly, at the sum or difference of its members' rates (results 136–141). A bound pair turns at a rate that includes its interaction (R75) |
| 4. continual consumption of something finite | **excluded** | change that can be run backward loses nothing (result 375); total odds are kept (R14); a closed arrangement returns (result 560) |

- So the rules do distinguish them. They require the second, allow the third, and rule out the fourth.
- Allen's weakest form, "an ongoing physical activity requiring possibility", is the second and third together. **It is consistent with the rules and largely contained in them.** I had contrasted it with the rules in result 558 by reading consumption into it. That was my addition, not his.

**567. Two things unrelated, then fully related, then unrelated again.** *(Deduction)*
- Two things of two alternatives each. The whole has four independent conditions throughout. That never changes.
- **What changes is how the capacity is held.**
  - Unrelated: each thing holds its two alternatives as its own. Each has a pattern of its own. Each can show interference alone. Each could enter a full relationship with some third thing.
  - Fully related: the same capacity is held jointly. Neither has a pattern of its own (0.5 on the scale of result 433). Neither shows interference alone. Neither can enter a second, independent, full relationship without giving up part of this one (result 498).
  - Unrelated again: as at first.
- **So yes, something is meaningfully occupied and released**, and it can be told by two tests on a party alone: whether it shows interference by itself, and whether it is free to be fully related to something else.
- Nothing is used up. What was held severally was held jointly for a while.

**568. Four quantities.** *(Definitions)*
- **Total capacity:** the independent alternatives an arrangement has. Fixed by what it is.
- **Occupied capacity:** how much of that is held jointly with other things.
- **Available capacity:** the remainder, held as its own. This is what a new independent relationship needs.
- **Ability to sustain simultaneous activity:** how much can be going on at once. A rate, not an amount.
- The first three are shares of one fixed number. The fourth is different in kind.

**569. Could an arrangement exhaust its ability to sustain further relationships without exhausting its possibility?** *(Deduction)*
- **Yes, and in two different ways.**
  - *By occupancy.* A thing wholly bound up has every alternative still open, and nothing available for a further independent relationship (result 498). Its possibility is intact; its ability to take on more is gone.
  - *By rate.* Under the rules the rate at which a pattern turns is its energy (R30), and energy is conserved (R48). Every interaction that goes on has an energy of its own (R75). So an arrangement with a fixed store of energy can sustain only so much activity at once. *(Does not follow. Exchange 85, result 578: there is no least energy per interaction, and interaction energies need not be positive.)* Established physics has a limit of this kind on how fast any arrangement can change (from memory; not derived here). This is a limit on **simultaneous activity**, separate from how many alternatives there are.
- The second is the nearer to "drawn upon and returned": each turn returns to where it began, nothing is consumed, and how much turning can go on at once is finite.
- Neither way forces anything (result 499).

**570. Is there anything requiring a source?** *(Deduction)*
- Under the existing rules, **no.** A relationship's occupancy is a share of its parties' own capacity. Its activity is its own turning, at the rate of its own energy. Nothing drains, so nothing needs replenishing.
- A source would be needed only on the fourth reading, which the rules exclude.
- So the question of parties against place, as the source of upkeep, does not yet arise. Left unchosen, as Allen directs.

**571. "The pattern is the relationship."** *(Deduction)*
- Allen's earlier statement. Have we been assuming a distinction between a pattern and the activity that sustains its relationships, which his picture does not require? **Yes, I have, and the rules do not require it either.**
- In the rules a relationship is not a thing held in place by something else. It **is** the joint pattern: the arrangement of the alternatives of several things together. And a pattern is not a still arrangement. It turns. Its turning is what it is to be that pattern over a duration (R30).
- So there is no separate activity that sustains a relationship. The relationship's going on and its being sustained are one thing. *(Overstated. Exchange 85, result 577: I ran existence, turning and maintenance together. A relationship can exist with nothing whatever going on in it.)*
- My distinction in result 496, a link that "persists with no activity" against a binding that is "an interaction that goes on", was drawn too sharply. Both are patterns turning. They differ in whether the members pass possibility between them and whether there is an energy of interaction, and so in **how** they turn. Not in whether anything is happening.
- On this reading Allen's sentence is not an additional claim. "Maintaining a relationship is itself an ongoing physical activity" says what a pattern is.
- And conservation of possibility (R95) has a reading the rules already give. If the amount of possibility is the number of independent alternatives an arrangement has, then it never changes: not under reversible change (result 560), and not under commitment, which changes which alternative is actual and not how many the thing has. What changes is how it is held: as a thing's own, jointly, or settled. "Possibility returns, and its total amount remains unchanged" is then true by the rules, while history, which is not an amount of possibility, accumulates. Offered as a reading. Not adopted.

**572. Exhaustion would not establish commitment.** *(Correction; Allen's)*
- I wrote in result 563 that if upkeep drew on something finite, "something would have to give", and listed that as making commitment necessary. **That does not follow.** It would establish that something must change.
- What else could change, all without any alternative being excluded:
  - **relationships weaken:** the members' conditions come to depend less on each other. Reversible;
  - **relationships cease:** undone, or handed on (result 433). Reversible;
  - **redistribution:** capacity held with one partner comes to be held with another. Reversible;
  - **further relationships fail to form:** an interaction that would have made one leaves the parties as they were. Nothing in the rules obliges a relationship to form.
- Every one of these is open to a world of pure possibility. So exhaustion, even if it occurred, would not distinguish that world from one in which things become actual.

**573. What, specifically, would require the exclusion of alternatives?** *(Deduction)*
- All the changes in result 572 **rearrange** how a fixed number of distinguishable conditions is held. None reduces that number.
- A commitment is the one change in our rules that does something else: it brings conditions together that reversible change must keep apart, with total odds kept (results 510, 523).
- So exclusion is specifically required only where **the number of distinguishable conditions available must fall, or is smaller than the number arriving, and there is nowhere else for the difference to go.** That is a shortage of room for distinguishable alternatives. It is not a shortage of room for relationships, and not a shortage of activity.
- Applied to upkeep: upkeep would force exclusion only if what it drew upon were **that very room**. If sustaining relationships shrank the number of distinguishable conditions available, reversible continuation would in time be impossible and only exclusion could go on. If it drew on anything else, energy or time or capacity for further relationships, things would slow, weaken or cease, and nothing would need to become actual.
- Nothing in the rules makes that room shrink (result 560).

**574. Does sustaining patterned possibility impose a physical requirement?** *(Summary)*
- **Yes, two, both already in the rules:**
  1. it occupies capacity: what is held jointly is not held severally;
  2. it is activity at a rate: a pattern turns at the rate of its energy, and only so much can go on at once.
- Both are met for ever by change that can be run backward. Capacity is rearranged and never lost. Turning returns and consumes nothing.

**575. Could that requirement distinguish a world of pure possibility from one in which things become actual?** *(Assessment)*
- **Not as the rules stand.** A world of pure possibility meets both requirements indefinitely.
- **The one kind of requirement that could:** a requirement that change which can be run backward cannot meet. There is exactly one such thing in our rules: fitting more distinguishable conditions into fewer. Any physical requirement that comes to that, a region whose room is bounded whatever enters, a meeting place with fewer ways on than independent patterns arriving, a room that shrinks as it is used, would be met by a world with commitment and not by a world without.
- So the last several exchanges reduce to one statement: **commitment is necessary, and not merely permitted, exactly where more must go into less and nothing else can take the difference.** *(Too strong. Exchange 85, result 579: what would be necessary there is an irreversible loss of distinctions. That one alternative becomes actual is a further claim.)* Whether there is any such place is not established. Three candidates are on the table (result 563, items 2 to 4, with item 1 now restated as: upkeep that shrinks the room).
- This does not decide Allen's premise. It says what would have to be true of the world for becoming actual to be something possibility cannot do without.

**576. Attempts to break.** *(Deduction)*
- **Is reading 3 only a redescription of turning?** As the rules stand, yes: "drawn upon and returned" fits a turn exactly. If Allen means an exchange with something outside the pattern, that would be more than turning and would need a partner in the exchange.
- **Is the "ability to sustain simultaneous activity" really finite?** It rests on energy being finite and conserved and on a borrowed limit on rates of change. Within our rules: R30 and R48.
- **Does commitment conserve "the number of alternatives"?** The thing has as many after as before; its pattern is narrower. If "possibility" means the pattern's openness, a commitment reduces it and later change restores it. If it means the number of alternatives, nothing changes. Two readings of R95; both kept.
- **Could weakening or ceasing be excluded, leaving commitment?** Only by a rule that forbids relationships to be undone. That is close to "every fact leaves a permanent mark", applied to relationships. Not in the rules.
- **Have I dismissed upkeep?** No. In its weakest form it is on trial and consistent. What was wrong was my reading consumption into it, and my inference from exhaustion to commitment.

---

## What is meant by possibility (exchange 85)

The search for places where more must go into less is paused. Conceptual only: no calculation, mechanism, threshold, constant, web or formalisation. Possibility is not assumed to be a substance, a quantity, a resource, a mathematical space or a conserved amount, and none of those readings is ruled out.

### Three challenges from GPT

**577. Does the turning of a pattern establish that maintaining its relationships is an ongoing activity? No.** *(Deduction; corrects results 566 and 571)*
- GPT's case: two like things sharing the alternatives "A higher, B lower" and "A lower, B higher". Both alternatives have the same total energy. The whole turns. The relationship between the two alternatives never changes, and the interaction that made it can be switched off.
- Three things I ran together:
  - **existence:** the relationship is there;
  - **turning:** the whole pattern turns at the rate of its total energy. Where every alternative turns at the same rate this makes no difference to anything within the pattern (result 229);
  - **maintenance:** something being done to keep the relationship as it is.
- In GPT's case there is existence and turning and **no maintenance whatever.** Nothing is going on in the relationship. So turning does not establish that a relationship is an activity.
- What the rules do support in R94: that a relationship **requires possibility**, in the sense that it takes up capacity in its parties (result 567). What they do not establish: that it is **an ongoing physical activity**. They permit that, in an interaction that goes on. They do not require it.
- My statement in result 571 that "maintaining a relationship is what a pattern is" is withdrawn. Allen's sentence remains a claim the rules neither contain nor exclude.

**578. What limitation on simultaneous activity follows from our rules?** *(Deduction; corrects result 569)*
- I said a fixed store of energy limits how much activity can go on at once. **That does not follow.** As GPT says: nothing in our rules sets a least energy for an interaction, and the energies of interactions need not all be positive, so a finite total does not bound their number.
- What does follow, and it is less:
  - **a limit on independent full relationships per party**, through occupancy (result 498). That limits relationships, not activity;
  - **a limit on how fast a pattern can come to differ from itself**, set by how different the rates of turning of its alternatives are (R14, R30). That limits a rate, given the pattern, and not how many things go on together;
  - **a limit on how far an influence reaches in a given time** (R79, provisional).
- No limit on the number of simultaneous interactions follows from the rules. Result 568's fourth quantity, "the ability to sustain simultaneous activity", has no definite meaning under them yet.

**579. Irreversible loss, exclusion and actualization.** *(Deduction; corrects result 575)*
- Three different things:
  - **irreversible loss:** a distinction, or a relationship between alternatives, is destroyed and cannot be recovered. Nothing need be selected;
  - **exclusion:** some alternatives are no longer available;
  - **actualization:** one alternative is what happened.
- They come apart:
  - exclusion without actualization: walls that remove alternatives (results 268–270). Nothing has happened;
  - irreversible loss without exclusion: a relationship between two alternatives lost for good, both alternatives still available with their odds;
  - actualization brings exclusion of the other alternatives. Allen keeps open whether it is more than that.
- **Could a fundamentally irreversible change destroy distinctions without making one alternative actual? Conceivably, yes.** A world in which patterns simply lose relationships for good, by law, with no selection of anything, is not contradictory. What it leaves would be a pattern that is not definite, with no partner holding the remainder and no fact behind it. Our rules have no such thing (a pattern that is not definite is, in them, either bound up with something else or a description of unsorted facts). But that is a feature of the rules, not a proof.
- So result 575 claimed too much. Where reversible continuation is impossible, what is necessary is **an irreversible loss of distinctions.** That the loss takes the form of one alternative becoming actual is a further step. Within our rules commitment is the only irreversible change there is, so the two coincide there. That is because of what the rules contain.
- And, as before, the unsorted odds are the same either way (results 418, 422). The difference is that in one case something happened.

### Possibility itself

**580. Allen's own statements.** *(Collected from START_HERE and this record)*
- "A pattern is a way possibility is organized."
- "Even if there were no particles, no places and nothing happening anywhere, I think there could still be possibility." A "pre-thing".
- Absolute possibility: "no form, relationships, space, time or becoming." Later: "Absolute possibility has no differentiation."
- "I picture possibility as conserved … I don't yet know what conservation could mean here, whether there is an amount to count".
- "By conservation I mean that becoming actual doesn't consume underlying possibility. Possibility returns. History accumulates."
- "I do not yet know whether 'returns' is the correct description, or whether possibility was ever consumed in the first place."
- "if a place is over capacity with possibility it commits"; "maintaining a relationship is itself an ongoing physical activity requiring possibility".
- "Possibility supplies the structure of what can happen."

**581. How many distinguishable alternatives does absolute possibility have?** *(Deduction)*
- **The question does not apply.** An alternative is one of several that differ. Where there is no differentiation there is nothing to tell apart and so nothing to count. The answer is not none, not one, and not without limit.
- One could say "one, undivided". But then becoming patterned would turn one into many, and that is exactly what change that can be run backward cannot do (result 560). So either becoming patterned is not a change of that kind, which Allen has left open, or "one" was the wrong thing to say.
- So a count of alternatives begins only with differentiation. **It is a feature of patterned possibility.**

**582. Both my readings of "possibility" are properties of patterned possibility.** *(Deduction; Allen's suspicion confirmed)*
- I offered: the number of alternatives; the openness of the pattern. By result 581 neither applies before differentiation. Each describes how possibility is patterned. Neither measures possibility itself.
- The same is true of every item on Allen's list:

| | a feature of |
|---|---|
| the number of distinguishable alternatives | a pattern |
| the number of alternatives remaining open | a pattern, given what is actual |
| their odds | a pattern |
| the relationships between them | a pattern |
| the capacity to sustain those relationships | the things a pattern is of |
| the structure that determines what can happen | a pattern and the laws |
| the ability to become actual | **not obviously a feature of a pattern.** The nearest of the seven to possibility itself |

- So everything we have counted, conserved or found limits on in this investigation belongs to patterned possibility. We have not been measuring possibility itself at any point.

**583. Do Allen's statements have one common meaning?** *(Deduction)*
- **Not if "possibility" means the same in each.** *(Withdrawn, exchange 86, result 589. Allen: the statements are not inherently contradictory under one meaning. They speak of what exists, how it is organised and how it is available.)* The words are used in at least four senses:

| sense | what it is | statements that use it |
|---|---|---|
| **the ground** | what there is before any differentiation; what a pattern is an organisation *of* | "precedes differentiation"; "becomes patterned"; "underlying possibility" |
| **openness** | the alternatives of a pattern that are still open | "returns"; "is drawn upon" |
| **room** | how much an arrangement or place can accommodate or sustain | "requires possibility"; "over capacity with possibility" |
| **what can happen** | the structure of what is possible | "supplies the structure of what can happen" |

- Taken in one sense throughout they conflict:
  - **"conserved", "drawn upon" and "returns".** If it is conserved it never went. Allen has noticed this himself: "whether possibility was ever consumed in the first place".
  - **"requires possibility" and "becoming actual doesn't consume underlying possibility".** A thing that is required and occupied behaves like a resource. A thing that cannot be consumed does not.
  - **"over capacity with possibility" and "no … space".** An amount at a place presupposes places. Absolute possibility has none.
- **They are consistent on a two-level reading:**
  - *possibility itself:* the ground. Not differentiated, not counted, not consumed by anything becoming actual;
  - *its patterning:* alternatives, openness, odds, relationships, room. This is what narrows when something becomes actual and widens again, what is occupied and released, what has structure.
  On that reading "conserved" is said of the first level and "drawn upon", "returns" and "requires" of the second.
- That reading is permitted by Allen's statements. It is not forced by them. "A pattern is a way possibility is organized" is the sentence that most supports it.

**584. Could differentiation increase the number of alternatives without increasing the amount of possibility?** *(Deduction)*
- **Yes, if the number of alternatives is a feature of the patterning.** Dividing something into more parts gives more parts and no more of it.
- That holds whether or not possibility has an amount. If it has none, there is nothing to increase. If it has one, the number of alternatives is not it.

**585. Could a commitment reduce the alternatives currently open without destroying any possibility itself?** *(Deduction)*
- **Yes, on the same reading.** A commitment changes the patterning: fewer alternatives are open, in that case, for the time being. It does nothing to what is patterned.
- And under our rules even the patterning loses nothing lasting: the thing has as many alternatives as before, and later change opens them again (results 365, 571).
- This is what Allen said at the start: "becoming actual doesn't consume underlying possibility." On the two-level reading that sentence is not a conservation law about an amount. It says that the second level's narrowing does not touch the first.

**586. What, then, have we been trying to conserve?** *(Accounting)*
- Three different things in this record have been called conservation, and **none is possibility itself:**
  1. **total odds** (R14): the odds over a complete set of alternatives total one;
  2. **what passes from place to place** (R48): energy and the like;
  3. **the number of independent distinctions** (result 560): unchanged by change that can be run backward.
- Each is a feature of patterned possibility.
- Which is nearest to what Allen meant? His own gloss is negative: becoming actual **does not consume** it. Two of the three say something of that kind: after a commitment the odds again total one (noted as a maybe in exchange 13, Q33); and the thing has as many alternatives as before. Neither says there is an amount of possibility that is kept.
- So "possibility is conserved" may not be a statement that some quantity stays the same. It may be the statement that **possibility is not the kind of thing that is used up.** Those are different, and only the first needs an amount.
- Allen asked that conservation of possibility be kept distinct from conservation of odds. On this analysis they are distinct: the second is a fact about patterns; the first, if it is a fact, is about what patterns are patterns of.

**587. What the premise and the statements require, permit, and where they may be inconsistent.** *(Summary)*
- **Require:**
  - that possibility itself be distinguished from its patterning, since absolute possibility has none of the features by which a pattern is described;
  - that becoming actual does not diminish it;
  - that patterned possibility has structure and relationships with nothing actual.
- **Permit:**
  - possibility as not a quantity at all;
  - possibility as a whole that patterning divides, in which case the odds are shares of it. This reading would make conservation of possibility and conservation of odds one thing, which Allen has asked be kept apart. Noted, not adopted;
  - possibility as having an amount of some other kind. Nothing in the record says what.
- **May be inconsistent,** unless the two levels are kept apart: "conserved" with "drawn upon" and "returns"; "requires possibility" with "is not consumed"; an amount "at a place" with a ground that has no places.
- **One consequence for the capacity question.** Every capacity we found is a count of alternatives, which is a feature of patterning. "A place over capacity with possibility" is then about patterned possibility exceeding the room its own patterning provides. It is not about possibility itself running out or overflowing. Whether that is what Allen meant on 25 December is for him to say.

**588. Attempts to break.** *(Deduction)*
- **Is the two-level reading just the premise restated?** It is in START_HERE ("A pattern is a way possibility is organized"; absolute against patterned). What is added is the observation that every quantity in this record belongs to the second level. Not a result.
- **Does "the ground" smuggle in a substance?** Allen: "Possibility can't fill a sail." The reading needs only that a pattern be a pattern *of* something. It does not say what kind of thing.
- **Could possibility itself have a measure we have not found?** Nothing excludes it. Nothing in the rules supplies one.
- **Is "the ability to become actual" really outside patterning?** The rules place no such ability in any pattern: they fix what a commitment does and nothing that makes one occur (result 418). So it is the one item on the list that the patterned level does not account for. That fits its being the part of the premise that is still primitive.
- **Has result 579 reopened whether CO needs commitment at all?** It has shown that "something irreversible" and "something becomes actual" are different claims. The premise asserts the second.

---

## Possibility, differentiation, constraint and actuality (exchange 86)

Conceptual, at the level of the original ontology. No mechanism, threshold, calculation or formalisation. No first pattern is assumed to have occurred in time.

**589. Allen's statements do not conflict under one meaning.** *(Correction; Allen's. Withdraws the claim in result 583)*
- Allen: "Something can be conserved, drawn upon, returned, occupied and required for an ongoing activity without being consumed."
- He is right. A hall can be booked, used and released; it is required for the meeting, occupied during it, and no less a hall afterwards. My "if it is conserved, it never went" confused **being there** with **being available**.
- Three aspects of one thing, in Allen's words:
  - **what exists:** said of it by "conserved", "precedes differentiation", "is not consumed";
  - **how it is organised:** "becomes patterned", "supplies the structure of what can happen";
  - **how it is presently available:** "drawn upon", "returns", "occupied", "required".
- So what result 583 found was that the statements speak of different aspects. It did not show that the word changes meaning. The "two-level reading" is one way of keeping the aspects apart, and not the only one.
- What remains are not contradictions but choices the statements leave open (result 591).

**590. Three readings of how possibility and patterning stand to each other.** *(Definitions, Allen's)*
1. All possibility is patterned, and its underlying nature remains possibility.
2. Some possibility is patterned while some remains undifferentiated and available.
3. Patterning does not divide possibility into portions. It describes how possibility relates to itself.
- The first and third are compatible with each other. The second is the one that differs: it has a reserve.

**591. Do Allen's statements favour any?** *(Reading of the record)*

| statement | leans toward |
|---|---|
| "A pattern is a way possibility is organized" | 1 and 3 |
| the pattern is the relationship | 3 |
| "drawn upon and returned, possibly in a one-to-one exchange" | 2: there is something to draw from, in units |
| "The universe could lose its ability to maintain relationships before it actually runs out of possibility" | 2, or any reading that separates possibility from the ability to organise it |
| "I can imagine all becoming eventually ceasing, with only absolute possibility remaining" | absolute and patterned as two conditions of one thing: 1 or 3 |
| space as the relationships "through which possibility passes" | possibility is not the same as its relationships: 1 or 2 over 3 |
| "Even if there were no particles, no places … there could still be possibility" | none in particular |

- **No reading is favoured clearly.** The sentences about organisation lean to the first and third. The sentences about drawing and running out lean to the second.
- A difficulty for the second, stated not as a refutation: "some" and "the rest" divide possibility into a patterned part and an unpatterned part. That is itself a differentiation, and it needs a sense of how much. So the second reading carries the strongest form of conservation with it (result 593), and it must say how an undifferentiated reserve, which has no place or time, is "available" to anything in particular.

**592. What would distinguish them.** *(Deduction)*
- **Logically.** On the first, absolute possibility is not present alongside patterns; it is a condition the whole could be in. On the second it is present now, as a reserve. On the third there are no portions at all, so "how much" is not a question about possibility, only about how it relates to itself.
- **Physically.**
  - *The second* allows what the other two do not: **independent alternatives that were not there before**, with no fact to account for them. Under our rules change that can be run backward keeps the number of distinctions (result 560). A reserve could add to it. So a closed arrangement whose number of independent alternatives grew, with nothing committing, would favour the second. It would also allow a limit on how fast the reserve can be drawn.
  - *The first* makes the patterned world closed: everything that can be open already is, in some organisation.
  - *The third* predicts limits of exactly the kind we have found: what is related one way is to that extent not free to be related another way (results 498, 567). Those limits need no amount of anything. They are what it is for one thing to relate to itself in incompatible ways.
- **As the rules stand, the third is the nearest fit:** every capacity we have met is a sharing-out of relationship, and none is an amount of stuff. That is a fit with rules we wrote, not evidence about the world.

**593. Three strengths of conservation.** *(Allen's distinction)*

| | what it says | Allen's statements | needs an amount? |
|---|---|---|---|
| cannot be extinguished | there is always possibility | suggested: possibility with nothing else; absolute possibility remaining at the end | no |
| cannot be consumed by actualization | becoming actual leaves it undiminished | **required:** "By conservation I mean that becoming actual doesn't consume underlying possibility" | no |
| a measurable amount is conserved | some quantity stays the same | a stronger conjecture, kept open | yes |

- The first two hold on all three readings.
- The third is not excluded by our not having identified the quantity. Candidates the rules already contain, none adopted: the whole of the odds; the number of independent distinctions. The second reading of result 590 most needs the third strength. "A one-to-one exchange" also presupposes it.

**594. Possibility inexhaustible, the ability to organise and sustain it limited.** *(Deduction; bears on the December intuition)*
- **This is coherent, and it is what the rules show.** Every limit we have found is a limit of an arrangement: how much of a thing is held jointly (result 567); how many ways on a place has against ways in (result 533); how many alternatives a confined thing has at a given energy (result 559). None is a limit on possibility.
- It is also what Allen said on 21 December: "The universe could lose its ability to maintain relationships before it actually runs out of possibility."
- On this reading "a place over capacity with possibility" has one consistent meaning: more is arriving than that arrangement can organise. The shortage is of organisation, not of possibility.
- And it says where a capacity comes from: **a capacity is a feature of how possibility is patterned.** To be patterned in one way is to be limited in what further can be held in that pattern. That is the next question.

**595. Is patterning already a form of constraint? Yes.** *(Deduction)*
- Absolute possibility has nothing in it to be restricted, since nothing in it is distinct from anything else.
- A pattern has alternatives that differ, standing in relationships. **To be alternatives is already to be conditional on one another:** if this, then not that. *(Withdrawn, exchange 87, result 609. That exclusiveness belongs to what happens, not to the form: a pattern can occupy both routes. Differentiation makes alternatives available. It is not a constraint.)* **To be related is to be conditional across things:** if this here, then that there.
- So the existence of a pattern does mean that possibilities have been **made conditional upon others**. It need not mean that any has been **excluded**: every alternative can remain open. Restriction lies between the two.
- And a pattern is some pattern and not another. Whether that particularity is itself an exclusion is taken up in result 599.

**596. The six kinds.** *(Deduction)*

| | what is constrained | is any alternative excluded? | has anything happened? | can it be undone? |
|---|---|---|---|---|
| differentiation | alternatives are set against each other | no | no | open (how patterning arises is open) |
| establishing a relationship | one thing's alternatives conditional on another's; some joint combinations absent | no alternative of either party | no | yes |
| binding | a relationship held within a range over time, by energy | combinations outside the range, given the energy | no | yes, given energy |
| confinement | alternatives outside removed by something else | yes, relative to the confiner | no | yes, with the confiner |
| increasing determinacy through accumulated relationships | each thing conditional on very many others; little pattern of its own | none; the whole holds everything | no | in principle; only through the whole |
| commitment | the alternatives that did not happen | yes | **yes** | no |

**597. The common principle: conditional restriction.** *(Deduction)*
- Through the first five runs one thing: **each makes what is possible for something depend on something else.** On the other alternatives; on a partner; on an energy; on a confiner; on a whole.
- Each restriction is therefore **relative**. Remove or include the thing it is relative to and the alternatives are there again. The whole retains all of them. That is why all five can be undone and why none of them is a fact.
- They form a scale of how much is conditional. At its far end is **certainty**: given everything else, only one alternative remains.
- **That far end is not commitment.** Allen: "Certainty isn't actuality. Reducing the available alternatives to one doesn't establish that an event has occurred." However strong, a conditional says "given that, this". It never says "this". The rules already respect this: after a commitment at one place a distant partner can be certain, and nothing has happened there (results 146–150).
- So **commitment is not the limit of the constraint already present in patterned possibility.** Piling up conditions reaches certainty and stops there. This restates in Allen's terms what the research note put as: do not assume a continuum of constraint resolves the measurement problem.

**598. Is commitment a different kind of occurrence, or a particular kind of constraint?** *(Assessment; not decided)*
- **As a constraint it is a particular kind: the one that is not conditional on anything.** *(The phrase is withdrawn, exchange 87, result 610. A commitment can be highly conditional on what preceded it. What I meant was already in results 422–430 and adds nothing to Allen's definition.)* The other five restrict the parts relative to each other while the whole keeps everything. A commitment restricts the whole: what is excluded is held nowhere else (results 510, 573). That is the single physical mark the rules give it.
- **But that does not capture it.** An irreversible loss of distinctions with nothing selected would also restrict the whole (result 579), and it is not a commitment. And the five are features of how things stand, while a commitment is something that occurs. A constraint says what can be. A commitment is that something is.
- So the most that can be said from the rules: **a commitment involves a constraint of a particular kind, the unconditional one, and is not exhausted by it.** Physically the rules show only the constraint. That it is an occurrence is the premise.
- This agrees with what Allen has kept open: "Becoming actual is still part of my premise. I haven't decided that exclusion exhausts its meaning."
- The contrast between conditional and unconditional is close to the contrast between possible and actual with which the premise starts. **It is a restatement, and should not be counted as a result.** What is new is only the placing of the other five kinds on one scale, and the observation that the scale does not reach commitment.

**599. The particularity of a pattern.** *(A difficulty, raised not resolved)*
- A pattern is this pattern and not another. In Allen's division, commitment supplies particularity. So where does the particular form of patterned possibility come from? *(Exchange 87, result 602: I ran two kinds of specificity together. Commitment supplies specificity of occurrence. Specificity of form is a separate matter, and a fourth answer is added: necessity.)*
- Three answers, none chosen:
  - from earlier commitments: the pattern present is partly accumulated history (result 456). That cannot reach all the way down without a first pattern, whose form Allen leaves open;
  - patterned possibility is not one pattern among others: every pattern is included, and particularity enters only with commitment. Then differentiation excludes nothing even at this level;
  - there is a particularity that is not a commitment. Then "some possibilities excluded" would be true of patterning itself, and the sharp line of result 597 would need redrawing.
- No first pattern in time is assumed in any of these.

**600. How the readings of result 590 look in this light.** *(Observation)*
- On the third reading, patterning, relationship and constraint are one notion: possibility relating to itself is possibility being conditional on itself. Absolute possibility is possibility under no condition. "Maintaining a relationship requires possibility" then says that a relationship is possibility in a conditioned state. "Possibility returns" says that conditions lapse.
- On that reading a commitment is the one thing that is not possibility relating to itself. That is either a strength, since it marks commitment off cleanly, or a sign the reading leaves no room for it.
- The first and second readings do not have that consequence.

**601. Attempts to break.** *(Deduction)*
- **Is confinement conditional?** In our calculations the walls were put in from outside. Result 557 required the confiner to be included. Then what is excluded is excluded relative to it.
- **Is differentiation really a constraint, if nothing is restricted?** It restricts nothing by itself. It makes restriction possible. If that is not enough to call it constraint, the scale begins at relationship.
- **Could enough conditions amount to a fact?** Only by an added rule that sufficient certainty is actuality. Allen's premise denies it.
- **Is "unconditional" well defined?** In the rules: no partner and no larger whole in which the excluded alternatives remain. It depends on there being a complete whole to speak of.
- **Is the third reading favoured only because we wrote the rules that way?** Possibly. The rules were built from patterns and relationships, with no reserve, so they could hardly favour the second.

---

## Specificity of form and specificity of occurrence (exchange 87)

Conceptual. No mechanism, calculation, threshold or formalisation. The reserve question stays open.

**602. Two kinds of specificity.** *(Allen's distinction; corrects result 599)*
- **Of form:** a pattern has definite properties and relationships, with its outcome open. "Possibility supplies the structure of what can happen."
- **Of occurrence:** one alternative is what happened. "Commitment supplies the particularity of what does happen."
- In result 599 I treated a pattern's being this pattern as a particularity of the kind commitment supplies, and so found a difficulty. There is none of that kind. A definite form is not a fact that something occurred.

**603. Do the two need the same explanation? No, and they cannot have wholly the same one.** *(Deduction)*
- **An asymmetry.** What happens can shape later form: the crater (R93). Form never supplies what happens: certainty is not actuality.
- **A priority that is not a priority in time.** A commitment is one alternative out of those a form provides. So every occurrence presupposes some form. Specificity of form cannot be supplied entirely by occurrences, whether or not there was a first pattern. Some of it must come from elsewhere.
- So the sources of form are: necessity, law, and inheritance (which includes past occurrences). The source of occurrence is commitment. They overlap only through inheritance.

**604. The four headings.** *(Definitions, Allen's)*
1. Structure required by the consistency of patterned possibility itself.
2. Structure supplied independently as physical law.
3. Structure inherited from earlier arrangements and accumulated history.
4. Particularity supplied by actual occurrences.

**605. What we have established, under each.** *(Accounting, from RULES and RESULTS)*

*Heading 1, and only conditionally.* Results of the form "given these requirements, the structure is not a further choice":

| structure obtained | requirements of a consistency kind | physical premises it also needs |
|---|---|---|
| odds as a square of a total; adding before squaring | total odds kept; a spot's odds depend on its own total; grouping | **contributions have opposites** (R7, a fit to observed cancellation); smoothness |
| two components (one angle) | the present includes how it is changing (from history-independence) | a device acts the same whenever used: presupposes time |
| how pairs combine, with the multiplication of turning arrows | pairs built from members | the same time-shift premise |
| what a commitment does to a linked pair | order of counting makes no difference; a certain answer changes nothing; identical presents behave identically | no signalling: presupposes separate places |
| relationships are shared out (a thing fully related is not free for another) | follows from the pair structure | as above |
| a chance of commitment may depend on the pattern only as odds do | identical presents | no signalling |
| the waiting law | dividing an opportunity changes nothing | equal readiness |
| a route's duration is a sum over its direct steps | independence of how finely the route is described | that routes and durations exist |
| change that can be run backward keeps the number of distinctions | none beyond reversibility | reversibility |

*Heading 2.* Supplied, and not reduced: space and time as the stage; that contributions cancel; the budget for turning; the limit on influence and that no experiment distinguishes states of motion; energy and its conservation; every rule for gravity; the electric field; every constant; the kinds of things there are; the number of dimensions. The gravity, budget and propagation results returned what was borrowed (note 60, section 4).

*Heading 3.* Shown possible in small models, not shown of the world: a succession of commitments builds structured possibility from little (result 452); the particular pattern present can be partly accumulated history (result 456); present constraint can also arise with no commitment at all (result 476).

*Heading 4.* The premise. The rules fix what a commitment does. They contain nothing that makes one occur.

**606. How much has moved from the second heading to the first.** *(Assessment)*
- **Strictly, nothing.** No result rests only on requirements of patterning itself. Every entry in the table needs at least one physical premise. *(Allen, exchange 88: keep two assessments apart, what follows from the ontology itself and how much supplied physics is consolidated once it is adopted. "Conditional necessity and explanatory economy are genuine gains." This line is the first assessment only. See result 614.)*
- **Conditionally, one region:** the general form of how possibilities combine, relate and respond to commitment. Given that possibility's contributions can cancel, and that what is done at one place does not show at another, most of the rest of that form is not a separate stipulation. Perhaps a dozen rules reduce to about four principles and two physical facts (results 389–391, 403).
- **Nothing has moved** concerning space, time, motion, gravity, energy, constants or kinds of thing.
- **And the part that moved is standard physics by another route.** Derivations of the quantum form from a few plain requirements exist in the literature (from memory; no search made). So the movement is real, and it is not new.
- **The conditions that themselves need explaining**, in order of weight:
  1. *that contributions have opposites.* Everything in the first rows hangs on it, and it entered as a fit to observation. Why possibility should be the kind of thing that cancels is not touched;
  2. *no signalling.* It presupposes separate places, which we have not obtained;
  3. *sameness under shift in time.* It presupposes time;
  4. *that a pattern fixes repeatable odds at all* (R5), taken for granted from the start.
- So the necessity found is of the kind Allen warns about: necessary given assumptions that are themselves unexplained.

**607. Which distinctions hold, and which overlap.** *(Deduction)*

| between | does the line hold? |
|---|---|
| 1 and 4 | **cleanly.** Necessity never says which alternative occurs. An occurrence never changes what is necessary |
| 1 and 3 | **cleanly in principle.** What is necessary is the same in every history. What is inherited could have been otherwise |
| 1 and 2 | **movable.** A law is whatever has not yet been shown necessary or inherited. And a result that is necessary given a physical premise belongs partly to each |
| 2 and 3 | **movable.** What is taken for law may be accumulated arrangement. Under our rules commitment changes the pattern and leaves the laws alone, but that is how we wrote them (result 454) |
| 3 and 4 | **one flows into the other.** An occurrence becomes inherited form at once. But not all inherited form came from occurrences |

- So the four are not four independent sources. There are two clean lines, around necessity; two lines that are really a programme of work, around law; and one flow, from occurrence into history.
- **Heading 2 is the remainder.** The original objective, restated in these terms: how much of the second heading can be moved to the first or the third.

**608. What a claim of necessity would need.** *(Observation)*
- "Required by patterning itself" means nothing until it is said what patterning itself requires. Candidates from the record, not adopted as a list:
  - there are distinguishable alternatives, in relationships (Allen's definition);
  - the same pattern described in two ways behaves in one way (order of counting, fineness of description, dividing an opportunity, grouping);
  - the present pattern carries everything that can still matter;
  - something happens out of a complete set of alternatives, so the odds total one.
- Those are the requirements in our derivations that look like consistency and not like physics. Whether any of them is physics after all is open. History-independence was entered as "Physical; or part of what 'pattern' means".
- A limit on what necessity can give: only what is the same everywhere and always. Anything that differs from case to case must be inherited or occur. And where several forms are all consistent, necessity does not choose between them.

**609. Differentiation is not constraint.** *(Correction; Allen's. Corrects results 595–597)*
- Allen: "Differentiation can make alternatives available that didn't previously exist as distinguishable alternatives. A relationship can subsequently constrain their combinations."
- I put differentiation on the scale of constraint by saying that to be alternatives is to be conditional on one another: if this, then not that. **That imported occurrence into form.** Alternatives exclude one another as things that happen. As form they stand together: the pattern occupies both routes.
- So there are two different things in a pattern:
  - **differentiation opens:** it makes alternatives there are to be had;
  - **relationship conditions:** it makes what is open for one depend on another.
- The scale of conditional restriction (result 597) begins at relationship. Differentiation is not on it. Nothing in this reduces possibility: result 584 already had differentiation increasing the alternatives.
- The conclusion of result 597 is unaffected: the scale ends at certainty, and certainty is not actuality.

**610. "Unconditional constraint" adds nothing to the original definition.** *(Correction; Allen's)*
- Allen: "a commitment can be highly conditional upon what preceded it. What is unconditional is that once something has happened, its having happened is no longer an open question."
- My phrase was wrong in one way and empty in another.
  - *Wrong:* it suggested a commitment depends on nothing. It depends on the pattern, the interaction and everything before it.
  - *Empty:* what I meant was that the alternatives which did not happen are not held anywhere else, in a partner or a larger whole. That was already established (results 422–430: exclusion is the one thing the rules leave to a fact alone; recovery 100% against 52%). And it is what "it happened, whether anybody knows it or not" says.
- The phrase is withdrawn. Allen's definition stands as it was, with that earlier result as its one physical mark under our rules.

**611. The reserve.** *(Deduction; kept open)*
- Allen: would a reserve that is available to particular things or places already be patterned to that extent?
- **Yes.** "Available here and not there", or "to this and not that", is a difference between places or things in what is open to them. That is differentiation and relationship. Such a reserve is patterned possibility: it is part of what a place or thing is, namely its capacity.
- So the second reading (result 590) divides:
  - **a reserve available to particular things or places:** already patterned. It is not absolute possibility held back. It is what we have been calling the capacity of a place or arrangement, and it agrees with Allen's third reading of a future place: the capacity for a further relationship belonging to present possibility;
  - **a reserve available to nothing in particular:** undifferentiated, and so with no portions and no location. The only thing it could mean is that differentiation is never exhausted: there can always be further alternatives. That is not a stock. It is result 594 again: possibility inexhaustible, organisation limited.
- **Why it matters for absolute against patterned.** It tells against picturing them as two stocks side by side, since anything that stands in a relation to particular things is on the patterned side. It fits "two conditions of the same underlying thing". It does not settle it.
- A reserve of the first kind would still be physically distinguishable from none: independent alternatives could become available at a place with no fact behind them (result 592).

**612. The central question.** *(Assessment)*
- *Might the specificity of patterned possibility arise in part from necessity, while the specificity of what happens arises through commitment?*
- **It is coherent, and the two clean lines of result 607 are what make it so.** Necessity and occurrence cannot do each other's work. Form can be partly necessary without any occurrence being so, and Allen's "certainty isn't actuality" guarantees that.
- **Evidence so far: partial and conditional.** One region of form, how possibilities combine and respond, follows from few requirements once two physical facts are granted. Nothing else has moved.
- **What would make it substantial:** showing that one of the physical premises is itself required by patterning. The first candidate is cancellation: is there a reason that possibility, once differentiated and related, must have contributions that can oppose? We have never asked that. It was fitted in exchange 2.
- **What it cannot do alone:** account for anything that varies. That is left to inheritance and occurrence.
- So the picture in full: form from necessity where that can be shown, from history where it varies, from law where neither has been shown; occurrence from commitment. The honest size of the first part today is small.

**613. Attempts to break.** *(Deduction)*
- **Is the priority of form over occurrence (result 603) a first pattern by another name?** No time is involved. It says only that "which one" presupposes "of which". But it does mean history cannot be the whole account of form.
- **Is heading 1 empty, since every derivation needs a physical premise?** As things stand, strictly yes. It is a target, not an achievement.
- **Are the "consistency" requirements really physics?** Possibly all of them. A world in which fineness of description mattered is conceivable.
- **Does separating form from occurrence make commitment idle?** The same doubt as note 60, section 7: if form does everything detectable, the second primitive has no law of its own. Unchanged by this exchange.

---

## Cancellation (exchange 88)

Allen: investigate whether opposition is "a requirement of the way patterned possibility can change while remaining possibility", not an observed feature supplied at the beginning. Observed interference is set aside throughout. The earlier formalisation and the inertia paper were not consulted. Reserve and capacity stay open. Check: `WORKSPACE/checks/opposition_from_reversal.py`.

**614. Two assessments of progress, kept apart.** *(Allen's direction)*
1. What follows from the ontology itself.
2. How much independently supplied physics can be consolidated into fewer principles once the ontology is adopted.
- Allen: "Conditional necessity and explanatory economy are genuine gains, even where the remaining principles are themselves unexplained. Consilience remains central to the objective."
- Result 606 answered the first and understated the second. On the second: about a dozen rules of combination and response reduce to about four principles and two physical facts. That is a real gain of economy. This exchange bears on one of the two facts.

**615. The arrangement.** *(GPT's, relayed by Allen)*
- Possibility can spread among alternatives with nothing becoming actual. The spreading can be completely reversed.
- A device has two entrances and two exits, a and b. Either entrance gives equal odds at the exits.
- Reversed, a pattern that entered at 1 returns entirely to 1; likewise for 2.

**616. Something other than odds must be carried.** *(Deduction)*
- After the device the odds are the same whichever entrance was used. The reversed device is one fixed device. It must send one pattern to entrance 1 and the other to entrance 2.
- So the two patterns differ in something that is not their odds, and by candidate requirement d it is carried in the present pattern.
- The only things at the exits are a and b. So what differs is **how a and b stand to each other**: a relationship between the two open alternatives, of at least two kinds. Call them R1 and R2.
- This needs only that the distinction is kept and that reversal is by a fixed device. It says nothing yet about cancelling.

**617. Reversibility does not follow from nothing becoming actual.** *(Deduction)*
- Three grades: distinct patterns stay distinct; some device undoes the change; that device is of the same kind and is itself undone by the first.
- None follows from "nothing became actual". Possibility that spread and lost its distinctions for good, with no fact, is conceivable (result 579). It would be spreading with ordinary positive shares, and nothing in it would need to cancel.
- Nor do Allen's four candidate requirements give it. Requirement d says a difference is carried in the present. It does not say the difference survives change.
- What would give it: **a difference capable of having consequences is not lost unless something happens.** That is close to Allen's supposition that direction in time comes only from commitments (R89): if possibility alone could lose distinctions, there would be a direction with no commitment. It is a fifth statement, not among the four.
- So reversibility here is a supposition with a reason in the ontology, not a consequence of it.

**618. Ordinary positive contributions fail.** *(Calculation and deduction)*
- If a pattern is nothing but non-negative shares over the alternatives, and devices pass shares along, then a rule that spreads has no reverse that also passes non-negative shares. On a grid of 441 forward rules, the only ones with such a reverse are the two that spread nothing.
- The equal-odds device is worse: both entrances give the same shares, so there is nothing to reverse.
- Directly: the wrong entrance must receive nothing. A total of shares that cannot be negative is nothing only if every share is nothing.
- Excluded by: spreading, with reversal.

**619. Each exit alone must lead back to both entrances.** *(Deduction)*
- Exit a by itself is a possible pattern: a commitment at the exits would leave it, or a wall at b. So it can enter the reversed device.
- Where does it go? Not to entrance 1 alone: the forward device sends entrance 1 to the spread pattern R1, not to a, and the two devices undo each other. Not to entrance 2 alone, likewise. If 1 and 2 are all the alternatives there, it goes to a pattern open at both.
- The same for b.
- So: **a alone gives odds at entrance 2. b alone gives odds at entrance 2. The pattern from entrance 1, which is open at a and at b, gives none.**

**620. That is opposition, in the sense that matters.** *(Deduction)*
- A spread pattern is not "a or b, we do not know which". If it were, the odds at entrance 2 would be the average of what a alone and b alone give, 0.5 in the smallest case. It is nothing. *(Exchange 89, result 627: without further symmetry the ignorance reading gives only some wrong value, not 0.5 in particular.)*
- If the spread pattern's behaviour is made up from what its alternatives would do alone, together with their relationship, then what comes to entrance 2 by way of a and what comes by way of b are each something and together nothing. **They oppose.**
- And the relationship of result 616 is what decides it. Under R1 the two ways annul at entrance 2 and reinforce at entrance 1. Under R2 the reverse. So the retained distinction and the capacity to cancel are the same thing: R1 and R2 are opposite relationships between a and b.
- No rule of adding numbers was used. This is cancellation as a fact about odds: two ways, each of which alone leads there, together do not.

**621. From opposition to numbers that add.** *(Deduction)*
- To represent this by contributions with signs that add, and odds got from the total, one more thing is needed: that the contributions of the alternatives combine by addition (our R19 and the grouping clause). Not obtained here.
- Granted that, the smallest case needs two signs (check, part E: parts 0.5 and −0.5 at the wrong entrance). Whether more than two are needed, angles, is a question about other devices and is not touched.
- So what is obtained is: something not classical. Not yet the particular form.

**622. The rivals, and exactly what excludes each.** *(Deduction; check parts A–D)*

| rival | does it work? | what excludes it |
|---|---|---|
| ordinary positive contributions | no | spreading with reversal (result 618) |
| a hidden internal alternative (a coin, open half and half) | **yes, with no cancellation** | that the entering pattern has nothing else open. In each single case nothing spreads: exit a with coin 0 goes back to entrance 1 alone |
| a retained label of the entrance | no | the reversed device must itself be reversible: exit a with label 1 goes to entrance 1, and forward again gives a or b. Also it is four conditions against two |
| relationships with nothing resembling opposition | no | result 620: given that each exit alone is a permitted pattern, the relationship must decide whether two ways annul |
| the spread patterns as two further alternatives (four conditions re-labelled) | **yes, with no cancellation** | that a and b are all the alternatives there: a thing whose exit question has two answers has no more than two perfectly distinguishable patterns |
| nonlinear rules of combination | result 620 survives; result 621 does not | nothing here excludes them. Addition is a separate assumption |
| reversible arrangements that never cancel | they are re-labellings | that there is spreading from a pattern with nothing open |

- Two rivals survive unless something is stipulated: the hidden coin and the four conditions. **Both are worlds in which nothing ever spreads.** What looks like spreading is an alternative that was open, or unknown, beforehand, or a condition that was definite all along.
- In both, an open alternative behaves exactly as a settled one that is not known. The distinction between possibility and unknown fact does no physical work in them.

**623. The weakest conditions I can justify without observed interference.** *(Summary)*

| | condition | where it comes from |
|---|---|---|
| A | **genuine spreading:** a pattern with nothing open comes to have two alternatives open, with nothing becoming actual | Allen's supposition; close to what "possibility" is meant to be if it differs from unknown fact |
| B | **reversal:** by a fixed device, itself reversible | supposition; reason in R89 (result 617). Not from the four requirements |
| C | **no alternatives beyond those named:** two each side; a pattern certain to be found at one alternative is that alternative's pattern | a stipulation about the count. Not derived |
| D | **each spread-over alternative is a permitted pattern by itself** | from the premise: a commitment among the alternatives is possible and leaves a pattern |
| E | **a spread pattern's behaviour is made up from its alternatives and their relationship** | an assumption; near our R19 |
| F | **contributions add** | an assumption; R19 and grouping |

- A, B → something besides odds is carried, a relationship (result 616).
- A, B, C, D → a spread pattern is not ignorance of which alternative; two ways that each lead somewhere can together not lead there (results 619–620).
- + E → contributions that oppose.
- + F → signed numbers.

**624. The two necessities Allen asks to be kept apart.** *(Deduction)*
- **Retaining a distinction:** follows from B alone, with requirement d.
- **Representing it through contributions that can cancel:** needs A, C, D and E as well.
- But they are not two separate things in the end. Given A–E the retained relationship is the thing that decides whether ways annul or reinforce (result 620).

**625. Where this stands on the two assessments.** *(Assessment)*
- **From the ontology itself:** not obtained. A is near the premise and D follows from it. B has a reason in one of Allen's suppositions. C and E are not from the ontology.
- **Consolidation:** a gain. Opposition entered in exchange 2 as a fit to observed cancellation (R7). It can now be stated as a conditional consequence: **if possibility spreads from a definite pattern and that can be undone, and nothing is hidden, then ways must be able to oppose.** The observed fact is no longer needed to motivate it.
- And a point for the ontology that I did not expect: **the rivals that avoid opposition are exactly the worlds in which possibility is indistinguishable from unknown fact.** So opposition is what a world needs in order for "open" to differ from "settled but not known" while change stays reversible. That is close to the distinction CO starts from.
- **Standard by another route.** That reversible change between definite conditions separates this kind of theory from one of ordinary chances is a known result in the literature on deriving quantum theory from plain requirements (from memory; no search). And what is obtained is the non-classical kind in general, not the particular theory.

**626. Attempts to break.** *(Deduction)*
- **Is A assumed in order to get the answer?** It is what Allen supposed. But the hidden-coin world shows it is a real assumption: a world with only primordially open alternatives and re-labellings is consistent.
- **Is C circular?** It fixes the count of alternatives as two. A rival can always add hidden ones. Nothing here forbids that except the wish that "open" not mean "hidden". The weakest point.
- **Does D use commitment?** It uses that one alternative can be had by itself. A wall would do as well.
- **Does result 619 need the odds to be equal?** No. Only that neither entrance goes to a single exit.
- **Is irreversible spreading excluded?** Not by anything here. It is excluded only by B.
- **Has the double slit come in by the back door?** The arrangement is two alternatives in, two out, and its reverse. No observation is used. But the argument is known, and I cannot be sure my sense of where it leads was not shaped by knowing the answer.

---

## Three levels of opposition, and the preservation of distinctions (exchange 89)

Allen takes conditions A, B, D and E on trial (R96–R99), keeps F provisional (R19), does not adopt C in its strongest form, and takes "a difference isn't lost unless something happens" as a candidate (G26). R7 is recorded as conditionally derived, with its original experimental motivation kept. The earlier formalisation and the inertia paper remain unconsulted. Check: `WORKSPACE/checks/opposition_from_reversal.py`, parts F–H.

**627. The small check: 0.5, or only some wrong value?** *(Calculation; corrects my reply in exchange 88)*
- **Only some wrong value, without further symmetry.** Let an isolated a return to entrance 2 with odds q, an isolated b with odds r, and the exit odds be p and 1−p. The ignorance reading gives p·q + (1−p)·r at entrance 2. Nothing fixes q and r.
- 0.5 follows only with more: in the signed form with equal exit odds, q = r = 0.500 for every device tried. That uses condition F.
- I said the reading "would give 0.5". That was the smallest signed case, stated as if general.

**628. Level 1: a difference beyond the odds must survive.** *(Deduction)*
- **Weakest requirements:** (i) both entrances give the same exit odds; (ii) the difference between the two entering patterns is still capable of consequences afterwards, that is, distinct patterns stay distinct (G26); (iii) whatever is capable of consequences is carried in the present (G24d).
- Not needed: spreading from a definite pattern, an available reversing device, isolation, any count of alternatives.
- Where the difference is carried is left open at this level: in the relationship between the routes, in internal alternatives, or in a label.

**629. Level 2: opening another route can eliminate an otherwise possible outcome.** *(Deduction; uses GPT's weaker condition)*
- **Weakest requirements:** level 1's, and (iv) a fixed process that returns each whole pattern to its own entrance; (v) each route can be isolated, with what it carries left as it was (R98); (vi) an isolated route does not tell the process which entrance was used (G25).
- **The argument, which is shorter than result 619.** By (vi) an isolated a returns to entrance 2 with the same odds q whichever entrance was used, and an isolated b with the same odds r. If the whole pattern were "a or b, not known which", it would return to entrance 2 with odds p·q + (1−p)·r: **the same number for both entrances.** But it must be 0 for one and 1 for the other. So for at least one entrance the whole does what no mixture of its isolated routes does (check F: fails for at least one entrance whatever q and r).
- Since the whole returns to one entrance with certainty, what differs is that some outcome possible with a route isolated is absent with both open. That is level 2.
- **GPT's condition suffices for level 2.** It does not need: the number of alternatives; that the reversing device is itself reversed; that each route alone returns to both entrances; equal odds.
- **What it excludes** (check G): the hidden coin, where exit a from entrance 1 carries coin 0 and from entrance 2 carries coin 1; the retained label. Both tell. Additional internal alternatives that do not tell are allowed.
- **What it does not establish:** level 3; and the value 0.5.
- The rival of four re-labelled conditions (result 622) is no longer a rival at this level. In it an isolated a returns to a third condition and the whole returns to an entrance, so opening the other route does eliminate an outcome.

**630. What isolation must preserve.** *(Deduction)*
- The danger Allen names: a label on the route could be destroyed by the act of isolating it. Then (vi) would hold of isolated routes while, in the whole, the label did the work with no opposition at all.
- So isolation must:
  - **leave untouched** everything the route itself carries: every internal alternative, and anything at the route capable of consequences;
  - **remove only** the other route, and with it the relationship between the two.
- That is a requirement of locality: closing off b does nothing at a. It presupposes that the routes are separate, which we take for granted here.
- It also gives the distinction between a label and a relationship a definite meaning. **A label is what survives at a route when the other is closed off. A relationship between routes is what does not.** Level 2 then says: the entrance distinction is carried in what does not survive isolation.

**631. Level 3: contributions have mathematical opposites.** *(Deduction)*
- **Weakest requirements:** level 2's, and (vii) a pattern open at several alternatives behaves as made up from what they would do alone, with their relationship (R99); (viii) contributions combine by adding (R19, provisional).
- (vii) gives contributions that annul. (viii) gives numbers with opposites.
- Two signs or an angle: not touched.

**632. Five things "a difference isn't lost" could mean.** *(Definitions, Allen's; deduction)*

| | what it says | what it needs beyond the one before |
|---|---|---|
| keeping every distinction | patterns that differ go on differing | — |
| recoverability in principle | the earlier pattern is fixed by the later | nothing, where change is lawful: the same statement |
| invertibility on reachable patterns | every pattern that can occur has a predecessor | that no pattern is a beginning |
| an available reversing process | some physical process carries later to earlier | that the reverse is among the things devices can do |
| sameness of the two directions of time | the reversed process is lawful in the same way | that the laws do not tell the directions apart |

- Each implies those above it. None implies the one below. *(Not a single ladder. Exchange 90, result 640.)*
- **Allen's example separates the first from the third.** The rule that adds one to every whole number from zero upward keeps every distinction, and zero comes from nothing (check H). No reversing device exists for it that accepts every permitted pattern.
- **What each level of opposition uses:** level 1, the first only. Level 2, the fourth, and only for the two whole patterns. Nothing in the three levels uses the fifth.

**633. Can pure possibility keep every distinction without permitting reversal? Can it have a direction without commitments?** *(Deduction)*
- **Yes to both, if its alternatives are without limit.** The adding rule is such a world: nothing is lost, nothing can be undone by an available process, and it has a direction, away from the pattern that has no predecessor.
- **No to both, if its alternatives are limited.** On a limited set every rule that keeps all distinctions is a re-arrangement, has a reverse, and returns (check H: all 24 such rules on four conditions). *(Wrong as stated. Exchange 90, results 637–639, GPT: I counted a limited number of complete patterns. Two alternatives support unlimited patterns, and a world that blurs toward even odds keeps every distinction with no reverse and with a direction.)*
- So **G26 gives reversibility only together with limited capacity.** Where room is without limit, or keeps arriving, possibility could have a direction with no fact anywhere. Confinement case 3 (result 554), a pattern continually entering new relationships, is of that kind.
- Where the direction comes from in the adding rule: not from the rule, which run on all whole numbers, negative included, has none. From the pattern that has no predecessor. A direction from a boundary, as in result 378.
- So Allen's supposition that direction comes from commitments (R89) is not forced by G26. It is forced by G26 with limited capacity and no beginning.

**634. Does G26 follow from the original picture?** *(Assessment)*
- **Not from the premise.** That reality begins with possibility and becomes actual through commitment does not say possibility keeps its distinctions. A possibility that blurred, with nothing happening, is not contradictory (result 579).
- **From the distinction between change in possibility and the accumulation of facts: nearly.** Allen: "Patterns can change, turn, interact and reverse. In the world of commitments, however, time has a direction because commitments accumulate." If possibility alone could lose a distinction, that loss would have a before and after that cannot be exchanged. It would accumulate. It would be a second kind of thing that happens and cannot be undone, beside commitment. The picture has one such kind. So: **if commitment is the only thing that happens irreversibly, then no difference is lost unless a commitment occurs.** That is G26.
- But that reading of the picture is R89, a supposition Allen holds with uncertainty, and by result 633 G26 and R89 are not the same: G26 allows a direction without commitments where capacity is unlimited.
- **From "possibility is not consumed": no.** A lost distinction is a loss of differentiation, not of possibility (result 584).
- So G26 is a natural partner of G24d. That one says every difference capable of consequences is in the present. This one says it stays there unless something happens. Together: the present carries everything and drops nothing by itself. It expresses the picture. It is not a consequence of the premise.

**635. Could preservation of distinctions consolidate earlier results?** *(Assessment, by re-reading the record; no new calculation)*

| earlier result | reached before through | under G26 |
|---|---|---|
| **cancellation and opposites** | a fit to observation (R7) | levels 1–2 follow, with a returning process, isolation and G25. Level 3 still needs R99 and R19 |
| **the quantum eraser** (results 12–14; pairs) | what a commitment settles (R20), relationships staying intact (R21), the rules for pairs | when a marker comes to depend on the route, the relationship between the routes cannot have been lost, since nothing happened. So it is held jointly with the marker, and bringing the marker back returns it. A faint marker takes part of it. Gives the whole qualitative structure; not the amounts |
| **relationships and capacity** | the pair structure; results 433, 498, 560 | with limited alternatives, what comes to be held jointly is no longer held singly, because the number of distinctions cannot change. Result 560 was already this principle |
| **convergence of histories** (results 385–388) | a constructed procedure | change in possibility alone cannot make two different patterns the same. Where histories were made indistinguishable, the procedure included new answers, that is, commitments. G26 says it had to |
| **the direction of time** (results 360–378) | reversible patterns against accumulating commitments | no direction in possibility alone, given limited capacity and no beginning (result 633). Otherwise not |
| **possibility and commitment** | exclusion as the one physical mark (results 422–430, 510, 573) | change in possibility always keeps distinctions; only where something happens need they not be kept. Gives the mark, and the 100% against 52% recovery. Does not say every commitment loses one, nor that every loss is a commitment |

- **So: five of the six are connected by the one principle, qualitatively.** Three needed nothing else (capacity, convergence, the mark of commitment). Two needed one thing else each (opposites: a returning process and G25; direction: limited capacity).
- **What it does not reach:** that contributions add; the square rule; one angle; no signalling; the budget; anything about space. And it gives no amounts.
- **How much is real consolidation and how much re-reading?** The eraser and capacity results were derived from the pair structure, which itself keeps distinctions. So finding G26 in them is partly finding what was put in. The gain is that a rule we fitted (R7) and several that we assumed separately (R21, the sharing-out, the direction) can be seen as one requirement, stated without observed interference.
- On Allen's two assessments: for the second, consolidation, this is the largest single step since the core principles were reduced to four. For the first, it is a candidate requirement of patterning with a reason in one of his suppositions.

**636. Attempts to break.** *(Deduction)*
- **Does G25 smuggle in the count?** It allows any number of internal alternatives. It forbids only those that tell.
- **Is isolation a commitment, so that level 2 uses commitment to show something about possibility?** Closing off a route may be one. The argument needs only what the isolated route then does. But it does mean level 2 is a statement about what is found when routes are closed, not about the undisturbed pattern alone.
- **Could the whole differ from every mixture without anything opposing?** Yes, if R99 fails: the whole is then simply another thing. That is why level 2 is stated about outcomes and level 3 about contributions.
- **Is G26 only "change is reversible" again?** No: result 633. It is weaker, and the difference is the question of capacity.
- **Does G26 conflict with anything on record?** With a commitment whose answer is certain: nothing is lost, and something happens. Allowed: G26 is one-way. With irreversible loss that is not a commitment (result 579): G26 would count it as "something happens". Left open, as Allen directs.
- **Is the consolidation table too kind?** The eraser row is the one I trust least. I have not re-run it under G26 alone.

---

## Keeping distinctions: two counterexamples, the stronger principle, and the eraser (exchange 90)

Check: `WORKSPACE/checks/keeping_distinctions.py`. No web, capacity mechanism or threshold. Kept open, at Allen's direction: that patterned possibility may have change, duration and some direction of its own, while commitments supply the accumulation of actual history, and that these directions need not have one origin.

**637. The world that blurs.** *(GPT's counterexample; verified)*
- Two alternatives; the whole pattern is the odds p; at each step p′ = 1/4 + p/2.
- Verified: patterns starting at 1 and 0 differ at every step (difference 1, 0.5, 0.25, … 0.00098 at step 10); total odds are kept; the earlier odds are 2p′ − 1/2; that inverse sends the permitted patterns 0 and 1 to −0.5 and 1.5, which are not odds; and the best odds of telling the two apart in one trial fall 1.0, 0.75, 0.625, … 0.5005.
- It is ordinary spreading of chance: the rule on shares [[3/4, 1/4], [1/4, 3/4]]. With nothing becoming actual, it has a direction.

**638. Which existing principles exclude it?** *(Deduction)*

| principle | excludes it? |
|---|---|
| different patterns stay different (G26, weakest meaning) | no |
| every difference is carried in the present (R65, G24d) | no: the odds are the whole pattern |
| total odds kept (R14) | no |
| description independence (G24c); a certain answer changes nothing (R64); order independence (R61); no signalling (R62) | no |
| **spreading can be reversed by a fixed process (R97)** | **yes:** no process undoes it on every permitted pattern |
| direction only from commitments (R89) | yes, but Allen now keeps open that possibility may have some direction of its own |

- So among rules held, **only R97 excludes it**, and R97 went on trial one exchange ago. It is not excluded by anything older, and I do not exclude it for failing to be the standard theory.
- It is the world of result 617: possibility that spreads and blurs with no fact.

**639. Capacity: my error.** *(Correction; GPT's)*
- In result 633 I argued from a limited number of complete patterns. Our meaning of capacity has been a limited number of independent alternatives. Two routes support unlimited patterns, through odds and relationships. On an unlimited set a rule can keep all distinctions and still not be a re-arrangement. The blurring world is one.
- So "keeps distinctions, with limited capacity, therefore reversible" is withdrawn in that form. What replaces it is in result 642.

**640. Three rates 0, 1 and √2; and whether the properties form a ladder.** *(Calculation and deduction)*
- Three alternatives turning at those relative rates. Every distinction kept, the change reversible. The least departure of the relative angles from their start, up to time 10, 100, 1000, 4000: 1.03, 0.077, 0.013, 0.0024. It comes back as nearly as you like and never exactly, since that would make √2 a ratio of whole numbers.
- So result 560's "a closed confined arrangement returns" should read: returns as nearly as you please.
- **The seven properties do not form one ladder.**

| world | differ | degree kept | recoverable | available inverse | exact return | near return | two directions alike |
|---|---|---|---|---|---|---|---|
| blurring | yes | **no** | yes | no | no | no | no |
| three rates | yes | yes | yes | yes | **no** | yes | yes |
| adding one, from zero | yes | yes | yes | **no** | no | no | no |
| re-arrangement of four | yes | yes | yes | yes | yes | yes | yes |

- What implies what:
  - staying different and being recoverable are one statement;
  - degree kept ⇒ staying different. Not the other way (blurring);
  - an available inverse ⇒ degree kept (result 641). Not the other way (adding one);
  - exact return ⇒ near return, and ⇒ a mathematical inverse. Near return does not give exact (three rates);
  - two directions alike ⇒ an available inverse. Not the other way;
  - degree kept, **with a limited number of alternatives**, ⇒ a mathematical inverse on every pattern, and near return (result 642).
- So there are two branches, through degree and through an available inverse, which meet only under further conditions.

**641. Telling patterns apart, defined without the rules we are trying to obtain.** *(Definition and deduction)*
- How well two patterns can be told apart: the best odds of saying correctly which of the two is present, over every procedure that is permitted, a procedure being any devices followed by a question.
- This uses only that procedures have repeatable odds (R5). No square rule, no adding, no angle.
- Two consequences of the definition alone:
  - **no process can make two patterns easier to tell apart.** Whatever can be done afterwards is a procedure that could have been done before, with the process as its first part;
  - **so a process with an available inverse keeps the degree exactly:** neither it nor its inverse can raise it.
- That is why the blurring world fails both: its degree falls, so it can have no available inverse.

**642. What the stronger principle adds to the weaker.** *(Deduction)*
- *Weaker:* patterns that differ go on differing. *Stronger:* how well any two can be told apart is unchanged.
1. **It excludes blurring.** The weaker does not.
2. *(Wrong as stated. Exchange 91, result 653, GPT: a limited number of perfectly distinguishable alternatives does not make the set of patterns bounded and closed in the needed sense. What is needed is that a pattern be fixed by a limited number of numbers.)* **With a limited number of alternatives it gives an inverse on every permitted pattern, and near return.** A change that keeps every degree of difference, on a set of patterns that is bounded and closed, reaches every pattern. (A standard fact about such sets, borrowed; stated from memory.) This is the repaired form of result 633: the relevant limit is on alternatives, and the principle must be the stronger one.
3. **It does not give exact return** (three rates), nor a beginning-free world (adding one keeps degree among definite conditions where alternatives are unlimited).
4. **It does not by itself make the inverse physically available.** That remains R97.
- So on Allen's earlier question: possibility alone can have a direction under the weaker principle, by blurring. Under the stronger it can have one only where alternatives are unlimited or there is a pattern with no predecessor. Those are directions of a different origin from the accumulation of facts, as he asks be kept open.

**643. Does the stronger principle constrain the form of reversible change?** *(Deduction)*
- **Yes, substantially, once one more thing is granted:** that unsorted cases behave as the average of their cases (a process acts on each case as it would alone).
- Then reversible changes are exactly the re-arrangements of the set of patterns that keep every degree of difference and respect averaging.
- **For ordinary chances over two alternatives there are two such changes: leave, and swap** (check D: 2 of 10201 rules). No gradual spreading is among them. So gradual reversible spreading (R14, R96, R97 together) needs a set of patterns richer than odds: one in which a definite pattern can be carried smoothly into a spread one while staying perfectly distinguishable from its partner.
- That is the conclusion of exchange 88 reached by another way, and it adds that the extra must be continuous enough to allow a smooth path.
- **Sizes and relationships of contributions.** For change in which nothing happens: yes, an independent reason. Every comparison that any procedure could make between patterns is kept, so whatever in the pattern bears on outcomes, relative sizes and relationships included, is carried forward. For what remains **after a commitment** (R21): no. Something happened, and the principle is silent unless read as in meaning (iv) of result 645.

**644. The angle, the square rule, addition.** *(Assessment)*
- **The angle: no.** A smooth reversible path from a definite pattern to a spread one can be had with two signs only, the sign changing where one alternative's odds pass through nothing. What needs a continuous relationship is a change confined to one route that no isolated route shows: a delay by any fraction (R8, a fit). The principle does not supply that such changes exist.
- **Addition: no.** Respect for averaging is about odds of unsorted cases. That contributions add is a statement about the parts of one pattern (R19, R99). Not obtained.
- **The square rule: only by the earlier route.** Given contributions that add, and a continuous family of reversible mixings that keep total odds, our earlier result was that odds go as the square (R16 with R14). The principle supplies a reason for the second premise. It does not supply the first.
- So the stronger principle reaches the shape of the set of patterns and the kind of change allowed. It does not reach how a pattern is built from contributions.

**645. Possible meanings of Allen's second principle.** *(Analysis; none adopted)*
- "Until something happens, everything about the present that can make a difference remains available to the future."

| | meaning | what it gives | what it leaves |
|---|---|---|---|
| i | patterns that differ go on differing | level 1 of opposition | allows blurring |
| ii | how well they can be told apart is unchanged | excludes blurring; with limited alternatives an inverse and near return; constrains reversible change | availability of the inverse |
| iii | what could be brought out can still be brought out by an available process | R97; and then ii follows (result 641) | a strong physical claim |
| iv | "until something happens" excepts only what the happening itself settles | R20 and R21: what a commitment does not settle stays as it was | needs a rule for what a happening settles |
| v | "available to the future" means to the future of the whole, not of each part | the eraser: the relationship is there for thing and marker together | presupposes parts |

- "Everything … that can make a difference remains" reads nearest to ii: under i a difference can make less and less difference for ever. The eraser needs v. R21 would need iv.
- These are independent choices. ii and v seem to me the least that the wording asks.

**646. The two principles together.** *(Deduction)*
- *First:* everything the past can still influence is carried by the present. *Second:* until something happens, everything about the present that can make a difference remains available to the future.
- **They are not mirror images, and that is what makes them work together.**
  - The first allows the past to be lost: two pasts may lead to one present. Allen: "The present may contain everything the past can still do, without containing everything the past was."
  - The second forbids the present to be lost, so long as nothing happens.
- Together: **between happenings, presents correspond one to one, and histories can merge only where something happens.** That is what we found when histories were made to converge: the procedure included commitments (results 385–388).
- So the present fails to contain everything the past was only to the extent that things have happened. That joins the two sentences of Allen's to his third, that history accumulates while its particulars need not stay recoverable.
- They also divide the work with no overlap: the first says nothing outside the present matters; the second says nothing inside it is dropped. Neither implies the other. The blurring world satisfies the first and fails the second (on meaning ii).

**647. The eraser, as a test of what the principle supplies.** *(Deduction; illustration in check E)*
- The arrangement: the device of exchange 88; a marker that comes to depend on the route, with nothing happening; then the reversing device on the thing.
- Four things are found (early results 12–14; in the signed form, check E: return 1.000 with no marker; 0.946, 0.794, 0.500 as the marker strengthens; 1.000 after undoing; sorted by a crosswise question on the marker, 1.000 to entrance 1 in one group and 1.000 to entrance 2 in the other; sorted by "which route", 0.500 in both).

| what is found | supplied by the second principle? | what else is needed |
|---|---|---|
| **the entrance distinction is not destroyed by marking** | **yes** (meaning ii): nothing happened, so it is still there, and since no isolated route or the marker alone tells it, it is in the relationship of thing and marker together (meaning v) | — |
| **undoing the marking restores the return** | yes, given that the marking has an available inverse | R97, or meaning iii |
| **the thing alone no longer returns** | **no** | that the marker, if asked which route, leaves the thing on an isolated route (R98); that the count does not depend on which is asked first (R61); that asking the marker does not change the thing's unsorted odds (R62). Then the thing's odds are the mixture's, whether or not the marker is ever asked |
| **sorting by a crosswise question on the marker recovers return in each group** | no | that the marker has such a question, and the rule for what a commitment on one member does to the pair (results on linked pairs) |
| **a faint marker loses part** | no | amounts: the square rule |

- **So the principle supplies the book-keeping and no more:** where the distinction went and that it can come back. Why the thing alone behaves as an unknown route comes from the first principle's companions, order independence and no signalling, which were already in the core.
- **The eraser row of result 635 was too generous.** Correct reading: the eraser follows from the two principles **together with R61 and R62**, qualitatively; its amounts need the square rule.
- And that is nearly the core we had already: R61, R62 (in its weak form R64), R65, with the second principle now standing beside them.

**648. Where this leaves the consolidation.** *(Assessment)*
- Re-stated after this exchange's corrections:

| earlier result | now rests on |
|---|---|
| opposites, levels 1–2 | second principle (i suffices for level 1); a returning process; isolation; G25 |
| eraser | the two principles, R61, R62 |
| sharing-out of relationships | second principle (ii), limited alternatives |
| convergence of histories | the two principles together (result 646) |
| direction | second principle (ii) removes blurring; a direction from unlimited room or a beginning remains possible |
| the mark of commitment | second principle: only where something happens need a difference go |

- On Allen's second assessment, consolidation: the core is now the two principles about the present, with order independence and no signalling, plus spreading, isolation and composition on trial. Opposites has left the list of fits.
- On his first, what follows from the ontology: unchanged. The second principle expresses the picture; it is not derived from the premise (result 634).
- Standard by another route: keeping the ability to tell states apart under reversible change is a known starting point for deriving the quantum form (from memory; no search).

**649. Attempts to break.** *(Deduction)*
- **Is the definition of telling apart circular?** It uses odds and procedures only. But "every permitted procedure" depends on what is permitted, which the rules fix. In a world with fewer procedures, fewer things differ.
- **Is "unsorted cases behave as their average" innocent?** It is what makes result 643 bite, and it is close to the old grouping clause. An assumption.
- **Does the blurring world really have nothing happening?** One can read its shares as hidden facts being shuffled. Then something happens at every step, unknown. On that reading it is excluded by R9 (nothing is singled out before commitment), not by the second principle.
- **Does the borrowed fact in result 642 hold for our patterns?** It needs the set of patterns for limited alternatives to be bounded and closed, and the measure of difference to be a true distance. Assumed.
- **Meaning v and separated parts.** If the marker goes far away, the distinction is available only where the two can be brought together. "Available to the future" then has a where in it. Not examined.

---

## What it means for possibility to remain available (exchange 91)

Allen takes "unsorted cases behave as their average" on trial, restricted to genuine mixtures of preparations (R100), and proposes a stronger reading of the second principle as a candidate (G27). Gravity, horizons, cosmology, mechanisms and thresholds are kept out. Check: `WORKSPACE/checks/availability.py`.

**650. Three patterns, one question.** *(GPT's counterexample; verified)*
- A, B and C can at first be told apart in one examination. After a change, any one yes-or-no question about them is answered perfectly, and then the pattern is used up.
- Verified: every pair is still told apart perfectly; for 2000 random pairs of mixtures the loss in telling the two mixtures apart is 0; the best odds of naming which of the three falls from 1 to 0.6667.
- **My stronger principle, as I defined it in result 641, permits this loss.** It was stated for pairs. Every two-way comparison is kept. A three-way one is not.

**651. Three things that could be preserved.** *(Deduction)*

| | what is kept | excludes GPT's example? |
|---|---|---|
| every individual question | each two-answer question that could be asked still can be | no |
| every set of questions that can be asked together | every examination, with any number of answers | yes |
| the ability to restore the earlier pattern | the pattern itself, for whatever further use | yes |

- Each is stronger than the one before. The second does not give the third: the shift of result 652 keeps every examination and has no inverse on every pattern.
- To exclude the example it is enough to keep **what can be asked together**: for every examination available before, with however many answers, one with the same odds is available after.
- Allen's reading, "whatever the complete present makes physically available remains physically available", is stronger still if what the present makes available includes **the pattern itself as material for further processes.** Then keeping what is available means the earlier pattern can be had again. That is restoration, and R97.
- So the second principle has at least five strengths on record: staying different; two-way comparisons kept; examinations kept; restoration on the patterns that occur; restoration by a process that accepts every pattern.

**652. Arrows in a ball of unlimited dimension.** *(GPT's counterexample; verified)*
- Patterns: arrows of length at most one, with unlimited components. A question picks a unit direction u; yes has odds (1 + u·x)/2.
- Verified: only opposite unit arrows are told apart perfectly, so never more than two at once. The change that puts a zero first and moves every component along keeps lengths (0.5 and 0.5), angles (−0.014363 and −0.014363) and the odds of every question (0.487811 and 0.487811). Any pattern with a first component comes from nothing. The arrow along the first axis stays at distance 1.4142 from its start at every step.
- So: every degree of difference kept, two alternatives, no inverse on every pattern, no near return.

**653. What my repaired argument actually needs.** *(Correction; GPT's)*
- In result 642 I said a limited number of alternatives gives an inverse and near return, under the stronger principle. **It does not.** The fact I borrowed needs the set of patterns to be closed, bounded and such that any unlimited collection of patterns has members as close together as you please. A limited number of perfectly distinguishable alternatives does not give that.
- **The additional assumption:** a pattern is fixed by the odds of a **limited number of questions**. Then the patterns form a bounded closed set described by a limited number of numbers, and a change keeping every degree of difference reaches every pattern and returns nearly (in the check: a turning in two dimensions comes within 0.00006 of its start in 2000 steps).
- So capacity now has three meanings that must be kept apart:
  1. how many alternatives can be told apart perfectly at once;
  2. how many numbers fix a pattern;
  3. how many patterns there are.
  Reversal on every pattern and near return go with the second. Our earlier capacity results used the first.
- Whether a limit of the first kind brings a limit of the second is a further assumption. (From memory: derivations of the quantum form assume it in some such words.)

**654. Mixtures.** *(Recorded at Allen's direction)*
- R100 is about preparations of which one is the case and not known. It is not about the open alternatives of one pattern. Result 643 used it only in the first sense. The distinction is the one level 2 of opposition turns on: a pattern open at two routes is not a mixture of the routes.

### Where

**655. Availability has a causal requirement.** *(Deduction)*
- A procedure is carried out somewhere. Its odds can depend only on what can influence that place (R79, provisional).
- So a distinction is available at a place only if influence from **everything that carries it** can arrive there.
  - Carried by one thing: available along that thing's future.
  - Carried entirely in a relationship between two things: available where influence from both can arrive. To neither separately. That is what meaning v of result 645 comes to once parts are apart.
- Two ways of bringing such a distinction out, and both need a meeting:
  - bring the two things, or things they have handed the relationship on to (result 433), together and examine them jointly;
  - ask each separately and compare the answers. That involves commitments, and then the records must meet.
- So "remains available to the future" cannot mean available here, or now. It means: there are future places where it can be brought out.

**656. Not yet met; could meet but never do; could meet only after an arbitrarily long time.** *(Deduction)*
- **Not yet met:** available in full. Nothing has been lost, and nothing is available yet at any one place.
- **Could meet but never do:** still available. Availability is what can be done, not what is done. The same as an opportunity not used (results 410–412).
- **Only after an arbitrarily long time:** still available, and the principle has no deadline in it. But every procedure that finishes sooner is blind to the distinction. So availability is not all-or-nothing in time: at each stage, what is available is what can still be brought out in the common future of the carriers.
- In all three the complete present includes the relationship, by Allen's own test: it can still make a difference.

**657. The simplest arrangement.** *(Calculation)*
- Two things leave one place at speed v each way. Influence sent from both at time t first meets at the middle, at time t(1 + v).
- **With an endless future and nothing else assumed, a meeting place always exists.** In the plain arrangement, whatever has once been together can always be brought together in influence again, however fast it separates, up to the limit speed.
- If there were a last time T, a meeting place would exist only while t ≤ T/(1 + v): 0.91 T, 0.67 T, 0.53 T, 0.50 T for v = 0.1, 0.5, 0.9, 1.
- So the fourth case does not arise in the plain arrangement. It needs an end, or a structure of places in which some futures do not overlap. (This is what the finite boundary of our scattered webs did, results 533–536.)
- One more condition, separate from geometry: that there is something to carry the distinction to the meeting place. Two things that interact with nothing and are never turned back take their relationship with them.

**658. No future place where their influences can ever meet.** *(Deduction; not decided)*
- **In what physical sense is the distinction preserved? In none that any procedure can show.** No examination, anywhere, ever, has odds that depend on it. By the definition of result 641, two presents differing only in such a relationship are not different. *(Wrong. Exchange 92, results 663–666, Allen: under the joint commitment rule the two presents lead to different joint facts. They differ in what can become actual, though no one place can show it.)*
- **Does the complete present include relationships that can never again have any physical consequence?**
  - By the first principle, no. The present carries everything the past can still influence. This can influence nothing. *(An error of logic, corrected by Allen, exchange 92, result 665: the principle says what the present must contain, not that it contains only what an examination can reveal. And the relationship does influence what becomes actual.)* Allen, exchange 78: "I lean toward whatever continues to have physical consequences being represented in the present."
  - So history-independence is untroubled. Two such presents are the same present.
- **The second principle is what is strained.** If the two things could once have met and now cannot, then something the present made available has ceased to be available, with nothing having become actual. Three ways to take that, none chosen:
  1. **It cannot occur.** Then the second principle places a requirement on the relationships through which possibility passes: what has been related can always be brought together in influence again. A requirement on space, from a principle about possibility.
  2. **The present includes it anyway.** Then the complete present contains something that can make no difference, against the test by which we have said what the present contains.
  3. **It can occur, and the distinction goes.** An irreversible loss with nothing actual (result 579). The second principle then holds only where futures overlap.
- **Nothing that can be observed tells these apart from inside.** Each thing alone already behaved as an unsorted case (R62), and goes on doing so. The loss changes the odds of no procedure that is still available. What has shrunk is the set of procedures, not any pattern.
- And, as Allen directs: that the distinction cannot be recovered is not a commitment. No alternative has become what happened.

**659. How it fits the picture of space.** *(Assessment)*
- Allen's picture: space is the relationships through which possibility can pass. Then whether two things' influences can meet is not a fact beside the pattern. **It is part of the pattern:** a matter of which relationships there are for possibility to pass through.
- *(Exchange 92, result 667: this ran together two kinds of relationship. Allen's statement about space concerns those through which possibility passes, not those that constrain what becomes actual jointly.)* On that picture the fourth case is a loss of relationships of the spatial kind, and the question "can a distinction become unavailable with nothing happening" becomes "can the relationships through which possibility passes be lost with nothing happening". The second principle, applied to them too, says no.
- So the second principle and the picture of space together suggest the first of the three readings: **possibility that has parted can always come together again.** That is near one sense of "possibility returns", and I note the resemblance without leaning on it.
- It also restates locality. No signalling says what is done here does not show there. This says what is carried between here and there shows only where the two meet. The first is about odds; the second about where a distinction is.

**660. Is there a geographic or causal requirement on availability?** *(Summary)*
- **Causal: yes.** A distinction is available only within the common future of whatever carries it (result 655). This follows from the limit on influence and from procedures being somewhere.
- **Geographic: only through that.** In the plain arrangement with an endless future the common future is never empty (result 657). Where it is empty, the principle is either a constraint on the structure of places, or limited in scope, or the present contains what can make no difference (result 658).
- *(The completion is withdrawn, exchange 92, result 669: it is satisfied automatically where there is nowhere to meet, and so leaves the question open.)* **For the second principle's wording:** "remains physically available" needs "somewhere in the future". Candidate completion, not adopted: *until something becomes actual, whatever the complete present makes available can still be brought out wherever influence from all that carries it can meet.*

**661. What "remaining available" has come to mean.** *(Summary)*
1. Available is what can be done, not what is done.
2. Available is to be judged by examinations with any number of answers, and if the pattern itself counts as available, by restoration.
3. Available has a where: the common future of the carriers.
4. Available to the whole can be unavailable to every part.
5. Near return and an inverse on every pattern need, besides, that a pattern be fixed by a limited number of numbers.

**662. Attempts to break.** *(Deduction)*
- **Is result 655 only R79 again?** It adds that a distinction can be at no one place. R79 was stated for influence, not for where a distinction is.
- **Does reading 1 of result 658 smuggle in a structure of space?** It is a constraint, not a construction: futures of related things must overlap. It does not say how.
- **Could handing-on rescue the fourth case?** If each thing hands the relationship to slower carriers that can meet, yes. Then it was not the fourth case.
- **Is "no procedure can show it" the same as "it is not there"?** Only on the operational test. Allen's note warns: do not treat inability to reconstruct a history as evidence it never occurred. That was said of facts. A relationship in possibility is not a fact, and the warning may not carry over. Left open.
- **Does the three-pattern world contradict anything else we hold?** R97, if read as restoration. Nothing older.

---

## A relationship that constrains what becomes actual without being demonstrable (exchange 92)

Allen proposes a fourth reading of the case with no future meeting place. Conceptual; no gravity, cosmological models, mechanisms or thresholds. Restoration is kept as a separate, stronger candidate. The three counts of capacity stay distinct, and compactness stays a mathematical requirement whose conditions are not established.

**663. The arrangement.** *(Allen's)*
- Two things share a joint pattern and travel into regions whose futures never overlap again.
- *Pattern one:* each alone has even odds; if both undergo the relevant commitments, their answers agree. *Pattern two:* each alone has even odds; their answers disagree.
- Both commitments occur, each in its own region. The answers can never be brought together.

**664. Under the existing joint commitment rule, must the answers still respect the relationship? Yes.** *(Deduction)*
- R61: when two separate things each commit, the odds of the pair of outcomes are fixed by the joint pattern, and are the same whichever commitment is counted first. Allen's condition on it: "for separated local operations that cannot influence one another. There needn't be a physically meaningful first commitment."
- The rule has no clause about where the answers can be compared. It applies to this case as it stands, and more simply than usual, since here there is no first commitment in any sense.
- So under pattern one the pair of answers is (0,0) or (1,1). Under pattern two it is (0,1) or (1,0). **The two patterns lead to different joint histories.**
- **There does not have to be anywhere the answers can be compared for the relationship to constrain what becomes actual.** Under the rules as they are.

**665. The point of logic.** *(Correction; Allen's)*
- "The present carries everything the past can still influence" says what the present must contain. I read it as saying the present contains only what a later examination can reveal. That does not follow.
- And even on its own terms I misapplied it. The relationship **does** still influence something: which pairs of answers can become actual. I counted as influence only what can be examined at one place.
- So by the first principle the relationship **is** carried in the present. Indeed it must be: the two presents can lead to different facts, so by history-independence (R65) they cannot be the same present.
- Result 658's statement that two such presents "are not different" is withdrawn.

**666. Should the distinction between a fact and the ability to establish it apply to relationships in possibility?** *(Deduction)*
- Allen's premise: a fact is something that happened "whether anybody knows it or not" (R3).
- A relationship in possibility is not a fact. Nothing has happened. But it constrains facts. If facts do not depend on being established, then a constraint on which facts can occur together does not depend on anyone's being able to establish that they occurred together.
- **So yes, and it is not a further assumption: it follows from R3 with R61.** The pair (0,0) occurred, or it did not, whether or not any place can hold both answers.
- The one way to refuse it is to hold that there is no fact about the pair beyond the two facts singly, unless some place can hold both. That is a different ontology from Allen's.

**667. Four things that are not equivalent.** *(Deduction)*

| | what | what it needs |
|---|---|---|
| 1 | the relationship continues to exist | nothing |
| 2 | it continues to constrain what can become actual jointly | nothing further, under our rules: a relationship is the joint odds |
| 3 | it can be established by a physical examination | a place where the two things, or their answers, can meet |
| 4 | the earlier pattern can be restored | the things brought together, no commitment yet, and an available inverse |

- 4 ⇒ 3 ⇒ 2 ⇔ 1. Not backward: Allen's case has 2 without 3. Answers compared after both commitments give 3 without 4.
- **Two kinds of relationship (G28).** Under the rules they were already different:
  - *those through which possibility and controllable influence pass:* links (R74). Allen's picture of space concerns these;
  - *those that constrain what can become actual jointly:* the joint pattern of a linked pair. It passes nothing (R62).
- **I had assumed, in results 658–659, that a relationship persists only where the first kind is available to it.** The rules do not say that. The second kind needs the first in order to be **established** (things must have met, or facts about intermediaries must be sorted: result 448) and in order to be **examined**. It needs nothing of the first kind in order to **exist and constrain**.
- So not every relationship in patterned possibility is spatial. The second kind has no where. It belongs to the whole. *(Allen, exchange 93: "don't yet describe it as outside space." Three readings kept open; see G28.)* This agrees with the earlier finding that the present is not a set of places (results 297, 329, 354).

**668. Is it compatible with the existing rules?** *(Deduction)*

| rule | compatible? |
|---|---|
| history-independence (R65) | yes, and required: presents that can lead to different joint facts are different presents |
| order independence (R61) | yes: it is the rule being applied; no first commitment is needed |
| no signalling (R62) | yes: each thing alone has even odds under both patterns, whatever is done at the other. Nothing can be sent. It is because nothing passes that the constraint needs no path |
| a fact is independent of future events (R26) | yes. And it tells against the rival (result 670) |
| a certain prediction is not an actual event (exchange 34) | yes: after one commitment the other thing is certain, and nothing has happened there until its own commitment |
| limit on controllable influence (R79) | yes: nothing here is controllable |

- **So a relationship can remain physically consequential to what becomes actual without ever again being demonstrable from any one place.** Nothing in the rules forbids it, and R61 as it stands asserts it.

**669. The second principle in this light.** *(Deduction)*
- **My completion was empty where it mattered.** "Can still be brought out wherever influence from all that carries it can meet" is satisfied automatically if there is nowhere to meet. As Allen says, it leaves the original question open. Withdrawn as a completion. It is a true statement about demonstrability (item 3), and it is not a statement of preservation.
- **Allen's fourth reading:** what change in possibility must not narrow is **what can become actual, and with what joint odds.** Not what can be examined from a place. *(This wording fails. Exchange 93, results 672, 679: a turn of relative angle changes which outcome is certain, and separation narrows what can be settled. Replaced in result 682.)*
- On that reading, in the case with no meeting place:
  - the relationship is **kept** (items 1 and 2);
  - demonstrability and restorability are **lost** (items 3 and 4), and their loss is not a loss of anything the present contains. It is a limit on what any one place can do.
- So the strain I reported in result 658 goes. The second principle holds in that case, with no requirement on space, and with nothing in the present that makes no difference.
- **It still excludes the earlier counterexamples.** The blurring world narrows what can become actual with what odds. "Three patterns, one question" removes a three-way answer that could have become actual. Neither depended on a where.
- **What it no longer gives:** restoration (kept as a stronger, separate candidate, as Allen directs); and any constraint on the relationships through which possibility passes. Result 659's suggestion, that what has parted can always come together again, loses its support.
- Where the relationship ends up: when both commitments occur, it has become a pair of facts that respect it. Its consequence is then in the history of the whole for good, though in no one place.

**670. Attempts to break.** *(Deduction)*
- **A rival rule: the joint constraint holds only where the answers can be compared.** No observation from any place could tell it from R61. Against it:
  - whether answers can be compared is usually a matter of what happens later (a mirror, a turning back). Then the facts at the two things would depend on future events, against R26. Only where the absence of any meeting place is fixed by the present does the rival escape that;
  - it needs a geographic clause added to R61;
  - it is discontinuous: a meeting after any length of time, however great, requires the constraint; no meeting at all removes it.
  So the rival is not refuted. It costs an extra rule, and R26 in most cases.
- **Is "the history of the whole" meaningful where no place can hold it?** On Allen's premise a fact does not need a holder. But this commits CO to there being a fact of the matter about the whole that no part can reach. That is a real commitment, and some would decline it. It is compatible with every rule we have.
- **Can it ever be tested?** Not in this case, by construction. Its standing rests on the generality of R61 and on R3, not on observation.
- **Does the constraint need anything to pass between the regions at the time of the commitments?** Under the rules, no: R62. That a joint constraint is honoured with nothing passing is the same feature we accepted in exchange 34. This case removes the last appearance of a path.
- **Does a relationship that never meets a commitment have any consequence?** None in what is actual. It exists as what would constrain, like an opportunity not used.
- **Is item 2 really the same as item 1?** Under our rules a relationship is nothing over and above joint odds for some pair of questions. If there were relationships that constrain no possible pair of answers, they would be 1 without 2. We have none.

**671. What this does to "remaining available".** *(Summary; replaces result 661 in part)*
- Three things were run together under "available":
  1. **can constrain what becomes actual:** kept by change in possibility, everywhere, with no where;
  2. **can be demonstrated:** needs a place where the carriers' influences meet;
  3. **can be restored:** needs that and an available inverse.
- The second principle, on Allen's fourth reading, is about the first. The causal requirement of result 655 is about the second and third.
- The three counts of capacity stay apart, and the physical meaning of capacity is not identified with the number of parameters of a pattern.

---

## The four linked patterns, together and apart (exchange 93)

Allen provisionally accepts truths about the whole that no part can establish (R101). Check: `WORKSPACE/checks/four_linked_patterns.py`, one copy of the pattern throughout. Literature consulted at Allen's direction, for this question only: Ghosh, Kar, Roy, Sen(De) and Sen, "Distinguishability of Bell states", Phys. Rev. Lett. 87, 277902 (2001), arXiv:quant-ph/0106148; Bandyopadhyay and Russo, arXiv:2106.08721. No commitment mechanism, threshold, gravity or cosmological model.

**672. What survives when outcomes and odds change.** *(Correction; Allen's)*
- A reversible turn of relative angle can make an exit that was certain impossible, with nothing committing. So "what can become actual, and with what odds" is **not** kept by change in possibility, for any fixed examination.
- What is kept: **there is still an examination whose answer is certain**, the correspondingly turned one. The odds for a given examination change; the table of odds for patterns against examinations is carried along whole, with both changed together.
- Put without the table: what survives is **the pattern's place among patterns**: every difference between it and any other pattern the whole could have had, for examinations with any number of answers (result 651).

**673. Occurrence, truth about occurrences, establishing occurrence.** *(Allen's distinction)*
- An occurrence: a commitment. A truth about occurrences: that two answers agree. An establishing occurrence: a further commitment somewhere that holds both.
- The second needs no third. Used below.

**674. The four patterns.** *(Calculation, from our pair rules in the signed form)*

| pattern | both asked which route: agree? | both asked recombined exit: agree? | one of each | each alone |
|---|---|---|---|---|
| routes agree, exits agree | 1.00 | 1.00 | 0.50 | even |
| routes agree, exits differ | 1.00 | 0.00 | 0.50 | even |
| routes differ, exits agree | 0.00 | 1.00 | 0.50 | even |
| routes differ, exits differ | 0.00 | 0.00 | 0.50 | even |

- Two two-way distinctions make up the four-way one. A member alone shows neither.

**675. Arrangement 1: together.** *(Calculation)*
- One joint question with four answers gives each pattern its own answer with certainty (the table of odds is 1 on the diagonal, 0 elsewhere).
- Since the answer is certain, asking changes nothing (R64). The pattern is left as it was. The distinction is settled, established at one place, and nothing needs restoring.

**676. Arrangement 2: apart, local questions, answers compared afterwards.** *(Calculation; general statement from the literature)*
- Both asked which route: the answers settle routes-agree against routes-differ, and nothing else. Both asked recombined exit: the other two-way distinction, and nothing else.
- Best odds of naming the pattern, the first party asking any two-answer question and the second adapting: **0.5** (search over questions). A bound for any such one-way scheme: after the first answer the second holds one of four arrows in two dimensions, so at most 2 in 4.
- **From the literature, not from my check:** no scheme of local operations with communication in either direction, however many rounds, tells three or four of these patterns apart with certainty from one copy (Ghosh et al.). I checked one class of schemes only.
- After the local commitments the unasked distinction is **gone**: following "which route" with answers 0 and 0, the pair is the same whichever of the two routes-agree patterns it was (0.5 and 0.5). It was lost where something happened, which the second principle allows.

**677. Arrangement 3: apart for good, answers never compared.** *(Deduction)*
- By R61 the same joint odds hold as in arrangement 2. The pair of answers respects one two-way distinction, according to what the two were asked. No place holds both answers.
- A truth about the whole, with no establishing occurrence (R101).

**678. Arrangement 4: apart for good, with a second linked pair shared beforehand.** *(Calculation)*
- Each party asks one four-answer joint question of its own two members, one from each pair.
- Each party's answer alone is even over its four values, whichever pattern (0.25 each): nothing is shown locally.
- The pairs of answers that can occur, by pattern: (0,0),(1,1),(2,2),(3,3); (0,1),(1,0),(2,3),(3,2); (0,2),(1,3),(2,0),(3,1); (0,3),(1,2),(2,1),(3,0). **No pair of answers belongs to two patterns.**
- So **the complete four-way distinction is settled in the pair of answers**, with certainty, by local commitments alone. No one place can establish it unless the answers are brought together.
- The second pair's relationship is used up in this: afterwards each party's two members are related to each other, and nothing relates the parties.
- From the literature: one such shared pair is both necessary and sufficient for telling the four apart by local means with communication (Bandyopadhyay and Russo). My check shows the sufficiency.

**679. The five questions, by arrangement.** *(Summary)*

| | 1 together | 2 apart, compared later | 3 apart for good | 4 apart for good, with a second pair |
|---|---|---|---|---|
| original relationship survives, until a commitment | yes | yes | yes | yes |
| constrains which joint histories occur | yes | yes | yes | yes |
| complete distinction can be settled by the available interactions | **yes** | **no:** one two-way part | **no:** one two-way part | **yes** |
| some one place can establish the answer | yes | that one part, after comparing | nothing | nothing |
| earlier pattern can be restored | yes; the examination itself leaves it | only if brought together before any commitment | no | no |

- **Separation alone reduces what can be settled, and destroys nothing.** Between arrangements 1 and 2 the relationship is the same. What has gone is the four-answer question, which needs both members at one place.
- **An additional relationship restores what can be settled**, though not where it can be established.

**680. What this says about capacity, availability and existing relationships.** *(Deduction)*
- What can become actual next is fixed by three things together, not by the pattern alone:
  1. **the joint pattern** examined;
  2. **the relationships of passage:** which members are at one place, and which answers can be brought together;
  3. **the other joint relationships held** by the parties.
- **Existing relationships are a means, and they are spent.** A shared pair lets two separated parties jointly settle a four-way distinction that neither could settle locally. Doing so uses the pair up. So relationships are not only constraints on what becomes actual. They are part of what decides how much can become actual, and where.
- **On capacity.** Each party holding one member has two alternatives and can settle one two-way distinction. Holding two members it has four and can settle a four-way one, but only the shared pair makes the two parties' answers bear on each other. So there are two separate limits: how many alternatives a party has at hand, and what relationships join the parties. Neither is the number of parameters of a pattern. This may be nearer to what Allen means by physical capacity; I do not assume so.
- **Settled and established come apart by exactly the passage of answers.** In arrangement 4 the distinction is settled with nothing passing. To establish it, both four-valued answers must meet.

**681. The second kind of relationship: what the test shows for Allen's three readings.** *(Observation; all three kept open)*
- **Where the members are makes no difference to the constraint** (arrangements 1–4, first two rows). That fits reading 1 and reading 2.
- **Where the members are makes a large difference to what can be settled** (third row). So the relationship is not indifferent to spatial structure in what can be done with it. That tells against reading 1 in its strongest form and fits reading 2: the members have locations; the constraint needs no continuing passage; using it does depend on location.
- **A second joint relationship can stand in for being together.** With it, a question that needed both members at one place is settled with the members apart. So a joint relationship does part of what nearness does. That is at least suggestive for reading 3, that spatial relationships are one kind among relationships. Not more than suggestive: establishing still needs passage.

**682. A wording of the preservation principle that survives all four.** *(Candidate; not adopted)*
- Failed wordings: "what can become actual, and with what odds, is not narrowed" (fails by the turn of angle, result 672, and by separation, result 679); "can be brought out wherever influences can meet" (empty where there is nowhere, result 669).
- **Candidate:** *Until something becomes actual, change in possibility leaves every difference between patterns of the whole as it was: whatever an examination of the whole could tell apart before, a correspondingly changed examination of the whole could tell apart after. Which examinations can be carried out, and so what can be settled, depends besides on where the parts are and on what other relationships they hold.*
- Against the four arrangements: in 1 the examination is available. In 2 and 3 the difference between the four patterns is intact and the examination that would show it is not available. In 4 it is available again by other means. In each, what is lost is lost at a commitment.
- **What it asserts where no examination of the whole can ever be carried out:** the joint odds of whatever local commitments do occur (truths about the whole), and what would become settlable if further relationships were held. That is less than demonstrability and more than nothing.
- It separates **what the pattern is** from **what can be done with it**. The first is kept by change in possibility. The second is not.
- Restoration stays outside it, as a stronger candidate.

**683. From CO's rules, and from established theory.** *(Accounting)*
- **From our rules:** the pair structure and joint odds (exchanges 31–35), R61, R62, R64; hence the table of result 674, arrangement 1 given that a joint question may be asked of two members at one place, the particular local questions of arrangement 2, and the whole of arrangement 4. All in the signed form, so with addition (R19) assumed.
- **Supplied by established theory:** that **no** local scheme with communication does better in arrangement 2; that one shared pair is the least that suffices. These are statements over all schemes. I verified one class and one sufficient scheme.
- **From Allen's premise:** that arrangement 3 and 4 contain truths about the whole (R101).

**684. Attempts to break.** *(Deduction)*
- **Is "settled" in arrangement 4 real, if no one can ever know?** By R101, yes. Without R101 the claim has no content.
- **Is the candidate wording only "patterns of the whole change reversibly"?** Its first sentence is the level of result 651 that keeps examinations. It does not assert an inverse. Its second sentence is new.
- **"Examination of the whole" where none can be carried out.** The phrase is counterfactual there. Its cash value is stated in result 682. A stricter reader may want only that.
- **Does the second pair smuggle in passage?** It had to be shared beforehand, so passage at an earlier time. Relationships of joint constraint are made through passage (result 667). What the test shows is that they can then do work where passage is no longer available.
- **Does spending a relationship conflict with "a difference isn't lost unless something happens"?** No. It is spent at commitments.
- **The signed form is used throughout.** The qualitative pattern of results 679–680 depends on it only through the pair rules. I have not examined which of it would hold in a non-classical world of another form.

---

## Shared relationships as means: one pair, two pairs (exchange 94)

Check: `WORKSPACE/checks/shared_pairs_as_means.py`; no communication between the parties in any procedure. Literature consulted at Allen's direction: Dür and Cirac, "Non-local operations: purification, storage, compression, tomography, and probabilistic implementation", arXiv:quant-ph/0012148, section VIII. No commitment threshold, new constant or mechanism. Entanglement is not identified with possibility, nor its consumption with the destruction of possibility.

**685. The three statements.** *(GPT's, relayed by Allen; checked)*
- **No additional pair:** the four are not all identified locally (result 676; general statement from Ghosh et al.).
- **One additional pair:** identified through the joint answers (result 678).
- **Two additional pairs:** identified, and the original pair left in the corresponding pattern. **Verified:** for each of the four patterns supplied, the two answer-parities name it, and the original members are left in a linked pattern with overlap 1.000.
- The established result (Dür and Cirac, section VIII): a complete Bell measurement on separated members costs one fully linked pair if only the outcome is wanted and two if the system must be left in the corresponding state. Their procedure sends a member across and back and uses communication. I rebuilt procedures that need none, from Allen's description of GPT's; I have not seen GPT's.

**686. The two procedures, with no communication.** *(Calculation)*
- **One pair.** Each party asks one four-answer joint question of its own original member and its member of the added pair. Two commitments.
- **Two pairs.** First pair: each party lets its original member act on its added member (the added member is switched if the original is on route 1), then asks the added member which route. The two answers agree or differ as the original routes do. Second pair: the same the other way round, and the added members are asked the crosswise question. The two answers agree or differ as the original recombined exits do. Four commitments, none on the original members.
- **What the parties need if they cannot communicate: nothing further.** In both procedures every step is local. Each single answer is even (0.5 each, checked). The pattern is named only by answers taken together, so it is settled and not established at any place (R101).

**687. An answer open beforehand.** *(Calculation)*
- Both original members start independently on route 0. Asked jointly at one place, the four-way question would answer "routes agree, exits agree" or "routes agree, exits differ", 0.5 each.
- One pair: the joint answers name those two patterns with odds 0.5 and 0.5. Two pairs: 0.5 and 0.5. **The same odds**, as GPT found.
- **Only the second leaves the original members in the pattern named:** overlap 1 for every set of answers. After the one-pair procedure the original members are not related to each other at all: each is fully related to its own party's added member (1.0), and nothing relates the parties (0.0).
- In the two-pair case the original members **began unrelated and end fully related**. A relationship between them has been made, with nothing passing between the parties.

**688. Five things.** *(Summary)*

| | what it is | least means, parties apart | without communication? |
|---|---|---|---|
| 1 | identifying which pattern was supplied | one added pair | yes, as a truth about the answers |
| 2 | settling a question whose answer was open | one added pair | yes |
| 3 | leaving the original in the pattern the answer names | two added pairs | yes |
| 4 | establishing the answer at one place | the answers must meet: passage | no |
| 5 | the means for each | pairs shared beforehand for 1–3; passage for 4 | |

- Together at one place, 1 to 4 need no added pair: one joint question does all of them.
- 1 and 2 cost the same. Whether the answer was certain or open beforehand makes no difference to the means.
- 3 costs one pair more than 2. 4 is of another kind: no number of shared pairs gives it.

**689. The device's own action and the bare commitment.** *(Deduction)*
- Our earlier distinction (exchange 34, results 157–162, and the commitment specification, exchanges 67–68): a commitment settles which alternative became actual; what the device does to the thing besides is the device's own action.
- **The two procedures separate them cleanly.** Both give the same odds for the same answers. So the odds belong to the commitment. They differ in what is left. So what is left belongs to the device.
- And here the difference has a cost: **leaving the thing in the pattern the answer names takes one fully linked pair more.** Where the members are together that comes free, which is why we had not seen it as a separate thing.
- So "relationships among what remains stay intact" (R21) and the update rule for linked pairs describe a commitment **by a device of a particular kind**. A commitment can occur with the right odds and leave no such pattern behind. That agrees with Allen's qualification of exchange 68: what must be preserved about the remaining possibilities was not stipulated.
- One further thing the procedures show. In neither is there a commitment **of the original pair** to a pattern. The commitments are on other things, or on each party's pair of members. That the original pair is then in a named pattern (two-pair case) is a settled form, not an event at the pair: a certain prediction is not an actual event.

**690. How much relationship joins the parties, before and after.** *(Calculation; the measure is borrowed)*

| | one pair | two pairs |
|---|---|---|
| a linked pattern supplied | 2 → 0 | 3 → 1 |
| both on route 0, nothing shared | 1 → 0 | 2 → 1 |

- Units of one fully linked pair, by the standard measure of established theory, which I am borrowing.
- In no case does the relationship joining the parties go up. In the last case the original pair gains one and the added pairs lose two. *(Exchange 102, result 776: "relationship" here is of the linked kind. The parties' answers are correlated facts, and that correlation does come into being.)*
- Established theory: local doings cannot increase it. Our rules have the nearest thing in result 448: a relationship between things that never met appears only when cases are sorted by an answer.

### Capacity

**691. "A shared relationship occupies some capacity of its members."** *(Deduction, from our rules)*
- **What is occupied:** each member's own pattern. A member of a fully linked pair gives even odds to every question asked of it alone (results 433, 674). It carries no distinction by itself, and to that extent it is not free to be fully related to anything else (result 498).
- The member still has its two alternatives. They are held jointly.

**692. "…while supplying the joint arrangement with capabilities it otherwise lacks."** *(Deduction, from our rules)*
- **What becomes available:**
  1. **four joint alternatives addressable from one side.** Acting on one member alone carries the pair among all four linked patterns (that is how the four are built in the check). One member of two alternatives, alone, could be set in two ways only;
  2. **joint questions settled from apart:** one pair for each two-way joint question (results 686, 688);
  3. **a relationship handed to other things** (result 687).
- So the two statements are precise and compatible: **the members lose their separate patterns; the pair gains joint alternatives and the power to make joint distinctions actual between separated parties.** What is occupied is capacity of the first kind, alternatives at hand singly. What is gained is of another kind.
- On Allen's supposition to keep open: under our rules relationships do **both** constrain (which joint answers can occur) and enable (what can be settled and where). Result 680 already had the second.

**693. What is transferred, and what is spent.** *(Calculation and deduction)*
- **Transferred:** in the two-pair case with unrelated originals, relationship passes from the added pairs to the original pair. In the one-pair case the relationships joining the parties become relationships within each party.
- **Spent:** relationship joining the parties. Two pairs' worth goes in every case of result 690, less what the original pair is left holding.
- **Is the loss due to the commitment, the device's action, or redistribution?** The check separates them (part D, first step of the two-pair procedure):
  - before the devices act: the parties share 2.0;
  - after the devices act, nothing committed: still 2.0, and the action is undone exactly. **The device's action only redistributes.** The added pair's relationship is now bound up with the originals' agreement, and nothing is lost;
  - after the two local commitments on the added members: 1.0. **The loss is at the commitments.**
- **Why those commitments lose it.** Each local answer is open, even where the two answers together are certain. "A question whose answer is certain changes nothing" (R64) would protect the added pair only if the **joint** question could be asked of it, and that needs the two added members at one place, or another pair. So: **a relationship joining separated parties is spent when the only commitments available are local ones whose answers are singly open.**
- This is the second principle at work: until something becomes actual, the difference is kept, and is only moved. It goes at a commitment.

**694. Can a relationship supply a capability without being consumed?** *(Deduction)*
- **Exact reuse, yes, in two cases:**
  - *as a constraint, asked a question whose answer is certain, jointly:* nothing changes (R64, result 675). The relationship is used and is intact;
  - *in reversible use, with nothing committing:* it is redistributed and can be brought back exactly (result 693).
- **Exact reuse, no:** for making an open joint distinction actual between separated parties by local commitments. The relationship joining the parties cannot go up under local doings, and it goes down by what is settled. Nothing is left to use again.
- **Use that leaves a changed relationship:** acting on one member moves the pair among the four patterns. The relationship is there, and it is a different one.
- **Approximate reuse:** a faint use should take a little and leave most, as a faint marker did (results 12–14, 647). I have not calculated this for the present procedures.
- Established theory has relationships that assist a change and are returned whole, under the name of catalysis (from memory; not looked up). I do not know of one for this task.

**695. CO's reading.** *(Interpretation; kept apart from the results)*
- **What is spent is not destroyed.** The added pair's relationship becomes a truth about two occurrences: the pair of answers carries what the relationship was, for good. Patterned possibility has become history.
- **And capacity is released.** After its commitment each added member is a thing with its own pattern again, free to enter new relationships. Occupied capacity comes back at the commitment.
- So in this one arrangement both halves of Allen's sentence appear: possibility returns, history accumulates. I record this as a reading of the calculation. It does not show that the sentence holds generally.
- Nothing here identifies the relationship with possibility itself. The members' alternatives are the same in number before and after. What changed is how they are held and what has happened.

**696. Three sources, kept apart.** *(Accounting)*
- **Established quantum theory:** the costs of one and two pairs as least costs (Dür and Cirac); that local doings cannot raise the relationship joining the parties; the measure used in result 690; catalysis.
- **Our existing rules:** every number in the check (pair rules in the signed form, R61, R62, R64); that a device's reversible action loses nothing; that the loss is at commitments; occupancy (results 433, 498).
- **CO's interpretation:** settled against established (R101); the commitment against the device's action; spent relationship as history and released capacity.

**697. Attempts to break.** *(Deduction)*
- **Is "leaving the pattern costs a pair more" an artefact of my procedures?** The established result says two is the least for that. So no cheaper procedure exists.
- **In the one-pair case, was the open question really settled, if the original pair is not left in the pattern?** The joint answers have the odds the joint question would have had, and name a pattern. Nothing afterwards bears it out at the original pair. Whether that counts as the question having been answered is a matter of what "settling a question about a thing" means when the thing is not left as the answer says. Left open.
- **Does result 693 depend on the borrowed measure?** The numbers do. That the devices' action is undone exactly, and the commitments' is not, does not.
- **Does "capacity is released" contradict occupancy being a share of a fixed total?** No: result 567. Held jointly, then singly again.
- **Could the parties use a relationship of another kind, not a fully linked pair?** Not examined.

---

## Commitment as what it initiates (exchange 96)

Allen's working description: "A commitment ends one question and supplies the conditions for the next" (R102). Examined against the existing results. Conceptual: no mechanism, threshold, constant or formalisation. "Question" means something physically open in patterned possibility, with no reference to observers or apparatus.

**698. What resets.** *(Deduction, from R20, R21, the pair rules, results 433, 689–695)*
- Through a commitment of a thing on a question whose answer was open:

| | through the commitment |
|---|---|
| the pattern | replaced. For the ideal device, by the part of the old pattern that agrees with the fact. What else is left is the device's doing (result 689) |
| its alternatives | **persist.** The thing has the same alternatives as before |
| its odds | for the settled question: one answer certain. For other questions: new odds, fixed by the new pattern |
| its relationships | those that held the settled distinction jointly with other things: ended. Those among alternatives left open, and those not touching the question: kept (R21, for the ideal device) |
| its constraints | what was conditional on a partner becomes conditional on a fact |
| its available capacity | what the settled distinction occupied in relationships is released (result 695) |

- **Persists:** the thing; its alternatives; the laws; earlier facts; relationships the question did not touch.
- **Genuinely new:** a fact. A condition for what follows that is a fact and not a pattern. With other facts, truths about the whole (R101). For the individual thing, a pattern of its own where it had none.
- **Released:** capacity; the thing's own pattern.
- **Unavailable from then on:** the excluded alternatives, in that instance; the relationship between the alternatives of the settled question; restoration of the earlier pattern; any other distinction that was carried only in a relationship the commitment spent (result 676).

**699. Is a reset distinguishable from ordinary change in possibility, without defining one by the other?** *(Deduction)*
- Ordinary change can rearrange everything. A relationship forms and goes; interference vanishes and returns. So rearrangement is not the mark.
- **A mark that does not mention commitment.** Compare what the later pattern of the whole depends on.
  - *Ordinary change:* the later pattern is fixed by the earlier one, and fixes it. Nothing is dropped and nothing is added (the second principle, candidate).
  - *A reset:* the later pattern **depends on less than the earlier one carried**, and **on something the earlier one did not fix.** A thing open between two alternatives in any proportion, with any relationship between them, is afterwards simply at one of them. The proportions and the relationship have no bearing on what follows. Which one it is was not fixed by the earlier pattern.
- So a reset has two faces. It **forgets** (many earlier patterns, one later) and it **particularises** (one earlier pattern, several possible later). Change in possibility does neither. An irreversible loss with nothing selected (result 579) does the first only. That gives three kinds of change, told apart by what the later pattern depends on, with no use of the word commitment.
- **The view matters.** For one thing inside a larger arrangement, forming a relationship looks like forgetting: the thing alone loses its own pattern. Seen in the whole nothing is dropped. So the mark must be applied to the complete arrangement. "I'm a wave, then a new wave" can be true of the thing while, in the whole, nothing has happened. What makes it a reset is that the whole has no part holding the rest.
- The recovery test (100% against 52%, result 422) is this mark in another form.

**700. "Because something happened."** *(Observation)*
- The mark of result 699 says how the patterns before and after stand to each other. It does not show the occurrence between them. Under our rules nothing does: the rules give the two patterns and the odds. That something happened is the premise.

**701. Does every commitment require a change of pattern? No.** *(Deduction, R64)*
- Asking a question whose answer is already certain changes nothing: the pattern before and after is the same (R64).
- Allen keeps open whether an already-certain event can become actual: certainty and actuality are distinct. If it can, that commitment resets nothing in the pattern. Neither face of result 699 is present: nothing is forgotten, nothing is particularised.

**702. Then what, if anything, has changed?** *(Deduction)*
- Allen's suggestion: what subsequent possibilities are **conditioned upon**, though their odds and form are the same.
- Under our rules that is the only candidate, and it has no consequence for any odds. What differs:
  - there is one more fact, which can enter truths about the whole (R101);
  - history is longer by one occurrence.
- **This is where the working description strains.** "Ends one question" needs something to have been open. With a certain outcome nothing was, unless **whether it has yet happened** is itself a question. Three ways to take it, none chosen:
  1. a certain outcome does not commit: actuality needs openness. (Allen's note asks whether commitment requires uncertainty.)
  2. it commits, and the question ended is whether it has happened, its timing being open (as in the waiting law, results 411–414);
  3. it commits, ends no question, and the description covers commitments with open answers only.
- One case shows the matter is not idle. After a commitment at one member of a linked pair, the other's answer is certain given that fact, and Allen holds that nothing has yet happened there. Its own commitment, when it comes, has an answer certain relative to the whole and open in its own pattern. So "open" has to be said relative to something: the thing's own pattern, or the whole with the facts so far.

**703. Does a commitment select part of an existing pattern, or establish a new starting condition?** *(Deduction)*
- **Both, according to the view.**
  - *The complete arrangement:* an ideal commitment leaves the part of the old pattern that agrees with the fact (R20). In form, nothing is there that was not there. It selects.
  - *The individual thing:* it had no pattern of its own, being bound up with others, and now has one. That is a new starting condition for it.
- And three ways in which more than selection occurs even for the whole:
  - **other questions open.** Settling one question leaves the thing with definite new odds for every other. Committed to a place, it is open as to where it goes next;
  - **relationships exist given the answer that did not exist before** (result 448): things that never met are related once cases are sorted by the answer;
  - **the device's own action** may leave something that was no part of the old pattern (result 689).
- So "supplies the conditions for the next" is stronger than selection, and the rules bear it out: it is R93, commitment restructures subsequent possibility.
- What it does **not** supply: new alternatives. The thing has the same ones.

**704. What happens to a question that has been settled.** *(Deduction)*
- An electron committed to a place spreads again (R96). That it was there is a fact. Where it is now is open.
- **Is this the physical meaning of possibility returning?** Under our rules it is the plainest one: the thing has all its alternatives, and they are open again, from a new starting pattern. It agrees with the reading in result 571 (the number of alternatives never changed; their openness returned) and with result 695 (capacity released).
- **Reopening the same question, or a new instance? A new instance.** "Where was it then" has its answer for good (R87). "Where is it now" is another question, about another occasion, and is conditioned on the first's answer.
- That gives a second mark of a reset, again without the word commitment. **In change within possibility the same question can come back to exactly its former state**, since nothing was ever settled. **After a reset the old question stays answered, and only new instances open.**
- The occasions need no universal clock. Each new instance is "what next, given that".

**705. Capacity and relationships.** *(Deduction)*
- In the procedures with shared pairs: reversible interactions moved relationships about and occupied capacity; local commitments spent the relationships and left particular answers and new patterns (results 686–695).
- *(Not in general. Exchange 97, result 714, GPT: a commitment can settle one distinction and concentrate another relationship, 0.569 to 1 in one case. True on average, and for a complete question.)* **Does commitment release capacity in general? Yes, under our rules, in this form:** a commitment releases, for the thing the question was asked of, whatever the settled distinction occupied in relationships with things outside it. It follows from what a commitment leaves (R20 with the rule for linked pairs), not from anything special to those arrangements.
- Qualifications:
  - a commitment that leaves several alternatives open releases only part (R21);
  - a commitment with a certain answer releases nothing (R64);
  - "the thing" is whatever the question was asked of. Asked of two members together, the pair is released from its relationships outside, and its members end related to each other (result 687);
  - the device may bind the thing anew.
- *(The slogan is withdrawn, exchange 97, result 715.)* **The picture this gives, as an interpretation:** interaction binds possibility into relationships, so that each thing has less pattern of its own and the whole in which its coherence lives grows (results 488–490). Commitment cuts that back: the thing has its own pattern again, and what was held jointly has become history. Interaction occupies; commitment releases and records.
- This bears on Allen's note: a thing becomes more determinate through accumulated relationships **and** through commitments, by different routes. The first is reversible and occupies capacity. The second is not and frees it.

**706. The direction of time.** *(Assessment)*
- The description gives an order: a fact conditions the possibilities from which later commitments arise, and not the other way (R26, R87).
- **That order is partial, and needs no universal present.** Separated commitments that cannot influence one another stand in no order (R61). What there is, is a succession along each line of conditioning.
- **Does it explain the direction, or restate it? Mostly it restates it.** "Ends", "next" and "supplies conditions for" already face one way. Our earlier finding stands: the rule for commitment is the same both ways when the conditions at the two ends are exchanged, and the direction lies in which side the fact conditions (results 361, 378).
- What the description adds:
  - it says what the asymmetry **is**: a fact organises the possibilities on one side of it and not the other. The two faces of result 699 are that asymmetry seen in the patterns: on the one side the pattern carries proportions and relationships the fact does not fix, on the other it does not;
  - it gives a division of labour for time that agrees with Allen's recent supposition (R89): change and duration belong to patterned possibility between occurrences; succession belongs to the occurrences.
- What is still unexplained: why a fact conditions only one side.

**707. "Condition" is not peculiar to facts.** *(Attempt to break)*
- A wall conditions what is possible beyond it, with nothing having happened (results 268–270). A pattern conditions what can follow from it. So "supplies the conditions for subsequent possibility" is true of arrangements and patterns generally.
- What is peculiar to a commitment is that the condition is **a fact**: it cannot be undone, and it enters truths about what has happened. That is carried by "ends one question", not by "supplies the conditions".

**708. Three descriptions compared.** *(Assessment)*

| | says | physical content under our rules | difficulty |
|---|---|---|---|
| "a consequence that can itself have consequences" | a commitment has effects | **little that is distinctive:** an uncommitted possibility also has consequences, which cascade (results 424–430) | does not tell a fact from a possibility |
| "makes one possibility actual" | one alternative is what happened | the exclusion of the others (results 422–430). Silent on what is left and on what follows | none found. Covers the certain case |
| "ends one question and supplies the conditions for the next" | something open is settled; the fact conditions what follows; something is open afterwards | the second, **plus:** one question and not all (R20); restructuring (R93); openness again ("possibility returns") | needs something open beforehand (result 702) |

- **They are not equivalent.** The third implies the first, and implies the second wherever an answer was open. The second does not imply the third: it says nothing of what follows, and it allows a commitment with nothing open.
- **Can any be ruled out?** The first, as a definition, fails to distinguish. None is contradicted by a result.
- **Does the third improve the premise?** It gathers into one sentence three things Allen held separately, and each is supported by the rules. Its one commitment beyond them is openness. That is a real choice, and it is reading 1 or 2 of result 702.
- It is compatible with the central distinction: possibility supplies the structure of each question and of the conditions; commitment supplies which answer.

**709. Attempts to break the description.** *(Deduction)*
- **Nothing observable changes:** the certain outcome. Strains it (result 702).
- **Histories converge** (results 385–388): the conditions two different answers supply can later become the same, through further commitments. So "supplies the conditions for the next" is true at each step and does not promise lasting distinguishability. Allen has left that open.
- **Relationships survive:** a commitment that leaves several alternatives open keeps the relationships among them (R21). Consistent: it ends **one** question.
- **Several separated commitments:** two members of a linked pair each commit. On our rule they are one joint commitment (R61, result 389), ending one joint question, with no place and no order of its own. "The next" is then what is open given both facts. The description holds if a commitment need not be at one place.
- **An opportunity not used** (results 410–412): the part in which nothing has responded is reweighted with nothing actual. It looks like a pattern organised around "not yet". It is reversible, so by result 699 it is not a reset. It becomes one only where "not yet" is itself settled.
- **Is there always a next?** The description says so. Allen's speculation that everything may return to absolute possibility (R90) would be a last commitment with no next. He keeps that apart.

**710. The central question.** *(Summary)*
- *Is commitment the transition through which patterned possibility becomes the condition of further patterned possibility, with an actual occurrence between them?*
- **Under our rules, yes, with three things to be kept in view.**
  1. What marks the transition, without using the word commitment: the later pattern depends on less than the earlier carried and on something the earlier did not fix; and the old question stays answered while only new instances open.
  2. The occurrence between is not shown by the rules. They show the before, the after and the odds.
  3. The certain outcome. Either it is not a commitment, or a commitment can occur with no transition in the pattern at all.
- Nothing here says when a commitment occurs.

---

## Determination, occurrence, and what is given (exchange 97)

Working statement recorded: "Possibility can return without history returning" (R103). Candidates: G29, G30. Conceptual apart from one small check (`WORKSPACE/checks/commitment_concentrates.py`). No mechanism, threshold, constant or model. README not updated.

**711. If uncertainty were required for commitment, which of two linked things committed?** *(Deduction)*
- Two linked things whose answers must agree. Reckon A first: A's answer was open, B's is then certain. Reckon B first: the reverse.
- If a commitment needed an answer open given the facts so far, then under the first reckoning only A committed, and under the second only B. **The answer depends on the order of reckoning, which R61 says has no physical significance.** Allen's own condition on R61: "There needn't be a physically meaningful first commitment."
- So **reading 1 of result 702, in that form, is excluded by our existing rules.** A commitment cannot require uncertainty relative to everything that has happened.
- Two ways remain in which something like it could hold, and neither is forced:
  - uncertainty in the thing's **own** pattern: both answers are open there, both commit;
  - the two are **one** joint commitment of one open joint question (result 389).
- The first of these is what the collision tests.

**712. Will collide, are colliding, have collided.** *(Deduction)*
- Four things, in Allen's terms:

| | what it is | belongs to |
|---|---|---|
| determination | the present arrangement fixes what is to occur | patterned possibility: its structure |
| certainty | the odds are one | patterned possibility: the same thing seen as odds |
| occurrence | it happens | commitment |
| actualization | it has happened: a fact, and from then on given | commitment, and history |

- **"Certainty doesn't accomplish the collision."** Agreed, and the rules have always kept them apart: a certain prediction is not an actual event (exchange 34).
- **Are determination and commitment doing different jobs? Yes.**
  - Determination is how far the structure narrows what can happen. At its limit one thing can happen.
  - Commitment is its happening.
  - Where several things could happen, the happening also settles **which**. That made it look as though settling which were commitment's job. It is what an occurrence does when more than one thing was open. Its own job is **that**.
- This fits the central distinction exactly. Possibility supplies the structure of what can happen, including the case where the structure leaves only one thing. Commitment supplies what does happen.
- And it fits result 711: a commitment does not need anything to have been open.

**713. Can an occurrence be inevitable, time included, and still supply a new physical condition?** *(Deduction)*
- *(Confused two things. Exchange 98, result 722, GPT and Allen: R64 is about an ideal examination of an already-certain answer. An inevitable collision still excavates a crater. What the rules lack is any signature of its becoming actual **beyond** its physical consequences.)* **In content, under our rules: no.** A question whose answer is certain changes nothing (R64). The arrangement after an inevitable collision is the one the earlier arrangement already led to. No odds anywhere differ according to whether we say a commitment occurred. The recovery test shows nothing either.
- **In standing: yes.** Before, the crater is what the arrangement leads to. After, it is something there, which whatever follows starts from. What follows then depends on it directly, and no longer through the arrangement that led to it.
- I cannot make that difference show in any odds, and I do not resolve it by calling "has it happened yet" an open question. As Allen says, that would assume the becoming under investigation.
- So, plainly: **that an inevitable occurrence makes a difference by occurring is the premise.** The rules neither give it nor contradict it. A world in which the pattern simply went through the collision, with nothing becoming actual, has the same odds everywhere.
- What the rules do require, from result 711, is that occurrences of this kind be counted. So the premise is at least not idle in the rules: without certain-answer commitments the linked pair has no consistent account of who committed.

**714. A commitment can concentrate a relationship.** *(GPT's example; verified)*
- Joint pattern with contributions √0.9 on routes 0 and 0, √0.05 on 1 and 1, √0.05 on 2 and 2. A local commitment distinguishes route 0 from routes 1 and 2 together, leaving the survivors' relationship intact.
- Verified, by the same borrowed measure: before 0.569. After "route 0" (odds 0.90): 0. After "route 1 or 2" (odds 0.10): **1.000**. Average afterwards 0.100.
- In the second case the thing is **more** bound up with its partner than before. Its own pattern went from odds 0.9, 0.05, 0.05 to 0, 0.5, 0.5.
- **So result 705's general claim is wrong.** A commitment releases what the settled distinction occupied. It does not follow that the thing is left freer. Where alternatives remain open, their relationship is kept and is now the whole of the pattern.
- What stays true: on average the relationship does not rise (established theory; here 0.569 to 0.100); and a complete question leaves none (0 in every case).

**715. "Interaction occupies, commitment releases and records": withdrawn.** *(Correction)*
- Each half fails:
  - *interaction occupies:* a reversible interaction can also remove a relationship (results 433, 567);
  - *commitment releases:* result 714;
  - *and records:* a commitment need not leave a lasting record; histories can be brought to one present (results 385–388).
- **Allen's candidate (G29):** "Interaction reorganises possibility. Commitment establishes a fact around which subsequent possibility is organised."
- Against the cases:

| case | does it hold? |
|---|---|
| a relationship forms, or is removed, reversibly | yes: reorganised |
| the procedures with shared pairs | yes: the devices reorganise; the answers are facts; what follows is organised around them |
| GPT's concentrating commitment | yes: the fact "not route 0" leaves possibility organised around it, with the survivors more bound |
| a certain outcome | yes as to the fact; the organisation is unchanged in form |
| histories that converge | yes at each step; it promises no lasting record |

- It claims less than my slogan and is not broken by anything tried. It says nothing about amounts of capacity, which seems right: result 714 shows there is no general rule about them case by case.

**716. What resets: what is given.** *(Deduction)*
- Allen: "Could what resets be what is GIVEN to subsequent possibility, rather than necessarily the alternatives, their odds or the amount of relationship? An outcome becomes a condition."
- Check against what result 698 listed. The alternatives persist. The odds may or may not change (R64). The amount of relationship may fall, stay or rise (result 714). **None of those is common to every commitment.**
- What is common: **an outcome that was in prospect is afterwards something there.** In the open case the outcome was one of several. In the certain case it was the only one. In both it passes from what the arrangement could or would lead to, to what possibility proceeds from.
- So yes. Of everything we have called a reset, this is the one thing every commitment does. The two marks of results 699 and 704 are what it looks like when an answer was open.

**717. "Ends one question", revised.** *(Deduction)*
- With an open answer, an outcome's becoming given ends a question: the answer is given.
- With a certain answer, no question ends. A prospect ends. "Will" becomes "has".
- So R102's first clause holds for open answers, and **"an outcome becomes a condition"** is the form that holds for all. Its second clause, supplying the conditions for the next, is the same statement.

**718. Does it connect Allen's six?** *(Assessment)*

| | as an aspect of "an outcome becomes a condition" |
|---|---|
| commitment ending a question | where the outcome was one of several, its becoming given is the question's end |
| a fact supplying subsequent conditions | the given is the condition |
| possibility returning | possibility proceeds from the given: the same alternatives, open as new instances. Nothing was used up; something was added to what is given |
| history accumulating | what has become given is not un-given (R87). Each occurrence adds |
| determinacy through accumulated history | the more is given, the more what follows is organised by it: the crater and the light |
| a certain prediction against an actual occurrence | a prediction, however certain, is what the given leads to. It is not itself given |

- "Possibility can return without history returning" (R103) is the third and fourth together.
- **All six can be read as aspects of one statement.** Candidate wording, not adopted: *At each occurrence an outcome becomes part of what is given, and possibility proceeds from what is given.*
- That is close to what "becomes actual" means in the premise. So what has been found is a unification of Allen's suppositions under the premise, not a new result (result 720).

**719. Three distinctions the candidate needs.** *(Deduction)*
1. **The fact, and the arrangement it leaves.** The impact is a fact for good. The crater is part of the present arrangement, and can be changed or worn away. By the first principle what subsequent possibility encounters is the present. So **facts accumulate; the given arrangement need not.** Determinacy comes from accumulated history only so far as the consequences of facts persist in the present. Allen has left open whether they must (exchange 65).
2. **What is given by occurrences, and what is given otherwise.** A wall conditions what lies beyond it with nothing having happened. The form of patterned possibility, and the laws, are given too. So occurrences **add to** the given. They are not its only source. (The four headings of result 604.)
3. **Given along lines of influence, and given to the whole.** There is no universal present. A fact is given to the possibilities it can influence. For a linked partner elsewhere it is given only in the sense of a joint constraint: the partner's own pattern is unchanged and nothing has happened there. So "given to" has the same two senses as "relationship" (G28).

**720. Is it one principle, and is it physical?** *(Assessment)*
- **One principle: plausibly.** The six do not need separate assumptions once "an outcome becomes a condition" is granted with R87.
- **Physical content under our rules:**
  - where an answer was open: the marks of results 699 and 704, and the 100% against 52% recovery;
  - where it was certain: none.
- **So it is not derived.** It says what the premise means by becoming actual, uniformly for open and certain outcomes, and it is consistent with every rule. The rules cannot distinguish it from a world where certain outcomes merely come about in the pattern.
- What it buys: commitment no longer has to be understood through exclusion, or through uncertainty. Exclusion is what happens to the other alternatives when there were any.

**721. Attempts to break.** *(Deduction)*
- **Is "given" only "earlier"?** In change within possibility the later arrangement fixes the earlier as much as the earlier the later. Neither is given to the other in a one-way sense. One-wayness comes in only with an occurrence. But that is to say the asymmetry is the occurrence, which is the premise again.
- **A world of pure possibility with a certain course.** It has will, is and has as relations of earlier and later, and no becoming. Our rules cannot tell it from Allen's world in the certain case. Not broken; not confirmed.
- **Result 711 and a joint commitment.** If the two linked commitments are one, neither has a certain answer and the argument does not force certain-answer commitments. True. But then a commitment has no one place, and each member's part in it still has to happen where that member is.
- **Does "organised around a fact" survive convergence?** Yes, as a statement about each step. The organisation can later be the same for two different facts.
- **Does G29 say anything?** Less than the slogan it replaces. Its content is the division: reorganising is possibility's, a fact is commitment's.

---

## What constitutes an occurrence (exchange 98)

Working description accepted: "An outcome becomes a condition" (R104). Candidate articulation recorded (G31). Conceptual. No mechanism, threshold or constant. README unchanged.

**722. Consequences, and a signature beyond them.** *(Correction; GPT's and Allen's)*
- In result 713 I said an inevitable occurrence supplies no new condition "in content", citing R64. **R64 does not say that.** It says an ideal examination of an answer already certain need not change the pattern. An inevitable collision excavates a crater, releases energy and restructures what is possible afterwards.
- Two things:
  1. **the physical consequences of an occurrence.** These are large in the collision and nothing in the rules denies them;
  2. **an additional signature of its becoming actual, beyond those consequences.** Under our rules there is none where the outcome was certain.
- Allen does not presently require the second. So result 713 should read: an inevitable occurrence has all its physical consequences; the rules show no further mark of its having become actual.

**723. Determinacy.** *(Recorded; Allen's inclination)*
- Determinacy depends on what of history persists in the present. History accumulates. The arrangement it leaves need not become more constrained: an explosion may destroy constraints.
- This agrees with result 719 (facts accumulate, the given arrangement need not) and with the first principle.

**724. The loophole: openness judged against each occurrence's causal past.** *(Deduction)*
- Two separated linked commitments. Neither lies in the other's causal past. Judged against the facts in its own causal past, each answer is open. Each is certain only conditional on the other.
- **Does this keep order independence while allowing a requirement of uncertainty? Yes.** The test makes no reference to any order of reckoning. Both commit. Result 711 excluded only the test "open given everything that has happened".
- What it costs:
  - it needs a causal past, so the limit on influence (R79, provisional) or order as reachability (R82, on trial);
  - where one linked commitment lies in the other's causal past, the later answer is certain, and under the requirement the later event is not a commitment. Yet no odds distinguish that arrangement from the separated one. Whether it counts as an occurrence would change as the two are moved from beside each other to one after the other, with nothing observable changing.
- So the loophole is sound, and the requirement of uncertainty is **not excluded** in this form. Nor is it supported. The question of inevitable commitments stays open, as Allen directs.

**725. The collision, stage by stage.** *(Deduction)*

| stage | under our existing principles |
|---|---|
| passes a million kilometres; a thousand; one | **descriptions of continuous change.** Nothing marks these distances from those between them. The arrangement at each conditions the next and is fixed by it equally |
| makes first contact | a description, for bodies that act on each other across a distance. Where "contact" begins is a convention |
| molecular bonds break | **the first stage where the rules can find occurrences**, if which bond, when, and where the released energy goes are open and become settled |
| a shock wave develops; a crater forms | descriptions, at a larger scale, of a great many changes and of whatever occurrences are among them |

- What distinguishes the third row is the only thing our rules have to distinguish anything by: alternatives that were open and are afterwards settled, in the whole and not merely for a part (results 699, 704).

**726. One commitment, many, or a description at another scale?** *(Deduction)*
- **Under our rules: a description of an arrangement of commitments at another scale.**
- Allen's distinction applies (result 673): an occurrence; a truth about occurrences; a further occurrence that establishes it. "They have collided" is a truth about very many occurrences. It needs no commitment of its own.
- **This lets the collision be inevitable while every occurrence in it was open.** Which bonds broke, and when, need not have been fixed. That a crater of about that size would form was. Determination at one scale, openness at another. Nothing in that requires a commitment whose own answer was certain.
- But Allen's case is stipulated as **completely** determined. If that includes every detail at every scale, the rules find no occurrence in it anywhere (result 729).

**727. The other cases.** *(Deduction)*

| case | an occurrence, by our existing principles? |
|---|---|
| a freely propagating electron | none required. Change in possibility. Whether a persisting thing keeps committing is Allen's old open question (exchange 12) |
| an electron passing a double slit | none as to which slit: interference forbids it (R9). Possibly one as to **passing at all**: if absorption in the screen would be a fact, not being absorbed is settled with it (results 255–258). Something can happen there without settling the route (exchange 6) |
| an electron arriving at a detector | **yes.** Where it arrives was open and is settled. Something must happen there, or odds mean nothing (R5) |
| a bound electron in a stationary pattern | none. It turns. Its relationship with what binds it persists. Nothing happens |
| a reversible interaction, later undone | none. The whole is as it was. Before it is undone nothing local tells it from a commitment (results 415, 422) |
| a completely determined transfer of energy | none the rules can find. Energy moving is not the mark: influence occurs with no energy moving (R74), and energy moves in reversible change |
| the formation of a relationship with no commitment | none, by description. Reversible |

**728. What our principles require of occurrences.** *(Summary)*
- **They cannot be everywhere.** If every moment of change were an occurrence there would be no reversible change, no interference and no eraser. So there are stretches of change with none. *(Too strong. Exchange 99, result 735, GPT: interference shows only which distinctions have not been settled. Occurrences that settle other distinctions, or have certain answers, leave it intact.)*
- **They are not the same as:** an interaction (some are undone); a transfer of energy; a change of pattern; the forming of a relationship. Allen's four cautions are each borne out by a result.
- **There must be some,** at least where alternatives are settled: something happens at the screen (R5). *(Exchange 99, result 736: that is Allen's premise with an observation, not a consequence of the rules of possibility.)*
- **Separated ones have no order** (R61), and linked ones count jointly.
- **Relationships are lost at them, and only at them** (result 693; the second principle). *(Wrong as stated. Exchange 99, result 742: particular relationships are removed by reversible interaction, and a commitment can raise one. What goes only at a commitment is the relationship between the alternatives it settles, in the complete arrangement.)*
- **An interaction supplies the opportunity** (R27b). That every occurrence needs one was adopted from the cases examined, not established (result 407).
- So the principles fix occurrences from two sides: not everywhere, and not nowhere. **Which interactions or arrangements are occurrences, between those, they do not say.**

**729. Can "an outcome becomes a condition" pick out occurrences without our already knowing which they are?** *(Deduction)*
- **Where alternatives were open: yes, in principle.** Look at the complete arrangement. If the later pattern depends on less than the earlier carried and on something the earlier did not fix, an outcome has become a condition. If everything is still held somewhere, it has not. In practice that is the recovery test, which may be far beyond reach.
- **In completely determined change: no.** Each arrangement is an "outcome" of the one before and a "condition" of the one after. The phrase applies at every instant or at none. It supplies no reason to pick first contact over the kilometre before it.
- **A condition changing continuously, against a new condition being established.**
  - *Changing continuously:* each arrangement fixes the next and is fixed by it. The conditioning runs both ways. Nothing is given to what follows that what follows does not equally give back.
  - *Established:* one way only. What follows starts from it and cannot fix what it came from.
  In determined reversible change there is only the first. So "given", in the one-way sense Allen means, has no foothold there unless it is put in.

**730. Have we approached commitment too exclusively through uncertainty and selection?** *(Assessment)*
- **Yes, and the rules made us.** Selection is the only thing an occurrence does that our rules can see. Where nothing is selected they are blind to it.
- So the commitment problem has been standing in for a prior one: **what is a physical event.** The two are the same gap from two sides. "When does a commitment occur" asks it of open alternatives. "Which stages of the collision are occurrences" asks it where nothing is open.
- Result 728 is what we have toward the prior question: a list of what an occurrence is not, and two bounds.

**731. Where a new assumption would be needed.** *(Summary)*
- Three places, and they are alternatives to one another.
  1. **Occurrences require openness** (in the causal-past form, result 724). Then a completely determined course contains none, and every fact is, or is a truth about, occurrences with open answers. Inevitable events are truths about many such (result 726). This adds no new kind of thing. *(But it is an addition: exchange 99, result 737. The premise does not ask for two or more outcomes.)* It denies Allen's inevitable commitment at the finest scale.
  2. **Occurrences do not require openness.** Then something else must say which stages of determined change are occurrences. Nothing we have does. It would be a criterion on interactions or arrangements, which is a rule for commitment by another name, and it could not be irreversibility (R18).
  3. *(Not excluded in general: exchange 99, results 735, 743.)* **Becoming is continuous:** every stage is an occurrence. Excluded by result 728, unless occurrences of that kind are something other than commitments, which would be a third primitive.
- I do not choose. The first is the only one that needs nothing new, and it is the one Allen is reluctant about.

**732. Allen's three sentences against the rules.** *(Check)*
- "Possibility supplies the conditions for occurrence": agrees with possibility supplying the structure, and with an interaction supplying the opportunity.
- "Occurrence supplies the conditions for subsequent possibility": R104, R93.
- "History accumulates through that succession": R87. The succession is an order along lines of conditioning, not one order for the world (result 706).
- No conflict found. Result 729 bears on it: in determined change "supplies the conditions for" holds between any two stages, so the sentences need occurrences to be already distinguished.

**733. Attempts to break.** *(Deduction)*
- **Is bond-breaking really open?** I have assumed the usual physics, in which when and which are matters of odds. If it were determined, row three of result 725 joins the others.
- **Does "a truth about many occurrences" make the crater less of a fact?** No more than the agreement of two answers (R101). But it does mean "the collision" is not itself an occurrence.
- **Could a determined stage be an occurrence with no mark?** Yes, by the premise. Then nothing distinguishes one stage from another, and how many occurrences a collision contains has no answer.
- **Is the two-way against one-way distinction just reversibility again?** Close. But it is stated of conditioning, not of whether a process can be run back: the blurring world (result 637) is one-way without an outcome, and it has no facts.
- **The slit screen.** If passing is an occurrence, then "a freely propagating electron" is rarely free: anything it could have been stopped by supplies one. Not pursued.

---

## Which distinctions can become actual (exchange 99)

GPT challenges both bounds of result 728 and the claim that requiring openness adds nothing. Check: `WORKSPACE/checks/coarse_commitment.py`. No mechanism, threshold, constant or web. Continuous becoming is not adopted. No third primitive. README: one stale link corrected at Allen's request, nothing else.

**734. Three routes, a coarse commitment.** *(GPT's example; verified)*
- Routes A, B, C with equal contributions. Odds of finding the original pattern again afterwards, the answer not sorted:

| what was settled | recovery | A–B relationship | A–C relationship |
|---|---|---|---|
| nothing | 1 | intact | intact |
| "among A and B" or "on C" | 5/9 (0.5556) | **intact** | gone |
| every route | 1/3 (0.3333) | gone | gone |

- With no contribution on C the coarse answer is certain beforehand: recovery 1, the A–B relationship intact, however many times the commitment is repeated.

**735. Does interference exclude continuous becoming? No.** *(Correction; GPT's)*
- In result 728 I argued that occurrences cannot be everywhere, or there would be no interference. That assumed every occurrence settles the distinction that interferes. It need not.
- **Interference establishes what cannot have been settled. It does not establish that nothing happened.** An occurrence leaves an interference intact if it settles some other distinction, or settles a distinction whose answer was certain.
- So what our rules exclude is narrower: **a distinction that shows interference, or that can be recovered, has not been settled with an open answer.** Repeatedly settling such a distinction freezes it (results 413–414).
- What they do not exclude: occurrences, even continual ones, whose answers are certain; and occurrences that settle distinctions other than the one in question.
- **Could becoming be continuous in some respect while particular distinctions remain unresolved? Under our rules, yes.** R64 makes a commitment with a certain answer change nothing, so nothing counts against any number of them. Allen's lead of exchange 12 was of this kind: committing to existence need not mean committing to a location.
- Not adopted. The point is only that the rules do not forbid it.

**736. Is "something happens at the screen" derived, or the premise?** *(Acknowledgement)*
- **The premise, with an observation.** The premise says possibility becomes actual. Observation says marks appear on screens with stable frequencies (R5, taken for granted from the start).
- The rules of possibility do not require any occurrence. A world in which patterns went on for ever with nothing becoming actual would satisfy every one of them.
- So result 728's second bound is not a result about possibility. Commitment is a premise, and Allen is comfortable with that. I had listed it as something "our principles require" without saying which principle.

**737. Requiring uncertainty is an addition.** *(Correction)*
- The premise: possibility becomes actual. Nothing in it asks for two or more outcomes beforehand. "Possibility supplies the structure of what can happen" covers the case where the structure leaves one thing.
- In result 731 I said that requiring openness "adds no new kind of thing" and was "the only one that needs nothing new". The first is true and the second is not. It adds a restriction on what can become actual, and brings with it the problem of result 738.

**738. If openness is required, which question?** *(Deduction)*
- Allen's case: the collision is certain as a collision, open as to the first molecule to make contact, certain as to some transfer of energy, open as to its distribution. Whether "the outcome was open" depends on the description and the scale.
- So a requirement of openness needs the alternatives to be fixed physically, not by our choice of words. Without that it says nothing definite.
- Even with the alternatives fixed physically (result 740), they come nested: the arrangement distinguishes the coarse and the fine together. A requirement of openness would then let the fine ones commit and not the coarse ones, though the coarse are just as physically distinguished. That is a cost of the requirement, not a contradiction.

**739. Selection, or becoming actual with selection accompanying it?** *(Deduction)*
- For each of Allen's cases, four things:

| case | the physical change itself | alternatives available | a reversible version |
|---|---|---|---|
| absorption of a photon | energy passes from light to matter; the two become related | when; by which absorber | light and one absorber exchanging energy back and forth, nothing settled |
| emission | the reverse | when; in which direction | emission into an enclosure that returns the light |
| a bond forming or breaking | two things come to be, or cease to be, bound; energy goes elsewhere | when; where the energy goes | the two alone, with nowhere for the energy to go: they part again |
| a collision of two particles | their motions become related | which way each goes | always, in principle: the pair keeps every alternative jointly |
| a transition between patterns | a thing open between two patterns, changing steadily | when | the steady change itself, which runs back |

- In every case the **physical change** has a version in which nothing is settled and all is undone. So the change is not the occurrence. Allen's caution holds: an interaction is not a commitment, nor is a transfer of energy or a relationship forming.
- In every case **alternatives** are usually available, mostly as to when and where the energy goes. But the change does not need them, and a **selection** is made only if something occurs with them open.
- So the cases fit the second reading: **an occurrence is something becoming actual. Where several outcomes were possible, a selection goes with it.** They do not fit "an occurrence is the physical change", and they do not require "an occurrence is a selection".
- The rules are neutral between the two readings of commitment, because where nothing is selected they show no mark. Result 712 already put commitment's own job as "that it happens".

**740. What makes a distinction one that nature can settle.** *(Deduction, from R9, R22, R73)*
- Our rules contain one statement on this, made for the case with no experimenter (exchanges 8–9): **the alternatives are those the surroundings would respond to differently** (R22).
- So a distinction is physically there, and not only in our description, when **something in the arrangement itself is so related to it that that thing's own alternatives depend on it.** "Nothing settled doesn't mean nothing distinguished" (Allen, exchange 26).
- Applied:
  - *"passes a million kilometres":* nothing responds to that distance differently from its neighbours. A mark in our description. **It cannot become actual as such;**
  - *"among A and B, or on C":* physically there only if something responds one way to C and the same way to A and to B;
  - *"which slit":* not physically there in an interference arrangement. Nothing responds differently, and nothing is singled out before commitment, including how routes are grouped (R9);
  - *"a bond has broken":* fragments and released energy respond;
  - *"they have collided":* responded to by an immense number of things at once.
- This answers the problem of convenient descriptions: **the arrangement chooses the questions, by what in it responds.** It does not choose a scale. It usually supplies many at once.

**741. Three standings of a distinction.** *(Deduction)*
1. **Describable only.** Available to us; nothing in the arrangement depends on it. It cannot become actual as such.
2. **Physically distinguished, unsettled.** Something's alternatives depend on it. This can be undone. Necessary for becoming actual, not sufficient.
3. **Actual.** It has been settled: an outcome has become a condition.
- And beside these: **true of what is actual.** A distinction of the first kind can be true or false of facts without having been a question that was settled. "Among A and B" is true if A was settled. "They collided" is true of many settled things. Allen's R20 already has it: a commitment settles what became actual "and whatever necessarily follows".
- **The gap is between the second and the third.** What, beyond being physically distinguished, makes a distinction settle. That is the commitment problem, stated without uncertainty and without a chosen scale.

**742. Which relationships are lost only through commitment?** *(Correction; GPT's and Allen's)*
- "Relationships are lost at commitments and only at commitments" (result 728) is wrong as it stands:
  - reversible interaction removes particular relationships between particular things, by moving them (results 433, 693);
  - a commitment can leave a particular relationship greater than before (result 714).
- **What goes only at a commitment:** the relationship **between the alternatives the commitment settles**, as held by the complete arrangement. In the three-route case the coarse commitment removes A–C and B–C and leaves A–B untouched (result 734). With it goes the possibility of restoring the earlier pattern of the whole.
- And only where the answer was open. A certain answer loses nothing.
- **What can go without commitment:** any relationship between two given things, since interaction can carry it elsewhere. Nothing goes from the whole.
- So, stated carefully: **change in possibility never removes a relationship from the complete arrangement; a commitment with an open answer removes exactly the relationships between the alternatives it settles.** The first half is the second principle (a candidate). The second half is R20 with R21.
- Whether a loss from the whole can occur with nothing actual (the blurring world) is excluded only by that candidate.

**743. Continuous becoming, discrete occurrences, resolution of alternatives.** *(A reading; not adopted)*
- Allen wishes to keep open that these are three things, without a third primitive.
- **The rules allow it with commitment alone,** because they treat certain and open answers so differently:
  - **for a certain answer,** "whatever is physically distinguished is actual" is consistent with everything we hold. R64 makes it change nothing. It could hold continually;
  - **for an open answer,** "whatever is physically distinguished is actual" is excluded: a marker can be brought back and the interference restored (the eraser). Something further is needed, and each resolution is a discrete loss (result 742).
- On that reading:
  - *continuous becoming:* what is physically distinguished and certain is actual as it goes. The spacecraft exists, is on its course, collides;
  - *discrete occurrences:* commitments with open answers;
  - *resolution of particular alternatives:* what those do to a pattern.
  All three are possibility becoming actual. None is a new primitive.
- It fits Allen's instincts about the collision: the collision is actual, being distinguished and certain; passing a million kilometres is not an occurrence, being distinguished by nothing.
- **Its cost:** "certain" must be said relative to something (result 724); and for certain answers it asserts occurrences that no rule can show.
- I offer it as the reading under which Allen's three things are distinct and the existing rules are untouched. It is not adopted.

**744. The bounds of result 728, restated.** *(Summary)*
- **From the rules:** a distinction that shows interference or can be recovered has not been settled with an open answer. An occurrence is not the same as an interaction, a transfer of energy, a change of pattern or a relationship forming. Separated occurrences have no order. A commitment with an open answer removes the relationships between the alternatives it settles.
- **From the premise and observation:** something becomes actual.
- **Not fixed by either:** whether occurrences with certain answers take place; how many occurrences there are; what, beyond being physically distinguished, makes an open distinction settle.

**745. Attempts to break.** *(Deduction)*
- **Is R22 circular: "respond" meaning "commit"?** No. Responding is a relationship forming, which can be undone. That is why it is necessary only.
- **Does everything respond to everything, so that every distinction is physically distinguished?** A million kilometres changes the pull between the two bodies a little, so strictly something responds. The honest statement is of degree: how differently things respond to one alternative and another. Then "physically distinguished" is not all-or-nothing, and the first and second standings shade into each other. That is near Allen's continuum of constraint, and near multiplicity, which failed as a threshold. No threshold is proposed.
- **Continual certain-answer commitments and the waiting law.** Harmless only if the answer is exactly certain. If nearly certain, repetition has effects (results 413–414).
- **Does the coarse commitment of result 734 need a responder of a special kind?** Yes: one that responds alike to A and to B. Whether nature commonly supplies such responders is a question about arrangements, not about the rules.

---

## Relationship, identity, and what becomes actual (exchange 100)

Allen's philosophical leads are recorded as leads (G33). The three-things reading is investigated further (G32). Check: `WORKSPACE/checks/relationship_becomes_actual.py`. No mechanism, threshold, constant, or revival of the old formalisation. N is not formulated. README unchanged.

### Identity and physical distinction

**746. Does a difference acquire physical significance only through a relationship in which something responds differently?** *(Deduction)*
- **Under our rules, yes. That is R22:** a difference that could make no difference to anything else is not something that can be settled. With the first principle: whatever can make a difference is carried in the present, and what can make none is not a physical difference.
- So a thing's alternatives are not properties it has by itself. They are the ways other things, or its own parts (exchange 39), could respond to it.
- This is an assumption on trial, and it came from Allen's description of a fact. It is not derived. But every later result has used it without strain.

**747. Can two intrinsically identical things have distinct identities entirely through their relationships?** *(Deduction)*
- **Under our rules they can have them in no other way.** If two things have the same alternatives and respond alike, nothing in either tells them apart. "This one" can only mean the one so related to something else: the one at this place, the one this responder met. And location is itself a relationship (R73).
- **Two identical things, alone, in a completely symmetrical relationship:** exchanging them changes nothing any responder could respond to. Only questions that treat them alike have answers: do they agree or differ. "Which of them is on route 1" is not a physical question. That is the poor relationship of Allen's intuition, and it follows from R22.
- What enriches it: a difference between the two, or another thing to which they stand differently.

**748. What a third thing makes possible.** *(Deduction)*
1. **The relationship between two becomes something that can be responded to**, without either member being responded to (result 749).
2. **Two identical things become distinguishable**, by standing differently to it.
3. **Relationships between relationships:** with three things, that A agrees with B and B with C carries something about A and C.
4. **A relationship held by all three and by no two** (result 749).
5. **An occurrence that establishes a truth about two others** (result 673).
- With one thing there is nothing to respond, so by R22 no physical difference at all. With two there can be response, and nothing to respond to their relationship. With three a relationship can itself be distinguished, and so can become actual. That runs parallel to Allen's "One is none, two to do, three to be". I note the parallel. The numbers are not made fundamental: what matters is whether something stands outside a relationship and can respond to it.

**749. GPT's example: a third thing that responds only to whether two agree.** *(Calculation)*
- A and B independent, each open evenly between two alternatives. Relationship between them: 0.
- **C responds, nothing committed.** C alone is even. A alone is even. Between A and B, leaving C out: 0. Between A and C, leaving B out: 0. **The relationship is held by the three together and by no pair.** *(Wrong. Exchange 101, result 761, GPT: the test I used measures one kind of relationship only. Every pair is already correlated: recombined exits agree with certainty. What no pair has is a relationship of the linked kind.)*
- **C commits.** Answer "agree" (odds 0.50): A and B are in the linked pattern whose answers agree, relationship 1.000, and A alone is still even. Answer "differ" (0.50): the linked pattern whose answers differ, 1.000, A alone even.
- Cases not sorted by the answer: 0.

**750. What the example shows.** *(Deduction)*
- **Can something become actual about the relationship between A and B while neither member acquires a definite answer? Yes.** That they agree is a fact. What either is on remains open, evenly.
- **Does the commitment establish a linked relationship between them, from independence? Yes, in each case.** Before, none. After, a full one.
- **Care, as Allen asked in exchange 71, over what the commitment did and what the interaction did.**
  - The interaction made a relationship among three. It made none between A and B. *(It made a correlation between them: exchange 101, result 761. It made no linked relationship.)*
  - The commitment removed C from it, leaving a relationship between two, and a fact.
  - Without the commitment, undoing C's response leaves A and B independent again.
  - A linked pair can also be made by A and B interacting directly, with nothing committing (check: 1.0, undone exactly).
- So a commitment does not create relationship from nothing. **It turns a relationship among several into a relationship among fewer, together with a fact.** And which relationship the fewer are left in is what the fact says.
- The unsorted cases show none (0), as in result 448. The relationship is real in each case and is usable only by what has the answer. But it constrains which joint answers A and B can later give in every case, whether or not the answer is at hand (R101).

**751. Establishing, preserving and releasing, in one commitment.** *(Deduction)*
- In the example the one commitment:
  - **establishes** a relationship between A and B;
  - **preserves** the relationship between the two alternatives within "agree" (R21);
  - **releases** C, which has a pattern of its own again;
  - **binds** A and B, each of which had a pattern of its own and now has none.
- So whether a commitment releases or occupies depends on which thing is asked. That is result 714 again, and it fits Allen's candidate (G29): a fact is established, and subsequent possibility is organised around it.
- **Becoming actual can itself establish new relationships.** Here, and in the two-pair procedure (result 687).

**752. Aspects of relational richness.** *(Distinctions; N not formulated)*

| aspect | what it is | where it has appeared |
|---|---|---|
| strength of a distinction | how differently a responder responds to two alternatives, from not at all to wholly | the faint marker; the check below |
| number of things responding | how many separate things each respond to the same distinction | multiplicity (results 471–474). Failed as a trigger |
| number of independent distinctions | how many different distinctions the arrangement can respond to at once | capacity, as alternatives at hand |
| relationships between relationships | something responding to a relationship and not to its members | result 749 |
| ability to distinguish its own conditions | parts of an arrangement responding to other parts | internal responders (exchange 39; results 190–194) |

- They vary separately. One perfect marker: full strength, one responder. Many faint markers: many responders, little strength each. A responder to agreement only: a relationship between relationships with no distinction of the members at all.
- So "physically distinguished comes in degrees" (result 745) is not one degree. **It has at least these five dimensions.** Any measure would first have to say which it measures. None is chosen.

### Continuous becoming, discrete occurrences, resolution

**753. Could something be continuously actual in some respects and patterned possibility in others?** *(Deduction)*
- **Our rules permit it, on one condition that can be stated exactly.** A respect can be settled while others stay open if what responds to it **responds alike across the alternatives left open** (result 734).
- The check shows the condition is one of degree. Three routes, a responder that answers one way to C and nearly alike to A and B. As its distinction between A and B goes 0, 0.1, 0.5, 1, the A–B relationship left is 1.000, 0.988, 0.707, 0.
- So a respect can be actual with the rest fully open only where its responder is wholly blind to the rest. Otherwise the rest is disturbed in proportion.

**754. Existence without location.** *(Deduction; Allen's lead of exchange 12)*
- An electron with definite charge, mass and existence and unresolved location.
- **Merely definite in the pattern:** charge, mass, that there is one electron. They are the same in every alternative, so any question about them has a certain answer.
- **Could be actual:** only what something responds to. What responds to the electron's charge or mass **without** responding to where it is? Whatever is far enough away that its response is the same for every place the electron may be. The far pull of a charge or a mass depends on how much there is and hardly on where, within a small region. That is a responder of the C kind: blind, or nearly, to location.
- *(Exchange 101, result 770: "hardly" is not "not at all". Many faint distinctions add up. This holds undisturbed only for exact blindness.)* So the rules allow this: the electron's charge, mass and presence in a region are continually distinguished by distant things and, if anything occurs there, continually actual, while its location within the region stays open and interferes.
- **What responds nearby is different.** A near responder answers differently for different places. It distinguishes location.
- From memory, and not relied on: established physics has a rule that patterns open between different total charges are never found. That would sit easily with charge being always actual. I have not looked it up and claim no explanation.

**755. What physical difference would "actual" against "merely definite" make?** *(Deduction)*
- **For the electron alone: none.** If the responder is wholly blind to location and the answer certain, a commitment changes nothing (R64). If it is slightly sensitive to location, the electron's interference is reduced by the relationship alone, and the electron's unsorted odds are the same whether or not the responder commits (R62).
- **For the electron and responder together: only what the recovery test shows** (results 422, 734), and only so far as the answer was open.
- So the distinction between definite and actual makes no difference to any odds where the respect is certain. Allen does not require a signature beyond consequences (result 722). This is the same position, for properties.
- **"Do not infer that certainty constitutes actuality."** Nothing here infers it. The reading **supposes** that something occurs where a respect is distinguished and certain. That supposition is an addition (result 758).

**756. Could blinking concern particular relationships or properties, and not an entire thing?** *(Deduction)*
- **Under our rules it could concern nothing else.** A commitment settles a question, not a thing (R20): "what became actual and whatever necessarily follows", with what remains staying open. So whatever comes and goes between open and settled does so respect by respect.
- **Would such commitments preserve interference among the unresolved alternatives? Yes, to the degree of result 753:** wholly, if the respect settled is blind to them.
- I treat "blinking" only as Allen's lead about contrast. Nothing is taken from the old formalisation.

**757. Attempts to break the reading.** *(Deduction)*

| against | result |
|---|---|
| **the eraser** | an open distinction that is only distinguished can be undone, so it is not actual. The reading says so: for open answers distinction is not enough. For a certain respect there is nothing to erase. Survives |
| **partial commitment** | R20 and R21 are the reading's basis. A commitment to a coarse respect leaves the finer pattern (result 734). Supports |
| **certain answers** | R64 makes continual commitments to a certain respect harmless. But only if exactly certain: a nearly certain respect, settled repeatedly, freezes change (results 413–414). **A limit on the reading:** it is safe only for respects that are exactly the same in every open alternative |
| **history-independence** | two presents alike in pattern, in one of which a respect is "actual" and in the other "only definite", behave alike. Consistent with R65 only because the standing makes no difference to behaviour. So the standing is not part of the present pattern. It belongs to history. That agrees with "facts accumulate; the arrangement they leave need not" (result 719) |
| **no signalling** | a distant responder committing to a coarse respect leaves the thing's unsorted odds as they were. Survives |
| **a thing spread over two regions** | "is it in this region" is then open, and a local responder settles location. So "existence" can be continually actual only as existence somewhere in a region large enough to hold every open alternative. **A second limit:** the respect must be one to which something responds alike over the whole spread |

- Not broken. Two limits found: exact certainty, and a responder blind to everything left open.

**758. What the reading still assumes.** *(Accounting)*
- **From the rules:** that a coarse or certain respect can be settled with the rest intact; that settling is respect by respect; that nothing observable distinguishes "actual" from "definite" for a certain respect.
- **Added by the reading:** that something **does** occur where a respect is physically distinguished and certain. The rules neither require nor forbid it.
- **Still wholly open:** what makes an open distinction settle. The reading moves none of that.
- So the reading gives Allen's three things a consistent place, at the cost of one supposition that no rule can test.

### The larger question

**759. Can the relational nature of patterned possibility tell us anything about what becomes actual?** *(Summary)*
- **Four things, from the existing rules:**
  1. only what is physically distinguished can become actual, and to be distinguished is to stand in a relationship in which something would respond differently (R22);
  2. what becomes actual is always some respect, and a respect can be a **relationship** between things with nothing actual about the things singly (result 750);
  3. a respect can be actual with others open to the degree that its responder is blind to them (result 753);
  4. which respects there are to become actual depends on how many things there are to respond and how they stand to each other (result 748).
- **And becoming actual can establish new relationships** (results 750–751).
- **What it does not tell us:** when anything becomes actual.

**760. Identity, physical distinction, actuality: levels of one thing, or different concepts?** *(Assessment; kept open)*
- **Identity and physical distinction are of one kind under our rules.** Both are matters of what would respond differently to what. Identity is distinction applied to things.
- **Actuality is not of that kind under our rules.** The eraser shows a distinction fully made and nothing actual. No amount of relationship has been found that amounts to a fact (results 471–474, 597).
- So as the rules stand: two levels of relational organisation, and then something the rules do not reduce to relationship. Whether it can be so reduced is open. Allen's instruction stands: certainty is not to be taken for actuality, and by the same reasoning neither is distinction.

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

---

## Successive response; a distinction made and undone; minimum structures (exchange 102)

Order is included as an aspect of relational richness, at Allen's direction. Check: `WORKSPACE/checks/successive_responder.py`. No threshold, formulation of N, mechanism, or revival of the earlier formalisation. README unchanged.

**776. Audit: "no relationship" where only the absence of entanglement was shown.** *(Audit, with calculation)*
- Two kinds of case.
  - **A definite joint pattern, conditional on answers.** There, zero on the linked measure means the pattern is a product, which is independence. So the statement "unrelated" is right as it stands. This covers results 179, 567, 678, 687, 690, 693, 714 and 751.
  - **Cases with something left out of account, or answers not sorted.** There zero on the measure does not give independence, and each needs checking.
- The second kind, checked:

| result | statement | correlation between the two | verdict |
|---|---|---|---|
| 447–448 | A linked to C1, B to C2; C1 and C2 asked jointly; answer not used: A and B unrelated | 0.000 | **stands.** They are independent. "A relationship between things that never met appears only when cases are sorted by an answer" is right |
| 749–750 | C has responded to agreement; nothing committed: no pair related | 1.000 | **wrong; corrected** in result 761 |

- **Where the distinction changes a conclusion:**
  - results 749–750: already corrected. The interaction makes correlation in every pair; the commitment makes it a linked relationship;
  - result 690, "in no case does the relationship joining the parties go up": true of the linked kind. But the parties' **answers** are correlated afterwards. So the fuller statement is that a linked relationship is turned into correlated facts. That is what result 695 said in other words, so its conclusion stands and is sharpened;
  - result 714 and Allen's candidate (G29): unaffected; definite patterns throughout.
- I did not find another conclusion that turns on it. I searched the record for the words used and read the reasoning at each. I may have missed uses that were phrased differently.

### A responder that meets the members in turn

**777. GPT's construction.** *(Verified)*
- A responder starts at 0 and switches whenever it meets a member on route 1. It meets A, B and C in turn. Nothing commits between.
- Odds of finding the responder at 1:

| | pattern 1 | pattern 2 |
|---|---|---|
| before | 0 | 0 |
| after A | 0.5 | 0.5 |
| after B | 0.5 | 0.5 |
| after C | **0** | **1** |

- **What happens to the patterns:** at the end the responder has no relationship with the members (0.000), and the original pattern is recovered with odds 1.000. Its coherence is untouched. Between A and B the responder holds a full two-way distinction with the members (1.0). It gives it back.
- **If the responder's answer is settled on the way:** after A, or after B, the final reading is still right, and the original pattern is recovered with odds 0.500. Settled after C, where the answer is certain: 1.000.
- So my statement in result 767, that a distinction of order n needs something standing to all n **at once**, is wrong. One responder with two alternatives, meeting the members one at a time, ends holding it.

**778. Four different counts.** *(Distinctions)*

| | in the example |
|---|---|
| **order of the distinction:** how many members must be included before it exists | 3 |
| **members interacting at one time** | 2: the responder and one member |
| **successive interactions** | 3 |
| **capacity needed to carry the distinction between interactions** | one two-way alternative |

- They are independent. The order fixes how many members must be met, not how many at a time. The capacity depends on what is being gathered: for even-or-odd, one two-way alternative however many members there are.
- What the gathering needs besides: **that nothing commits on the way**, and that the carrier keeps what it holds between meetings. A settled intermediate answer keeps the final reading and destroys the pattern it was read from.

**779. Integrating distinctions through successive interactions.** *(Deduction)*
- **Yes, this is a further aspect of relational richness**, distinct from the six of result 774: the ability of an arrangement to gather a distinction that exists in no part, by something that passes among the parts and keeps what it has, with nothing settled meanwhile.
- It relaxes result 767's limit on what can become actual. A high-order distinction does not need a responder that spans all its members together. It needs a carrier that can reach them all and stay unsettled until the last.
- And it is a first case in this record of something like memory **within possibility**: a condition of one thing that depends on what it met earlier, held without anything having happened.

### Presence in a region without location

**780. GPT's construction.** *(Verified)*
- One electron with three coherent alternatives: L (odds 0.25) and R (0.25), inside the region; O (0.5), outside. Existence is assumed: there is one electron. What is open is **presence in the region**.

| responder | odds of "present" | given present, L–R interference recovered |
|---|---|---|
| starts at 0; switches on L, then on R; nothing settled between | 0.50 | **1.00** |
| the same, intermediate answer settled | 0.50 | **0.50** |
| the same, and a second carrier keeps the first distinction | 0.50 | **0.50** |
| starts at 1; switches only on O | 0.50 | **1.00** |

- After the first interaction alone, with nothing settled, the L–R relationship left to the electron by itself is 0: the responder then does distinguish L from R. The second interaction removes that distinction.

**781. Four things that differ, and two that do not.** *(Deduction)*
- **Never responding differently to two alternatives**, and **responding differently and undoing it before anything commits:** the same final pattern, and so by history-independence the same in everything that follows (rows 1 and 4). The present carries everything, and the two presents are one.
- **Settling the intermediate distinction:** a fact. The L–R relationship is gone for good (row 2).
- **Retaining the distinction in some other carrier:** nothing has happened, and the L–R relationship is not in the electron. It is held jointly with that carrier, and would return if the carrier were brought back (row 3 shows the electron with the carrier left out).
- So the line that matters is not whether a distinction was ever made. It is **whether anything is left of it**: a fact, or a relationship with something else.

**782. Does exact blindness have to hold throughout, or only in what is left behind?** *(Deduction)*
- **Only in what is left behind, at the moment something becomes actual**, and only if nothing became actual on the way.
- That revises result 771, where I said I knew of no arrangement exactly blind to location throughout. Throughout is not required. A responder may pass through a stage in which it distinguishes locations, provided that stage is undone and leaves nothing.
- **A limit, for the reading of continuous becoming.** If a respect is to be actual continually, then something is becoming actual at every stage, and the blindness must hold at every stage. Passing distinctions that are later undone are safe only for an occurrence that comes after they are undone.
- And "leaves nothing" is exacting. Result 770 still applies to whatever faint distinctions remain.

**783. Existence, and presence in a region.** *(Kept apart)*
- The construction settles presence in a region, which was open. It assumes existence. Nothing in it bears on whether the electron's existence is actual.

### The electron alone

**784. My consequence overreached.** *(Correction)*
- In result 773 I drew from R22 that an electron alone, its existence certain, "has nothing actual about it". Allen is not ready to accept that, and the rule does not say it.
- R22: "A difference that could make no difference to anything else is not something that can be settled." It is about **settling a difference among alternatives**. A thing's certain existence is not one alternative among several. There is no difference there to settle.
- So R22 says: for a thing to which nothing responds, **no open distinction about it can be settled.** It is silent on whether something about it, to which there was no alternative, can be actual. That returns to the question of certain occurrences, which Allen keeps open (results 711–713).

**785. One object; one independent aspect; something with no relationships at all.** *(Distinctions)*
- **One object:** may have many aspects. An electron has its motion and its internal alternative, at the least. Its aspects can respond to one another (result 768). "Alone in the world" does not make it relationless.
- **One independent aspect:** a single set of alternatives and nothing else. It still has structure: the relative sizes and relationships among its own alternatives.
- **Something with no internal or external relationships:** nothing responds to it, and it has no alternatives that stand in any relation. That is close to Allen's absolute possibility, which has no differentiation.
- R22's consequence, as corrected, bears only on the second and third. And for the second it concerns only open distinctions.

**786. Can a single patterned thing respond to differences between its own conditions?** *(Deduction)*
- **With two or more aspects: yes** (results 768, 769).
- **With one aspect:** its later condition depends on its earlier one. Different earlier conditions give different later ones, since change in possibility keeps every difference. But that is the same distinction carried forward. Nothing has come to depend on it that was not it already. Under R22 that is not a response.

**787. Can a succession of conditions provide contrast that would otherwise need another object?** *(Deduction)*
- **It can stand in for another object. It cannot stand in for another aspect.**
- For a condition now to have physical significance **relative to** an earlier one, the earlier must be present now in some form. By the first principle the present carries whatever of the past can still matter. So something now must hold what was, alongside what is.
- If the thing has one aspect, what was has become what is. There is nothing beside it to compare with. On and off in succession, with nothing that keeps "was on", is no contrast: a whole turn of a pattern relative to itself makes no difference to anything (R8).
- If the thing has a second aspect that **keeps** while the first **changes**, the two together hold a contrast across the succession. That is what the responder of result 777 does: it carries what it met.
- **So what must persist is a keeper: a second aspect whose condition depends on the earlier condition of the first and is not carried along with it.** That is a relationship, and it is what memory is. It needs change and succession along the thing's own course. It needs no first instant and no universal clock.
- On Allen's lead about blinking and identity by contrast: the rules allow contrast through succession, provided something holds the other term. Whether blinking is of the whole thing or of particular relationships stays open.

**788. Minimum relational structure for identity, physical distinction, and actualization.** *(Assessment)*
- Counting aspects, not objects:

| | least structure under our rules |
|---|---|
| **physical distinction** of an alternative | two: the aspect, and another that would respond to it |
| **identity** of one of two identical things | three: the two, and something they stand differently to. Two, if the things differ in themselves |
| **a relationship** between two being physically distinguished | three: the two and a responder to their agreement. The third may be a further aspect of the same two (result 769) |
| **a distinction of order n** | n, and a carrier that reaches them all, at once or in turn |
| **actualization** of an open distinction | whatever its physical distinction needs. The rules add nothing further that they can state |
| **actualization** of a certain respect | not fixed by the rules |

- **The minimums are not the same**, and they depend on **what** is to be identified, distinguished or made actual. There is no single least number.
- The run of one, two, three is there in the first three rows, which is the parallel with Allen's expression. It does not continue as a law, and the count is of aspects. Kept as a lead.

**789. The aspects of relational richness, as they now stand.** *(Summary; N not formulated)*
1. strength of a distinction;
2. number of things responding;
3. number of independent distinctions;
4. relationships between relationships;
5. ability to distinguish its own conditions;
6. order;
7. **integration:** gathering a distinction through successive interactions, unsettled.

**790. Attempts to break.** *(Deduction)*
- **Is the successive responder really not a three-way response?** At no time do more than two things interact. But the responder's final condition depends on all three. So "stands to all three" is true of it at the end, and "at once" was the error.
- **Does result 781 assume nothing is left?** Yes. Real responders leave traces. The equivalence of "never" and "undone" is exact only where the undoing is.
- **Is a one-aspect thing's own turning a keeper?** A pattern carries its value and its rate of change (results 352–358). That is two components. But both belong to the one aspect and turn together. It has not been shown that either can hold the other's earlier condition.
- **Does result 787 bring in time?** It uses succession along a course, which Allen has supposed belongs to patterned possibility (R89). Nothing more.
- **The audit.** Only two cases needed calculation. The rest I judged by whether the pattern was definite. A definite pattern that is a product is independent, so I am confident of those.

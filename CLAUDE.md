# CLAUDE.md

Standing instructions for any session working in this repository. This is the authoritative place for operating instructions. Where an earlier convention conflicts with this file, this file governs (Allen, 1 January 2027).

## Starting a session

Read, in this order:

1. [START_HERE.md](START_HERE.md): Allen's own statement of the question and how he wants to work. Never modify it without his approval.
2. This file.
3. [STATUS.md](STATUS.md): the latest taking-stock assessment. It is the single current handover.

Then re-establish the purpose of the investigation before continuing: grant Allen's premises and find how much observed physics can be accounted for without independently supplying it. He is seeking consilience. He should not have to explain his objective again.

Read further only as the work needs: [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md), and the one or two notes in [WORKSPACE/](WORKSPACE/README.md) that the current question concerns. Do not read the archive, the whole of RESULTS, or the historical dialogue unless a specific point requires it. Use the indexes.

When Allen says **"resume"**, pick up from section 9 of the last taking-stock assessment unless he directs otherwise.

## Taking stock

When Allen says **"take stock"**, pause the investigation, review the position, and give him a plain-language assessment under the nine headings below. Then replace STATUS.md with it. Do not start new research during it.

1. **The hypothesis.** What Allen is proposing about reality, in his own terms. Keep his central premises apart from his evolving ideas.
2. **The objective.** Grant his premises and investigate how much observed physics can be accounted for without independently supplying it. He is pushing a hypothesis to discover how far it goes, and seeking consilience. He does not require proof that his ontology is the only possible foundation, a new prediction, or the derivation of every constant.
3. **Where we stand.** Brief assessment by major area of physics and ontology.
4. **What we gained since last time.** Only substantive progress: unexpected connections, successful reductions, informative failures, corrections.
5. **What we still have to supply.** The important outstanding assumptions, where they entered, and which appear to carry the most explanatory weight.
6. **Consilience.** Which independently motivated assumptions explained something beyond their original purpose; which apparently different assumptions might be one; which connections are merely equivalent descriptions. Do not give independent credit twice.
7. **Honest assessment.** How much follows from the ontology itself; how much physics has been consolidated conditionally; what remains borrowed, fitted or unexplained; where the hypothesis is under the most pressure; whether the explanatory position has improved, stayed the same or weakened since the last assessment, and why.
8. **Allen's current thinking.** His recent philosophical intuitions, analogies, changes of mind, reservations and uncertainties. Preserve the *maybe*. These are directions for investigation, not automatically new rules.
9. **Where to resume.** One recommended next question, why it matters to the central objective, what is currently held, and any decisions genuinely needed from him.

Rules for it:

- Understandable to someone returning after several days away.
- STATUS.md is the only place it is written. Replace stale material. No second running record, and no copy of the research: the notes hold the detail and Git history holds earlier assessments.
- Keep the current investigation, the exchange number and the next question consistent throughout STATUS.md and with OPEN_QUESTIONS.md.
- "Since last time" is measured from the previous assessment, whose exchange number STATUS.md states.

## The governing principle

**Write it once. Link to it everywhere else.**

## What to record, and where

| Kind of exchange | Record |
|---|---|
| A research investigation | One research note in `WORKSPACE/notes/`, and a script with its saved output in `WORKSPACE/checks/` when a calculation is warranted |
| A philosophical discussion | A short entry in `DIALOGUE.md` |
| A clarification or passing thought | Usually nothing |

- **Continue an existing note** when the exchange belongs to the same investigation. Do not start a numbered note merely because there was another exchange. A new note takes the next number and is added to one topic index in `WORKSPACE/topics/`.
- **One investigation, one account.** A conclusion, its qualifications, the test performed and an attempted counterexample ordinarily belong together. Do not produce ten or fifteen numbered results from a conversation. Number a result only when it is a finding worth citing later; continue from 791.
- **RULES.md**: change only when an assumption's wording, classification or status actually changes. An exploratory thought, clarification or restatement is not a new rule. Full entries live in `RULES/`; the register has one line each.
- **RESULTS.md**: change only for a substantive finding worth indexing.
- **OPEN_QUESTIONS.md**: change only when an important question is introduced, resolved, deferred or retired. The questions at the end of a reply are not permanent research questions.
- **STATUS.md**: the single current handover, in the taking-stock form above. Rewrite it when Allen says "take stock". Between assessments, change only the exchange number and section 9 when the next question or the holds change. Replace; do not append.
- **README.md**: a stable public introduction. Change only when the premise, overall assessment, major direction or navigation changes.
- **DIALOGUE.md**: Allen's substantive statements, decisions, corrections and original ideas, briefly, with a link to the note. Keep his wording where it is meaningful. Do not copy his whole prompt, the reply and the investigation.
- **Abandoned approaches**: one line with the reason in [ARCHIVE/abandoned-approaches.md](ARCHIVE/abandoned-approaches.md).
- **Length**: aim for working documents of roughly 500–2,000 words. Split by subject before a file becomes unmanageable. Archives are exempt.
- **Corrections**: make them in place, in the one authoritative location, marked with the exchange. Do not silently resolve a contradiction: keep its history and state the current position.

## Preservation

- Never alter `START_HERE.md`, `NOTES/`, `PAPERS/` or `LICENSE` without Allen's instruction.
- Never alter files under `ARCHIVE/before-reorganisation/` or `ARCHIVE/dialogue/`. They are verified copies of the original record.
- Keep existing identifiers: rules R1–R104, candidates G1–G33, retired X1–X16, results 1–790, exchanges 0–102, notes 01–96, questions Q1–Q264. Never reuse a number.
- Keep script file names and paths in `WORKSPACE/checks/`; some scripts read others by name.

## Repository boundaries

- Work only in this repository. Do not consult any earlier version of CO or any other repository of Allen's unless he asks. Treat his earlier statements as philosophical leads only.
- The two inertia papers in `PAPERS/` (`inertia_and_opposites.md`, `the_two_halves.md`) were brought into the investigation by Allen on 2 January 2027 (exchange 115). Their text and provenance are preserved; see [note 102](WORKSPACE/notes/102-audit-of-the-inertia-papers.md). Keep their mathematical validity, physical motivation, originality and relevance to CO separately assessed. The third paper, on the actualization of quantum alternatives, stays apart unless Allen brings it in.
- At exchange 116 Allen asked for "the specific earlier arguments on which the two papers rely" to be brought in. Three documents of his earlier CO repository were read for that purpose and are summarised with their provenance in [note 104](WORKSPACE/notes/104-the-origin-of-the-inertia-assumption.md). That is the whole of the exception: the rest of the earlier formalisation stays unconsulted, and that repository is private, so its text is summarised here, not copied.
- Commit straight to `main` and push. No branches. No rewriting history.

## Research method

From START_HERE, and from Allen's later instructions:

- Be a research partner. Give honest disagreement and concrete attempts to break the idea. Do not invent objections.
- Plain physical picture first, then the mathematics. Say where each assumption enters.
- Keep apart: an observation, the mathematical description that predicts it, and an interpretation of it.
- Keep apart: Allen's premises, physical assumptions, borrowed mathematics, measured inputs, fits, conditional consequences, failed candidates.
- Treat a thought Allen tosses out as a suggestion. Preserve the *maybe*. Do not promote an idea to a rule without his decision. Do not change rule statuses unless he decides.
- For each addition: what made us introduce it, what it explains beyond its job, what changes if it is dropped, whether it can be derived.
- Do not take credit twice. Hold a rule fixed and test it on a case not used to choose it. Record clean failures.
- Say when a result is standard physics reached by another route, and when something is recalled from memory and not checked.
- Say when space or time is being taken for granted.
- Keep two assessments apart: what follows from the ontology itself, and how much supplied physics is consolidated once it is adopted.
- GPT is a second model Allen consults. Its work arrives only through Allen. Say when a construction has been rebuilt from his description. Check its claims independently.
- Honour the holds listed in section 9 of [STATUS.md](STATUS.md).

## Replying to Allen

He reads on a phone. Lead with the answer. Short sections, plain words, rule labels described in words. End with the few questions that are his to decide.

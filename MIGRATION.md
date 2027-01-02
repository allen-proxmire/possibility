# Migration report: reorganisation of 1 January 2027

Requested by Allen after exchange 102. Governing principle: **write it once, link to it everywhere else.** No physics was investigated, no conclusion rewritten, no rule status changed.

- Starting commit: `7ce8c7f6598fa2a0b9516c5719c1c50e60f15432`
- Carried out on `main` in six commits, no branches, no history rewritten.

## What was done

| Before | After |
|---|---|
| `RESULTS.md`, 147,091 words: the full text of results 1–790 | `RESULTS.md`, an index by subject with a lookup of every result number. The full text of each result is **moved**, unchanged, into the research note of its investigation in `WORKSPACE/notes/`, under "Full record: results …" |
| `RULES.md`, 25,853 words: full entries | `RULES.md`, a register with one line per rule. Full entries **moved**, unchanged, into eight files in `RULES/`, each entry with an anchor |
| `OPEN_QUESTIONS.md`, 21,896 words: decisions list, Q1–Q264, leads, abandoned approaches | `OPEN_QUESTIONS.md`, what is open now. Earlier questions indexed in `ARCHIVE/question-index.md`. Abandoned approaches in `ARCHIVE/abandoned-approaches.md` |
| `DIALOGUE.md`, 51,687 words: exchanges 0–102 | `DIALOGUE.md`, an index and a brief current record. Full text in `ARCHIVE/dialogue/`, ten exchanges to a file |
| `WORKSPACE/README.md`, 4,218 words: a row per note and script | A short index; twelve subject indexes in `WORKSPACE/topics/`; scripts indexed in `WORKSPACE/checks/README.md` |
| — | `STATUS.md` (current handover), `CLAUDE.md` (standing instructions), `ARCHIVE/` |

Unchanged: `START_HERE.md`, `LICENSE`, `NOTES/`, `PAPERS/`, `WORKSPACE/REFERENCES.md`, every file in `WORKSPACE/checks/`, and the name and original text of every note. `README.md`: navigation rows only.

The complete original RESULTS, RULES, OPEN_QUESTIONS, DIALOGUE and workspace index are kept in `ARCHIVE/`, in parts. Each part is an exact slice with a one-line banner at the top.

## How results were assigned to notes

Each note already declared the results it supports. That gave one note for every result, with three results named by two notes (11, 28, 32: assigned to the earlier note that introduced them) and one named by none (359, a list of citation corrections: assigned to the review, note 60). The section headings and introductions that stood between results in RESULTS.md travel with the result they preceded.

The short "Conjectures" and "Withdrawn or narrowed claims" lists that stood before result 91 are in `ARCHIVE/abandoned-approaches.md`.

## Verification

Run from the repository root. Both scripts are in `ARCHIVE/before-reorganisation/`.

| Check | Result |
|---|---|
| Archived RESULTS, RULES, OPEN_QUESTIONS, DIALOGUE, workspace index rebuilt from their parts and compared by SHA-256 with the originals (`verify_archive.py`) | all five identical |
| Every original result's text found exactly once in the notes (`verify_migration.py`) | 790 of 790 |
| Section headings of the old RESULTS present in the notes | 48 of 48 (three were list headings, now in the archive register) |
| Original text of every note intact at the head of the note | 96 of 96 |
| Every rule entry's text found exactly once in `RULES/` and linked from the register | 151 of 151: R 103, G 32, X 16 (R35 and G21 were never in use) |
| Exchanges preserved and indexed | 103 of 103 (0–102) |
| Numbered questions preserved and indexed | 262 of 262 (Q40, Q41 never used) |
| Files required to be unchanged, compared with the starting commit | 160 of 160 unchanged: 76 check scripts, 76 saved outputs, 2 paper scripts, the papers, the research note, START_HERE, LICENSE, REFERENCES |
| Internal Markdown links in active documents | 1,444 links in 133 files checked; none broken |
| Scripts run from their unchanged paths | 6 run, including one that reads another script by name; all outputs identical to the saved ones. The other 70 were not re-run |

In the moved text only link paths were adjusted, so that links still resolve from the new location. The check compares the original text, with that same adjustment applied, against the new files.

## Counts preserved

| | |
|---|---|
| Rules | 103 (R1–R104), 32 candidates (G1–G33), 16 retired (X1–X16) |
| Results | 790 |
| Exchanges | 103 |
| Research notes | 96 |
| Check scripts and outputs | 76 and 76 |
| Questions | 262 |

## What was not done, and remaining problems

1. **The Git tag could not be pushed.** The tag `pre-reorganisation-exchange-102` exists only in the session that did this work: the push of a tag was refused (HTTP 403) where pushes to `main` are allowed. To create it: `git tag -a pre-reorganisation-exchange-102 7ce8c7f -m "Before reorganisation" && git push origin pre-reorganisation-exchange-102`. The archive does not depend on it.
2. **Notes were joined, not rewritten.** Each note now holds its earlier plain account followed by the full results. The two overlap, since the account was a digest of the results. 52 of the 96 notes exceed 2,000 words; the longest is 3,972. Merging each into a single narrative would mean rewriting the research record, which this task excluded.
3. **The audit for unique material was structural.** Because every result and every rule entry was moved whole, nothing could be dropped. No one has read the notes against each other for repeated argument across investigations.
4. **The old questions were not reviewed one by one.** The new `OPEN_QUESTIONS.md` was written from the state of the investigation at exchange 102. Of the 262 earlier questions, 59 carry a dated note; the others may include questions still open that are not on the new list. A pass through `ARCHIVE/question-index.md` is needed to confirm none that matters was left behind.
5. **Three things were set mechanically** and should be read with that in mind: the class of each rule in the register (from its recorded kind and status); the ⚠ flag on 67 results (from the wording of corrections); the "investigation" column of the dialogue index (from the first result an entry cites; 11 entries have none).
6. **Links inside archived files** are as originally written and mostly do not resolve from the archive.
7. **Some files exceed the length target:** `RULES.md` (3,284 words, a register), `RULES/candidates-and-leads.md` (6,279), three other rule files over 4,000, and two topic indexes just over 2,000.
8. **`STATUS.md` and the subject summaries in `RESULTS.md` are new text** written for navigation. They state no new conclusion, but Allen has not reviewed their wording.

## After the report: housekeeping pass

At Allen's request, after he accepted the reorganisation. Items 4 and 5 above were addressed: the earlier questions were reviewed and the substantive unresolved ones recovered into `OPEN_QUESTIONS.md`; the correction flags were redone from every dated mark and now stand at 109; five rule classes were corrected. `STATUS.md` was audited against the research. Fifty-seven notes now open with a notice of later corrections, so the head of those notes is no longer identical to the original, and `verify_migration.py` will report them; the original text follows the notice unchanged.

## Flagged for later, not resolved here

- The critical review (note 60) is as of exchange 63 and does not cover the later work.
- "Relationship" was used in many places for the linked kind only (note 95, result 762). An audit found one conclusion affected and corrected it (note 96, result 776); uses phrased differently may remain.
- R20 is recorded both as Allen's premise, refined, and as on trial; R7 both as a fit and as conditionally derived. Both are shown as recorded.
- The rule-status changes proposed after the consolidation of the commitment principles (notes 61–62) still await Allen.

## Checklist

- [x] Synchronise; record starting commit; tag (local only, see above)
- [x] Inventory; map every result to a note
- [x] Archive the originals in parts; verify by hash
- [x] Move results into notes; results index; subject indexes; checks index
- [x] Move rule entries into `RULES/`; register
- [x] Dialogue index; historical dialogue files; brief current record
- [x] Current open questions; question index; abandoned approaches
- [x] `STATUS.md`, `CLAUDE.md`, archive front page, README navigation
- [x] Verify; report

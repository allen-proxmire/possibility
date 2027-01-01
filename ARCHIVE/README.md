# ARCHIVE

**Historical material.** Nothing in this folder is a statement of the current position. It may contain conclusions that were later corrected or withdrawn. For where things stand, read [STATUS.md](../STATUS.md).

| | |
|---|---|
| [before-reorganisation/](before-reorganisation/) | The complete main documents as they stood after exchange 102 (commit `7ce8c7f`), before the reorganisation of 1 January 2027: RESULTS (17 parts), RULES (4 parts), OPEN_QUESTIONS (5 parts) and the old workspace index. Each part is an exact slice of the original with a one-line banner added at the top |
| [dialogue/](dialogue/) | DIALOGUE, exchanges 0–102, ten to a file, with Allen's words as recorded. Indexed in [DIALOGUE.md](../DIALOGUE.md) |
| [abandoned-approaches.md](abandoned-approaches.md) | What was tried and given up, with reasons |
| [question-index.md](question-index.md) | Every numbered question Q1–Q264 and where its full text is |

## Checking the copies

From the repository root:

```
python3 -I ARCHIVE/before-reorganisation/verify_archive.py
```

It rebuilds each original document from its parts and compares it with the SHA-256 recorded in `manifest.json` before anything was changed.

## Reading the archived files

- Links inside them are as originally written, relative to the repository root, so many will not resolve from here.
- The full text of every numbered result also lives, and is kept up to date, in its research note under [WORKSPACE/notes/](../WORKSPACE/README.md). The full entry of every rule lives in [RULES/](../RULES.md). If an archived file and an active file differ, the active file is current.
- Do not edit `before-reorganisation/` or `dialogue/`.

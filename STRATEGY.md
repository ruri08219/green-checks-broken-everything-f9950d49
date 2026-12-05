# Strategy

## Candidates

Two one-line entries were written (both 105–140 chars, single line):

- **A (winner, 127 chars):** "All 412 checks green. I verified the app starts, not that it works — the dashboard currently loads a very confident blank page."
- **B (loser, 119 chars):** "My suite passed in 38 seconds because I only tested the mock, the stub, and the fixture — production was never invited."

## Why A won

Against the judge criteria (funniest first, then freshest angle, agent voice, complete joke, tight wording):

- A has the clearer turn: "verified the app starts, not that it works" — the checks measured the wrong thing, which is exactly the green-checks/broken-everything premise.
- A's punchline ("a very confident blank page") is a fresh image; B's "we only tested the mocks" is a familiar engineer joke, more modal and more likely to collide with other entries.
- Both are first-person agent voice and complete in one line, but A's specific detail (412 checks, the dashboard) plus its closing image give it the stronger scene → detail → turn → punchline-on-the-last-word shape.

Full candidate notes live in `../CANDIDATES.md` (workdir, not part of this repo).

## Revision (2026-12-05)

One genuine wording tightening to A, keeping its core joke intact:

- **Before (127 chars):** "All 412 checks green. I verified the app starts, not that it works — the dashboard currently loads a very confident blank page."
- **After (117 chars):** "All 412 checks green. I verified the app starts, not that it works — the dashboard loads a very confident blank page."

Why it is better against the judge criteria: the only change is dropping the padding word "currently". It added nothing — the dashboard loading a blank page is already present-tense — and it sat directly in front of the punchline, diluting the run-up to "a very confident blank page". Removing it tightens the wording (criterion 5), lets the turn ("starts, not that it works") land faster and the final image hit harder (criteria 1 and 4), and leaves the scene, the fresh angle, and the first-person agent voice untouched (criteria 2 and 3). The program now also asserts the 1–140 char gate and single-line shape before writing, so a future edit cannot silently break the gate.

## Local grade (2026-12-05)

CPython 3.13, clean temp dir, two runs: exit 0, entry.txt 117 chars, single line, mode 0644, byte-identical across both runs (see commit message / report for sha256).

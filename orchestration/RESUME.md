---
method_version: 0.2.0
title: Resume
---

# Resume

The portable resume path is the investigation folder.

1. Read `state.md`, `question.md`, `coverage-check.md` if it exists, and the newest files under `requests/`, `evidence/`, `challenges/`, and `transcript/`.
2. Continue at the status in `state.md`. Do not restart the question and do not rephrase it.
3. Give the next role only the files its prompt allows. The evidence provider still does not receive a steering summary.
4. Write new files. Do not overwrite the recommendation, older evidence, or older requests.

To simulate a new session in the same process (portability test), ignore prior memory, reread those files, and write `transcript/NNN-resume.md` stating the next protocol step. Do not depend on a vendor session id.

A vendor session id is optional and local. If a product can resume a live session, store the id in gitignored `state.local.md` beside the investigation (the records template ignores that name). The committed `state.md` points at `transcript/` through `resume_from`. When the live session is gone, replay the transcript into a new session. Do not block the investigation on a missing session id.

`blocked` and `parked` resume the same way. Clear a blocker by adding a new file under `blockers/` that says what changed, then move status back to `gathering` or onward. Leave the original blocker file in place.

---
method_version: 0.1.0
title: Investigation layout
---

# Investigation layout

Paths are relative to `investigations/<id>/` in the private records repository.

```
question.md                 verbatim question, immutable
state.md                    front matter is the state machine
state.local.md              gitignored; optional vendor session id
requests/NNN-<slug>.md      one request file per strategist turn
evidence/NNN-<slug>.md      one labelled item per file
coverage-check.md           required before recommending
recommendation.md           strategist text, verbatim, never overwritten
revision-NNN.md             optional later strategist text
relay-note.md               optional notes from a courier; not part of the recommendation
challenges/NNN-<slug>.md    one challenge file per pass
transcript/NNN-<role>.md    redacted slices used for resume
blockers/NNN-<slug>.md      one blocker per file
decision.md                 formatted from the human's words, or a pointer to ../../decisions/<id>/
```

`NNN` is a three-digit sequence within that folder (`001`, `002`, …). The sequence is a reading aid. Uniqueness comes from "create a new file", not from locking a global counter. If two agents pick the same `NNN`, the second adds its run suffix.

`question.md` body is the question and nothing else. Front matter may hold `investigation_id` and `captured_at`.

Evidence, challenge, decision, and state front matter must validate against the schemas in `schemas/`.

# Decisions

One folder per decision. The decision file is immutable after the human approves the wording. Later changes are new files under `amendments/`.

```
decisions/<id>/
  decision.md
  amendments/001-<slug>.md
```

`decision.md` front matter matches `schemas/decision-record.schema.json` in the pinned method.

A re-consult does not rewrite `decision.md`. Add an amendment that links the new investigation, and open the new investigation with `prior_decision_id`.

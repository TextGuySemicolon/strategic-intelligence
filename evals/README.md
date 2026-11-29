# Evals

Replay the method against past cases. Each case states **expected properties**. It does not state a winning option. A run can recommend either option, or a bounded experiment, and still pass.

## When to replay

Replay **every** case in `cases/` before a material method change is offered for merge. As the operator accumulates private cases in the records repository (`records-template/evals/`), those join the set. A change is evaluated against the whole set that exists at the time, not against a single favorite case.

Routine doc fixes do not require a replay. When a "doc fix" changes a rule, it is material. See `GOVERNANCE.md`.

## How to replay

1. Start a fresh investigation folder in a private or temporary directory. Do not commit it to this public repository.
2. Read that case's `CASE.md`. Copy the verbatim question into `question.md`. Use only `corpus/` as allowed sources. The recommendation restates that question faithfully.
3. Run the protocol at the case's activation floor or higher.
4. Score the finished packet with [RUBRIC.md](RUBRIC.md) and [scorecard-template.md](scorecard-template.md).
5. Attach the scorecard to the improvement proposal (`evals_run` entries `pass`, `fail`, or `not_run`).

`not_run` is honest. It does not satisfy a material change. The baseline log entry for 0.1.0 records `not_run` because the case packs shipped with the method and no model replay is claimed. The 0.1.1 restatement change and the 0.2.0 consult-mode change likewise record `not_run` for the three public cases.

A greenfield investigation (no case pack) is scored with the greenfield appendix in [RUBRIC.md](RUBRIC.md).

## Layout

```
evals/cases/<id>/
  CASE.md
  expected.yaml
  corpus/          raw synthetic sources, unlabelled on purpose
```

`scripts/validate_examples.py` checks that each pack has these pieces and that the verbatim question appears in `CASE.md`. It does not grade a deliberation.

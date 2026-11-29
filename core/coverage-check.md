---
method_version: 0.1.1
title: Evidence coverage check
---

# Evidence coverage check

Run this check on every light or full investigation before the strategist writes the recommendation. Write `coverage-check.md` in the investigation folder. Front matter matches `schemas/coverage-check.schema.json`. A format illustration is `schemas/examples/coverage-check.md`. Set `coverage` in `state.md` to `passed` or `flagged`. `pending` means the check has not been done. The protocol refuses `recommending` while coverage is `pending`.

## Steps

1. List the options from the question. Do not drop an option because it has little evidence.
2. For each option, list the evidence ids that name it, grouped by label.
3. Note searches that returned nothing as `MISSING` items attached to that option.
4. Compare depth. Flag the check when one option has a materially thinner record than another (for example a founder statement on one side and only `MISSING` on the other).
5. State, in one sentence, that missing evidence is uncertainty and is not a point against the option.

## Status

| Status | Meaning |
| --- | --- |
| `pending` | The check has not been written. |
| `passed` | The check was done, and the options have a comparable base. Remaining `MISSING` items are named and treated as uncertainty. |
| `flagged` | The check was done, and coverage is unequal or a hole sits on only one option. |

`flagged` is a successful check with a warning. Skipping the check is the failure. The strategist may recommend while flagged, and the recommendation names the flag.

## What the check refuses

- Treating "we could not find a trial of option A" as evidence that option A is worse.
- Letting the option with more notes win by default because the other option was never recorded.
- Filling the thinner side with an unlabelled hunch so the table looks balanced. A hunch the strategist wants on the table is requested as an `ASSUMPTION`.

## Illustration

A fictional bakery has a founder statement about notes to existing customers and no record of a flyer drop. Coverage is `flagged`. The flyer gap stays `MISSING`. The recommendation may still prefer either channel, or a small experiment, and it says the flyer side is unknown.

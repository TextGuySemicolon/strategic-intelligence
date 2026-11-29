---
method_version: 0.2.0
title: Investigation state
---

# Investigation state

Each investigation has one `state.md`. The YAML front matter validates against `schemas/investigation-state.schema.json`. The body is a short human-readable status. The front matter is normative for the machine.

Only the orchestrator named in `orchestrator` edits `state.md`. Other roles add files. See [CONCURRENCY.md](CONCURRENCY.md).

## Fields

| Field | Meaning |
| --- | --- |
| `id` | Investigation id, same as the folder name. |
| `method_version` | Method version that started the investigation. |
| `activation` | Loop tier: `routine`, `light`, or `full`. `explicit_ask` remains legal for older records. |
| `status` | Where the loop is. |
| `question_file` | Usually `question.md`. |
| `round` | Count of evidence rounds started. `0` before the first request. |
| `coverage` | `pending`, `passed`, or `flagged`. |
| `orchestrator` | Who may edit this file. |
| `role_assignments` | Four strings. `approver` is `human approver` unless a material authority change says otherwise. |
| `opened_at` | UTC date the folder was created. |
| `resume_from` | Path to the transcript or folder to replay. A vendor session id is not stored here. |
| `prior_decision_id` | Set when this investigation is a re-consult. |
| `blockers` | Short strings. The detail is a file under `blockers/`. |
| `explicit_ask` | Optional boolean. `true` when the human asked for a deliberation, a second look, or this method by name. Store the loop you actually run in `activation`. |

## Status values

| Status | Meaning |
| --- | --- |
| `gathering` | An evidence round is in progress or may still be opened. |
| `blocked` | The loop cannot continue until something named in `blockers/` is resolved. |
| `recommending` | The strategist is writing or has just written the recommendation. |
| `challenge` | The challenger is writing or has just written a challenge. |
| `awaiting_approver` | The human has the packet. |
| `parked` | Deliberately paused. |
| `closed` | Decision recorded, or an explicit `not_decided`. |

## Transitions

```
open -> gathering
open -> closed            (routine, after the human accepts the one-line note)
gathering -> gathering    (another evidence round)
gathering -> recommending (coverage is passed or flagged)
gathering -> blocked
gathering -> parked
blocked -> gathering
recommending -> challenge
recommending -> awaiting_approver   (light tier, challenger skipped)
challenge -> recommending           (strategist will write a revision file)
challenge -> awaiting_approver
awaiting_approver -> closed
awaiting_approver -> parked
awaiting_approver -> gathering      (the human asked for another round)
parked -> gathering
```

`closed` is terminal for this folder. A re-consult is a new folder.

## Illustration

`schemas/examples/investigation-state.json` and `schemas/examples/investigation-state.md` are format illustrations for a fictional bakery. They are not a prescribed outcome.

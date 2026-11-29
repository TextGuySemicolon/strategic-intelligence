---
method_version: 0.1.0
title: Investigation protocol
---

# Investigation protocol

This is the round-by-round loop. Roles are defined in `core/roles.md`. The state file and legal transitions are in [STATES.md](STATES.md). Folder layout is in [LAYOUT.md](LAYOUT.md).

The orchestrator moves files between roles. It does not rewrite their words.

## 0. Open

1. Take the human's question verbatim into `question.md`.
2. Choose an investigation id: `YYYY-MM-DD-<slug>-<suffix>` (UTC date, hyphenated slug, four-character suffix). One folder. See [CONCURRENCY.md](CONCURRENCY.md).
3. Classify activation with `core/activation-rubric.md`. Record the tier and the reason.
4. Write `state.md`. Assign roles. The approver assignment is `human approver`.
5. If the tier is `routine`, stop. Optional one-line decision note. Set status to `closed` only after the human agrees with the note, or leave `parked` if they have not looked.

## 1. Evidence round

1. Give the strategist the question and the current evidence index.
2. Store the strategist's request as a new file under `requests/`. Do not edit older requests.
3. Give the evidence provider the request and the allowed sources only.
4. Store each returned item as a new file under `evidence/`.
5. Append a transcript slice under `transcript/` if the role produced prose worth replaying. Redact first.

The strategist may ask for contradictory evidence in the request. The provider honors that request.

## 2. Coverage

Run `core/coverage-check.md`. Write `coverage-check.md`. Set `coverage` to `passed` or `flagged`.

## 3. Another round, or recommend

Full tier: the strategist may open another evidence round. Default cap is **3 evidence rounds**. The cap keeps a broken loop from running without a human. It does not transfer ownership of the recommendation. On the cap, the strategist recommends with the remaining gaps listed. The approver may raise the cap by a line in `blockers/` or by an instruction file the orchestrator records.

Light tier: one evidence round, then recommend.

While `coverage` is `pending`, status cannot be `recommending`.

## 4. Recommendation

1. Set status to `recommending`.
2. Store `recommendation.md` exactly as the strategist wrote it.
3. The verbatim question is the first content of that file.
4. Relays that speak to the human quote or paste that file. Comments from the relay go in `relay-note.md`.

## 5. Challenge

Full tier: a challenge pass is part of the loop. Light tier: the challenger may be skipped. If the challenger is skipped, write `challenges/000-skipped.md` with an empty `points` list and `note: skipped`.

1. Set status to `challenge`.
2. The challenger sees the recommendation, the evidence, and the coverage check.
3. Store the challenge as a new file. Do not edit the recommendation.
4. If the challenger raised points, the strategist may write `revision-001.md`. It does not replace `recommendation.md`.
5. One challenge pass per version. A revision gets one further challenge file, then the investigation moves on even if the disagreement remains.

## 6. Approver

1. Set status to `awaiting_approver`.
2. Give the human the question, the recommendation, any revision, the challenge, the coverage flag, and the `MISSING` list.
3. Wait. Do not infer a decision from silence.
4. When the human decides, format a decision record with `core/prompts/approver-record.md` using their words.
5. Set status to `closed` for `decided` or `not_decided`. Set `parked` when they parked it.

## 7. Blocked and parked

Write a new file under `blockers/` when a missing source, a question for the human, or a tool failure stops the loop. Set status to `blocked` or `parked`. Resume by reading that file. See [RESUME.md](RESUME.md).

## Re-consult

When new evidence matches `review_criteria` on a decision record, open a new investigation. Set `prior_decision_id`. Add an amendment file beside the old decision. Classify activation again.

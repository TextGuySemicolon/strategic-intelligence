---
method_version: 0.1.1
title: Activation rubric
---

# Activation rubric

Classify the question before any strategist call. Record the loop tier (`routine`, `light`, or `full`) and a one-line reason in `state.md`. The strategist may ask to move up a tier. Moving down from an explicit ask, or from full to routine, requires the human.

Use the highest tier that matches.

## Routine

All of the following:

- The choice is reversible within a week at negligible cost.
- It sits inside a strategy already recorded in the private records repo, or it is a small operational preference with no meaningful downside.
- The human is not asking for a deliberation.

Write a one-line decision note if the human wants a trail. Do not open a strategist session.

## Light

Use light when a short look would settle the choice:

- The downside is real and still reversible, and one evidence round is enough to see whether the records agree.
- Or the disagreement is about a fact a single retrieval can label.

Run one evidence round, the coverage check, and one recommendation. The challenger may sit out. The approver still decides.

## Full

Use full when any of these is true:

- The choice is costly or hard to undo.
- The downside is large relative to the operator's ordinary week.
- The records already look like they conflict, or an option has no records at all.
- Values are in conflict (who is helped, who bears the cost), and that conflict needs to stay visible.

Run the multi-round loop in `orchestration/PROTOCOL.md`, including a challenge pass.

## Explicit ask

The human asked for a deliberation, a second look, or this method by name. Run at least light, even when the rest of the rubric says routine. If they asked for a full deliberation, or the full criteria match, run full.

Store the loop you run in `activation` (`light` or `full`). Set `explicit_ask: true` on `state.md`. Do not use `activation: explicit_ask` on new records; that value remains valid for investigations opened under 0.1.0.

## Re-consult is not a new tier

New evidence that meets a recorded decision's review criteria opens a new investigation. Classify that investigation with this rubric. Link `prior_decision_id`. The old decision stays as it was written, plus an amendment that points at the new investigation.

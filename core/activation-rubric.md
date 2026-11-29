---
method_version: 0.2.0
title: Activation rubric
---

# Activation rubric

Classify the question before any consultant or strategist call. There are three routes: **routine**, **consult**, and **investigate**. Consult is the default for strategic questions. Investigation (`light` or `full`) is an escalation.

## Routine

All of the following:

- The choice is reversible within a week at negligible cost.
- It sits inside a strategy already recorded, or it is a small operational preference with no meaningful downside.
- Nobody asked for a second opinion.

Just do the work. Write a one-line note if the human wants a trail. No consultant call.

## Consult (default)

Use consult for any strategic question that is not routine and does not meet the escalation criteria below, and for **every explicit ask to consult another model** ("ask ChatGPT", "get a second opinion", "sanity-check this"). Follow [CONSULT.md](CONSULT.md). No investigation folder, evidence pack, coverage check, challenge record, or decision record.

## Investigate (escalation)

Escalate to the recorded method only when the stakes genuinely warrant it. With the human's agreement, open an investigation when any of these is true:

- The choice is costly or hard to undo.
- The downside is large relative to the operator's ordinary week.
- The records already conflict, or an option has no records at all, and that decides the answer.
- Values are in conflict (who is helped, who bears the cost), and that conflict needs to stay visible.
- The human asks for a deliberation, a full investigation, or this method by name.
- The consultant replies `ESCALATE` and the harness agrees.

Then pick the loop:

- **Full**: the default investigation loop. Run the multi-round loop in `orchestration/PROTOCOL.md`, including a challenge pass.
- **Light**: one evidence round, the coverage check, and one recommendation; the challenger may sit out. Use it when the human wants a recorded decision but a single evidence round will settle it.

Use the higher loop when in doubt. Moving an investigation down from full requires the human. Record the loop (`light` or `full`) and a one-line reason in `state.md`. If the human asked for the deliberation, set `explicit_ask: true`. Do not use `activation: explicit_ask` on new records; that value remains valid for investigations opened under 0.1.0.

A consult that escalates hands its transcript to the investigation as context. The investigation's question is still the human's wording, verbatim.

## Re-consult is not a new tier

New evidence that meets a recorded decision's review criteria opens a new investigation. Classify that investigation with this rubric. Link `prior_decision_id`. The old decision stays as it was written, plus an amendment that points at the new investigation. A quick follow-up question about a past decision may use consult instead; it does not amend the record.

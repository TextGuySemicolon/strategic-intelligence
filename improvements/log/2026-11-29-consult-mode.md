---
id: 2026-11-29-consult-mode
date: "2026-11-29"
status: proposed
title: "Add a lightweight consult mode as the default route"
class: material
summary: "Make consult mode the default for strategic questions and for any explicit ask to consult another model. The harness sends the question and context, answers information requests in the same conversation, challenges only for a meaningful reason, and returns the recommendation. Investigations (light, full) become an escalation. Ship 0.2.0 with core/CONSULT.md, core/prompts/consult.md, and adapters/codex-cli/consult.sh."
method_version_from: "0.1.1"
method_version_to: "0.2.0"
evals_required: true
evals_run:
  - case_id: 001-maple-street-bakery-channels
    result: not_run
  - case_id: 002-lark-ceramics-pause
    result: not_run
  - case_id: 003-north-lantern-thursday
    result: not_run
note: "The investigation rules are unchanged, so the cases' expected properties still apply as written. No model replay of the three cases is claimed. A live smoke test of consult.sh (start, NEED_INFO round trip, follow-up on a resumed session, replay fallback) was run on a generic synthetic question."
---

## Proposal

Add a third route between routine and investigation: **consult**. It is the default for strategic questions and for every explicit ask to consult another model. Light and full investigations stay exactly as written and become an escalation for costly, hard-to-undo, or contested decisions, or when the human asks.

Consult mode has no investigation folder, evidence pack, coverage check, challenge record, or decision record. The protocol is `core/CONSULT.md`, the prompt is `core/prompts/consult.md`, and the Codex CLI adapter adds `consult.sh` on top of the existing `run.sh`.

## Why

The operator's real habit is to paste an assistant's answer into another model and ask for its view. Running the full deliberation for every such question is too heavy, so it was not being used for ordinary questions. Consult mode automates the habit and keeps the deliberation for decisions that warrant it.

## What changes

- `core/activation-rubric.md`: routes are routine, consult (default), investigate (light or full). An explicit ask to consult another model runs consult. An explicit ask for a deliberation still runs at least light.
- `core/METHOD.md`: activation table gains a consult row. Redaction covers anything sent to an outside model, including client and partner names and specific amounts.
- Existing records and schemas stay valid. `activation` on investigation state is still `light` or `full`.

## Authority and safety

The human still decides. A relayed consult reply is not approval. Redaction applies before anything is sent. Session ids and transcripts stay local, outside the repository. Class is `material` because the activation rules and the redaction section change.

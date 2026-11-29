# Changelog

This project follows semantic versioning. The version in `core/METHOD.md` is the method version. Git tags use the same number with a leading `v`. The maintainer creates the tag on the default branch after merge.

## 0.2.0 — 2026-11-29

Consult mode becomes the default route. Investigations become an escalation. Existing records stay valid.

- `core/CONSULT.md`: lightweight consult protocol. Send the question and context, let the consultant reason, answer `NEED_INFO` requests in the same conversation, challenge only for a meaningful reason, return the recommendation, continue on follow-ups. No investigation records.
- `core/prompts/consult.md`: the consultant prompt, with `NEED_INFO` and `ESCALATE` conventions.
- `core/activation-rubric.md`: routes are routine, consult (default for strategic questions and any explicit ask to consult another model), and investigate (light or full) on escalation.
- `core/METHOD.md`: consult row in the activation table; redaction now covers anything sent to an outside model, including client and partner names and specific amounts.
- `adapters/codex-cli/consult.sh`: `start`, `continue`, `status` on top of `run.sh`. Resumes the Codex session by id; replays a local transcript if resume fails. Local state stays outside the repository. Redaction preflight for emails, phone numbers, and an optional local denylist.
- `improvements/consult-lessons.md`: running notes for improving consult mode.
- Agent Skill, README, AGENTS.md, protocol, and manual adapter point to the new route.

## 0.1.1 — 2026-11-29

Compatible additions and a methodology clarification from a portability run.

- The original question stays verbatim in `question.md`. The recommendation restates it faithfully rather than copying it character for character.
- `scripts/validate_records.py` validates a private records tree against `schemas/`. CI runs it on `records-template/` and `schemas/examples/records-tree/`.
- Optional `explicit_ask` on investigation state. Store the loop tier in `activation`.
- Coverage-check front matter has a schema and an example.
- Portability test split into (A) replay of eval case 001 and (B) greenfield synthetic, with generic negative checks, a single-operator note, and optional adapters.
- Records-template pin, eval layout, and gitignore guidance clarified. Never put credentials in a clone URL.

## 0.1.0 — 2026-11-29

Initial public method.

- Four replaceable roles: strategist, evidence provider, challenger, and human approver.
- Activation tiers: routine, light, full, and explicit ask.
- Evidence labels, coverage check, and the split between decision information and execution information.
- Round-by-round investigation protocol, per-investigation state, and file-based resume.
- JSON Schemas and examples for the decision record, investigation state, evidence item, challenge, and improvement proposal.
- Agent Skill, Codex CLI adapter, manual web-chat adapter, and a future API/MCP note.
- Private records template, synthetic eval cases, improvement log, and governance.

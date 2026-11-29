# Changelog

This project follows semantic versioning. The version in `core/METHOD.md` is the method version. Git tags use the same number with a leading `v`. The maintainer creates the tag on the default branch after merge.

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

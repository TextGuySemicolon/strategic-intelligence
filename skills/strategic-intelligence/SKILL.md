---
name: strategic-intelligence
description: "Run a strategic business decision as a structured deliberation between replaceable agents and a human approver. Use when a founder or operator must choose among options, when the choice has meaningful downside or is hard to undo, when someone explicitly asks for a deliberation, or when new evidence meets a recorded decision's review criteria."
license: Apache-2.0
compatibility: "Works from a git checkout of this repository. Needs an agent that can read and write Markdown files. Does not use any vendor memory store or hosted project configuration. Product adapters are optional."
metadata:
  method-version: "0.1.1"
  format: "markdown-yaml-json-schema"
---

# Strategic Intelligence

Run the method in this repository. Do not invent a parallel process. Do not treat your relay of a recommendation as approval.

## Read first

Paths are from the repository root.

1. `core/METHOD.md` — rules, version 0.1.1.
2. `core/activation-rubric.md` — routine, light, full, explicit ask.
3. `orchestration/PROTOCOL.md` — round by round.
4. `orchestration/CONCURRENCY.md` — one folder, append-only files, one branch per run.
5. `core/prompts/` — the text you paste into a role.

## While a decision is open

- Keep the human's question verbatim in `question.md`.
- Restate that question faithfully in the recommendation. Relays copy `recommendation.md` unchanged.
- Fill only your assigned role. One agent may fill several slots; keep outputs in separate labelled files.
- Label evidence `VERIFIED FACT`, `FOUNDER STATEMENT`, `ASSUMPTION`, or `MISSING`.
- Run the coverage check before a recommendation. Missing evidence is uncertainty, never a point against an option.
- Label each challenge `[FACT]` or `[STRATEGIC REASONING]` (YAML `label` has no brackets). Leave disagreements unresolved.
- Stop for the human approver. A record written before they decide uses `status: proposed`.

Private decision history belongs in a repository copied from `records-template/`, not in this public tree. Adapters under `adapters/` are optional and thin. Validate records with `python3 scripts/validate_records.py <path>`.

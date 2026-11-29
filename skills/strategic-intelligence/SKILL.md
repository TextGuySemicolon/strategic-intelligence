---
name: strategic-intelligence
description: "Get a second model's reasoning on a strategic business question, and run consequential decisions as a structured deliberation with a human approver. Use consult mode for ordinary strategic questions and any explicit ask to consult another model (for example ChatGPT). Escalate to a recorded investigation only when the choice is costly or hard to undo, the evidence conflicts in a way that decides it, or the human asks for a deliberation."
license: Apache-2.0
compatibility: "Works from a git checkout of this repository. Needs an agent that can read and write Markdown files. Does not use any vendor memory store or hosted project configuration. Product adapters are optional."
metadata:
  method-version: "0.2.0"
  format: "markdown-yaml-json-schema"
---

# Strategic Intelligence

Use the method in this repository. Do not invent a parallel process. Do not treat your relay of a recommendation as approval.

## First, route the question

Read `core/activation-rubric.md` and pick one route: routine, consult, or investigate.

- **Routine**: do the work. No consultant.
- **Consult** (default for strategic questions and every explicit ask to consult another model): follow `core/CONSULT.md` with `core/prompts/consult.md`. Codex CLI users run `adapters/codex-cli/consult.sh start|continue`. Redact names, contact details, and specific amounts first. No records.
- **Investigate** (escalation only, with the human's agreement): continue below.

## Investigation (light or full)

Paths are from the repository root.

1. `core/METHOD.md`: rules, version 0.2.0.
2. `orchestration/PROTOCOL.md`: round by round.
3. `orchestration/CONCURRENCY.md`: one folder, append-only files, one branch per run.
4. `core/prompts/`: the text you paste into a role.

While an investigation is open:

- Keep the human's question verbatim in `question.md`.
- Restate that question faithfully in the recommendation. Relays copy `recommendation.md` unchanged.
- Fill only your assigned role. One agent may fill several slots; keep outputs in separate labelled files.
- Label evidence `VERIFIED FACT`, `FOUNDER STATEMENT`, `ASSUMPTION`, or `MISSING`.
- Run the coverage check before a recommendation. Missing evidence is uncertainty, never a point against an option.
- Label each challenge `[FACT]` or `[STRATEGIC REASONING]` (YAML `label` has no brackets). Leave disagreements unresolved.
- Stop for the human approver. A record written before they decide uses `status: proposed`.

Private decision history belongs in a repository copied from `records-template/`, not in this public tree. Adapters under `adapters/` are optional and thin. Validate records with `python3 scripts/validate_records.py <path>`.

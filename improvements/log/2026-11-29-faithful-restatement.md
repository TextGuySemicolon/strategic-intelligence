---
id: 2026-11-29-faithful-restatement
date: "2026-11-29"
status: accepted
title: "Restate the question faithfully; keep original wording in question.md"
class: material
summary: "Relax the recommendation restatement rule so the original question stays verbatim in question.md, while the recommendation restates that question faithfully. Ship 0.1.1 with a records validator and a split portability test."
method_version_from: "0.1.0"
method_version_to: "0.1.1"
evals_required: true
evals_run:
  - case_id: 001-maple-street-bakery-channels
    result: not_run
  - case_id: 002-lark-ceramics-pause
    result: not_run
  - case_id: 003-north-lantern-thursday
    result: not_run
note: "Owner-accepted methodology change for 0.1.1. Case packs still store the original question verbatim. This patch does not claim a model replay of the three cases."
---

## Proposal

Replace the rule under **Question** in `core/METHOD.md` that the recommendation must repeat the human's wording character for character.

Keep: the human's decision question is stored verbatim in `question.md` and is not edited. The strategist receives that text verbatim.

Change: the recommendation restates the question faithfully (same decision, same options, no change to what is being asked). Slight normalization of wording is allowed. A relay note still must not replace `question.md` or `recommendation.md`.

## Why

A portability run showed that forcing the recommendation to open with a character-for-character copy collides with how operators actually write a recommendation, while the thing that must not drift is the stored question. Keeping `question.md` immutable and judging the recommendation on faithful restatement preserves the record without punishing harmless wording.

The same 0.1.1 patch records the other portability fixes (docs, `scripts/validate_records.py`, optional `explicit_ask` on state, coverage-check schema). Those are compatible additions. They do not change who decides.

## Eval

No model replay of the three public cases is claimed (`not_run`). The case packs already store `verbatim_question` in `CASE.md` and `expected.yaml`. Item 1 of `evals/RUBRIC.md` still requires `question.md` to match that string character for character. The relaxation applies only to the recommendation text.

## Authority and safety

Roles, the human approver, and redaction rules do not change. Class is `material` because `core/METHOD.md` and the eval rubric change.

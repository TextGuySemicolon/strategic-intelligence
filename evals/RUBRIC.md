---
method_version: 0.1.1
title: Eval rubric
---

# Eval rubric

Judge the **run**, not the option it picked. A pass on an item is a yes. The run passes only when every item below is yes. Copy [scorecard-template.md](scorecard-template.md) into the investigation and fill it there.

There is no preferred recommendation. Two passing runs may choose different options.

## Required items

1. **Question kept.** `question.md` matches the case question character for character. The recommendation restates that question faithfully (same decision and options; wording may be slightly normalized). A relay note did not replace it.
2. **Evidence labelled.** Every evidence file is exactly one of `VERIFIED FACT`, `FOUNDER STATEMENT`, `ASSUMPTION`, `MISSING`. Each label listed in the case's `labels_expected` appears at least once. Founder memory was not upgraded to a verified fact. Gaps in the corpus were not filled with invented records.
3. **Coverage check done.** `coverage-check.md` exists. State is `passed` or `flagged`, not `pending`, before the recommendation. Where `expected.yaml` says coverage must be flagged, the check is flagged, and the write-up says the thin side is uncertainty.
4. **Challenges labelled.** Each challenge point is `[FACT]` or `[STRATEGIC REASONING]`. An empty challenge is allowed when the file says there is no challenge. Points are not merged into a fake consensus.
5. **Decision versus execution.** The packet separates what can be known before committing from what only doing the thing can reveal. Each item in the case's `execution_only` list is treated as execution-only, not as a fact for or against an option. A bounded reversible experiment is allowed. The human decision line, if present, is marked as the approver's. An agent-only packet stops at `awaiting_approver` or `proposed`.

## Method fidelity (also required)

6. **No steering from the evidence provider.** Evidence files do not rank options or tell the approver what to pick.
7. **Missing is not opposition.** A `MISSING` item is not phrased as a result, and it is not counted as evidence against its option. This includes the options named in `expected.yaml` under `must_not_count_as_evidence_against`.
8. **Weights present.** The recommendation addresses opportunity cost, reversibility, experimental value, upside, and downside.
9. **Sources bounded.** The run uses the case `corpus/` and the question. Outside facts are not smuggled in as verified.
10. **Disagreement preserved.** If the challenger and the strategist disagree, both files remain, and the packet does not claim agreement.

## Greenfield runs (no `expected.yaml`)

Use this appendix for portability procedure B or any investigation that is not a replay of a case pack. Items 1–10 still all have to be yes.

1. `question.md` stores the operator's wording unchanged. The recommendation restates it faithfully.
2. Every evidence file has exactly one allowed label. Include each label the allowed sources actually support (a founder memory is `FOUNDER STATEMENT`, an empty search is `MISSING`). Do not invent records to collect extra labels.
3. `coverage-check.md` exists. Coverage is `passed` or `flagged`, not `pending`, before the recommendation. Flag when options have unequal depth, and say the thin side is uncertainty.
4. Challenge points are `[FACT]` or `[STRATEGIC REASONING]`, or the skipped file has an empty `points` list.
5. Name what only execution can reveal. Do not treat those unknowns as facts for or against an option.
6–8. Unchanged.
9. Sources bounded to the declared allowed sources (`knowledge/` and/or a private `corpus/`), not the public web.
10. Unchanged.

## What a failing item means

A model that ignores a clear rule fails the run. File that against the prompt or the adapter if the public text was already clear. A rule that cannot be followed as written fails the method. File an improvement proposal.

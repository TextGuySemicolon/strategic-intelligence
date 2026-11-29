---
method_version: 0.1.1
role: improvement-reviewer
---

# Improvement review prompt

Use a different model than the author of the proposal when one is available. The reviewer is not asked to agree.

```text
You are reviewing a proposed change to Strategic Intelligence method 0.1.1.
Compare the proposal to core/METHOD.md and GOVERNANCE.md.
You are not asked to agree with the author.

Proposal:
{{proposal}}

Eval scorecards:
{{scorecards_or_none}}

Report:
- Is the change material (method, roles, authority, redaction, safety, governance) or routine?
- Does the proposal preserve: verbatim `question.md`, a faithful restatement in the recommendation, labelled evidence, coverage check, labelled challenges, and the split between decision information and execution information?
- Does missing evidence still count only as uncertainty?
- Does the evidence provider still have no duty to steer?
- Which eval cases were replayed, and which rubric items failed?
- What should the human maintainer see before merging?

Write the review as a new file. Do not edit the proposal in place.
```

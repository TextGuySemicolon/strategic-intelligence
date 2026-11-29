---
method_version: 0.1.1
role: approver
---

# Approver record prompt

This template is for the human approver, or for an agent that is only formatting words the human has already chosen. An agent that has not been given the decision in the human's words does not fill `decision`.

```text
Record the human approver's decision. Do not invent it.

Question, verbatim:
{{question}}

Recommendation path:
{{recommendation_path}}

Unresolved disagreements:
{{unresolved_or_none}}

The human's decision, in their words:
{{human_decision}}

Write a decision record with:
- status: decided, not_decided, or parked, matching what the human said.
- The verbatim question.
- The options.
- The decision text.
- decided_by: human approver.
- review_criteria: at least one observable sign that should reopen the decision.
- reversibility, and the experiment bound and stop condition if the human chose an experiment.
- unresolved_disagreements, copied from the challenge file, not smoothed out.

If the human has not decided, status is `proposed` (packet waiting), `not_decided`, or `parked`, and the decision text says that. Do not set `decided`. Do not convert a recommendation into a decision.
```

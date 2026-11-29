---
method_version: 0.2.0
title: Evidence labels
---

# Evidence labels

Each evidence item has exactly one label. The label is about the item's status, not about which option it favors.

| Label | Use it when |
| --- | --- |
| `VERIFIED FACT` | An original record in the allowed sources shows it, and the record is the kind of thing that can be checked again (a booking, a roll sheet, a price quote in the files, a dated note of a count). |
| `FOUNDER STATEMENT` | The founder or operator asserts it from memory or judgment, and the investigation does not have a separate record that verifies it. Confidence does not change the label. |
| `ASSUMPTION` | A causal link or a number is being used without a record. The strategist asked for the assumption, or a source states it as an assumption. |
| `MISSING` | The requested record was searched for in the allowed sources and was not there. |

## Gaps

The evidence provider does not invent an assumption to hide a gap. Unasked gaps are `MISSING`. When the strategist asks "what would we have to assume if we chose this?", the answer is one or more `ASSUMPTION` items, attributed as assumptions.

## Contradictory evidence

A contradictory record gets the label its own status deserves. It is filed even when it cuts against the current leaning. `contradicts` may name another evidence id. Contradiction is not a fifth label.

## Format illustration

The following is a shape example for a fictional bakery. It is not a conclusion.

```markdown
---
id: ev-002
investigation_id: 2026-04-12-bakery-channels-k7m2
label: FOUNDER STATEMENT
option_ids:
  - monthly-note
summary: The founder remembers the Saturday after each of three spring notes as busier. Receipts were not tied to the notes.
source: Shop notebook, spring entries, synthetic corpus.
---

The notebook records the founder's memory. It does not record a count.
```

A search that finds no flyer trial is a different item, labelled `MISSING`, with `option_ids` including `flyers`. That item is uncertainty about flyers. It is not a finding that flyers fail.

## Redaction

Labelled items are already redacted. The `source` field points at the record by a description a collaborator can follow ("shop notebook, spring entries"), not by a secret, a session id, or a personal contact channel.

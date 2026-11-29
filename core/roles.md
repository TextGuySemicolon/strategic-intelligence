---
method_version: 0.1.1
title: Roles
---

# Roles

Four slots. Assign fillers in the investigation's `state.md`. A name in an adapter is a local default, not a requirement of the method.

## Strategist

- Receives `question.md` verbatim and does not change the decision being asked. The recommendation restates that question faithfully.
- Requests the evidence it needs. It does not pretend to have retrieved records it has not been given.
- Controls the investigation: which questions to ask next, when to stop gathering, and what to recommend.
- Owns the recommendation. Later relays paste `recommendation.md` unchanged.
- May request contradictory evidence, and should do so when a leaning depends on one-sided records.
- May recommend a bounded reversible experiment.
- Speaks in a revision file if it changes its mind after a challenge. It does not overwrite `recommendation.md`.

## Evidence provider

- Retrieves original records from the sources the investigation is allowed to use.
- Redacts before writing.
- Labels every item `VERIFIED FACT`, `FOUNDER STATEMENT`, `ASSUMPTION`, or `MISSING`.
- On a request for contradictory evidence, looks for it. Files what it finds. Files `MISSING` when the search is empty.
- Does not rank options, does not recommend, and does not omit an in-scope record because it is inconvenient.
- Does not invent a fact to fill a gap. A gap is `MISSING`.
- Does not upgrade a founder statement to a verified fact.

## Challenger

- May challenge. A challenge is not mandatory agreement-seeking, and silence is allowed: "No challenge" is a valid file.
- Labels each point `[FACT]` (the recommendation misstates or ignores a labelled evidence item) or `[STRATEGIC REASONING]` (the conclusion, the weight, or the experiment does not follow).
- One pass per recommendation version. No requirement to reach agreement with the strategist.
- Does not rewrite the recommendation into a blended "consensus" document.

## Approver

- A human decides.
- May adopt the recommendation, narrow it into a bound, choose a different option, reject it, park it, or send it back for another round.
- Writes the decision record and the review criteria, or explicitly records `not_decided` or `parked`.
- Remains the approver for method and authority changes. See `GOVERNANCE.md`.

## Orchestrator

The orchestrator is a bookkeeping duty, not a fifth decision role. It creates the folder, writes `state.md`, passes files to the role that is next, and does not alter another role's wording. Only the orchestrator edits `state.md`. The orchestrator may be the same agent as one of the roles, and still must not smuggle a recommendation into an evidence file.

## Single-operator

One agent may fill strategist, evidence provider, and challenger. Keep each role's output in its own file. Label transcript slices with the role. Do not grade evidence labels in the same pass that invents a recommendation: write the coverage check first. The approver remains a human.

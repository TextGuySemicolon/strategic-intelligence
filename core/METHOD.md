---
title: Strategic Intelligence method
version: "0.2.0"
status: current
date: 2026-11-29
---

# Strategic Intelligence method

**Version 0.2.0.** This file is the method. Role notes, the activation rubric, label rules, prompts, and the orchestration protocol carry it out. If one of those disagrees with this file, this file wins.

The method runs a strategic business decision as a deliberation with four slots. Any agent or human can fill the strategist, evidence provider, or challenger slot. The approver is a human. A product adapter may name today's default filler for a slot. The core does not.

An agent's delivery of a recommendation is not approval. The method does not authorize spending, launching, hiring, or signing.

## Question

The human's decision question is stored verbatim in `question.md` and is not edited. The strategist receives that text verbatim. The recommendation restates it faithfully: same decision, same options, no change to what is being asked. Slight normalization of wording is allowed. A later clarification is a new file. The original question stays.

## Roles

| Role | Duty |
| --- | --- |
| Strategist | Receives the question verbatim, requests the evidence it needs, controls the investigation, and owns the recommendation. The recommendation is returned verbatim. |
| Evidence provider | Retrieves original records, redacts them, and labels each item. Honors requests for contradictory evidence. Does not steer toward a conclusion. |
| Challenger | May challenge the recommendation. Each point is `[FACT]` or `[STRATEGIC REASONING]`. |
| Approver | Decides. Human only, unless a material authority change says otherwise for a named class of routine decisions. |

Details: [roles.md](roles.md). Prompts: [prompts/](prompts/).

Consensus is not required. When the strategist and the challenger still disagree, both artifacts go to the approver. Nobody merges them into a compromise the challenger did not accept and the strategist did not write.

## Activation

Every question is classified before work starts. Consult is the default for strategic questions. Investigation is an escalation.

| Route | What happens |
| --- | --- |
| Routine | No consultant, no deliberation. The human may write a one-line decision note. |
| Consult | A second model reasons on the question and context, may ask for information, and returns a recommendation. Lightweight and unrecorded. Default for strategic questions and for any explicit ask to consult another model. Protocol: [CONSULT.md](CONSULT.md). |
| Light | Investigation: one evidence round, a coverage check, one recommendation. A challenge is allowed. |
| Full | Investigation: more than one evidence round, a coverage check, a recommendation, and a challenge pass. |
| Explicit ask | The human asked for a deliberation or this method. Run at least light. If the rubric says full, run full. Store the loop tier (`light` or `full`) in `activation` and set `explicit_ask: true` on `state.md`. The stored value `activation: explicit_ask` remains valid on older records and still means at least light. An ask only to consult another model runs consult. |

The rest of this file governs investigations (light and full). Consult mode follows [CONSULT.md](CONSULT.md) and does not create records. "Redaction and secrets" and "Authority" apply to consult mode too.

Rubric: [activation-rubric.md](activation-rubric.md).

## Evidence

Every evidence item carries one label: `VERIFIED FACT`, `FOUNDER STATEMENT`, `ASSUMPTION`, or `MISSING`. Definitions: [evidence-labels.md](evidence-labels.md).

A founder statement stays a founder statement when the founder is confident. An assumption is labelled as an assumption. A gap is `MISSING`. The evidence provider does not fill a gap with a plausible fact.

The provider returns the records that were requested, including contradictory records in scope. It does not drop a record because it cuts against a leaning. It does not rank options.

## Coverage check

Every light or full run includes a coverage check before the recommendation. Procedure: [coverage-check.md](coverage-check.md).

Unequal evidence across options is flagged. Missing evidence counts as uncertainty. It is never evidence against the option it belongs to. A recommendation may still be written while coverage is `flagged`. The recommendation says so, and it treats the hole as uncertainty.

## What is needed to decide

Split the record into two piles.

**Needed to decide.** Facts and labelled statements that can be known before committing, and that would change the option, the size of the step, or the decision to run an experiment.

**Only execution reveals.** The result of actually doing the thing: the real response, the real cost drift, the real behavior. That pile is a reason to design a bounded experiment or to name a review criterion. It is not yet a fact about the world, and it is not a point for or against an option.

When the decisive unknown sits in the second pile, the strategist says so. A bounded reversible experiment is a valid recommendation. Waiting until that unknown is certain is not required. Uncertainty, by itself, is not a reason to delay.

## Weights

The recommendation addresses each weight for the options in play:

- **Opportunity cost** — what is given up, including time and attention.
- **Reversibility** — what it takes to undo the choice, and what residue remains.
- **Experimental value** — what a smaller step would teach, and how soon.
- **Upside** — what improves if it works, and how someone would notice.
- **Downside** — what is lost if it fails, and whether that loss is bounded.

A missing weight is a legitimate `[STRATEGIC REASONING]` challenge.

## Investigation loop

Normative steps are in [../orchestration/PROTOCOL.md](../orchestration/PROTOCOL.md). In short:

1. Capture the question verbatim and classify activation.
2. Routine stops.
3. The strategist requests evidence, including contradictory evidence when it would change the recommendation.
4. The evidence provider files labelled items.
5. Coverage is checked. Further rounds are allowed in a full investigation, up to the round cap in the protocol.
6. The strategist writes `recommendation.md`, restating the question faithfully. Relays copy that file verbatim.
7. The challenger may write a challenge. The strategist may write a revision as a new file. The original recommendation is not overwritten.
8. The human approves, rejects, parks, narrows the choice into an experiment, or asks for another round.
9. The decision record stores review criteria.

State lives in one `state.md` per investigation. Resume is from the files. See [../orchestration/RESUME.md](../orchestration/RESUME.md).

## Re-consult

A decision record lists the evidence that would reopen it. When new evidence meets a criterion, open a **new** investigation that links `prior_decision_id`. Do not silently rewrite the old decision. Record the link in an amendment file next to the old decision (see `records-template/`).

## Redaction and secrets

Records that enter a repository are already redacted: no credentials, no session identifiers, no phone numbers, no email addresses. Use a role in place of a private person's name when the name is not needed to understand the decision. Unredacted working copies stay outside git.

The evidence provider redacts before writing the item. It does not leave a secret in a "temporary" tracked file.

Anything sent to an outside model is redacted first, in consult mode too: client, partner, and person names, phone numbers, email addresses, and specific quote or deal amounts become placeholders. See [CONSULT.md](CONSULT.md).

Changing this section is a material governance change.

## Records and evals

This repository is the public method. Decision history, knowledge, strategies, real investigations, and private eval cases live in a private records repository built from `records-template/`. That repository pins a git tag of this method.

Method changes are replayed against every case in `evals/cases/` and every private case the operator has accumulated. The judge is `evals/RUBRIC.md`. Cases state expected properties. They do not canonize one correct option.

## Authority

The approver decides the business question and records the decision. Material changes to this method, to roles, to authority, to redaction, or to governance wait for the human maintainer. See [../GOVERNANCE.md](../GOVERNANCE.md).

## Versioning

This version is `0.2.0`. Tags, rollback, and what counts as material are defined in `GOVERNANCE.md`.

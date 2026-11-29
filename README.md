# Strategic Intelligence

Strategic Intelligence is a vendor-neutral method for running a strategic business decision as a structured deliberation. A strategist leads the investigation, an evidence provider brings original records, a challenger may dispute the recommendation, and a human approver decides.

Any agent or person can fill the first three roles. The approver is human. The method is the files in this repository. It does not depend on a particular product, memory store, or hosted configuration.

Licensed under Apache-2.0. See [LICENSE](LICENSE).

## Five-minute quickstart

1. Read [core/METHOD.md](core/METHOD.md) (the rules) and [orchestration/PROTOCOL.md](orchestration/PROTOCOL.md) (the loop).
2. Create a **private** records repository from [records-template/](records-template/). Pin this method by git tag (`v0.1.1` once a maintainer has tagged it) as a submodule or a copy. Use the public HTTPS clone URL. Do not put a token or password in the URL.
3. Open one folder per investigation. The id is the UTC date, a short slug, and a four-character suffix, for example `2026-04-12-bakery-channels-k7m2`. Put the human's question in `question.md` and leave that wording unchanged.
4. Choose an activation tier with [core/activation-rubric.md](core/activation-rubric.md). Routine decisions stop here. Light and full decisions continue.
5. Run the roles with the prompt templates in [core/prompts/](core/prompts/). Adapters are optional ([adapters/](adapters/)). Copy the strategist's recommendation into the investigation **verbatim**. The recommendation restates the question faithfully; the original wording stays in `question.md`. Label challenges `[FACT]` or `[STRATEGIC REASONING]`.
6. The human writes the decision record, including review criteria. When later evidence meets those criteria, open a new investigation. Agents do not approve.

A fresh agent can follow [AGENTS.md](AGENTS.md) without any other setup. Confirm `core/METHOD.md` exists after clone. The portability procedure is [docs/portability-test.md](docs/portability-test.md) (replay case 001, or a greenfield synthetic, or both). Validate records with `python3 scripts/validate_records.py <path>`.

## Roles

| Role | What they own |
| --- | --- |
| Strategist | The question as asked, the evidence requests, the investigation, and the recommendation. |
| Evidence provider | Original records, redacted and labelled. No recommendation. |
| Challenger | Optional challenges, each marked `[FACT]` or `[STRATEGIC REASONING]`. |
| Approver | The decision. This role is human. |

Consensus is not required. Unresolved disagreements go to the approver.

## Rules, in short

- Separate what you need in order to decide from what only doing the thing can reveal. Uncertainty is not, by itself, a reason to wait. A bounded reversible experiment is a valid recommendation.
- Weigh opportunity cost, reversibility, experimental value, upside, and downside.
- Every run does an evidence coverage check. Unequal evidence across options is flagged. A missing record is uncertainty. It is not a point against the option it belongs to.
- The evidence provider does not steer.

## Repository map

```
core/                     method, roles, rubric, labels, prompts
orchestration/            rounds, state, resume, concurrency
schemas/                  JSON Schema and examples
skills/strategic-intelligence/   Agent Skills entrypoint
adapters/                 optional product adapters (thin)
records-template/         skeleton for a private records repo
evals/                    replay cases and the judging rubric
improvements/             proposal template and append-only log
docs/portability-test.md  test for a fresh agent
```

## Version

Method version **0.1.1** ([CHANGELOG.md](CHANGELOG.md)). A maintainer tags `v0.1.1` on the default branch after that version is accepted. Do not tag from a pull request. Rollback is a checkout of the tag. Governance, including the branch protection a maintainer should turn on, is in [GOVERNANCE.md](GOVERNANCE.md).

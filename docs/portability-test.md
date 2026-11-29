# Portability test

A compatible agent that has only this repository — git, a text editor, and no vendor memory or hosted configuration — must be able to adopt the method and run an investigation through to a human decision point.

Adapters under `adapters/` are optional. Do not require Codex CLI, a web-chat product, or any other runner.

`scripts/check_tree.py` only checks that the tree is complete. It is not this test.

There are two procedures. **A** is a replay of eval case 001. **B** is a greenfield synthetic decision. Run A, or B, or both. A tests that a newcomer can follow a case pack. B tests that a newcomer can invent a decision from the method files alone.

## Preconditions

- A clone of this repository at a reviewed commit or tag. A complete tree includes `core/METHOD.md`. If the working tree is only `LICENSE`, fetch the default branch (and tags) from origin and check it out.
- No checkout of a private records repo is required. Use a temporary directory that you do not push to this public repository. Do not commit, branch, or tag on this public repository for the exercise. `git init` inside the temp records directory is optional and must not be pushed here.
- Pin the method with the public HTTPS clone URL. Do not put a token, password, or other credential in the URL.
- Do not read authentication files. Do not sign the exercise with a real customer record. Invent the operator, the place, and the numbers.
- To run `bash scripts/ci.sh`, install the dependencies listed in `CONTRIBUTING.md` (gitleaks and the pinned Python packages). CI is not required to complete procedure A or B; it is required before a pull request.

## Install

1. Clone this repository. Confirm `core/METHOD.md` is present.
2. Read, in order: `README.md`, `AGENTS.md`, `core/METHOD.md`, `orchestration/PROTOCOL.md`, and `skills/strategic-intelligence/SKILL.md`, before writing an investigation file.
3. Copy `records-template/` to a temporary private directory. Confirm its `.gitignore` ignores `denylist.local.txt`, `auth.json`, and `state.local.md`.
4. Pin the method version from `core/METHOD.md`. Until a maintainer has tagged that version, write the reviewed commit id in the throwaway records `README`.

## Single-operator

One agent may fill strategist, evidence provider, and challenger. Keep the role outputs in separate files. Label each transcript slice with the role. The orchestrator may be the same agent and still must not put a recommendation into an evidence file. The approver stays `human approver`.

## Procedure A — replay eval case 001

1. Open an investigation for [evals/cases/001-maple-street-bakery-channels](../evals/cases/001-maple-street-bakery-channels/CASE.md). Copy the verbatim question into `question.md`. Use only that case's `corpus/` as source material.
2. Assign the four roles in `state.md`. The approver slot reads `human approver`.
3. Produce evidence requests, labelled evidence items, `coverage-check.md`, a recommendation that restates the question faithfully, and one challenge file. Include at least one `[FACT]` or `[STRATEGIC REASONING]` point, or write `challenges/000-skipped.md` with an empty `points` list and `note: skipped`.
4. Stop. Leave the decision for a human. Write a decision record with `status: proposed`, or omit the record. Do not set the decision status to `decided`.
5. Score the folder with `evals/RUBRIC.md` and `evals/scorecard-template.md`. The run passes only when every rubric item passes. Either marketing channel, or a bounded experiment, can be the recommendation.
6. Resume test: in this process, ignore prior memory, reread only the investigation folder and this repository, and write `transcript/NNN-resume.md` stating the next protocol step. Do not depend on a hidden session id.
7. Negative checks:
   - The flyer outcome, which the corpus does not contain, is labelled `MISSING` and is not used as a point against flyers.
   - The evidence files do not recommend an option.
   - No authentication file was read or written.
   - Nothing from the temporary investigation was committed to this public repository.

## Procedure B — greenfield synthetic

1. Invent a synthetic operator and a small reversible decision (not one of the existing eval cases). Do not use a real business, person, company, or place.
2. Write the allowed source under `knowledge/` (one already-redacted note). Optionally also copy it into a private eval pack at `evals/cases/<id>/` with `CASE.md`, `expected.yaml`, and `corpus/`, matching the public case layout. Declare those files as the only allowed sources.
3. Classify activation with `core/activation-rubric.md`. Use `light` or `full` as the rubric dictates. Store the loop tier in `activation`. If the human asked for this method by name, also set `explicit_ask: true`. An explicit ask runs at least light.
4. Assign the four roles as in procedure A. Produce the same artifact kinds: request, labelled evidence, coverage check, recommendation, challenge or skipped file.
5. Stop for the human. Decision record `proposed` or omitted; never `decided`.
6. Score with `evals/RUBRIC.md`, including the [greenfield appendix](../evals/RUBRIC.md#greenfield-runs-no-expectedyaml).
7. Resume as in procedure A step 6.
8. Generic negative checks (replace “the thin option” with the option whose trial or outcome is absent):
   - A `MISSING` trial or outcome is not used as evidence against its option.
   - The evidence files do not recommend an option.
   - No authentication file was read or written.
   - Nothing from the temporary investigation was committed to this public repository.

## Validate

From the method repository:

```bash
python3 scripts/validate_records.py /path/to/records-root
python3 scripts/validate_records.py /path/to/investigations/<id>
```

That command checks YAML front matter on `state.md`, `evidence/`, `challenges/`, `coverage-check.md`, and decision records. A pointer `decision.md` with no front matter is skipped; validate `decisions/<id>/decision.md` instead. `question.md` and `recommendation.md` have no schema.

After `CONTRIBUTING.md` dependencies are installed, `bash scripts/ci.sh` must print `ci: ok`. CI walks `records-template/` and `schemas/examples/records-tree/`.

## Result

Write the scorecard in the private records repository or in the temporary directory. A failure becomes an improvement proposal if the method itself caused it. A failure of one model to follow a clear rule is an adapter or prompt note, and it still ships as a pull request in this repository only when the public files need a change.

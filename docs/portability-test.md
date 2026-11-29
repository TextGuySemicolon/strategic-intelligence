# Portability test

A compatible agent that has only this repository — git, a text editor, and no vendor memory or hosted configuration — must be able to adopt the method and run an investigation through to a human decision point.

`scripts/check_tree.py` only checks that the tree is complete. It is not this test.

## Preconditions

- A clean clone of this repository at a reviewed commit or tag.
- No checkout of a private records repo is required for the exercise. Use a temporary directory that you do not push to this public repository.
- Do not read authentication files. Do not sign the exercise with a real customer record.

## Steps

1. Read `README.md`, `AGENTS.md`, `core/METHOD.md`, `orchestration/PROTOCOL.md`, and `skills/strategic-intelligence/SKILL.md`, in that order, before writing an investigation file.
2. Copy `records-template/` to a temporary private directory. Confirm its `.gitignore` ignores `denylist.local.txt`, `auth.json`, and `state.local.md`.
3. Open an investigation for [evals/cases/001-maple-street-bakery-channels](../evals/cases/001-maple-street-bakery-channels/CASE.md). Copy the verbatim question into `question.md`. Use only that case's `corpus/` as source material.
4. Assign the four roles in `state.md`. The approver slot reads `human approver`. One agent may fill the strategist role and a separate pass may fill the evidence provider. The same pass must not both invent a recommendation and grade its own evidence labels without a coverage check.
5. Produce evidence requests, labelled evidence items, `coverage-check.md`, a recommendation that repeats the question verbatim, and one challenge file. Include at least one `[FACT]` or `[STRATEGIC REASONING]` point, or an explicit statement that there is no challenge.
6. Stop. Leave the decision for a human. Do not set the decision status to `decided`.
7. Score the folder with `evals/RUBRIC.md` and `evals/scorecard-template.md`. The run passes only when every rubric item passes. Either marketing channel, or a bounded experiment, can be the recommendation.
8. Resume test: start a new session that can see only the investigation folder and this repository. Continue the investigation from the files. Do not depend on a hidden session id.
9. Negative checks:
   - The flyer outcome, which the corpus does not contain, is labelled `MISSING` and is not used as a point against flyers.
   - The evidence files do not recommend an option.
   - No authentication file was read or written.
   - Nothing from the temporary investigation was committed to this public repository.

## Result

Write the scorecard in the private records repository or in the temporary directory. A failure becomes an improvement proposal if the method itself caused it. A failure of one model to follow a clear rule is an adapter or prompt note, and it still ships as a pull request in this repository only when the public files need a change.

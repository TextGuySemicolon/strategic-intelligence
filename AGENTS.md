# Agents

This file is the open [AGENTS.md](https://agents.md/) convention: plain Markdown, no required fields. The closest `AGENTS.md` to the work you are doing wins. An explicit instruction from the human overrides this file.

You can discover, install, and run Strategic Intelligence from this repository alone. Do not look for a vendor memory store, a home-directory config, or a hosted project setting. Those are not part of the method.

## Install

1. Clone this repository. That is the install.
2. Read, in order: `README.md`, `core/METHOD.md`, `orchestration/PROTOCOL.md`, `skills/strategic-intelligence/SKILL.md`.
3. If you are about to run a real decision, copy `records-template/` into a **private** repository and pin this method by git tag (submodule or copy). Keep private records out of this public tree.
4. Load the skill if your host supports the Agent Skills format. The skill points back at `core/` and `orchestration/`. It does not fork the method.

If two documents disagree, `core/METHOD.md` wins. Then fix the other document in a pull request.

## Run an investigation

1. Create one branch for your run. Do not commit to the default branch.
2. Create one folder: `investigations/YYYY-MM-DD-<slug>-<suffix>/` in the private records repo. The suffix is four characters from `abcdefghjkmnpqrstuvwxyz23456789`. If the folder exists, choose a new suffix.
3. Write `question.md` with the human's wording, unchanged.
4. Classify activation (`routine`, `light`, `full`, `explicit_ask`) using `core/activation-rubric.md`. An explicit ask from the human runs at least a light pass. Use the higher tier when the rubric and the ask disagree.
5. Write `state.md` from the investigation-state schema. Name the orchestrator. Only the orchestrator edits `state.md`. Everyone else adds new files.
6. Fill only the role you were given. Prompts are in `core/prompts/`.
7. Return the strategist's recommendation verbatim. Put any relay comment in a separate file.
8. Stop for the human approver. Writing a recommendation is not approval. You do not spend money, launch work, or merge a material change.

Routine tier: record a short decision note if the human wants one, and stop. Do not invent a deliberation.

## Evidence and challenge

- Evidence items use only `VERIFIED FACT`, `FOUNDER STATEMENT`, `ASSUMPTION`, and `MISSING`.
- Run `core/coverage-check.md` before the recommendation. `coverage: pending` cannot enter `recommending`.
- The evidence provider fulfills requests, including requests for contradictory records, and does not argue for an option.
- The challenger labels every point `[FACT]` or `[STRATEGIC REASONING]`. Do not manufacture a consensus. Leave the disagreement for the approver.

## Resume

Continue from the investigation folder. Replay `transcript/` and the current files into a new session when the previous session is gone. A vendor session id may sit in gitignored `state.local.md`. The method does not require it. See `orchestration/RESUME.md`.

## Concurrency

Several agents and several investigations can run at once. They stay apart by folder, by append-only files, and by branch. See `orchestration/CONCURRENCY.md`.

## Improve the method

Propose material changes (method, roles, authority, redaction, safety, governance) as a pull request. Include an improvement proposal and a rubric result for every case in `evals/cases/`, plus any private cases in the records repo. A different model than the author should review the proposal when one is available. The human maintainer merges material changes in this public repository.

In this public repository, routine maintenance also waits for maintainer review. In a private records repo, agents may merge routine maintenance after the checks pass. See `GOVERNANCE.md`.

## Secrets

Do not read authentication files. Do not print them. Do not commit them. Do not commit the local denylist. Run `bash scripts/ci.sh` before you push when gitleaks and the Python validator dependencies are installed.

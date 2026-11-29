# Agents

This file is the open [AGENTS.md](https://agents.md/) convention: plain Markdown, no required fields. The closest `AGENTS.md` to the work you are doing wins. An explicit instruction from the human overrides this file.

You can discover, install, and run Strategic Intelligence from this repository alone. Do not look for a vendor memory store, a home-directory config, or a hosted project setting. Those are not part of the method.

## Install

1. Clone this repository. Confirm `core/METHOD.md` is present. If the working tree is only `LICENSE`, fetch the default branch (and tags) from origin and check it out. That is the method install.
2. Read, in order: `README.md`, `core/METHOD.md`, `orchestration/PROTOCOL.md`, `skills/strategic-intelligence/SKILL.md`.
3. If you are about to run a real decision, copy `records-template/` into a **private** repository and pin this method by git tag (submodule or copy). Use the public HTTPS clone URL. Do not put a token or password in the URL. Keep private records out of this public tree.
4. Load the skill if your host supports the Agent Skills format. The skill points back at `core/` and `orchestration/`. It does not fork the method.
5. Product adapters under `adapters/` are optional. Do not treat `adapters/codex-cli/run.sh` or `consult.sh` as required.
6. To run the same checks as CI, install the dependencies in `CONTRIBUTING.md` (gitleaks and the pinned Python packages), then `bash scripts/ci.sh`.

If two documents disagree, `core/METHOD.md` wins. Then fix the other document in a pull request.

## Route first

Classify every strategic question with `core/activation-rubric.md`: routine, consult, or investigate. Consult is the default, including for any explicit ask to consult another model. Follow `core/CONSULT.md`; it opens no folder and writes no records. Investigate only on escalation, then follow the steps below.

## Run an investigation

1. In a **private** records repository, create one branch for your run. Do not commit to that repository's default branch unless governance allows it. Do not put live investigations on branches of this public method repository. A throwaway portability exercise uses a temp directory and does not commit here.
2. Create one folder: `investigations/YYYY-MM-DD-<slug>-<suffix>/` in the private records repo. The suffix is four characters from `abcdefghjkmnpqrstuvwxyz23456789`. If the folder exists, choose a new suffix.
3. Write `question.md` with the human's wording, unchanged.
4. Record the loop tier (`light` or `full`) using `core/activation-rubric.md`. An explicit ask for a deliberation runs at least a light pass; set `explicit_ask: true` and store the loop tier in `activation`. Use the higher tier when the rubric and the ask disagree.
5. Write `state.md` from the investigation-state schema. Name the orchestrator. Only the orchestrator edits `state.md`. Everyone else adds new files.
6. Fill only the role you were given. Prompts are in `core/prompts/`. One agent may fill several slots; keep outputs in separate labelled files. See `core/roles.md` (single-operator).
7. Return the strategist's recommendation verbatim. Put any relay comment in a separate file. The recommendation restates the question faithfully; the original wording stays in `question.md`.
8. Stop for the human approver. Writing a recommendation is not approval. You do not spend money, launch work, or merge a material change. A decision record written before the human decides uses `status: proposed`. Do not set `decided`.

Routine tier: record a short decision note if the human wants one, and stop. Do not invent a deliberation.

## Evidence and challenge

- Evidence items use only `VERIFIED FACT`, `FOUNDER STATEMENT`, `ASSUMPTION`, and `MISSING`.
- Run `core/coverage-check.md` before the recommendation. `coverage: pending` cannot enter `recommending`.
- The evidence provider fulfills requests, including requests for contradictory records, and does not argue for an option.
- The challenger labels every point `[FACT]` or `[STRATEGIC REASONING]`. YAML `label` is `FACT` or `STRATEGIC REASONING` without brackets. Do not manufacture a consensus. Leave the disagreement for the approver. Light tier may write `challenges/000-skipped.md` instead.

## Resume

Continue from the investigation folder. Replay `transcript/` and the current files into a new session when the previous session is gone. In one process, reread the folder and write `transcript/NNN-resume.md`. A vendor session id may sit in gitignored `state.local.md`. The method does not require it. See `orchestration/RESUME.md`.

## Concurrency

Several agents and several investigations can run at once. They stay apart by folder, by append-only files, and by branch. See `orchestration/CONCURRENCY.md`.

## Improve the method

Propose material changes (method, roles, authority, redaction, safety, governance) as a pull request. Include an improvement proposal and a rubric result for every case in `evals/cases/`, plus any private cases in the records repo. A different model than the author should review the proposal when one is available. The human maintainer merges material changes in this public repository.

In this public repository, routine maintenance also waits for maintainer review. In a private records repo, agents may merge routine maintenance after the checks pass. See `GOVERNANCE.md`.

## Secrets

Do not read authentication files. Do not print them. Do not commit them. Do not commit the local denylist. Run `bash scripts/ci.sh` before you push when gitleaks and the Python validator dependencies are installed.

Validate a private records tree with `python3 scripts/validate_records.py <path>`. See `schemas/README.md`.

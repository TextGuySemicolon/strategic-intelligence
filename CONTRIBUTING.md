# Contributing

Strategic Intelligence is a method plus a file protocol. Changes land through a pull request. See `GOVERNANCE.md` for which changes a maintainer must approve.

## Setup

Clone the repository. The method itself has no package and no server.

To run the same checks as CI:

```bash
pip install jsonschema==4.23.0 PyYAML==6.0.2
# Install gitleaks 8.30.1 and put it on PATH, then:
bash scripts/ci.sh
```

`scripts/ci.sh` also runs `python3 scripts/validate_records.py` on `records-template/` and `schemas/examples/records-tree/`. To check some other records tree:

```bash
python3 scripts/validate_records.py /path/to/records-root
```

Optional git hooks:

```bash
pip install pre-commit
pre-commit install
pre-commit install --hook-type pre-push
```

A local denylist is optional. Copy nothing into the repository. Point `SI_DENYLIST_FILE` at a file outside the repo, or create a gitignored `.si-denylist.local` in your checkout. CI reads the `SI_DENYLIST` secret when it is set. The secret's terms are not printed.

## Pull requests

- One topic per pull request.
- Use a new branch. Do not push the default branch.
- Examples in this repository stay synthetic. Invent the company, the numbers, and the people. Do not adapt a real customer, a real contract, or a private investigation.
- A change to the method, the roles, authority, redaction, safety rules, or governance ships with an improvement proposal and a replay of every case under `evals/cases/`. Record the rubric result in the proposal. Add a new file under `improvements/log/`. Do not edit older log files.
- Schema changes update `schemas/examples/` in the same pull request.
- Adapter fixes must keep the credential boundary intact. The Codex adapter must keep unsetting API-key variables and must not start reading authentication files.

## Commits

Write messages that describe the change. Do not put secrets, contact details, or private case material in the message. History is public and permanent.

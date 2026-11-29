# Private records repository

Copy this directory into a **private** git repository that you control. It holds decision history. The public Strategic Intelligence repository holds the method.

Do not copy real investigations back into the public method repository. Do not put secrets, session ids, or an unredacted export in either repository.

## Pin the method

Pin a git tag of the method (`vMAJOR.MINOR.PATCH` matching `core/METHOD.md`) so a later edit upstream does not change the rules under an open investigation.

Use the **public HTTPS clone URL** of the method repository. Do not put a token, password, or other credential in the URL. Do not paste `git remote get-url` if that URL contains credentials.

Submodule (after the maintainer has tagged the version you reviewed):

```bash
git submodule add https://github.com/OWNER/strategic-intelligence.git vendor/strategic-intelligence
git -C vendor/strategic-intelligence checkout v0.1.1
```

Copy:

```bash
git clone --branch v0.1.1 --depth 1 https://github.com/OWNER/strategic-intelligence.git vendor/strategic-intelligence
```

Replace `OWNER` with the public GitHub owner of the method repository. Until a maintainer has tagged the version you reviewed, pin that commit id in this records `README` and check out the commit instead of the tag.

Read `vendor/strategic-intelligence/core/METHOD.md` at that pin before each investigation. `method_version` on every record matches the pin.

Validate this records tree from a checkout of the method:

```bash
python3 vendor/strategic-intelligence/scripts/validate_records.py .
```

## Layout

| Path | What goes here |
| --- | --- |
| `knowledge/` | Short redacted extracts and pointers to external systems. For a greenfield investigation, put the allowed source here and declare it as the only source. |
| `decisions/` | One folder per decision. Immutable decision file, amendments beside it. |
| `strategies/` | Standing choices that routine decisions should fit. |
| `investigations/` | One folder per investigation (`orchestration/LAYOUT.md`). |
| `results/` | What happened after a decision. Later evidence may cite a result. |
| `evals/` | Private replay cases. Never required to publish them. |
| `improvements/` | Local proposals and an append-only log for this records repo. |
| `denylist.local.example` | Format only. Copy to `denylist.local.txt` (gitignored). |

The `.gitignore` in this directory ignores credentials, session ids, local state, raw unredacted dumps, and `denylist.local.txt`. If you copy these files into an existing repository, merge those ignore rules into that repository's ignore file.

## Denylist

`denylist.local.txt` is a newline-separated list of terms that must not appear in the private repository. The scanner in the method repo (`scripts/scan_sensitive.py`) will use it when the file sits at the root of the checkout you are scanning, or when you set `SI_DENYLIST_FILE`. Keep the list out of git. Do not add it to the public method repository.

## Concurrency

Follow `orchestration/CONCURRENCY.md` in the pinned method: one investigation folder, one file per log entry, one git branch per agent run in this private repository. Do not open those branches on the public method repository.

## Routine merge

In this private repository, an agent may merge routine record updates after checks pass, if you have allowed that. Material method changes still happen in the public repository and wait for the maintainer. See `GOVERNANCE.md` in the method pin.

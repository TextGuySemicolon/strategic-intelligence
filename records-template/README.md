# Private records repository

Copy this directory into a **private** git repository that you control. It holds decision history. The public Strategic Intelligence repository holds the method.

Do not copy real investigations back into the public method repository. Do not put secrets, session ids, or an unredacted export in either repository.

## Pin the method

Pin a git tag of the method so a later edit upstream does not change the rules under an open investigation.

Submodule:

```bash
git submodule add <clone-url-of-strategic-intelligence> vendor/strategic-intelligence
git -C vendor/strategic-intelligence checkout v0.1.0
```

Copy:

```bash
git clone --branch v0.1.0 --depth 1 <clone-url-of-strategic-intelligence> vendor/strategic-intelligence
```

Until a maintainer has pushed the tag `v0.1.0`, pin the commit you reviewed and write that commit id in your records `README`. Replace `<clone-url-of-strategic-intelligence>` with the real clone URL. Do not commit credentials inside the URL.

Read `vendor/strategic-intelligence/core/METHOD.md` at that pin before each investigation. `method_version` on every record matches the pin.

## Layout

| Path | What goes here |
| --- | --- |
| `knowledge/` | Short redacted extracts and pointers to external systems. |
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

Follow `orchestration/CONCURRENCY.md` in the pinned method: one investigation folder, one file per log entry, one git branch per agent run.

## Routine merge

In this private repository, an agent may merge routine record updates after checks pass, if you have allowed that. Material method changes still happen in the public repository and wait for the maintainer. See `GOVERNANCE.md` in the method pin.

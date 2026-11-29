---
method_version: 0.1.1
title: Concurrency
---

# Concurrency

Several agents and several investigations can be in flight. They must not share a writable file.

## One folder per investigation

Investigation id:

```
YYYY-MM-DD-<slug>-<suffix>
```

- `YYYY-MM-DD` is the UTC date the folder is created.
- `<slug>` is a few words from the question, lowercase, hyphens, at most 40 characters, with no leading or trailing hyphen.
- `<suffix>` is four characters from `abcdefghjkmnpqrstuvwxyz23456789`.
- If that folder already exists, choose a new suffix. Do not reuse an id.

Example: `2026-04-12-bakery-channels-k7m2`.

Parallel investigations are different folders, so they do not collide.

## Append-only shared logs

Do not append to a shared log file. Two writers will clobber each other.

- One file per evidence item, request, challenge, blocker, transcript slice, and improvement-log entry.
- File names start with a number or a timestamp plus a slug. If the name exists, add your run suffix.
- Do not edit another agent's file. Correct it with a new file that points at the old id.
- Do not keep a hand-edited index as the source of truth. The directory listing is the index. A generated index, if you want one, is rebuilt from the files and is safe to delete.

Decision text is immutable after the human approves it. A later status change is a new file under that decision's `amendments/` directory.

## One branch per agent run

Each agent run uses its own git branch.

```
run/<investigation-id>/<role>-<suffix>
```

- Branch from the current default branch, or from the open investigation branch if the orchestrator has published one.
- Commit new files under that investigation, plus `state.md` only if you are the orchestrator.
- Do not push the default branch.
- Do not force-push.
- Open a pull request, or hand the branch to the orchestrator.
- In this public method repository, a maintainer merges. In a private records repository, follow `GOVERNANCE.md` for routine record updates.

## State file

`state.md` has a single writer: the `orchestrator` named in the file. Other roles that need a status change add `handoff-<suffix>.md` and stop. The orchestrator folds the handoff into `state.md` on its next pass.

If the orchestrator is stuck, the human approver may name a new orchestrator in a handoff file. The new orchestrator then edits `state.md`.

## Public method repository

Do not put live private investigations on branches of the public method repository. Run them in the private records repo. Public branches are for method, schema, eval, doc, and adapter changes, still one branch per change.

A throwaway portability exercise lives in a temporary directory outside this repository. Do not create branches or commits on the public method repository for that exercise. `git init` in the temp directory is optional and must not be pushed here.

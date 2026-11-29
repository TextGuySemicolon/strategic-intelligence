# Investigations

Create one folder per investigation. The id is `YYYY-MM-DD-<slug>-<suffix>`. Layout, state, and resume are defined by the pinned method:

- `orchestration/LAYOUT.md`
- `orchestration/PROTOCOL.md`
- `orchestration/STATES.md`
- `orchestration/RESUME.md`
- `orchestration/CONCURRENCY.md`

Do not store vendor session ids in `state.md`. Use gitignored `state.local.md` if you need one.

Allowed sources for a live or greenfield investigation are files you place under `knowledge/` (already redacted) and any other systems those notes point to. Declare the allowed sources in the first evidence request. Do not treat the public method repository's eval `corpus/` as your records unless you are replaying that case.

Validate the folder with `python3 scripts/validate_records.py` from the pinned method. A `decision.md` that is only a relative path is a pointer; the real record lives under `decisions/<id>/decision.md`.

Do not commit this public method repository's synthetic cases as if they were your decisions. Copy a case only when you are running the portability test or an eval, and keep that folder out of the public method repo.

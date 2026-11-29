# Investigations

Create one folder per investigation. The id is `YYYY-MM-DD-<slug>-<suffix>`. Layout, state, and resume are defined by the pinned method:

- `orchestration/LAYOUT.md`
- `orchestration/PROTOCOL.md`
- `orchestration/STATES.md`
- `orchestration/RESUME.md`
- `orchestration/CONCURRENCY.md`

Do not store vendor session ids in `state.md`. Use gitignored `state.local.md` if you need one.

Do not commit this public method repository's synthetic cases as if they were your decisions. Copy a case only when you are running the portability test or an eval, and keep that folder out of the public method repo.

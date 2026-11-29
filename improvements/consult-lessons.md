# Consult lessons

Short, practical notes on what makes consult mode work. Add a dated line when something surprises you. Move a lesson into `core/CONSULT.md` or `core/prompts/consult.md` by pull request once it has held up. Keep it generic: no client names, figures, or private history.

- 2026-11-29: A thin question with no draft answer reliably drew a `NEED_INFO` reply with three focused items. Answering them in the same conversation produced a specific recommendation in one more turn.
- 2026-11-29: Resuming the Codex session by id carried earlier context into a follow-up that only said "the extras I listed earlier". Replaying the transcript into a fresh session also kept that context when the id was invalid.
- 2026-11-29: Tag information replies with where each item came from, and say plainly what was not found. The consultant treated "not found" as uncertainty, as the prompt asks.

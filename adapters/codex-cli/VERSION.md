# Codex CLI pin

This adapter was written for **Codex CLI 0.172.0**.

| Item | Value |
| --- | --- |
| npm package | `@openai/codex@0.172.0` |
| Release tag | `rust-v0.172.0` |
| Release date | 2026-11-24 |

Confirm the binary before you rely on the flags in `run.sh`:

```bash
codex --version
```

The reported version should be `0.172.0`. A different version may not accept the same flags. Do not "fix" a flag failure by dropping the sandbox, the disabled shell, or the disabled web search.

## Sign-in

Use a ChatGPT plan. Run `codex login` and complete the browser flow, choosing sign-in with ChatGPT. Do this outside the repository. This adapter does not read or print authentication files. It does not run `codex login` for you.

API-key sign-in is out of scope for this adapter. `run.sh` unsets `OPENAI_API_KEY`, `CODEX_API_KEY`, and `ANTHROPIC_API_KEY` before launch so a leftover key in the environment cannot switch the process onto API billing.

## Docs used when the flags were chosen

- https://developers.openai.com/codex/noninteractive
- https://developers.openai.com/codex/cli/reference
- https://developers.openai.com/codex/config-reference

Vendor docs move. The pin above is the contract for this file.

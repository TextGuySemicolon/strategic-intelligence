# Codex CLI adapter

A thin, credential-free runner for the strategist (or another role) when you want Codex CLI 0.172.0 signed in with a ChatGPT plan. The method does not require this adapter. The portability test does not require it. See [VERSION.md](VERSION.md).

`run.sh` never reads or prints authentication files. Codex uses the login that already exists on the machine, outside this repository.

## Dependencies

- `bash`
- GNU `timeout` from coreutils (`timeout --version`)
- Codex CLI **0.172.0** on `PATH`, or `CODEX_BIN` pointing at that binary
- A completed ChatGPT-plan login (`codex login`)

## Install

Pin the version with npm:

```bash
npm install -g @openai/codex@0.172.0
codex --version
codex login
```

Choose sign-in with ChatGPT in the browser flow. Do not export an API key for this adapter. If `OPENAI_API_KEY`, `CODEX_API_KEY`, or `ANTHROPIC_API_KEY` is set in the environment, `run.sh` unsets it for the process it launches.

Other installers (the vendor's standalone script, Homebrew) are fine when they produce binary version `0.172.0`. The npm command above is the pinned path.

## What the runner does

From this directory, `run.sh` calls `codex exec` with:

- working directory `runs/sandbox-empty` (kept free of project config, secrets, and investigation files)
- `--sandbox read-only`
- `--disable shell_tool`
- web search disabled
- user config ignored and MCP servers forced empty
- approval policy `never`
- the prompt on stdin, the final message in the output file you name
- JSONL events, stderr, and a small `.meta` file next to that output

Optional environment:

| Variable | Meaning |
| --- | --- |
| `TIMEOUT_SECS` | Wall clock limit. Default `600`. |
| `CODEX_BIN` | Binary to run. Default: `tools/codex` beside this adapter if it is executable, otherwise `codex` on `PATH`. |

```bash
run.sh <prompt-file> <output-file>
run.sh --resume <SESSION_ID> <prompt-file> <output-file>
```

`SESSION_ID` is a local vendor handle. Keep it in gitignored `state.local.md`. The portable resume path is the investigation transcript (`orchestration/RESUME.md`). Do not pass `--last`.

Write the prompt and the output **outside** this public repository, or under a gitignored path. A connectivity check:

```bash
mkdir -p /tmp/si-out
printf '%s\n' 'Reply with the single word ready.' > /tmp/si-prompt.txt
./run.sh /tmp/si-prompt.txt /tmp/si-out/ready.txt
```

Build the prompt from `core/prompts/` plus the investigation files. The runner does not know the method. You still copy the final message into the investigation verbatim.

## Consult mode: `consult.sh`

`consult.sh` runs consult mode (`core/CONSULT.md`) on top of `run.sh`. Same sandbox, same flags, same credential handling.

```bash
consult.sh start    <topic> <message-file>   # new conversation
consult.sh continue <topic> <message-file>   # info reply, challenge, or follow-up
consult.sh status   <topic>
```

- The reply goes to stdout. A status line goes to stderr: `reply=answer|need_info|escalate` and `session=new|resumed|replayed`.
- `start` prepends the prompt from `core/prompts/consult.md`. `continue` sends your message as is.
- **Continuity.** `start` saves the Codex session id. `continue` resumes that session with `codex exec resume <SESSION_ID>` (through `run.sh --resume`). If resume fails, it replays the local transcript into a new session and saves the new id. It never uses `--last`, which could pick up an unrelated session.
- **Local state** lives outside the repository: `${SI_CONSULT_HOME:-${XDG_STATE_HOME:-$HOME/.local/state}/si-consult}/<topic>/` with `session-id.txt`, `transcript.md`, and `turns/`. The script refuses a state directory inside the repository. Delete a topic folder when you are done with it.
- **Redaction preflight.** A message that looks like it holds an email address or phone number is refused (exit 3). Set `SI_DENYLIST_FILE` to a local file of terms (one per line) to refuse those too. Names and amounts are still the sender's job.
- `TIMEOUT_SECS` and `CODEX_BIN` pass through to `run.sh`.

Example:

```bash
export SI_CONSULT_HOME=/tmp/si-consult
printf '%s\n' 'Question: should a small events studio raise prices or add a higher tier? Context: ...' > /tmp/q.md
./consult.sh start pricing /tmp/q.md          # may reply NEED_INFO
./consult.sh continue pricing /tmp/info.md    # same conversation
./consult.sh continue pricing /tmp/followup.md
```

## Sandbox directory

`runs/sandbox-empty/` is tracked so the script's working directory exists. Leave it empty of configuration. Do not point `CODEX_HOME` at this repository. Do not put auth files, `.env` files, or investigation records there.

Outputs (`*.jsonl`, `*.stderr`, `*.meta`, and the message file) are gitignored when written under `runs/`. Prefer `/tmp` for anything that might contain a private question.

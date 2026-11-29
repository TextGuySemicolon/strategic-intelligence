# API or MCP adapter

**Nothing in this directory is implemented.** There is no server, package, endpoint, or client.

The file protocol is the interface. A future Model Context Protocol server, or a plain API, would be a thin wrapper around the same Markdown files. It would not be a second store.

## Resources a future server could expose

Paths are the investigation layout in `orchestration/LAYOUT.md` and the method files in `core/`.

- `si://core/METHOD.md`
- `si://records/decisions/<id>/decision.md`
- `si://records/investigations/<id>/…`

## Tools a future server could expose

Each tool would validate JSON that matches the schemas in `schemas/` and write the same files the protocol already writes.

| Tool | Writes |
| --- | --- |
| `start_investigation` | a new investigation folder, `question.md`, `state.md` |
| `submit_evidence` | `evidence/<new-file>.md` |
| `submit_challenge` | `challenges/<new-file>.md` |
| `record_decision` | a decision record, only with the human's decision text |
| `propose_method_change` | a new file under `improvements/log/` |

`record_decision` would refuse to mark `decided` unless the caller supplied the approver's text. The tool would not become the approver.

## Auth

Authentication would stay outside the repository. A server would read host credentials from the environment or a host secret store. It would not read `auth.json` out of the tree, and it would not write session ids into committed `state.md`.

Until that server exists, use the files directly or one of the other adapters. None of the adapters is required to run the method or the portability test.

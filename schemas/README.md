# Schemas

JSON Schema draft 2020-12 describes the YAML front matter of the method's records. The Markdown body is for humans. The front matter is what `scripts/validate_examples.py` checks.

| Schema | Record |
| --- | --- |
| `decision-record.schema.json` | The human approver's decision. |
| `investigation-state.schema.json` | `state.md` for one investigation. |
| `evidence-item.schema.json` | One labelled evidence item. |
| `challenge.schema.json` | One challenger pass. |
| `improvement-proposal.schema.json` | A proposed change to the method or the records. |

`examples/` holds synthetic fixtures, including a fictional bakery. They show the file shape. They are not prescribed outcomes.

Records in a private repository use the same front matter. Validate a file by extracting the front matter and checking it against the matching schema, the same way the script checks `examples/*.md`.

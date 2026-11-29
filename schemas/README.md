# Schemas

JSON Schema draft 2020-12 describes the YAML front matter of the method's records. The Markdown body is for humans.

| Schema | Record |
| --- | --- |
| `decision-record.schema.json` | The human approver's decision. |
| `investigation-state.schema.json` | `state.md` for one investigation. |
| `evidence-item.schema.json` | One labelled evidence item. |
| `coverage-check.schema.json` | `coverage-check.md` front matter. |
| `challenge.schema.json` | One challenger pass. |
| `improvement-proposal.schema.json` | A proposed change to the method or the records. |

`examples/` holds synthetic fixtures, including a fictional bakery. They show the file shape. They are not prescribed outcomes. `examples/records-tree/` is a sanitized records layout for `validate_records.py`.

`question.md` and `recommendation.md` have no schema. The recommendation restates the question in `question.md` faithfully.

## Validate

Fixtures in this repository:

```bash
python3 scripts/validate_examples.py
```

A private records tree, an investigation folder, or the example records tree:

```bash
python3 scripts/validate_records.py /path/to/records-root
python3 scripts/validate_records.py /path/to/investigations/<id>
python3 scripts/validate_records.py schemas/examples/records-tree
```

A `decision.md` that is only a relative path (no YAML) is a pointer. The script skips it. Validate `decisions/<id>/decision.md` instead.

CI runs both scripts, including `validate_records.py` on `records-template/` and `schemas/examples/records-tree/`.

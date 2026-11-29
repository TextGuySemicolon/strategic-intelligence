#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Validate private-records front matter against the method schemas.

Usage:
  python3 scripts/validate_records.py <path> [<path> ...]

Each path is a file or a directory. Directories are walked. Files that are
not method records are skipped. Classified records must match their schema.

A `decision.md` that does not start with YAML front matter is treated as a
pointer to `decisions/<id>/decision.md` and is skipped. Validate the target
file instead.

Reuses the loaders and schema mapping in validate_examples.py.
"""

from __future__ import annotations

import sys
from pathlib import Path

from jsonschema.exceptions import ValidationError

from validate_examples import (
    ROOT,
    SCHEMAS,
    front_matter,
    load_instance,
    load_schema,
    schema_for_example,
)

SKIP_NAMES = {
    "README.md",
    "CASE.md",
    "question.md",
    "recommendation.md",
    "revision-001.md",
    "relay-note.md",
    "scorecard.md",
}
SKIP_DIR_NAMES = {
    "transcript",
    "requests",
    "blockers",
    "corpus",
    "knowledge",
    "strategies",
    "results",
}


def classify(path: Path) -> str | None:
    """Return a schema file name, or None if this path is not a method record."""
    if path.suffix not in {".md", ".json"}:
        return None
    if path.name in SKIP_NAMES:
        return None
    if any(part in SKIP_DIR_NAMES for part in path.parts):
        return None
    try:
        return schema_for_example(path).name
    except ValueError:
        pass
    name = path.name
    if name == "state.md":
        return "investigation-state.schema.json"
    if name == "coverage-check.md":
        return "coverage-check.schema.json"
    if name == "decision.md":
        return "decision-record.schema.json"
    if name == "TEMPLATE.md" and "decisions" in path.parts:
        return "decision-record.schema.json"
    if "improvements" in path.parts and "log" in path.parts:
        return "improvement-proposal.schema.json"
    parent = path.parent.name
    if parent == "evidence":
        return "evidence-item.schema.json"
    if parent == "challenges":
        return "challenge.schema.json"
    return None


def is_decision_pointer(path: Path) -> bool:
    if path.name != "decision.md":
        return False
    text = path.read_text(encoding="utf-8").lstrip()
    return not text.startswith("---")


def collect_paths(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    if not target.is_dir():
        raise ValueError(f"{target}: not a file or directory")
    return sorted(p for p in target.rglob("*") if p.is_file())


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print(
            "usage: python3 scripts/validate_records.py <path> [<path> ...]",
            file=sys.stderr,
        )
        return 2

    errors: list[str] = []
    checked = 0
    validators: dict[str, object] = {}

    for raw in args:
        target = Path(raw)
        if not target.is_absolute():
            # Prefer cwd, then the method repo root.
            candidate = Path.cwd() / target
            target = candidate if candidate.exists() else ROOT / raw
        if not target.exists():
            errors.append(f"{raw}: path does not exist")
            continue
        try:
            paths = collect_paths(target)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        for path in paths:
            schema_name = classify(path)
            if schema_name is None:
                continue
            if is_decision_pointer(path):
                continue
            if schema_name not in validators:
                schema_path = SCHEMAS / schema_name
                try:
                    validators[schema_name] = load_schema(schema_path)
                except (OSError, ValueError) as exc:
                    errors.append(f"{schema_path}: {exc}")
                    continue
            try:
                instance = load_instance(path)
                validators[schema_name].validate(instance)
            except (ValidationError, ValueError, OSError) as exc:
                errors.append(f"{path}: {exc}")
                continue
            checked += 1
            print(f"ok  {schema_name}  {path}")

    if errors:
        for error in errors:
            print(f"validate-records: {error}", file=sys.stderr)
        return 1
    print(f"validate-records: {checked} records ok")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001 — top-level reporter for a CLI check
        print(f"validate-records: {exc}", file=sys.stderr)
        sys.exit(1)

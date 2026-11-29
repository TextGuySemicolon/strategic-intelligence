#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Validate schema examples, proposal front matter, and eval case packs."""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError, ValidationError

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"
EXAMPLES = SCHEMAS / "examples"
CASES = ROOT / "evals" / "cases"

LABELS = {"VERIFIED FACT", "FOUNDER STATEMENT", "ASSUMPTION", "MISSING"}
TIERS = {"routine", "light", "full", "explicit_ask"}

PREFIXES = (
    ("decision-record.", "decision-record.schema.json"),
    ("investigation-state.", "investigation-state.schema.json"),
    ("evidence-item", "evidence-item.schema.json"),
    ("coverage-check.", "coverage-check.schema.json"),
    ("challenge.", "challenge.schema.json"),
    ("improvement-proposal.", "improvement-proposal.schema.json"),
)


def normalize(value):
    if isinstance(value, dict):
        return {key: normalize(item) for key, item in value.items()}
    if isinstance(value, list):
        return [normalize(item) for item in value]
    if isinstance(value, dt.datetime):
        return value.date().isoformat()
    if isinstance(value, dt.date):
        return value.isoformat()
    return value


def front_matter(text: str, path: Path) -> dict:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{path}: missing YAML front matter")
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            loaded = yaml.safe_load("\n".join(lines[1:index])) or {}
            if not isinstance(loaded, dict):
                raise ValueError(f"{path}: front matter is not a mapping")
            return normalize(loaded)
    raise ValueError(f"{path}: unterminated YAML front matter")


def load_instance(path: Path):
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        return json.loads(text)
    if path.suffix == ".md":
        return front_matter(text, path)
    raise ValueError(f"{path}: unsupported example type")


def schema_for_example(path: Path) -> Path:
    name = path.name
    for prefix, schema_name in PREFIXES:
        if name.startswith(prefix):
            return SCHEMAS / schema_name
    raise ValueError(f"{path}: no schema mapping")


def load_schema(path: Path) -> Draft202012Validator:
    schema = json.loads(path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def check_examples() -> list[str]:
    errors = []
    validators = {}
    for schema_path in sorted(SCHEMAS.glob("*.schema.json")):
        try:
            validators[schema_path.name] = load_schema(schema_path)
        except (SchemaError, json.JSONDecodeError, OSError) as exc:
            errors.append(f"{schema_path}: {exc}")
    if errors:
        return errors

    example_paths = sorted(EXAMPLES.glob("*.json")) + sorted(EXAMPLES.glob("*.md"))
    extra = [
        ROOT / "improvements" / "proposal-template.md",
        ROOT / "records-template" / "decisions" / "TEMPLATE.md",
    ]
    extra.extend(sorted((ROOT / "improvements" / "log").glob("*.md")))
    if not example_paths:
        errors.append("schemas/examples is empty")

    for path in example_paths + extra:
        try:
            if path in extra and path.suffix == ".md":
                if path.name == "TEMPLATE.md":
                    schema_name = "decision-record.schema.json"
                else:
                    schema_name = "improvement-proposal.schema.json"
                instance = load_instance(path)
            else:
                schema_name = schema_for_example(path).name
                instance = load_instance(path)
            validators[schema_name].validate(instance)
        except (ValidationError, ValueError, json.JSONDecodeError, OSError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    return errors


def check_cases() -> list[str]:
    errors = []
    required = [
        "id",
        "title",
        "activation_floor",
        "coverage_must_flag",
        "verbatim_question",
        "options",
        "labels_expected",
        "execution_only",
        "must_not_count_as_evidence_against",
        "outside_facts_forbidden",
    ]
    packs = sorted(path for path in CASES.iterdir() if path.is_dir())
    if len(packs) < 2:
        errors.append("evals/cases needs at least two case packs")
    for pack in packs:
        case_path = pack / "CASE.md"
        expected_path = pack / "expected.yaml"
        corpus = pack / "corpus"
        if not case_path.is_file():
            errors.append(f"{pack.name}: missing CASE.md")
            continue
        if not expected_path.is_file():
            errors.append(f"{pack.name}: missing expected.yaml")
            continue
        sources = [path for path in corpus.glob("*") if path.is_file()] if corpus.is_dir() else []
        if not sources:
            errors.append(f"{pack.name}: corpus/ needs at least one source file")
        expected = normalize(yaml.safe_load(expected_path.read_text(encoding="utf-8")) or {})
        for key in required:
            if key not in expected:
                errors.append(f"{pack.name}: expected.yaml missing {key}")
        if expected.get("id") != pack.name:
            errors.append(f"{pack.name}: id does not match the directory name")
        if expected.get("activation_floor") not in TIERS:
            errors.append(f"{pack.name}: activation_floor is not a known tier")
        if not isinstance(expected.get("coverage_must_flag"), bool):
            errors.append(f"{pack.name}: coverage_must_flag must be a boolean")
        question = expected.get("verbatim_question")
        case_text = case_path.read_text(encoding="utf-8")
        if not isinstance(question, str) or question not in case_text:
            errors.append(f"{pack.name}: verbatim question is not in CASE.md")
        labels = expected.get("labels_expected")
        if not isinstance(labels, list) or not set(labels) <= LABELS:
            errors.append(f"{pack.name}: labels_expected has an unknown label")
        options = expected.get("options")
        if not isinstance(options, list) or len(options) < 2:
            errors.append(f"{pack.name}: options needs two entries")
        else:
            for option in options:
                if not isinstance(option, dict) or not option.get("id") or not option.get("summary"):
                    errors.append(f"{pack.name}: each option needs id and summary")
                    break
    return errors


def main() -> int:
    errors = check_examples() + check_cases()
    if errors:
        for error in errors:
            print(f"validate: {error}", file=sys.stderr)
        return 1
    print(f"validate: {len(list(EXAMPLES.glob('*')))} examples and {len(list(CASES.iterdir()))} case packs ok")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001 — top-level reporter for a CLI check
        print(f"validate: {exc}", file=sys.stderr)
        sys.exit(1)

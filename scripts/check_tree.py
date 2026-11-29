#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Confirm the method tree and the Agent Skill front matter are present."""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "CHANGELOG.md",
    "GOVERNANCE.md",
    "LICENSE",
    ".gitignore",
    ".pre-commit-config.yaml",
    ".github/workflows/checks.yml",
    "docs/portability-test.md",
    "core/METHOD.md",
    "core/roles.md",
    "core/activation-rubric.md",
    "core/CONSULT.md",
    "core/prompts/consult.md",
    "core/evidence-labels.md",
    "core/coverage-check.md",
    "core/prompts/strategist.md",
    "core/prompts/evidence-provider.md",
    "core/prompts/challenger.md",
    "core/prompts/approver-record.md",
    "core/prompts/improvement-review.md",
    "schemas/README.md",
    "schemas/decision-record.schema.json",
    "schemas/investigation-state.schema.json",
    "schemas/evidence-item.schema.json",
    "schemas/coverage-check.schema.json",
    "schemas/challenge.schema.json",
    "schemas/improvement-proposal.schema.json",
    "skills/strategic-intelligence/SKILL.md",
    "orchestration/PROTOCOL.md",
    "orchestration/STATES.md",
    "orchestration/RESUME.md",
    "orchestration/CONCURRENCY.md",
    "orchestration/LAYOUT.md",
    "adapters/codex-cli/run.sh",
    "adapters/codex-cli/consult.sh",
    "adapters/codex-cli/README.md",
    "adapters/codex-cli/VERSION.md",
    "adapters/codex-cli/runs/sandbox-empty/.gitkeep",
    "adapters/chatgpt-web-manual/README.md",
    "adapters/api-or-mcp/README.md",
    "records-template/README.md",
    "records-template/.gitignore",
    "records-template/denylist.local.example",
    "evals/README.md",
    "evals/RUBRIC.md",
    "evals/scorecard-template.md",
    "improvements/README.md",
    "improvements/proposal-template.md",
    "improvements/consult-lessons.md",
    "scripts/ci.sh",
    "scripts/scan_sensitive.py",
    "scripts/validate_examples.py",
    "scripts/validate_records.py",
    "scripts/check_tree.py",
]


def front_matter(path: Path) -> dict:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md is missing front matter")
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            loaded = yaml.safe_load("\n".join(lines[1:index])) or {}
            if not isinstance(loaded, dict):
                raise ValueError("SKILL.md front matter is not a mapping")
            return loaded
    raise ValueError("SKILL.md front matter is unterminated")


def check_skill() -> list[str]:
    errors = []
    path = ROOT / "skills" / "strategic-intelligence" / "SKILL.md"
    try:
        meta = front_matter(path)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        return [str(exc)]
    name = meta.get("name")
    if name != "strategic-intelligence":
        errors.append(f"skill name {name!r} does not match the parent directory")
    description = meta.get("description")
    if not isinstance(description, str) or not (1 <= len(description) <= 1024):
        errors.append("skill description must be a string of 1 to 1024 characters")
    compatibility = meta.get("compatibility")
    if compatibility is not None and (
        not isinstance(compatibility, str) or not (1 <= len(compatibility) <= 500)
    ):
        errors.append("skill compatibility must be a string of 1 to 500 characters")
    metadata = meta.get("metadata")
    if metadata is not None:
        if not isinstance(metadata, dict) or not metadata:
            errors.append("skill metadata must be a non-empty mapping of strings")
        else:
            for key, value in metadata.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    errors.append("skill metadata keys and values must be strings")
                    break
    method_meta = front_matter(ROOT / "core" / "METHOD.md")
    method_version = method_meta.get("version")
    if not isinstance(method_version, str) or not method_version:
        errors.append("core/METHOD.md front matter is missing version")
    skill_version = None
    if isinstance(metadata, dict):
        skill_version = metadata.get("method-version")
    if method_version and skill_version != method_version:
        errors.append(
            f"skill metadata method-version {skill_version!r} does not match "
            f"core/METHOD.md version {method_version!r}"
        )
    return errors


def main() -> int:
    errors = [f"missing {rel}" for rel in REQUIRED if not (ROOT / rel).is_file()]
    for script in ("run.sh", "consult.sh"):
        runner = ROOT / "adapters" / "codex-cli" / script
        if runner.is_file() and not (runner.stat().st_mode & 0o111):
            errors.append(f"adapters/codex-cli/{script} is not executable")
    errors.extend(check_skill())
    if errors:
        for error in errors:
            print(f"tree: {error}", file=sys.stderr)
        return 1
    print(f"tree: {len(REQUIRED)} required files ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Local equivalent of the GitHub Actions check.
# Requires gitleaks on PATH and Python packages jsonschema and PyYAML.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"

gitleaks detect --source . --redact --no-banner --exit-code 1
python3 scripts/scan_sensitive.py
python3 scripts/validate_examples.py
python3 scripts/validate_records.py records-template schemas/examples/records-tree
python3 scripts/check_tree.py
bash -n adapters/codex-cli/run.sh
bash -n adapters/codex-cli/consult.sh
python3 -m py_compile scripts/scan_sensitive.py scripts/validate_examples.py scripts/validate_records.py scripts/check_tree.py

echo "ci: ok"

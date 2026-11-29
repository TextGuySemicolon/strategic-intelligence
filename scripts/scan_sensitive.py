#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Scan files and git history for secrets, contact details, and an optional denylist.

The denylist is not part of this repository. Provide it at runtime:

  SI_DENYLIST_FILE   path to a newline-separated list outside the repo
  SI_DENYLIST        newline-separated terms, for a CI secret

If either of these gitignored files exists at the checkout root, it is read too:

  .si-denylist.local
  denylist.local.txt

Matches against the denylist print the file and line number only.
The term and the line text are not printed.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 1_000_000

BUILTIN = (
    ("private-key", re.compile(r"-----BEGIN (?:[A-Z0-9]+ )?PRIVATE KEY-----")),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    (
        "assigned-secret",
        re.compile(
            r"(?i)\b(?:api[_-]?key|secret|access[_-]?token|password|session[_-]?id)"
            r"\s*[:=]\s*['\"][^'\"]{8,}['\"]"
        ),
    ),
    (
        "email",
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    ),
    ("phone-e164", re.compile(r"(?<!\w)\+\d{8,15}\b")),
    ("phone-dashed", re.compile(r"\b\d{3}[-.]\d{3}[-.]\d{4}\b")),
)


def git_output(args: list[str]) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT, stderr=subprocess.DEVNULL)


def is_tracked(path: Path) -> bool:
    try:
        relative = path.resolve().relative_to(ROOT.resolve())
    except ValueError:
        return False
    try:
        listed = git_output(["ls-files", "--error-unmatch", "--", relative.as_posix()])
    except subprocess.CalledProcessError:
        return False
    return bool(listed.strip())


def load_terms(path: Path, label: str, errors: list[str]) -> list[str]:
    if is_tracked(path):
        errors.append(f"{label} is tracked by git; refusing to read a committed denylist")
        return []
    terms = []
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        terms.append(stripped)
    return terms


def collect_terms() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    terms: list[str] = []
    file_env = os.environ.get("SI_DENYLIST_FILE", "").strip()
    if file_env:
        path = Path(file_env)
        if not path.is_file():
            errors.append("SI_DENYLIST_FILE is set but the file is missing")
        else:
            terms.extend(load_terms(path, "SI_DENYLIST_FILE", errors))
    raw = os.environ.get("SI_DENYLIST", "")
    if raw.strip():
        for line in raw.splitlines():
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                terms.append(stripped)
    for name in (".si-denylist.local", "denylist.local.txt"):
        path = ROOT / name
        if path.is_file():
            terms.extend(load_terms(path, name, errors))
    # Preserve order, drop duplicates without printing the terms.
    seen = set()
    unique = []
    for term in terms:
        key = term.casefold()
        if key in seen:
            continue
        seen.add(key)
        unique.append(term)
    return unique, errors


def iter_files() -> list[Path]:
    blobs = git_output(["ls-files", "-z"]) + git_output(
        ["ls-files", "-o", "--exclude-standard", "-z"]
    )
    files = []
    for raw in blobs.split(b"\0"):
        if not raw:
            continue
        path = ROOT / raw.decode("utf-8", "surrogateescape")
        if path.is_file():
            files.append(path)
    return files


def scan_text(label: str, text: str, terms: list[str], findings: list[str]) -> None:
    lines = text.splitlines()
    for number, line in enumerate(lines, start=1):
        for name, pattern in BUILTIN:
            if pattern.search(line):
                findings.append(f"{label}:{number}: built-in pattern {name}")
        folded = line.casefold()
        if any(term.casefold() in folded for term in terms):
            findings.append(f"{label}:{number}: denylist match")


def scan_files(terms: list[str], findings: list[str]) -> None:
    for path in iter_files():
        rel = str(path.relative_to(ROOT))
        folded = rel.casefold()
        if any(term.casefold() in folded for term in terms):
            findings.append(f"{rel}: denylist match in path")
        if path.stat().st_size > MAX_BYTES:
            findings.append(f"{path.relative_to(ROOT)}: file exceeds size cap")
            continue
        data = path.read_bytes()
        if b"\0" in data:
            continue
        scan_text(str(path.relative_to(ROOT)), data.decode("utf-8", "replace"), terms, findings)


def scan_history(terms: list[str], findings: list[str]) -> None:
    log = git_output(["log", "--all", "--format=%H%x1f%s%n%b%x1e"])
    for chunk in log.split(b"\x1e"):
        if not chunk.strip():
            continue
        header, _, body = chunk.partition(b"\x1f")
        sha = header.decode("utf-8", "replace").strip()[:12]
        scan_text(f"commit {sha}", body.decode("utf-8", "replace"), terms, findings)
    refs = git_output(["branch", "-a", "--format=%(refname:short)"]).decode("utf-8", "replace")
    scan_text("branch-names", refs, terms, findings)


def main() -> int:
    terms, errors = collect_terms()
    findings: list[str] = []
    scan_files(terms, findings)
    scan_history(terms, findings)
    if errors or findings:
        for line in errors + findings:
            print(f"sensitive-scan: {line}", file=sys.stderr)
        return 1
    mode = f"denylist loaded ({len(terms)} terms)" if terms else "built-in patterns only"
    print(f"sensitive-scan: clean ({mode})")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as exc:
        print(f"sensitive-scan: git failed ({exc.returncode})", file=sys.stderr)
        sys.exit(2)

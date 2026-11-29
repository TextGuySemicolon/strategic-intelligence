#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Strategic Intelligence — consult mode on the Codex CLI adapter.
# Protocol: core/CONSULT.md. Prompt: core/prompts/consult.md. Runner: run.sh.
#
# Usage:
#   consult.sh start    <name> <message-file>   new conversation on a topic
#   consult.sh continue <name> <message-file>   follow-up, info reply, or challenge
#   consult.sh status   <name>                  print turn count and session mode
#
# <name> is a short topic slug: lowercase letters, digits, and dashes.
# The consultant's reply goes to stdout. A status line goes to stderr:
#   consult: name=<name> turn=<NNN> reply=<answer|need_info|escalate> session=<new|resumed|replayed>
#
# Continuity: `continue` resumes the same Codex session by id (`run.sh --resume`).
# If that fails, it replays the local transcript into a new session.
#
# Local state lives OUTSIDE this repository:
#   ${SI_CONSULT_HOME:-${XDG_STATE_HOME:-$HOME/.local/state}/si-consult}/<name>/
#     session-id.txt   vendor session id (local only)
#     transcript.md    every message sent and every reply, in order
#     turns/NNN-*      prompt, reply, and runner logs per turn
#
# Redaction preflight: the message is refused if it looks like it holds an
# email address or phone number, or a term from SI_DENYLIST_FILE (one term per
# line). Names and amounts are the sender's job; see core/CONSULT.md.
# This script never reads or prints authentication files.
#
# Optional env: SI_CONSULT_HOME, SI_DENYLIST_FILE, TIMEOUT_SECS, CODEX_BIN.

set -euo pipefail

ADAPTER=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$ADAPTER/../.." && pwd)
RUNNER="$ADAPTER/run.sh"
TEMPLATE="$REPO/core/prompts/consult.md"
BASE=${SI_CONSULT_HOME:-${XDG_STATE_HOME:-$HOME/.local/state}/si-consult}

die() { echo "consult: $*" >&2; exit "${2:-2}"; }

usage() {
  sed -n '6,9p' "$0" | sed 's/^# \{0,1\}//' >&2
  exit 2
}

[[ $# -ge 2 ]] || usage
CMD=$1
NAME=$2
[[ "$NAME" =~ ^[a-z0-9][a-z0-9-]{0,63}$ ]] || die "name must be a lowercase slug"

mkdir -p "$BASE"
BASE=$(cd "$BASE" && pwd)
case "$BASE/" in
  "$REPO/"*) die "SI_CONSULT_HOME must be outside the repository" ;;
esac
DIR="$BASE/$NAME"

prompt_body() {
  sed -n '/<!-- consult-prompt:start -->/,/<!-- consult-prompt:end -->/p' "$TEMPLATE" \
    | sed '1d;$d'
}

preflight() {
  local file=$1
  [[ -s "$file" ]] || die "message file is missing or empty: $file"
  if grep -Eq '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' "$file"; then
    die "message looks like it contains an email address; redact it first" 3
  fi
  if grep -Eq '\+[0-9]{8,15}|[0-9]{10,}|(^|[^0-9])[0-9]{3}[-. ][0-9]{3,4}[-. ][0-9]{4}([^0-9]|$)|(^|[^0-9])0[0-9]{1,2}[- ][0-9]{3,4}[- ]?[0-9]{4}([^0-9]|$)' "$file"; then
    die "message looks like it contains a phone number; redact it first" 3
  fi
  if [[ -n "${SI_DENYLIST_FILE:-}" ]]; then
    [[ -f "$SI_DENYLIST_FILE" ]] || die "SI_DENYLIST_FILE is set but missing"
    local terms
    terms=$(mktemp)
    grep -v -e '^[[:space:]]*$' -e '^[[:space:]]*#' "$SI_DENYLIST_FILE" > "$terms" || true
    if [[ -s "$terms" ]] && grep -Fiq -f "$terms" "$file"; then
      rm -f "$terms"
      die "message contains a denylisted term; redact it first" 3
    fi
    rm -f "$terms"
  fi
}

next_turn() {
  local n
  n=$(find "$DIR/turns" -maxdepth 1 -name '*-reply.md' 2>/dev/null | wc -l)
  printf '%03d' $((n + 1))
}

session_from_jsonl() {
  sed -n 's/.*"type":"thread.started","thread_id":"\([^"]*\)".*/\1/p' "$1" | head -n 1
}

reply_kind() {
  local first
  first=$(grep -m 1 -v '^[[:space:]]*$' "$1" | tr -d '[:space:]*' || true)
  case "$first" in
    NEED_INFO*) echo need_info ;;
    ESCALATE*) echo escalate ;;
    *) echo answer ;;
  esac
}

run_turn() {
  # $1 prompt file, $2 output file, $3 optional session id
  if [[ -n "${3:-}" ]]; then
    "$RUNNER" --resume "$3" "$1" "$2" 2>/dev/null
  else
    "$RUNNER" "$1" "$2" 2>/dev/null
  fi
}

append_transcript() {
  # $1 turn, $2 message file, $3 reply file
  {
    printf '\n## Turn %s: harness\n\n' "$1"
    cat "$2"
    printf '\n\n## Turn %s: consultant\n\n' "$1"
    cat "$3"
    printf '\n'
  } >> "$DIR/transcript.md"
}

finish() {
  # $1 turn, $2 message file, $3 reply file, $4 session mode
  append_transcript "$1" "$2" "$3"
  cat "$3"
  echo "consult: name=$NAME turn=$1 reply=$(reply_kind "$3") session=$4" >&2
}

case "$CMD" in
  start)
    [[ $# -eq 3 ]] || usage
    MSG=$3
    preflight "$MSG"
    [[ ! -e "$DIR" ]] || die "topic '$NAME' exists; use continue, or pick a new name"
    mkdir -p "$DIR/turns"
    chmod 700 "$DIR"
    TURN=001
    PROMPT="$DIR/turns/$TURN-prompt.md"
    REPLY="$DIR/turns/$TURN-reply.md"
    { prompt_body; printf '\n---\n\n'; cat "$MSG"; } > "$PROMPT"
    printf '# Consult: %s\n\n## Instructions sent\n\n' "$NAME" > "$DIR/transcript.md"
    prompt_body >> "$DIR/transcript.md"
    run_turn "$PROMPT" "$REPLY" || die "runner failed; see $REPLY.stderr" 1
    [[ -s "$REPLY" ]] || die "empty reply; see $REPLY.stderr" 1
    session_from_jsonl "$REPLY.jsonl" > "$DIR/session-id.txt"
    finish "$TURN" "$MSG" "$REPLY" new
    ;;

  continue)
    [[ $# -eq 3 ]] || usage
    MSG=$3
    preflight "$MSG"
    [[ -d "$DIR/turns" ]] || die "no topic '$NAME'; use start"
    TURN=$(next_turn)
    PROMPT="$DIR/turns/$TURN-prompt.md"
    REPLY="$DIR/turns/$TURN-reply.md"
    SID=$(cat "$DIR/session-id.txt" 2>/dev/null || true)
    MODE=resumed
    cp "$MSG" "$PROMPT"
    if [[ -z "$SID" ]] || ! run_turn "$PROMPT" "$REPLY" "$SID" || [[ ! -s "$REPLY" ]]; then
      MODE=replayed
      {
        prompt_body
        printf '\n---\n\nThe live session was unavailable. The earlier conversation is replayed below. Continue it.\n\n'
        sed '1,/^## Turn 001: harness$/{/^## Turn 001: harness$/!d}' "$DIR/transcript.md"
        printf '\n## Turn %s: harness\n\n' "$TURN"
        cat "$MSG"
      } > "$PROMPT"
      rm -f "$REPLY"
      run_turn "$PROMPT" "$REPLY" || die "runner failed; see $REPLY.stderr" 1
      [[ -s "$REPLY" ]] || die "empty reply; see $REPLY.stderr" 1
      session_from_jsonl "$REPLY.jsonl" > "$DIR/session-id.txt"
    fi
    finish "$TURN" "$MSG" "$REPLY" "$MODE"
    ;;

  status)
    [[ -d "$DIR/turns" ]] || die "no topic '$NAME'"
    turns=$(find "$DIR/turns" -maxdepth 1 -name '*-reply.md' | wc -l)
    has_sid=no
    [[ -s "$DIR/session-id.txt" ]] && has_sid=yes
    echo "consult: name=$NAME turns=$turns session_id_saved=$has_sid dir=$DIR"
    ;;

  *) usage ;;
esac

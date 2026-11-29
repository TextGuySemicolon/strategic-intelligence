#!/usr/bin/env bash
# Strategic Intelligence — Codex CLI adapter (non-interactive, credential-free).
# Pinned to Codex CLI 0.172.0. See VERSION.md and README.md in this directory.
#
# Usage:
#   run.sh <prompt-file> <output-file>
#   run.sh --resume <SESSION_ID> <prompt-file> <output-file>
# Resume is `codex exec resume <SESSION_ID>` (0.172.0).
# Do not use --last.
# SESSION_ID is a local vendor handle. Keep it in gitignored state.local.md.
# The portable resume path is the investigation transcript.
# Optional env:
#   TIMEOUT_SECS  max runtime, default 600
#   CODEX_BIN     path to codex, default: tools/codex beside this script, then PATH
#
# Behaviour:
#   - Working directory is runs/sandbox-empty (leave it free of project config)
#   - Read-only sandbox
#   - approval_policy=never (see note below)
#   - shell tool disabled
#   - web search disabled
#   - user config / MCP servers not loaded
#   - Prompt is read from the prompt file (stdin "-")
#   - Final message written to <output-file>
#   - JSONL events written to <output-file>.jsonl
#   - stderr to <output-file>.stderr
#   - Exit code and timing written to <output-file>.meta
#   - This script never reads or prints authentication files.
#   - API-key environment variables are unset on purpose so a leftover key
#     cannot switch the run onto API billing.
#
# Flag notes recorded for Codex CLI 0.172.0:
#   `codex exec` does NOT accept --ask-for-approval / -a (those exist only on
#   the interactive `codex` command). Approval is set with
#   `-c approval_policy="never"`, the documented config key, whose `never`
#   value matches the interactive help: "Never ask for user approval".
#   `--sandbox read-only` is on `codex exec --help`.
#   `--disable shell_tool` maps to features.shell_tool=false; `shell_tool` is
#   a stable feature, default true (`codex features list`).
#   web_search is a top-level config enum, not a current feature flag:
#   disabled | cached | indexed | live (config reference). Default is cached.
#   `--ignore-user-config` skips $CODEX_HOME/config.toml (auth still uses
#   CODEX_HOME) so user-configured MCP servers are not loaded. An empty
#   mcp_servers table is also forced. The working dir is empty and untrusted,
#   so project MCP should not load. `--skip-git-repo-check` is required
#   because the sandbox dir is not a git repository.
#
# Docs consulted for 0.172.0:
#   https://developers.openai.com/codex/noninteractive
#   https://developers.openai.com/codex/cli/reference
#   https://developers.openai.com/codex/config-reference

set -u

RESUME_ID=""
if [[ "${1:-}" == "--resume" ]]; then
  if [[ $# -lt 4 ]]; then
    echo "Usage: $0 --resume <SESSION_ID> <prompt-file> <output-file>" >&2
    exit 2
  fi
  RESUME_ID=$2
  PROMPT_FILE=$3
  OUTPUT_FILE=$4
elif [[ $# -lt 2 ]]; then
  echo "Usage: $0 <prompt-file> <output-file>" >&2
  echo "   or: $0 --resume <SESSION_ID> <prompt-file> <output-file>" >&2
  exit 2
else
  PROMPT_FILE=$1
  OUTPUT_FILE=$2
fi
TIMEOUT_SECS=${TIMEOUT_SECS:-600}

ROOT=$(cd "$(dirname "$0")" && pwd)
WORKDIR="$ROOT/runs/sandbox-empty"

if [[ -z "${CODEX_BIN:-}" ]]; then
  if [[ -x "$ROOT/tools/codex" ]]; then
    CODEX_BIN="$ROOT/tools/codex"
  else
    CODEX_BIN=$(command -v codex || true)
  fi
fi

if [[ -z "$CODEX_BIN" ]]; then
  echo "codex binary not found" >&2
  exit 127
fi

if [[ ! -f "$PROMPT_FILE" ]]; then
  echo "prompt file not found: $PROMPT_FILE" >&2
  exit 2
fi
if [[ ! -d "$WORKDIR" ]]; then
  echo "sandbox working dir missing: $WORKDIR" >&2
  exit 2
fi

# Never fall through to API billing if these happen to be set.
unset OPENAI_API_KEY CODEX_API_KEY ANTHROPIC_API_KEY

mkdir -p "$(dirname "$OUTPUT_FILE")"

JSONL_FILE="${OUTPUT_FILE}.jsonl"
STDERR_FILE="${OUTPUT_FILE}.stderr"
META_FILE="${OUTPUT_FILE}.meta"

# Do not read or print credential files. Auth is used only by Codex itself.
START_ISO=$(date '+%Y-%m-%d %H:%M:%S %Z')
START_EPOCH=$(date +%s)

set +e
if [[ -n "$RESUME_ID" ]]; then
  # Parent flags that resume inherits must come before the subcommand.
  # Resume-subcommand flags (--disable, -c, --json, -o, etc.) come after.
  timeout --signal=TERM --kill-after=15 "${TIMEOUT_SECS}" \
    "$CODEX_BIN" exec \
      --sandbox read-only \
      -C "$WORKDIR" \
      resume "$RESUME_ID" \
      --skip-git-repo-check \
      --disable shell_tool \
      --ignore-user-config \
      --json \
      --output-last-message "$OUTPUT_FILE" \
      -c 'approval_policy="never"' \
      -c 'web_search="disabled"' \
      -c 'mcp_servers={}' \
      - \
      < "$PROMPT_FILE" \
      > "$JSONL_FILE" \
      2> "$STDERR_FILE"
else
  timeout --signal=TERM --kill-after=15 "${TIMEOUT_SECS}" \
    "$CODEX_BIN" exec \
      --skip-git-repo-check \
      --sandbox read-only \
      --disable shell_tool \
      --ignore-user-config \
      --color never \
      --json \
      --output-last-message "$OUTPUT_FILE" \
      -C "$WORKDIR" \
      -c 'approval_policy="never"' \
      -c 'web_search="disabled"' \
      -c 'mcp_servers={}' \
      - \
      < "$PROMPT_FILE" \
      > "$JSONL_FILE" \
      2> "$STDERR_FILE"
fi
EXIT_CODE=$?
set -e

END_ISO=$(date '+%Y-%m-%d %H:%M:%S %Z')
END_EPOCH=$(date +%s)
ELAPSED=$((END_EPOCH - START_EPOCH))

cat > "$META_FILE" << EOF
prompt_file=$PROMPT_FILE
output_file=$OUTPUT_FILE
resume_id=${RESUME_ID:-}
jsonl_file=$JSONL_FILE
stderr_file=$STDERR_FILE
workdir=$WORKDIR
codex_bin=$CODEX_BIN
started=$START_ISO
ended=$END_ISO
elapsed_seconds=$ELAPSED
timeout_secs=$TIMEOUT_SECS
exit_code=$EXIT_CODE
EOF

echo "exit_code=$EXIT_CODE elapsed_seconds=$ELAPSED" >&2
exit "$EXIT_CODE"

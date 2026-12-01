#!/usr/bin/env bash
# Generate a custom NotebookLM report from selected sources, using notebooklm-py.
# Usage: generate_report.sh <notebook_id> <prompt_file> <source_id> [<source_id> ...]
set -euo pipefail

if [ "$#" -lt 3 ]; then
  echo "Usage: $0 <notebook_id> <prompt_file> <source_id> [<source_id> ...]" >&2
  exit 1
fi

notebook="$1"
prompt="$2"
shift 2

sources=()
for id in "$@"; do
  sources+=(-s "$id")
done

notebooklm generate report --prompt-file "$prompt" --format custom \
  --notebook "$notebook" "${sources[@]}" --json

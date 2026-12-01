#!/usr/bin/env bash
# Generate the seven NotebookLM outputs (uses notebooklm-py).
# Usage: generate_all.sh <notebook_id> <prompts_dir> <source_id> [<source_id> ...]
# Rate-limited outputs are retried every few minutes (ROUNDS and WAIT can be overridden).
set -uo pipefail
if [ "$#" -lt 3 ]; then echo "Usage: $0 <notebook_id> <prompts_dir> <source_id> [<source_id> ...]" >&2; exit 1; fi
nb="$1"; dir="$2"; shift 2
sources=(); for id in "$@"; do sources+=(-s "$id"); done
ROUNDS="${ROUNDS:-12}"; WAIT="${WAIT:-180}"
done_list=" "

run() {  # run <name> <command...>
  local name="$1"; shift
  case "$done_list" in *" $name "*) return ;; esac
  local out
  out="$("$@" 2>&1)"
  if printf '%s' "$out" | grep -Eq '"(task_id|note_id)": *"[^"]+"'; then
    echo "started: $name"; done_list="$done_list$name "
  else
    local why
    why="$(printf '%s' "$out" | grep -oE '"(code|message)": *"[^"]*"' | cut -d'"' -f4 | tr '\n' ' ' | sed 's/ $//')"
    [ -n "$why" ] || why="$(printf '%s\n' "$out" | grep -v '^[[:space:]]*$' | tail -n 1)"
    echo "not started yet: $name (${why:-no message returned})"
  fi
}

for round in $(seq 1 "$ROUNDS"); do
  run report      notebooklm generate report --prompt-file "$dir/01_report.txt" --format custom --notebook "$nb" "${sources[@]}" --json
  run slide-deck  notebooklm generate slide-deck --prompt-file "$dir/02_slide_deck.txt" --format detailed --length default --notebook "$nb" "${sources[@]}" --json
  run audio       notebooklm generate audio --prompt-file "$dir/03_audio.txt" --format deep-dive --length long --notebook "$nb" "${sources[@]}" --json
  run video       notebooklm generate video --prompt-file "$dir/04_video.txt" --format explainer --style classic --notebook "$nb" "${sources[@]}" --json
  run infographic notebooklm generate infographic --prompt-file "$dir/05_infographic.txt" --orientation landscape --detail detailed --style professional --notebook "$nb" "${sources[@]}" --json
  run mind-map    notebooklm generate mind-map --instructions "$(cat "$dir/06_mind_map.txt")" --kind note-backed --notebook "$nb" "${sources[@]}" --json
  run data-table  notebooklm generate data-table --prompt-file "$dir/07_data_table.txt" --notebook "$nb" "${sources[@]}" --json
  [ "$(echo $done_list | wc -w | tr -d ' ')" -eq 7 ] && { echo "All seven outputs started."; exit 0; }
  [ "$round" -lt "$ROUNDS" ] && sleep "$WAIT"
done
echo "Some outputs did not start. Run the script again later." >&2
exit 1

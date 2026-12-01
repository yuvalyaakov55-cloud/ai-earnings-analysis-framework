#!/usr/bin/env bash
# One-time setup: installs the third-party NotebookLM command-line tool in a local environment.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "Python 3.10+ is required." >&2; exit 1; }
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' || { echo "Python 3.10+ is required." >&2; exit 1; }
python3 -m venv .venv
./.venv/bin/pip install --quiet --upgrade pip
./.venv/bin/pip install --quiet "notebooklm-py[browser]==0.7.3"     # tested version; third-party project by Teng Lin, not part of this repository
./.venv/bin/playwright install chromium
./.venv/bin/python workflow/scripts/make_prompts.py >/dev/null
cat <<'TXT'

Setup finished. Next:
  source .venv/bin/activate
  notebooklm login                      # sign in with your own Google account
  notebooklm auth check --test          # must report success
  claude                                # start Claude Code in this folder
  /earnings-analysis TICKER             # type this inside Claude Code, not in the shell
TXT
if ! command -v claude >/dev/null; then
  cat <<'TXT'

WARNING: the "claude" command was not found. Install Claude Code for the terminal before step "claude":
  https://docs.claude.com/en/docs/claude-code/setup
The editor extension alone does not provide this command.
TXT
fi

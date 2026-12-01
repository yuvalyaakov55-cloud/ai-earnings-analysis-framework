---
name: earnings-analysis
description: Run the full earnings analysis protocol for a US-listed company from its ticker - sources, NotebookLM notebook, seven NotebookLM outputs, audit, and the interactive HTML scorecard. Use when asked to analyze a company's quarterly earnings, or invoked as /earnings-analysis TICKER.
---

# Earnings analysis protocol

Input: a ticker (the skill argument). Run every step in order. Work inside `work/<TICKER>/` (git-ignored). Run commands from the repository root with the virtual environment active (`source .venv/bin/activate`).

## Rules

- Never invent or estimate a figure. If a figure is not in the sources, it is `null` / "N/A".
- Filings and company releases outrank every other source. Cite the source of every material number in the memo.
- Present conflicting third-party figures as a range.
- Do not quote anything that is not in the transcript.
- Leave out sensitive personal matters about individuals; say only that the topic is outside the scope of the analysis.
- Respect the terms of use of every data source. Do not redistribute licensed data.
- Output is research, not investment advice.

## 0. Preflight

1. `notebooklm auth check --test --json` must report `"status": "ok"` and `"token_fetch": true`. If not, ask the user to run `notebooklm login` (their own Google account). Do not attempt to sign in for them.
2. Ask only if unclear: output language, and whether to download the NotebookLM files or leave them in the notebook.

## 1. Identify the quarter

Search for the company's latest earnings report. Confirm the fiscal quarter label, period-end date and report date from the company's own release. Fiscal calendars differ from calendar quarters.

## 2. Collect sources

Follow `sources/sources-list.md` (groups 1-9). Minimum:

- Current quarter: press release, 10-Q (or 6-K / 10-K), CFO commentary or presentation if published, earnings call transcript.
- History: releases for the previous 8 quarters (9 quarters in total).
- Two closest listed peers: their latest release, the prior-quarter release (for the change in growth rate and prior balance sheet), and the 10-Q if the release has no cash-flow statement. Releases for four trailing quarters are needed for debt-maturity cover.
- Dated market data the user is entitled to use (prices, consensus, short interest, sector and market benchmarks). Without it, those parts stay N/A.

## 3. Build the notebook

1. `notebooklm create "<TICKER> - <Quarter> Earnings Analysis" --json`
2. `notebooklm source add "<url>" -n <id> --json` for each source. Check `notebooklm source list -n <id> --json`; delete sources in `error` state and replace them (another URL, or add the text with `--type text`).
3. Rename sources `CURRENT ...` or `PRIOR ...` (`notebooklm source rename`).
4. Save the text of every source to `work/<TICKER>/sources/` with `notebooklm source fulltext <source_id> -n <id> --json`.
5. Write a **fact sheet** (headline figures from the release; derived values marked `[derived]`) and add it as a text source.

## 4. Prompts

1. Copy `prompts/anchor_template.txt` to `work/<TICKER>/anchor.txt` and fill every placeholder.
2. `python3 workflow/scripts/make_prompts.py --company "<Name>" --ticker <TICKER> --quarter "<Quarter>" --anchor work/<TICKER>/anchor.txt --out work/<TICKER>/prompts`

## 5. Generate the NotebookLM outputs

Select the CURRENT sources, the prior-quarter filings needed for trends, and the fact sheet.

`./workflow/scripts/generate_all.sh <notebook_id> work/<TICKER>/prompts <source_id> ...`

The script retries rate-limited outputs. Check progress with `notebooklm artifact list -n <id>`. Optional data tables: the `07a`-`07f` prompts, one `generate data-table` call each.

## 6. Build the data file

Create `work/<TICKER>/analysis.json` following `docs/ANALYSIS_SCHEMA.md` (a complete example is in `examples/NVDA-Q3-FY2027/analysis.json`). Extract numbers from the source text, not from the NotebookLM draft. Set `"example": false`. Follow the unit rules in the schema: convert thousands to millions (`sourceScale`), turn year-to-date cash flows into quarterly values, and record every derived value in `parts`.

Then run `python3 workflow/scripts/verify_values.py work/<TICKER>/analysis.json work/<TICKER>/sources` and resolve every item. Outlook midpoints are not checked by the script; confirm them by hand.

## 7. External data

Fill `external` and `benchmarks` only with dated data from sources the user may use:

- Multiples from price, share count and four trailing quarters.
- Beta: covariance of 60 monthly returns with the index / index variance (24 observations minimum); show R², correlation and window.
- ROIC minus WACC only if every input is cited.
- Consensus, short interest, analyst ratings, insider activity.

State period mismatches between peers and consensus.

## 8. Build the scorecard

`python3 dashboard/build.py work/<TICKER>/analysis.json work/<TICKER>/<TICKER>_scorecard.html`

Open the file and check it. If more than 30% of weighted metrics are missing, the scorecard shows "insufficient data" instead of an overall score. Do not work around this.

## 9. Audit and deliver

1. Read the NotebookLM report. Compare its key figures, guidance, quotes and analyst questions with the source text. Typical errors: wrong quarter, wrong guidance, invented quotes or questions, "not provided" for data that was provided.
2. Write the corrected memo (sections 0-12 of `prompts/Earnings_Analysis_Prompt.md`) to `work/<TICKER>/<TICKER>_memo.md`.
3. Report to the user: notebook name and ID, status of each of the seven outputs, the scorecard path, the errors found, and everything that is missing.

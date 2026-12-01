# Process

The agent instructions that run these steps are in [.claude/skills/earnings-analysis/SKILL.md](../.claude/skills/earnings-analysis/SKILL.md).

## 1. Collect sources
Use the [source checklist](../sources/sources-list.md). Priority: filings and press release, call transcript, annual and ownership filings, market data, media. A media source must be dated inside the quarter being analyzed.

## 2. Load and verify
Add each source to a new notebook, then check its status. A successful upload does not mean the content loaded. If a site blocks NotebookLM, find the same document elsewhere or add the text directly.

## 3. Label the quarter
Rename sources `CURRENT` or `PRIOR` and generate from selected sources only. Without this, the prior quarter's filing can dominate and the report silently analyzes the wrong quarter.

## 4. Build a fact sheet
Extract the headline figures from the filings into one text source. Mark every computed value `[derived]`.

## 5. Anchor and fill the prompts
Fill [anchor_template.txt](../prompts/anchor_template.txt), then run `make_prompts.py`.

## 6. Generate
Run `generate_all.sh`. It retries rate-limited outputs.

## 7. Data file and verification
Write `analysis.json` from the source text and run `verify_values.py`.

## 8. Scorecard
Run `dashboard/build.py`.

## 9. Audit
Compare the NotebookLM draft with the filings. Check quotes and analyst questions against the transcript.

## Errors this process has caught

| Error in a NotebookLM draft | Countermeasure |
|---|---|
| Analyzed the previous quarter | Quarter labels, source selection, anchor |
| Wrong guidance figures | Compare with the press release |
| Analyst questions that were never asked | Check against the transcript |
| "Not provided" for data that was in the sources | Fact sheet and manual check |
| Wrong prior-quarter values in data tables | Build the data file from filings |

# Process

## 1. Collect sources
Use the [source checklist](../sources/sources-list.md). Priority: filings and press release, call transcript, annual and ownership filings, market data, media. A media source must be dated inside the quarter being analyzed.

## 2. Load and verify
Add each source to a new notebook, then check its status. A successful upload does not mean the content loaded. If a site blocks NotebookLM, find the same document elsewhere or add the text directly.

## 3. Label the quarter
Rename sources `CURRENT` or `PRIOR`. Generate with `-s` on the selected sources only. Without this, the prior quarter's filing can dominate and the report silently analyzes the wrong quarter.

## 4. Build a fact sheet
Extract the headline figures from the filings into one text source. Mark every computed value `[derived]`.

## 5. Anchor the prompt
State the quarter, period end, report date and a few headline figures in the `ANCHOR` line.

## 6. Generate
Start all outputs without waiting. Retry rate-limited types later.

## 7. Audit
Compare the draft's numbers with the text of the filings (`notebooklm source fulltext`). Check quotes and analyst questions against the transcript. Present conflicting third-party figures as a range.

## Errors this process has caught

| Error in a NotebookLM draft | Countermeasure |
|---|---|
| Analyzed the previous quarter | Quarter labels, source selection, anchor |
| Wrong guidance figures | Compare with the press release |
| Analyst questions that were never asked | Check against the transcript |
| "Not provided" for data that was in the sources | Fact sheet and manual check |
| Wrong prior-quarter values in data tables | Rebuild the table from filings |

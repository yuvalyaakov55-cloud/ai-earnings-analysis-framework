# AI-Assisted Earnings Analysis Framework

A structured workflow for in-depth, objective analysis of U.S. public company earnings reports.

**Yuval Yaakov** · Independent project · Run with Claude Code and NotebookLM

> Research and learning project. Nothing here is investment advice. AI output can be wrong and must be checked against the original filings.

## What it does

Given a stock ticker, the workflow collects the quarter's filings, call transcript and market sources, loads them into a NotebookLM notebook, runs a fixed analyst framework over them, and checks the draft against the original documents.

The guiding rule is objectivity: all sources are reviewed before a conclusion, risks and opportunities get equal depth, and a figure that is not in the sources is reported as N/A instead of being estimated.

```mermaid
flowchart LR
    A[Ticker] --> B[Source gathering]
    B --> C[NotebookLM notebook<br/>CURRENT / PRIOR labels]
    C --> D[Fact sheet from filings]
    D --> E[Analysis prompt<br/>anchored to the quarter]
    E --> F[NotebookLM outputs]
    E --> G[Audit against filings]
    D --> H[Scorecard dashboard<br/>built by Claude Code]
    G --> H
```

It is **semi-automated**: Claude Code runs the commands, and every draft goes through a verification step before it is trusted. See [workflow/PROCESS.md](workflow/PROCESS.md).

## What is mine and what is not

| Part | Origin |
|---|---|
| Analysis framework, output prompts, source checklist, scoring rubric, quality-control process | This project. Written and iterated with the help of AI models |
| Command-line access to NotebookLM | [notebooklm-py](https://github.com/teng-lin/notebooklm-py) by Teng Lin (MIT). Used as is, not built here. It relies on unofficial Google interfaces and may break |
| Agent that runs the workflow | [Claude Code](https://claude.com/claude-code) by Anthropic |
| Source-grounded generation | [NotebookLM](https://notebooklm.google.com) by Google |

## About the example

> ### ⚠️ ILLUSTRATIVE EXAMPLE ONLY
> **This is an illustrative example only. It shows what the output looks like. Only figures from company filings and releases are displayed. Anything that depends on external data sources is not displayed; each such place is marked, and in the real output the data appears there. In practice, results will look different for every user, depending on the sources, peers, timing, data access and model output used. Not investment advice.**

## Repository layout

| Path | Content |
|---|---|
| [prompts/](prompts/) | Master analysis prompt, condensed NotebookLM prompt, prompts for each output |
| [sources/](sources/) | Recommended source checklist |
| [workflow/](workflow/) | Process description and the generation script |
| [examples/](examples/) | A worked example on NVIDIA, Q3 fiscal 2027: [full memo](examples/NVDA-Q3-FY2027/report.md), [HTML scorecard](examples/NVDA-Q3-FY2027/scorecard.html) and [audit log](examples/NVDA-Q3-FY2027/audit-log.md) |

## Analysis sections

0. Business, moat and market
1. Executive summary and headline rating
2. Financial analysis, cash quality, leverage and liquidity
3. Guidance
4. Earnings call analysis
5. Segments and contracts
6. Valuation
7. Market reaction and sentiment
8. Insiders, institutions and capital allocation
9. Red flags and risks
10. Opportunities and catalysts
11. Next-quarter watch list
12. Balanced summary, bull and bear cases, confidence level

## Outputs

Analyst report, slide deck, audio overview, video explainer, infographic, mind map and data tables from NotebookLM, plus an HTML scorecard dashboard built by Claude Code. Video, audio and infographic generation can be rate-limited by Google.

## Viewing the scorecard

The scorecard is a single interactive page: choose a quarter and range, hide chart series, switch to percent of revenue, explore each metric and its scoring steps, compare peers and try next-quarter scenarios. GitHub shows HTML files as source code. Download [scorecard.html](examples/NVDA-Q3-FY2027/scorecard.html) and open it in a browser. The example shows category scores based on company filings only; the overall score appears in the real output.

## Getting started

```bash
pip install "notebooklm-py[browser]"
notebooklm login
notebooklm create "TICKER - Quarter Earnings Analysis" --json
notebooklm source add "<filing url>" -n <notebook_id>
./workflow/scripts/generate_report.sh <notebook_id> my_prompt.txt <source_id> [<source_id> ...]
```

Fill the `ANCHOR` line and the company placeholders in the [condensed prompt](prompts/NotebookLM_Condensed_Prompt.md) before running.

## Known limitations

- NotebookLM drafts have analyzed the wrong quarter, left cells empty although the data was in the sources, and invented analyst questions. This is why the audit step exists.
- Sector, peer and market benchmarks need dated sources. Without them the cells are N/A.
- Choosing different peers can change the scores materially.
- The scoring rubric has not yet been validated for run-to-run consistency.
- Price, consensus and short-interest data come from third parties and often disagree.

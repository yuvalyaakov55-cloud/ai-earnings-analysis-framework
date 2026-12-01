# AI-Assisted Earnings Analysis Framework

A repeatable workflow for in-depth, objective analysis of U.S. public company earnings reports: one ticker in, a NotebookLM notebook with seven outputs and an interactive HTML scorecard out.

**Yuval Yaakov** · Independent project · Run with Claude Code and NotebookLM

> Research and learning project. Nothing here is investment advice. AI output can be wrong and must be checked against the original filings.

## Quick start

### What you need

| Requirement | Why |
|---|---|
| Python 3.10 or later, git, macOS or Linux (Windows: use WSL) | Runs the scripts |
| A Google account with access to [NotebookLM](https://notebooklm.google.com) | Creates the notebook and the seven outputs. Plan limits and rate limits apply |
| [Claude Code](https://claude.com/claude-code) and an Anthropic account | Runs the protocol |
| [notebooklm-py](https://github.com/teng-lin/notebooklm-py) | The connection between Claude Code and NotebookLM. A **third-party project by Teng Lin (MIT), not part of this repository**; `setup.sh` installs the tested version (0.7.3) from the Python package index. It uses unofficial Google interfaces and may stop working |
| Your own market data access (optional) | Valuation, beta, consensus and benchmarks. Without it those parts show as missing |

### Steps

Before you start:

- Install Claude Code for the terminal ([official instructions](https://docs.claude.com/en/docs/claude-code/setup)) and check that `claude --version` prints a version. An editor extension alone does not provide the `claude` command.
- Check `python3 --version`: the Python that ships with macOS may be older than 3.10.

```bash
# 1. Get the project
git clone https://github.com/yuvalyaakov55-cloud/ai-earnings-analysis-framework.git
cd ai-earnings-analysis-framework

# 2. Install the third-party NotebookLM tool into a local environment
./setup.sh

# 3. Connect NotebookLM (opens a browser; sign in with your own Google account)
source .venv/bin/activate
notebooklm login
notebooklm auth check --test

# 4. Start Claude Code in this folder
claude
```

5. On first start Claude Code asks you to sign in and whether you trust this folder; choose **Yes**. Then, inside Claude Code (not in the shell), type `/earnings-analysis TICKER` (for example `/earnings-analysis NVDA`). Claude Code loads the [skill](.claude/skills/earnings-analysis/SKILL.md) from this folder and asks for permission before running commands.
6. Results: the seven outputs are in your NotebookLM notebook; the memo, data file and scorecard are in `work/TICKER/`.

Copying one command is not enough on its own: the skill, the prompts and the scripts work together, so run Claude Code from the cloned folder.

**Next time** (setup and login are one-time; sign in again only if the check fails):

```bash
cd ai-earnings-analysis-framework
source .venv/bin/activate
claude
```

NotebookLM writes in the language set on your account; `notebooklm language set en` changes it.

## What you get

| Output | Made by |
|---|---|
| Analyst report, slide deck, audio overview, video explainer, infographic, mind map, data table | NotebookLM |
| Verified memo (sections 0–12) | Claude Code |
| Interactive HTML scorecard | [dashboard/build.py](dashboard/build.py) |

**[Every output with its command and full prompt →](docs/OUTPUTS.md)**

### Same format, different content
The prompts, the scoring rules and the scorecard layout are fixed, so every user gets the same structure. The content is not identical between runs: it depends on the sources collected, the peers chosen, the data you have access to, the date and the model output.

## How it works

```mermaid
flowchart LR
    A[Ticker] --> B[Source gathering]
    B --> C[NotebookLM notebook<br/>CURRENT / PRIOR labels]
    C --> D[Fact sheet from filings]
    D --> E[Filled and anchored prompts]
    E --> F[Seven NotebookLM outputs]
    D --> G[analysis.json<br/>values verified]
    G --> H[HTML scorecard]
    F --> I[Audit against filings]
    I --> J[Memo]
```

It is **semi-automated**: Claude Code runs the steps, you approve them, and every draft goes through verification before it is trusted.

## What is mine and what is not

| Part | Origin |
|---|---|
| Analysis framework, prompts, source checklist, scoring rubric, skill, scripts, scorecard engine and dashboard | This project. Written and iterated with the help of AI models |
| Command-line access to NotebookLM | [notebooklm-py](https://github.com/teng-lin/notebooklm-py) by Teng Lin (MIT). Used as is, not built here |
| Agent that runs the workflow | [Claude Code](https://claude.com/claude-code) by Anthropic |
| Source-grounded generation | [NotebookLM](https://notebooklm.google.com) by Google |

## About the example

> ### ⚠️ ILLUSTRATIVE EXAMPLE ONLY
> **This is an illustrative example only. It shows what the output looks like. Only figures from company filings and releases are displayed. Anything that depends on external data sources is not displayed; each such place is marked, and in the real output the data appears there. In practice, results will look different for every user, depending on the sources, peers, timing, data access and model output used. Not investment advice.**

## Repository layout

| Path | Content |
|---|---|
| [.claude/skills/earnings-analysis/](.claude/skills/earnings-analysis/SKILL.md) | The protocol Claude Code follows |
| [prompts/](prompts/) | Master prompt, artifact prompts, anchor template, ready-to-use files in `notebooklm/` |
| [sources/](sources/) | Recommended source checklist |
| [dashboard/](dashboard/) | Scoring engine, template and builder |
| [workflow/](workflow/) | Process description and scripts |
| [docs/](docs/) | Outputs and prompts, data file format |
| [examples/](examples/) | NVIDIA, Q3 fiscal 2027: [memo](examples/NVDA-Q3-FY2027/report.md), [scorecard](examples/NVDA-Q3-FY2027/scorecard.html), [data file](examples/NVDA-Q3-FY2027/analysis.json), [audit log](examples/NVDA-Q3-FY2027/audit-log.md) |

To rebuild the example scorecard (no accounts needed):

```bash
python3 dashboard/build.py examples/NVDA-Q3-FY2027/analysis.json scorecard.html
```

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

## Viewing the scorecard

The scorecard is a single interactive page: choose a quarter and range, hide chart series, switch to percent of revenue, explore each metric and its scoring steps, compare peers and try next-quarter scenarios. GitHub shows HTML files as source code. Download [scorecard.html](examples/NVDA-Q3-FY2027/scorecard.html) and open it in a browser. The example shows category scores based on company filings only; the overall score appears in the real output.

## Known limitations

- The slash command was run once on a fresh clone (macOS, with an existing NotebookLM sign-in) on a second company. It produced the memo and the scorecard and started five of the seven outputs; the video and the data table did not start. Other systems and a first-time NotebookLM sign-in have not been tested.
- NotebookLM may refuse to start an output, for example because of rate or plan limits. The script retries and prints the reason; run it again later.
- NotebookLM drafts have analyzed the wrong quarter, left cells empty although the data was in the sources, and invented analyst questions. This is why the audit step exists.
- Sector, peer and market benchmarks need dated sources. Without them the cells are N/A.
- Choosing different peers can change the scores materially.
- The scoring rubric has not yet been validated for run-to-run consistency.
- Price, consensus and short-interest data come from third parties and often disagree.

## Disclaimer

This project is provided for research and educational purposes only, "as is", without warranty of any kind. Nothing in it or in its outputs is investment, financial, legal or tax advice, or a recommendation to buy or sell any security. The author is not a licensed investment adviser. AI-generated output may be inaccurate or incomplete; verify it against the original filings. You use this project at your own risk, and to the maximum extent permitted by law the author accepts no liability for any loss or damage arising from its use. You are responsible for complying with the terms of the services and data sources you use.

## License

[MIT](LICENSE) © 2026 Yuval Yaakov. Third-party tools and services named here have their own licenses and terms, and company filings and releases belong to their owners.

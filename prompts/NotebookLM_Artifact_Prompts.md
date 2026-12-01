# Ready-Made Prompts for Every NotebookLM Artifact Type
### Report · Slide Deck · Audio · Video · Infographic · Mind Map · Data Table · Detailed HTML Scorecard Report

> **General usage instructions:**
> This file is a companion to the main file "Earnings_Analysis_Prompt.md"
> (the full report) and to "../sources/sources-list.md" (the recommended source list). Together, these
> files form the complete workflow for analyzing any company's quarterly earnings
> report via NotebookLM.
>
> For each artifact below: (a) the recommended CLI command, defaulted to the
> **most detailed/in-depth** option NotebookLM offers for that artifact type, and
> (b) the full prompt/instructions text to copy. In every prompt - replace
> [Company Name], [Ticker], and [Q_ 20__] with the details of the company being
> analyzed.
>
> **Recommended workflow for every company analysis:**
> 1. Confirm all sources are uploaded and show status `ready`
>    (`notebooklm source list --json`).
> 2. Fill in the placeholders in each of the 7 prompts (including the main report)
>    and save each as its own file (`report_prompt.txt`, `slide_deck_prompt.txt`,
>    `audio_prompt.txt`, etc.).
> 3. Run all 7 `generate` commands back-to-back - all of them are non-blocking and
>    return a `task_id` immediately.
> 4. Wait for the 7 tasks and download the finished outputs - processing times vary widely by
>    artifact type.
> 5. Mind Map only: **`--prompt-file` is not supported** for this artifact type -
>    paste the instructions directly inside the quotes of `--instructions` on the
>    command line.
> Note: the prompt pasted into NotebookLM for the memo is the condensed version in
>    `NotebookLM_Condensed_Prompt.md` (under the 10,000-character limit); the master prompt is
>    the specification used for scoring.
> 6. 8th deliverable: the HTML Scorecard Report (section 8 below) is built outside NotebookLM, by
>    an AI coding agent (Claude Code) - run its data extraction after step 3.

---

## 1. Report (the full memo) - Custom Format

**No new prompt needed** - this is exactly the main report already built in
"Earnings_Analysis_Prompt.md"
(12 sections plus Section 0, including the objectivity principle and
Bull/Bear/confidence level). This is the most detailed and in-depth of all seven
artifacts, and therefore also serves as the "source of truth" from which the
other artifacts (slides, audio, video, etc.) are derived.

```bash
notebooklm generate report --prompt-file report_prompt.txt --format custom --notebook <NOTEBOOK_ID> --json
```

---

## 2. Slide Deck

### Recommended CLI command (most detailed - format detailed, length default, not short)
```bash
notebooklm generate slide-deck --prompt-file slide_deck_prompt.txt --format detailed --length default --notebook <NOTEBOOK_ID> --json
```

### Full prompt (slide_deck_prompt.txt)
```
Role: You are a Senior Equity Research Analyst preparing a professional Investor
Deck based on all the documents uploaded to the notebook, for [Company Name]
([Ticker]), [Q_ 20__].

Guiding principle - absolute objectivity: On every slide, present both risks and
opportunities in equal balance, do not base a conclusion on a single source
(e.g., a Press Release headline alone), and mark the source of every material
numeric data point in small print. If a source is phrased in a marketing tone,
note that explicitly.

Build a deck of exactly 17 slides, one slide per topic, in this order:

1. Opening slide: company name, ticker, quarter, report publication date, and one
   headline rating (the 5-band label Excellent / Good / Mixed / Weak / Poor from the 12.7
   score) with a short justification.
2. Understanding the business: business model (how the company actually
   makes money), understanding the product/service and how it differentiates,
   the competitive/technological advantage (Moat) the company claims, and the
   total addressable market (TAM) and its current market share within it.
3. Executive summary: 4-6 concise bullets + one prominent "VERDICT" line at the
   bottom of the slide.
4. Key financial performance: table/chart of revenue, gross/operating/net
   margin, EPS - the trend across the last 8 quarters with QoQ and YoY. +
   VERDICT: is growth accelerating or decelerating?
5. Sector benchmark: revenue/margin comparison to the sector benchmark and to two
   key competitors - is the gap widening or narrowing? + VERDICT.
6. Cash flow and balance sheet health: OCF, FCF, FCF Margin, FCF Yield vs. the
   10-year Treasury yield; interest coverage ratio and a stress test (EBITDA
   -30%); leverage and liquidity: Net Debt/EBITDA, Debt/Equity, Total Liabilities/Total
   Assets (split financial debt from operating liabilities), Current Ratio, Quick Ratio, debt
   maturities - each judged against explicit thresholds and sector norms. + VERDICT
   (Positive/Neutral/Negative for Leverage & Solvency).
7. Guidance: next-quarter and full-year guidance vs. consensus - raised/
   lowered/unchanged, conservative or aggressive. + VERDICT.
8. Earnings call and management quality: management's tone (confident/
   defensive/enthusiastic/hesitant) with 2-3 short quotes, hedging language,
   repeated analyst questions, and management's historical track record on
   hitting its own guidance. + VERDICT.
9. Business segments and new contracts: revenue/profitability by segment,
   backlog, customer KPIs (ARR/Churn/ARPU if relevant), and any significant new
   contracts/customers disclosed this quarter. + VERDICT: which segment is
   driving the story?
10. Valuation: P/E, Forward P/E, EV/EBITDA, EV/Sales, FCF Yield, P/B, PEG - vs. the 5-year
    mean and ±1 standard-deviation bands, and vs. competitors. + VERDICT:
    discount, premium, or fair value?
11. Market reaction and sentiment: stock price reaction, analyst consensus
    distribution (Buy/Hold/Sell, price target range), trend in 90-day EPS
    estimate revisions. + VERDICT.
12. Capital allocation: buybacks vs. SBC dilution (real reduction or just
    offsetting?), annualized buyback yield, insider activity including cluster
    buying if present. + VERDICT.
13. Red flags and risks: up to the 5 most significant bullets.
14. Opportunities, potential, and catalysts for the coming year: up to the 5
    most significant bullets - with the same level of seriousness as the risks -
    including catalysts expected over the next 12 months with an estimated date
    and certainty level (confirmed/expected/speculative) for each.
15. Expectations for the next report (Watch List): specific metrics to track,
    open questions to confirm/refute, catalysts expected before the next report,
    estimated date of the next report.
16. Bull vs. Bear + final conclusion: a short category-weighting table, a Bull
    Case paragraph, a Bear Case paragraph, and a final conclusion with a
    confidence level (High/Medium/Low) and justification.
17. Closing slide: list of sources used, and an explicit note of any information
    category that wasn't covered (if any).

Format instructions:
- A clear title on every slide, up to 5-6 concise bullets - not long paragraphs.
- Incorporate precise tables/numbers on every relevant slide, not vague
  estimates.
- Cite the source for every material numeric data point in small print
  (footnote-style).
- Slide 16 must be unambiguous about the overall lean (positive/negative/mixed)
  + confidence level.
- Do not invent data - if information is missing from the sources, state this
  explicitly on the relevant slide.
```

---

## 3. Audio - Podcast (Deep Dive)

### Recommended CLI command (most in-depth - format deep-dive, length long)
```bash
notebooklm generate audio --prompt-file audio_prompt.txt --format deep-dive --length long --notebook <NOTEBOOK_ID> --json
```

### Full prompt (audio_prompt.txt)
```
The two hosts are senior analysts discussing the quarterly report of
[Company Name] ([Ticker]), [Q_ 20__], based on all the documents uploaded. This
is a professional, in-depth Deep Dive podcast - not a marketing summary.

Guiding principle - absolute objectivity and genuine debate: the hosts must not
automatically agree with each other. One host may lean slightly more toward the
optimistic (Bull) side and the other toward the critical/cautious (Bear) side -
but both must ground every claim in concrete data from the sources, not general
opinion. When one host raises a positive point, the other should test it against
risks that emerge from other sources (e.g., the 10-Q vs. the Press Release), and
vice versa.

Topics to cover in depth, not superficially (no need to read tables aloud -
describe trends and precise numbers verbally, as in a real analyst
conversation):
1. What happened this quarter in brief - beat/missed/met expectations, and what
   changed materially vs. the prior quarter.
2. Understanding the business: before diving into the numbers - how does
   the company actually make money (business model), what does the product do
   and why does it differentiate, what is its competitive/technological
   advantage (Moat), and what is the total addressable market (TAM) it
   addresses.
3. Financial performance: the trend in revenue and margins over the last 8
   quarters - accelerating or decelerating? How does this look vs. the sector
   and 1-2 key competitors?
4. Cash flow and balance sheet health: does FCF track net income? Interest
   coverage ratio, and what happens under an EBITDA -30% stress scenario? Also: Net
   Debt/EBITDA, Total Liabilities/Total Assets, Debt/Equity, Current and Quick Ratio - good
   or weak for this sector, and is the trend improving?
5. Guidance: conservative or aggressive? Above or below consensus?
6. Earnings call and management quality: what is management's tone, is there
   hedging language, what questions kept coming up, and what is management's
   historical track record on hitting the guidance it itself gave in prior
   quarters?
7. Segments and new contracts: which segment is leading, and was a significant
   new contract/customer disclosed that already affects results or is expected
   to affect them in the future?
8. Valuation: is the current multiple cheap, expensive, or fair vs. its own
   history (5 years) and vs. competitors?
9. Capital allocation: are buybacks actually reducing share count, or just
   offsetting SBC dilution?
10. Risks vs. opportunities - discuss both with equal seriousness, without
    skewing the conversation.
11. What to watch going forward - concrete metrics to track until the next
    report, and key catalysts over the next 12 months.
12. Closing: each host gives their own take (Bull/Bear), then a joint conclusion
    with a confidence level (High/Medium/Low) and explicit reasoning why.

Important: cite a source (10-Q, Earnings Call, Press Release, etc.) whenever
discussing a key data point, as a real analyst would in a professional
conversation. Do not invent data that doesn't appear in the sources.
```

---

## 4. Video (Explainer)

### Recommended CLI command (format explainer = deepest non-cinematic option; style classic for a professional financial look)
```bash
notebooklm generate video --prompt-file video_prompt.txt --format explainer --style classic --notebook <NOTEBOOK_ID> --json
```
> Style alternatives: `--style auto` (Google's automatic choice) if `classic`
> comes out too rigid. Avoid kawaii/anime/watercolor for serious financial
> content. `--format cinematic` exists but takes 30-40 minutes, requires a
> Google AI Ultra subscription, and ignores `--style` - not the default for
> recurring quarterly-analysis use.

### Full prompt (video_prompt.txt)
```
A professional Explainer video about the quarterly report of [Company Name]
([Ticker]), [Q_ 20__], based on all documents uploaded to the notebook.

Guiding principle - absolute objectivity: the story must be balanced - both
risks and opportunities receive real weight in the narrative, not just the
optimistic headlines from the Press Release.

Narrative structure (a clear arc, not a dry bullet list):
1. Opening hook: what is the bottom line of this quarter in one sharp sentence?
2. What the company does and why it has an edge: a sentence or two on the
   business model (how it makes money), what makes its product different from
   alternatives, and the size of the market it addresses (TAM) - brief context
   before diving into the numbers.
3. The financial picture: revenue, margins, EPS - the trend over the last 8
   quarters, vs. the sector.
4. Guidance and management: what management says will happen now, and what that
   signals about its confidence in the future - including a brief mention of
   whether it has a strong or weak historical track record on hitting the
   guidance it itself gave.
5. What's concerning: 2-3 genuine red flags from the documents.
6. What's promising: 2-3 genuine opportunities from the documents - including
   any significant new contract/customer, if one exists - with the same level
   of seriousness as the risks.
7. Valuation: is the stock cheap, expensive, or fair relative to its own
   history?
8. Closing: a clear final conclusion - does the overall picture lean positive,
   negative, or mixed - with a confidence level, a note on what could "break"
   this conclusion, and a mention of one key catalyst expected over the next 12
   months.

Instructions: use precise numbers, not vague estimates. Visually flag (via
charts/callouts) at least: a revenue-trend chart, a margin-trend chart, and a
comparison of the current multiple vs. its historical average. Do not invent
data that doesn't appear in the sources.
```

---

## 5. Infographic

### Recommended CLI command (detail detailed, orientation landscape for a multi-panel layout, style professional)
```bash
notebooklm generate infographic --prompt-file infographic_prompt.txt --orientation landscape --detail detailed --style professional --notebook <NOTEBOOK_ID> --json
```
> Style alternative: `--style bento-grid` fits the 4-separate-panel structure
> very well - try it if
> `professional` comes out too dense.

### Full prompt (infographic_prompt.txt)
```
One professional single-page infographic (4 panels) summarizing the quarterly
report of [Company Name] ([Ticker]), [Q_ 20__], based on all documents uploaded.

Top banner: title + one overall rating (the 5-band label Excellent/Good/Mixed/Weak/Poor) + a one-sentence
final conclusion.

Business-context line (below the banner, one to two short lines only):
business model in one sentence (how the company makes money), its competitive/
technological advantage (Moat) in one sentence, and the total addressable
market (TAM) if known from a source.

Panel 1 - The Foundation (Income Statement): revenue, net income, FCF - current
values + YoY trend. If a significant new contract/customer was disclosed this
quarter, add one small chip for it next to the panel. One VERDICT line at the
bottom of the panel.

Panel 2 - The Momentum: LTM growth (revenue/EPS/FCF), the EPS beat/miss streak
vs. consensus, Forward P/E. VERDICT line.

Panel 3 - The Price (Valuation): current P/E, EV/Sales, EV/EBITDA vs. the 5-year mean
and ±1 standard-deviation bands. VERDICT line: cheap/expensive/fair relative to
history.

Panel 4 - The Allocation (Capital and Management): FCF Yield vs. its mean, buyback
spend and diluted share count over time, analyst price-target range (high/
average/low). At the bottom of the panel - one key catalyst expected over the
next 12 months, with an estimated date if known. VERDICT line.

Instructions: use precise numbers only (no estimates), clean and readable
design, clear icons for risk (red) and opportunity (green) where relevant. Do
not invent data.
```
> **Note:** "Management quality" (historical guidance track record,
> management tenure) was not given its own panel/line in the infographic - this
> is a qualitative-narrative topic that fits less well into a numbers-dense
> format; it is covered in the report, slide deck, audio, and video instead.

---

## 6. Mind Map

### Recommended CLI command (kind: note-backed - **required** for `--instructions` to be applied at all;
### the `interactive` kind ignores custom instructions)
```bash
notebooklm generate mind-map --instructions "<see text below>" --kind note-backed --notebook <NOTEBOOK_ID> --json
```
> **`--prompt-file` is not supported for mind-map** - paste the text directly
> inside the quotes of `--instructions`. Keep the text relatively concise
> compared to the other prompts (it's built into a node tree, not free-form
> text).

### `--instructions` content (mind_map_instructions.txt - to paste inside the quotes)
```
Create a mind map for the quarterly report of [Company Name] ([Ticker]),
[Q_ 20__]. Central node: "[Ticker] - [Q_ 20__] Earnings". 12 main branches, each
with 3-5 sub-nodes containing concrete data points (not generalities):
(1) Understanding the business - business model, product understanding,
competitive/technological advantage (Moat), total addressable market (TAM);
(2) Financial performance - revenue/margins/EPS and their trend;
(3) Guidance - forecast vs. consensus;
(4) Earnings call and management quality - tone, key points, and historical
guidance track record;
(5) Segments and new contracts - revenue and fastest-growing/contracting,
significant new contracts/customers;
(6) Valuation - key multiples vs. history;
(7) Market sentiment - analyst consensus and price target;
(8) Capital allocation - buybacks and insider activity;
(9) Balance sheet health - Net Debt/EBITDA, Liabilities/Assets, Current and Quick Ratio,
interest coverage, with a Positive/Neutral/Negative verdict;
(10) Risks - up to 4 concrete red flags;
(11) Opportunities and catalysts for the coming year - up to 4 concrete
catalysts with an estimated date and certainty level;
(12) Conclusion - Bull/Bear and confidence level.
Every sub-node must be grounded in a concrete data point from the sources, not
a generalization.
```

---

## 7. Data Table

> `generate data-table` has no depth flag (`--detail`) - depth is set only
> through the table's own description. Since one command produces **one
> table**, the primary prompt below covers the most useful table (core
> financial metrics), followed by 6 short variant prompts to run separately
> when extra depth is needed on a specific topic.
> **Note:** business model, product understanding, competitive
> advantage (Moat), and TAM were not given a table variant - these are
> qualitative-narrative topics that don't fit a CSV-table format; they are
> covered in the report, slide deck, audio, video, and mind map instead.

### CLI command (primary table)
```bash
notebooklm generate data-table --prompt-file data_table_prompt.txt --notebook <NOTEBOOK_ID> --json
```

### Primary prompt (data_table_prompt.txt) - full financial metrics table
```
Build one complete data table for [Company Name] ([Ticker]) - the last 8
quarters as rows, and columns: Quarter | Revenue | YoY Change % | QoQ Change % |
Gross Profit | Gross Margin % | Operating Income | Operating Margin % | EBITDA |
Adjusted EBITDA | Net Income GAAP | Net Income Non-GAAP | EPS GAAP | EPS
Non-GAAP | Operating Cash Flow | Free Cash Flow | CapEx | Diluted Shares
Outstanding | Cash and Equivalents | Total Debt | Total Current Assets | Total Current Liabilities.
For each cell - a precise numeric value only (not a range or estimate). If a
data point is missing from the sources - leave it as "N/A" and do not fill in
an estimate.
```

### Variant A - Valuation table (valuation_table_prompt.txt)
```
Build a table for [Company Name] ([Ticker]): one row per multiple (P/E GAAP,
P/E Non-GAAP, Forward P/E, EV/EBITDA, EV/Sales, FCF Yield, P/B, PEG), with columns:
Current Value | 5-Year Mean | +1 Std Dev | -1 Std Dev | Relative Position
(below/above/within the mean range).
```

### Variant B - Capital allocation table (buybacks_table_prompt.txt)
```
Build a table for [Company Name] ([Ticker]) - the last 8 quarters as rows,
columns: Quarter | Buyback Spend ($) | Shares Repurchased | Average Repurchase
Price | Diluted Shares Outstanding at Quarter End | Change in Diluted Share
Count vs. Prior Quarter.
```

### Variant C - Segments table (segments_table_prompt.txt)
```
Build a table for [Company Name] ([Ticker]) - one row per business segment,
columns: Segment | Current-Quarter Revenue | Prior-Quarter Revenue | Year-Ago
(Same-Quarter) Revenue | QoQ Change % | YoY Change % | % of Total Company
Revenue.
```

### Variant D - Management track-record table (management_track_record_table_prompt.txt)
```
Build a table for [Company Name] ([Ticker]) - one row for each of the last 8
quarters, columns: Quarter | Revenue Guidance Given (range) | Actual Revenue |
Beat/Missed/Met | EPS Guidance Given (range) | Actual EPS | Beat/Missed/Met.
Purpose of the table: to reveal whether management tends to give conservative
guidance (and consistently beats it) or aggressive guidance (and frequently
misses it).
```

### Variant E - New contracts and customers table (new_contracts_table_prompt.txt)
```
Build a table for [Company Name] ([Ticker]) - one row per significant new
contract/customer/partnership disclosed over the last 4 quarters, columns:
Disclosure Date/Quarter | Customer/Partner Name (if disclosed) | Short
Description | Estimated Financial Scope (if disclosed) | Already Reflected in
Current-Quarter Revenue/Backlog, or Expected Only in the Future.
```

### Variant F - Coming-year catalysts table (catalysts_table_prompt.txt)
```
Build a table for [Company Name] ([Ticker]) - one row per catalyst/event
expected over the next 12 months, columns: Catalyst/Event | Estimated Date (if
known) | Category (product launch / regulatory / investor conference / M&A /
other) | Certainty Level (confirmed / expected / speculative) | Potential
Impact on Results (positive/negative/unclear).
```

---

## 8. Detailed HTML Scorecard Report

> **This is not a NotebookLM artifact.** It is built by an AI coding agent (Claude Code). It is the
> 8th item of the standard package and the deepest deliverable: the page puts all the data, every
> comparison, every percentage and every number in front of the reader, each with an explanation.
> Favour completeness and depth over brevity. The scoring rubric is defined once, in section 12.7 of
> the main prompt - use it exactly. NotebookLM produces the memo from the condensed prompt
> (`NotebookLM_Condensed_Prompt.md`); the agent builds the verified raw data set, computes every
> ratio (formula shown), the betas and the scores; the HTML page only renders them. Analysis only,
> not investment advice.

### Prerequisites
- The notebook contains the prior 4-8 quarters of filings/press releases (sources labeled CURRENT /
  PRIOR) and the filings of the two closest listed peers (group 8 of the sources list). Without them
  the "vs. prior reports" and peer columns are N/A.
- External data (sector benchmarks, S&P 500 / Nasdaq 100 aggregates, 5-year multiple history,
  consensus, the dated 10-year Treasury yield and equity risk premium, price history for beta) comes
  from group 9 of the sources list. A benchmark without a source and date makes the dependent
  comparison N/A - never an estimate.

### Step 1 - Build the verified raw data set (the "Fact Sheet")
Read `notebooklm source fulltext` of the current and prior 10-Q/press releases (and the peers')
and build the raw tables from them (cap history at 5 quarters unless more are requested; the
scorecard's 8-quarter averages need 8-9):
- Table A - income statement and cash flow line items: revenue, COGS, gross profit, R&D expense,
  SG&A expense, operating income, pre-tax income, income tax expense, net income, diluted EPS (GAAP
  and non-GAAP), D&A, SBC, operating cash flow, capex, interest expense.
- Table B - balance sheet line items: cash and marketable securities, accounts receivable,
  inventory, accounts payable, total current assets, total current liabilities, short-term debt,
  long-term debt, debt maturity schedule (next 12 months, 2-3 years, fixed vs. floating share),
  lease liabilities, deferred revenue, total assets, total liabilities, equity.
- Table C - shares outstanding (period-end and diluted), share price, market cap, buybacks (the 10-Q
  Part II Item 2 repurchase table), dividends.
- Tables D1/D2 - the same rows as A and B for each of the two peers, latest 5 quarters.
- Table E - material items and one-offs (Material Items block): amount, % of revenue / |pre-tax
  income| / EPS, recurring or one-off (recurring if in 3 or more of the last 8 quarters), lines
  affected, tax effect, and the reported -> normalized bridge.
NotebookLM data tables (`generate data-table`, one table per command) may be generated as a
cross-check. They can contain wrong prior-quarter rows and spurious N/A, so they never replace the
fact sheet: compare their key numbers with the source full text and discard any mismatching table.

### Step 1b - Market data and benchmarks (outside NotebookLM)
- Beta price data: monthly closes for the stock, the S&P 500 (SPX) and the Nasdaq 100 (NDX), 61
  months, plus 1 year of daily closes, from a source you can cite; without price data, beta = N/A.
  Compute simple returns r = P_t / P_(t-1) - 1; beta = cov(r_stock,
  r_index) / var(r_index); R^2 = correlation squared; keep n, the window and the 2-year maximum
  drawdown. Align the two series on identical dates and drop any date missing from either; use ddof=1 consistently for
  cov and var; use closes adjusted for splits and dividends (or state that they are unadjusted); the 2-year
  maximum drawdown is min(P_t / running_max(P) - 1) over the last 25 monthly closes; the 1Y daily window
  needs at least 200 observations, otherwise N/A; if fewer than 61 monthly closes exist, use what exists
  and apply the 24-observation rule. Fewer than 24 monthly observations: N/A. Peer betas (and their price
  history) with the identical method. Only
  the S&P 500 5Y monthly beta is scored; the other three are shown (see 12.7).
- Sector benchmark: the Damodaran industry datasets (about 95 industries; map the GICS sub-industry
  to the nearest Damodaran industry and state the mapping and the dataset date; flag "stale" after
  9 months). Covered: margins, growth, multiples, debt ratios, betas, cost of capital. NOT covered
  (N/A vs sector unless peers give it): DSO, DIO, DPO, accruals, SBC %. Peers come first. Files (pages.stern.nyu.edu/~adamodar/pc/datasets/):
  betas.xls, margin.xls, dbtfund.xls, pedata.xls, vebitda.xls, psdata.xls, fundgrEB.xls; ERP:
  histimpl.xlsx; US sheets, updated each January.
- Market benchmarks: dated S&P 500 aggregates (multpl.com gives P/E, Shiller P/E, earnings and
  dividend yield, P/S, P/B and growth - not margins, FCF yield or leverage; other S&P figures from
  S&P Dow Jones Indices / FactSet Earnings Insight / Yardeni, or user-supplied). Nasdaq 100: N/A
  unless the user supplies a dated source URL.
- 10-year Treasury yield (dated) and the equity risk premium (Damodaran, dated) for Ke = yield +
  beta x ERP. Ke is a conservative upper bound for WACC; WACC is computed only if market cap, debt,
  cost of debt and tax rate are all cited, otherwise the ROIC-WACC spread is N/A.

### Step 2 - Compute, with a tie-out
Compute every ratio from the raw rows (margins, growth, Net Debt/EBITDA, Interest Coverage,
Quick Ratio, DSO/DIO/DPO, CCC, ROIC, FCF Yield, PEG, multiples, EV), showing the formula and labeling
each value Reported or Computed (never Estimated). Tie the raw rows out to the reported totals first; a
mismatch makes the dependent metric N/A. A ratio is computed only if every input is cited. EV =
market cap + financial debt (+ operating leases if included - state it) - cash and short-term
investments. Align fiscal vs. calendar periods and currency per 12.7.

### Step 3 - Score every metric
Apply the 12.7 rubric exactly: sector score and market score (or "N/A (no benchmark): reason") for
every metric, reported and normalized scores where a material item applies, trend and relative
adjustments, the valuation mapping, the financials/REIT metric map, N/A and minimum-data rules, the
override and veto rules, the single 5-band rating and the mandatory "why this score" chain for every
score. Recompute the prior quarter's fundamentals scores from the prior-quarter column for "Score
Change", label them "restated" and compare fundamentals only (Valuation, Sentiment and Beta are
"price-driven, not compared"). If the prior scorecard is not available (as a NotebookLM note or a record of the previous run),
show Score Change as "n/a" and
omit the improvers/decliners lists. Before output, check each conclusion against the scores it
cites and list any mismatch.

### Step 4 - Build the HTML (data-driven, maximum detail)

In this repository the HTML is produced by a script: write `analysis.json` (see
`../docs/ANALYSIS_SCHEMA.md`) and run `python3 dashboard/build.py analysis.json scorecard.html`.
The text below is the content specification behind the dashboard.
Build it data-driven: write the
`scorecard` data (metrics, values, benchmarks, sector and market scores, why-chains, sources, flags)
as JSON in chunks per section; a reusable template renders the JSON (embedded in a script tag,
vanilla JS, inline SVG); a validation pass checks that every metric has a source or N/A, that no
value is NaN and that every why-chain is complete; then the page is built. For several companies in one week: a JSON array and a tab per company. Metric record schema (one
object per metric): {id, cat (one of the 8 categories), name, unit, tag (Reported|Computed), formula,
inputs[{k, v, src}], cur, prior, yoy, avg8, min8, max8, bench{sector, peer1, peer2, sp500, ndx},
pct_vs{same keys}, trend, score{sector, market, reported, normalized, change, na_reason}, why{what,
formula, matters, normal, market, chain[value, benchmark, rule, trend, relative, final]}, src{doc, page,
ext_url, ext_date}, flags[stale|low_conf|oneoff]}. The validator rejects a metric with an unknown key, a
NaN value, value and source both null, a missing why element, a sector score outside 1-10 that is not
"N/A", an "N/A" score without na_reason, a computed value without a formula, or a cat outside the 8.
The narrative is written in English. Everything is
expanded by default (a "collapse all" toggle exists); a sticky table of contents links to every
section; a search box filters metrics. Required sections, in this order:
1. Header and summary strip: company, ticker, quarter, report date, data dates, overall sector score with a gauge, the 5-band label, the secondary market-relative score with its
   coverage ("X of Y metrics"), the lowest category score, the veto flag, the "one-off effect" flag,
   the confidence level, a one-sentence thesis, the 3 best / 3 worst points, the key catalysts and
   the invalidation triggers.
2. Executive dashboard: bar chart of the 8 category scores (sector and market side by side) with
   the change vs. the prior quarter (fundamentals only); a category contribution panel (weight x
   score = points); a "what changed vs. last quarter" table (each metric: delta, arrow, one-line
   reason); score history across quarters per category (only from earlier scorecard notes kept in NotebookLM, else
   "N/A (no history)").
3. Material items and one-offs: a table of every item (amount, % of revenue / |pre-tax income| /
   EPS, recurring or one-off and why, lines affected, tax effect), a "thesis-change" box for a new
   major revenue source (organic or acquired, share of revenue, concentration flag), one waterfall
   per metric (revenue, operating margin, EBITDA, net income, EPS; bars: reported value, one signed
   step per material item - after-tax for net income and EPS - then the normalized value), a
   normalized EPS/FCF row, and the reported vs. normalized score of every affected metric.
4. Full raw data tables A-E exactly as built, every number visible, the source document and page
   for each row; computed columns (QoQ %, YoY %, margins) marked "computed" with the formula.
5. One detailed table per category with EVERY metric: current, prior quarter, same quarter last
   year, 8-quarter average and min/max, sector benchmark, peer 1, peer 2, S&P 500, Nasdaq 100 (N/A unless a dated source URL is supplied), "%
   vs. benchmark" for each (defined in 12.7), trend arrow with the numbers, sector score, market
   score (or "N/A (no benchmark): reason"), reported vs. normalized score, score change, source,
   and stale / low-confidence badges. Under each row an always-visible explanation panel: what the
   metric is; the formula and inputs; why it matters; what is normal for this sector and why this
   company differs; the market comparison; and the full "why this score" chain (value ->
   benchmark and position -> rule and base -> trend -> relative -> final).
6. Sector-metric table: the sector's decisive metrics (names per sector as in the condensed prompt),
   each with value, sourced sector figure or N/A, verdict and reason - no invented thresholds.
7. Leverage and solvency deep dive: each ratio against its bands (conservative / acceptable /
   elevated / danger) drawn on a scale with the company, sector benchmark and market marked, the
   "sector-normal" flag where applicable, the veto status, the -30% EBITDA stress result and the
   debt maturity timeline versus cash and FCF.
8. Valuation deep dive: each multiple against its 5-year mean and +/-1 standard deviation (or "no 5Y
   data"), the sector, both peers, the S&P 500 and the Nasdaq 100, the PEG, and the sentence on what
   the multiple implies about growth.
9. Market risk and market-relative panel: the beta table (S&P 500 and Nasdaq 100, 5Y monthly and 1Y
   daily, R^2, correlation, n, window, descriptive label, which one is scored), peer and sector
   betas, the 2-year maximum drawdown, a scatter plot of stock vs. index returns with the
   regression line, 1M/3M/YTD/1Y return vs. the indices where sourced, the Ke (cost of equity), and the
   explanation of what the beta means for this company.
10. Comparison vs. prior reports: each metric's value and score now vs. the prior quarter vs. the
    year-ago quarter, with the largest improvers and decliners (fundamentals, not restated).
11. Peer and market comparison: the company vs. the sector benchmark, both peers, the S&P 500 and
    the Nasdaq 100 on all key metrics, with a ranking table.
12. Guidance and management track record: guidance vs. actual over 8 quarters, beat rate, tone, quotes.
13. Red flags, opportunities and catalysts (with certainty labels); Bull case, Bear case, what
    would break each, and the qualitative "expectations vs. price" note.
14. Final conclusions: the 14 conclusions of 12.7 - each with a headline, 1-3 cited numbers, the
    sector/market reference, a confidence level with its reason, and what would change it - plus the
    reconciliation with the qualitative conclusion (12.6) and the next-quarter watch list.
15. Assumptions, data quality, methodology and glossary: every number tagged Reported / Computed
    with its source and page; the confidence level; the explicit list of every N/A metric,
    stale benchmark and missing source - visible, never hidden; the full rubric, weights and band
    tables; a glossary of every metric and formula; a collapsible "all
    numbers" section.

Layout: tables sit in a horizontally scrollable wrapper and charts stack below 600px width. Also:
category tabs, sortable columns, a "show only metrics scoring 4 or below" toggle (N/A rows excluded; a separate "show N/A rows" toggle) and a "show only
metrics affected by one-offs" toggle.

### Delivery rules
- Every INPUT number must trace to a source (document + page, or a dated external source);
  computed values show their formula; anything not sourced is N/A.

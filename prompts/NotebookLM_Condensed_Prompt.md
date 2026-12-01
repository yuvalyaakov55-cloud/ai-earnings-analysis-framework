# Condensed NotebookLM Prompt

> **What this is.** The full prompt (`Earnings_Analysis_Prompt.md`, ~52KB) is the MASTER
> specification - it is used for ratios, scoring and the HTML report. NotebookLM cannot take
> that much text, so this file holds a condensed version for the notebook.
>
> **Verified limit:** NotebookLM's chat customization (custom instructions) box accepts up to
> **10,000 characters** (raised from 500 in December 2025, per Google's announcement as reported
> by secondary sources). A per-query / report-prompt limit was NOT found in any official source (a
> third-party site estimates 2,000-4,000 characters per chat query - unverified), so test it
> empirically. The prompt below is 9,659 characters (measured as characters, not bytes), under 10,000,
> leaving room for the ANCHOR line. If a query box rejects the text, paste it into the
> custom-instructions box and send short queries: "Answer only sections 0-3 now", then "sections
> 4-8", then "sections 9-12 and the RAW FIGURES table".
>
> **How to use:** (1) rename sources with quarter labels (CURRENT / PRIOR) and select the current-quarter
> sources with `-s`, plus the prior 10-Qs needed for the 8-quarter trend; (2) fill the ANCHOR line (quarter label, period end, report
> date, 4-5 headline figures from the press release) - this prevents the notebook from silently
> analyzing the prior quarter; (3) replace [Company], [Ticker], [Q_ 20__]; (4) run; (5) diff the
> key numbers against `notebooklm source fulltext` of the 10-Q/press release before trusting any
> figure (NotebookLM drafts have contained wrong cells, invented analyst questions and N/A for
> data that was in the sources). Sector, peer and market benchmarks must come from dated uploaded
> sources - upload the Damodaran industry sheet and a dated S&P 500 aggregate as sources, or the
> benchmark cells will correctly read N/A. The ratios, the 1-10 scores, the beta and the HTML
> report are produced outside NotebookLM (by Claude Code) from verified raw figures.
>
> **Acceptance test (once):** paste the prompt body into a notebook for one finished company and
> check that it obeys the BENCHMARK RULE (no undated numbers) and the quote rule.
>
> Any change to the master prompt must be mirrored here in the same pass.

## Prompt (paste into NotebookLM)
```
ROLE: Objective senior equity analyst. Analyze ONLY the uploaded sources for [Company] ([Ticker]), [Q_ 20__]. Weigh risks and potential equally. Never invent: a figure not in the sources = N/A. Cite source + page for every number. For every ratio you compute show the formula and cited inputs. Markdown tables. End each numeric section with one "VERDICT:" line. Separate organic from acquired growth and GAAP from adjusted. Analyze the CURRENT quarter only (see ANCHOR); older filings are for trend only. Judge every metric against ITS OWN SECTOR first (say in words what is normal and why this company is above/below), then the 2 named peers and the broad market, using ONLY dated figures from the uploaded sources (see BENCHMARK RULE).
ANCHOR: [quarter label | period end | report date | 4-5 headline figures from the press release]

BENCHMARK RULE: Sector, peer, S&P 500 and Nasdaq 100 figures come ONLY from uploaded sources that show a publisher and a date; write each as value (source, date). Never use memory for a benchmark number; if none is sourced write "N/A (no dated benchmark)". Typical sector behavior may be described in words only, tagged [unverified]. A metric with no market-wide equivalent: "N/A (no benchmark: reason)" - keep the sector view. Benchmark older than 9 months: add "(stale)". Own 5Y mean/SD, 10Y Treasury, consensus and short interest also need dated sources, else N/A; figures from the peers' own filings count as dated sources.
0. BUSINESS: how it makes money, product, customers and concentration, moat, TAM (cite), GICS sector, the 2 closest listed peers.
1. SUMMARY: 5-8 sentences - beat/miss/meet vs consensus, biggest change vs prior quarter, provisional rating Excellent/Good/Mixed/Weak/Poor.
2. FINANCIALS: table of the last 8 quarters (QoQ + YoY): revenue, gross/operating/net/EBITDA margin, R&D and SG&A % of revenue, EPS GAAP and non-GAAP, OCF, FCF, capex, SBC, diluted shares. Growth accelerating or decelerating? vs sector benchmark and the 2 peers. Per line: improving/weakening/stable, management's reason, convincing or a justification?
Efficiency: DSO, DIO, DPO, cash conversion cycle (DSO+DIO-DPO), inventory build, deferred-revenue growth, working capital; receivables growth vs revenue growth; capex % of revenue; dilution.
Cash quality: FCF/net income, FCF yield vs 10Y Treasury, accruals (NI-OCF)/avg assets, SBC % of revenue, ROE (DuPont), ROIC vs WACC.
Leverage and liquidity (non-financial cos.; a value exactly on a boundary takes the better band; judge vs sector):
- Net Debt/EBITDA (financial debt + leases - cash; GAAP EBITDA, show adjusted beside; state lease treatment): <1.5x conservative | 1.5-3.0 acceptable | 3-4 elevated | >4 danger; EBITDA<=0 = not meaningful.
- Interest coverage EBIT/interest: >8 | 4-8 | 2-4 | <2 danger (cyclical: <3 = danger). Stress test: EBITDA -30%.
- Quick ratio (cash+securities+receivables)/current liabilities: >1.0 | 0.7-1.0 | <0.7. Current: >1.5 | 1.0-1.5 | <1.0. Flag a wide Current-Quick gap.
- Total liabilities/total assets (also excl. deferred revenue): <40% | 40-60 | 60-80 | >80. Debt/Equity: <0.5 | 0.5-1.5 | >1.5 (N/A if equity<=0).
- Debt maturing in 12 months and in 2-3 years vs cash+FCF; fixed vs floating; refinancing risk.
- Banks/insurers: CET1 or solvency ratio, NIM, efficiency ratio, NPL; REITs: FFO/AFFO, payout; utilities: the bands above, judged vs sector/peers.
- Verdict: Negative if a primary leverage metric (ND/EBITDA, coverage, maturities) is in danger or two are elevated, else Positive/Neutral.
Quality-of-earnings checks: GAAP vs non-GAAP gap and what is added back (SBC, restructuring recurring every quarter?), capitalized costs, changes in estimates/useful lives, revenue recognition changes, customer concentration (>10% of revenue = flag).
3. MATERIAL ITEMS AND ONE-OFFS (mandatory, check before judging any ratio): list everything that changes the picture - one-time gains/losses (asset or business sales, litigation or insurance settlements, impairments, restructuring, debt extinguishment, mark-to-market of investments/warrants/crypto, FX), tax events (valuation-allowance release, deferred-tax revaluation, rate change, one-off benefit/charge), M&A/divestitures/discontinued operations, a major new revenue source or customer, pull-forward or lumpy deals, accounting or non-GAAP definition changes. Per item: amount; % of revenue, of pre-tax income, of EPS; recurring or one-off and why (cite); lines affected. Material = >=2% of revenue OR >=5% of |pre-tax income| OR flagged by management (if |pre-tax| is under 1% of revenue, revenue test only). For each material item show reported vs excluding-the-item ("normalized") revenue, margins, EBITDA, net income, EPS, and the clean run-rate. One sentence: what does the quarter look like without it, and does the headline beat/miss survive? Check what "adjusted" excludes and whether those exclusions recur every quarter.
4. GUIDANCE: next-quarter and full-year vs prior guidance (raised/lowered/unchanged) and vs consensus; conservative or aggressive? Track record over 8 quarters (guided vs actual, beat rate).
5. EARNINGS CALL: explicit vs implicit message, tone (confident/defensive/hesitant), hedging language, analyst questions pressed or dodged, 2-3 short quotes, consistency with the filings, topics management avoided.
6. SEGMENTS AND CONTRACTS: revenue/margin per segment, QoQ/YoY, share of total; new contracts/customers (already in revenue or only future?); backlog/RPO/ARR/NRR where relevant.
7. VALUATION: P/E GAAP, Forward P/E, PEG, EV/EBITDA, EV/Sales, FCF yield, P/B - each: current vs own 5Y mean and +/-1 SD, vs sector benchmark, vs the 2 peers, vs the S&P 500 (and Nasdaq 100 for tech/growth), with the reason (growth, margin, risk, cyclicality) it is cheap or expensive.
8. SENTIMENT AND CAPITAL: stock reaction vs size of beat/miss; consensus distribution and revisions (not price-target upside as proof); insiders (Form 4), institutions (13F), short interest; buybacks vs SBC (net share count, net buyback yield), dilution.
9. RED FLAGS: accounting or non-GAAP changes, unexplained expense growth, liquidity/leverage deterioration, litigation, one-offs masking profitability, insider selling.
10. OPPORTUNITIES: catalysts for the next 12 months with certainty (confirmed/expected/speculative).
11. NEXT-QUARTER WATCH LIST: metric | last | guided/expected | level that would break the bull or bear thesis.
12. SYNTHESIS: table - financial performance, cash-flow quality, leverage and solvency, guidance, management credibility, business momentum, valuation, sentiment, risk vs potential: Positive/Negative/Mixed + 1-2 sentences each. Bull case paragraph; Bear case paragraph; what would break each; trajectory vs prior quarter (and its pace); expectations vs price (reaction vs beat/miss; what the multiple implies vs actual growth); final conclusion + confidence High/Medium/Low (lower if sources conflict or are missing); 3 best and 3 worst points. Analysis only, not investment advice.
LAST (before the table): list expected documents/data that are missing from the sources.
MANDATORY: end the answer with the RAW FIGURES TABLE.
SECTOR METRICS (names only; show value vs sourced sector figure, else N/A; never invent a threshold): SaaS: NRR, RPO/cRPO growth, Rule of 40, SBC % revenue, gross margin. Semis/hardware: gross margin, inventory days, book-to-bill, top-customer share, R&D %. Biotech: cash runway months, quarterly burn, milestone dates, royalty revenue, dilution. Banks/insurers: NIM, efficiency ratio, CET1, net charge-offs, reserve coverage, ROTCE, combined ratio (Net Debt/EBITDA and Liabilities/Assets = N/A). REITs: FFO/AFFO per share, AFFO payout, same-store NOI, occupancy, maturity wall. Pre-revenue: cash, burn, runway, milestones, grants, dilution.
SCORING NOTES (labels only; numeric scores are produced outside NotebookLM): leverage bands apply to EVERY leverage ratio: conservative | acceptable | elevated | danger. Net cash = conservative; EBITDA at or below 0 with net debt = "not meaningful". Danger in any sector: interest coverage under 2x; debt due within 12 months above cash plus 12-month FCF. Trend = change of at least 2% of the metric's own value versus prior quarter AND the 8-quarter average (the 8 quarters ending with the current).
NORMALIZING: tax-effect only net income, EPS and FCF if cash (operating margin and EBITDA are pre-tax) at the US 21% statutory rate unless the filing gives the tax amount. Gains are removed in the normalized view (except a recurring item); a loss only if the filing calls it non-recurring; an item in 3 or more of the last 8 quarters is recurring and is NOT removed. A new revenue source: organic or acquired, share of revenue, customer share above 10%. Show reported vs normalized for revenue, operating margin, EBITDA, net income, EPS, and whether the beat/miss survives.
QUOTES: only verbatim from the transcript with speaker and page, else "not in sources". Beta: write "N/A here" (computed outside).
RAW FIGURES TABLE (append at the end, raw reported figures only, no ratios; current quarter | prior quarter | year-ago quarter | source+page; N/A if absent): revenue, COGS, gross profit, R&D, SG&A, operating income, pre-tax income, income tax, net income, diluted EPS (GAAP and non-GAAP), D&A, SBC, interest expense, OCF, capex, cash and securities, receivables, inventory, payables, current assets, current liabilities, short-term debt, long-term debt, lease liabilities, deferred revenue, total assets, total liabilities, equity, diluted shares, period-end shares, debt due within 12 months, buyback shares, dividends, buybacks, units/currency.
Respond in English.
```

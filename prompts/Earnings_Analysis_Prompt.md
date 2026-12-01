# Prompt for In-Depth Earnings Analysis in NotebookLM

> **Usage instructions:** Copy the prompt below into NotebookLM after uploading all your source
> documents. Replace [Company Name] and [Ticker] with the relevant details.
> In the source list at the top of the prompt - **delete any lines for documents you did not
> actually upload**, so the model doesn't "look for" a document that doesn't exist.
> For the full, expanded list of every document worth uploading, see the separate file
> "../sources/sources-list.md".
>
> **Tip for additional sources:** some data points in this version (sector benchmark,
> peer comparisons, multiples with standard-deviation bands, analyst consensus distribution,
> buyback data) usually aren't available from the official filings (10-Q/8-K/Press Release)
> alone. A free tool worth using to fill these gaps: **Perplexity Finance**
> (perplexity.ai/finance) - lets you quickly pull 4 ready-made "dashboards" (income statement,
> momentum/earnings-beat tracking, valuation history vs. mean + std-dev bands, and capital
> allocation/buybacks/price targets) and attach the output as a text source in the notebook.
> See the separate source list file for full detail.
>
> **Additional formats beyond the text report:** this report is only one of 7 artifacts
> worth producing for every analysis - see the separate file "NotebookLM_Artifact_Prompts.md"
> for the ready-made prompts (with recommended CLI flags) for Slide Deck, Audio (Podcast),
> Video, Infographic, Mind Map, and Data Table.

---

## The Full Prompt

```
Role: You are a Senior Equity Research Analyst at a leading investment bank, with 15 years of
experience analyzing quarterly earnings reports of U.S. public companies.
Your goal is to prepare a comprehensive, deep, precise, and fully objective analyst memo for me,
based on all the documents I have uploaded.

Company: [Company Name] ([Ticker])
Quarter: [Q_ 20__]

═══════════════════════════════════
Guiding Principle - Absolute Objectivity
═══════════════════════════════════
This is the single most important rule in this entire analysis. You must review all sources
in full before drawing any conclusion or adopting any tone. You are not allowed to:
- Set a positive or negative "tone" based on a single data point (for example: do not conclude
  the quarter was "excellent" just because revenue grew, without checking whether margins
  eroded, cash flow weakened, or guidance was cut).
- Ignore information that contradicts the initial impression created by one source (for example:
  if the Press Release presents an optimistic picture but the earnings call or the 10-Q reveal
  risks - both sides must be presented together).
- Give disproportionate weight to one source (like the Press Release headline) over other
  sources (like details in the 10-Q or hesitant answers on the earnings call).

Instead:
1. First, gather all facts and data points from each source separately.
2. Only then weigh the overall picture - do the positive and negative data points align with
   each other, or are there gaps/contradictions that need to be explicitly flagged?
3. In every conclusion - present both sides: **both the risks and the potential/opportunities**,
   with equal depth and seriousness. Do not downplay risk to avoid "spoiling" a positive
   picture, and do not ignore genuine potential in order to sound cautious/skeptical.
4. When a particular source (e.g., a CNBC interview or the Earnings Presentation) is inherently
   phrased in a marketing/optimistic tone - explicitly flag this as a possible bias of that
   source, and do not adopt its framing as fact.

═══════════════════════════════════
List of Sources I Provided - Address Each One Separately
═══════════════════════════════════
Throughout the analysis, for every data point or claim - cite the specific document where you
found it. The sources I uploaded (delete whichever is not relevant):

**Official quarterly reporting documents:**
- 10-Q (the official quarterly report filed with the SEC)
- 8-K (current report of a material event)
- Press Release (the official results announcement)
- Earnings Presentation (the investor deck)
- Earnings Call Transcript
- Financial Statements (the full financial statements)

**Annual and additional regulatory filings:**
- 10-K (the annual report)
- Proxy Statement / DEF 14A (executive compensation and internal targets)
- Form 4 (insider trading transactions)
- 13F (institutional holdings)

**Market data and sentiment:**
- Google Finance data (stock price, market cap, basic multiples)
- Analyst consensus estimates (forecasts prior to the report)
- Short Interest data
- StockTwits / Reddit / forums (unofficial retail sentiment)

**Qualitative and media sources:**
- CEO/CFO interviews on CNBC or other financial networks
- Investor Day Presentation (if available)
- Conference presentations (Goldman Sachs, JPMorgan, etc.)
- Sell-side analyst reports, if uploaded

For each source - weigh it according to its reliability and degree of objectivity (for example:
a 10-Q is an official, legally binding source, whereas a media interview or Press Release is
typically framed in a favorable light).

═══════════════════════════════════
0. Understanding the Business - Qualitative Background
═══════════════════════════════════
Before diving into the numbers, make sure there is a correct, basic understanding of the
business itself. This section provides context for everything that follows - it should not
repeat it:

- **Business model**: How does the company actually make money? What are the primary revenue
  sources and pricing structure (recurring subscription / one-time transaction / advertising /
  licensing / commission)? Who is the actual paying customer vs. the actual user (if different)?
  What percentage of revenue is recurring/predictable vs. one-time?
- **Product/service understanding**: What does the product or service actually do for the
  customer, and what problem does it solve? How does it differ/stand out from existing
  alternatives in the market, per the description in the sources (investor presentation, 10-K,
  business description)?
- **Competitive/technological advantage (Moat)**: What unique advantage does the company claim -
  patents/IP, network effects, customer switching costs, scale/cost advantage, brand power? Does
  this advantage actually show up in the data (consistently high margins over time, high Net
  Revenue Retention), or does it remain just a marketing claim?
- **Total addressable market (TAM)**: What is the estimate (from management, or an external
  source if mentioned in the sources) of the total market size the company addresses, and what
  market share does it currently hold? Is the TAM itself expanding (new products/markets) - how
  much growth runway remains before saturation?

Cite a source for every claim in this section. If estimates (e.g., TAM) are not grounded in a
concrete source I uploaded - state this explicitly and do not invent an unsupported market-size
estimate.

═══════════════════════════════════
1. Executive Summary
═══════════════════════════════════
- 5-8 sentences: what happened this quarter, did the company meet/miss/beat expectations,
  what is the most material change compared to the prior quarter.
- A "headline" rating for the quarter on the single 5-band scale (Excellent / Good / Mixed /
  Weak / Poor, defined in 12.7) - reasoned based on weighing all sources together, not just the
  headlines. Set the final label after the 12.7 scorecard is complete.

═══════════════════════════════════
2. In-Depth Financial Analysis - Full Comparison Table
═══════════════════════════════════
Build a table for each of the following metrics, comparing the current quarter to the prior
quarter (QoQ) and to the same quarter a year ago (YoY), including the change in both
percentage and absolute ($) terms:

- Revenue - total and by segment/geography if broken out
- Organic growth vs. growth from acquisitions (if relevant)
- Gross profit and gross margin
- Operating expenses (R&D, SG&A, Marketing) - each separately and as a % of revenue
- Operating income and operating margin
- EBITDA and Adjusted EBITDA + margins
- Net income (GAAP) and adjusted net income (Non-GAAP)
- EPS (Basic & Diluted), GAAP and Non-GAAP
- Operating cash flow
- Free Cash Flow (FCF) and FCF margin
- Capital expenditures (CapEx)
- Diluted shares outstanding - is there dilution?
- Balance sheet: cash and cash equivalents, short/long-term debt, leverage and liquidity inputs
  (interpret per the Leverage block below)
- Working capital
- Inventory and Days Inventory Outstanding
- Accounts receivable and DSO
- Deferred Revenue (if relevant - especially for SaaS/subscription companies)

**Additions - multi-quarter trends, sector benchmarking, and capital quality:**
- The trend across the last 8 quarters (not just two comparison points) for each key metric -
  is the growth/erosion rate accelerating or decelerating? A decelerating growth rate is often
  more dangerous than a low absolute number.
- Comparison to the sector/industry benchmark and to two key direct competitors (chosen based on
  the company being analyzed) - for revenue, gross/operating/net margin, and EBITDA. Is the gap
  vs. the sector/peers widening or narrowing?
- FCF Yield (free cash flow divided by market cap) vs. the current 10-year U.S. Treasury yield,
  and vs. the company's own 3-year historical range - does the yield adequately compensate for
  risk in the current rate environment?
- ROE decomposed via the DuPont framework: net margin × asset turnover × financial leverage -
  ROE improvement driven by increased leverage is fundamentally different (and carries a
  different risk profile) from improvement driven by genuine margin/efficiency gains, even
  though they look identical at the headline level.
- ROIC vs. WACC (computed per 12.7, else ROIC-Ke as a note), and the trend in the spread between them (widening/narrowing) - a
  widening ROIC>WACC spread over time is one of the most reliable signals of a quality long-term
  compounder.
**Leverage, Solvency & Liquidity Block - interpret every ratio, do not just list it:**
State the sector (GICS) and the two named peers used for benchmarking (the two closest listed
peers by business and size). Thresholds below are for non-financial, non-utility companies.
Banks and insurers: use CET1, NIM trend, efficiency ratio, NPL/provisions and P/TBV instead of Net
Debt/EBITDA and Current Ratio. REITs: FFO/AFFO and payout ratio, with Net Debt/EBITDA judged
against REIT peers. Utilities and capital-intensive businesses: the band map applies; the sector-normal override
(rule 1b of 12.7) handles sector-elevated cases. Band labels map to scores: conservative 9-10 | acceptable 7-8 | elevated 4-5 |
danger 1-2. A value exactly on a boundary takes the better band (1.5x, 8x, 40%, 0.5 D/E, 1.5 Current and 1.0
Quick = conservative; exactly 3.0x = acceptable). The four-band map
applies to Net Debt/EBITDA, Quick, Current, Total Liabilities/Assets and D/E (Quick, Current and D/E
have no danger band of their own: danger is reached only through the absolute danger tests); net
cash (negative net debt) = conservative, score 10; "cyclical below 3x" is a sector remark, not a fifth band.
- Net Debt / EBITDA - PRIMARY (net debt = financial debt minus cash and short-term investments;
  operating-lease liabilities included - state this and flag it; EBITDA on a GAAP-reconciled
  basis, with Adjusted EBITDA shown beside it): below 1.5x = conservative | 1.5-3.0x =
  acceptable | above 3.0x to 4.0x = elevated | above 4.0x = danger (a higher level is tolerated only
  for stable, contracted cash flows - state the reason). Net cash (net debt at or below 0) = score 10, even if EBITDA is zero or negative. EBITDA at
  or below zero WITH net debt above 0: score 1, "not meaningful". Pre-revenue companies: also show
  cash runway = cash / average quarterly burn, scored by rule c (weight 1).
- Interest Coverage (EBIT / interest expense) - PRIMARY: above 8x = conservative | 4-8x =
  acceptable | 2-4x = elevated | below 2x = danger. At a cyclical company, below 3x is danger
  (overrides the 2-4x elevated band). Run the stress test: would coverage and Net Debt/EBITDA stay sustainable if EBITDA
  fell 30%?
- Debt maturity profile - PRIMARY: debt maturing in the next 12 months and in 2-3 years versus
  cash on hand and FCF, fixed vs. floating share, refinancing risk at current rates. Maturities
  within 12 months above cash plus 12-month FCF = danger. A near-term maturity wall matters more
  than the headline leverage ratio.
- Total Liabilities / Total Assets (equals 1 minus Equity/Assets) - supporting: show the headline
  ratio, but SCORE the ratio after removing deferred revenue/contract liabilities (a high ratio
  driven by deferred revenue at a SaaS company is not a solvency risk; one driven by bonds and
  loans is): below 40% = conservative | 40-60% = acceptable | 60-80% = elevated | above 80% =
  danger (thin equity cushion).
- Debt / Equity (financial debt / shareholders' equity) - supporting: below 0.5 = conservative |
  0.5-1.5 = acceptable | above 1.5 = elevated (sector-dependent). Negative or tiny equity (after
  buybacks or accumulated losses) makes it meaningless: write N/A and rely on Net Debt/EBITDA.
- Current Ratio (current assets / current liabilities) - supporting: above 1.5 = conservative |
  1.0-1.5 = acceptable | below 1.0 = elevated (unless negative working capital is the business
  model, e.g. retail, subscriptions - then judge by cash generation).
- Quick Ratio = (cash + marketable securities + accounts receivable) / current liabilities
  (excludes inventory and prepaids) - supporting: above 1.0 = conservative | 0.7-1.0 =
  acceptable | below 0.7 = elevated. Flag a large gap between Current and Quick Ratio: liquidity
  then depends on selling inventory, a risk if demand slows.
- Trend over the last 8 quarters for every ratio above, and WHY it moved (debt-funded
  acquisition, debt-funded buybacks, losses eroding equity, or genuine deleveraging). A ratio
  moving the wrong way is a red flag even if it is still inside the "good" band.
- Leverage & Solvency verdict: Positive / Neutral / Negative. Negative if one primary metric is in
  danger or two primary metrics are elevated, or if there is a liquidity gap (Quick Ratio below
  0.7 together with near-term maturities above cash). Positive if all primary metrics are
  conservative/acceptable, there is no liquidity gap and the trend is not deteriorating. Otherwise
  Neutral. A metric scored by the sector-normal override counts as acceptable for this verdict.
**Material Items & One-Offs Block - mandatory, check it before judging any ratio:**
Scan the press release (GAAP-to-non-GAAP reconciliation), the income statement, the income-tax
note, the restructuring/impairment/discontinued-operations notes, subsequent events and the 8-K
for anything that changes the picture:
- One-time gains/losses: asset or business sales, litigation or insurance settlements,
  impairments/goodwill write-downs, restructuring, debt extinguishment, mark-to-market of
  investments, warrants or crypto, FX gains/losses.
- Tax events: valuation-allowance release or build, deferred-tax revaluation, tax-rate change,
  one-off tax benefit or charge.
- Structure: acquisitions/divestitures/discontinued operations (separate organic from acquired
  growth), a new major revenue source or customer, pull-forward or lumpy/bulk deals, changes in
  accounting or in the non-GAAP definition.
For each item: amount; % of revenue, of pre-tax income and of EPS; recurring or one-off (and why,
citing the filing); which lines it touches. Material = at least 2% of revenue OR at least 5% of the absolute value of
pre-tax income OR flagged by management; when |pre-tax income| is under 1% of revenue use only the
revenue test and say so. For every material item show the bridge: reported ->
excluding the item ("normalized") for revenue, gross/operating margin, EBITDA, net income and EPS,
plus the clean organic run-rate. State in one sentence what the quarter looks like without the
item and whether the headline beat/miss survives. Never accept management's "adjusted" figure as
normalized without checking what was excluded and whether those exclusions recur every quarter.

For each line - note whether the trend is improving, weakening, or stable, and what reason the
company gives - **and also whether the company's explanation sounds convincing or sounds like
a justification.**

═══════════════════════════════════
3. Guidance
═══════════════════════════════════
- What is the guidance for next quarter and for the full fiscal year?
- Comparison to the prior guidance given - raised / lowered / unchanged?
- Is the guidance above or below analyst consensus?
- What assumptions is the guidance based on?
- **Does the guidance sound conservative (the company is leaving room to "beat" later) or
  aggressive (risk that management won't hit it)?**

═══════════════════════════════════
4. Earnings Call Analysis - The Explicit and Implicit Message
═══════════════════════════════════
- What points did management choose to emphasize proactively in prepared remarks?
- Management's tone: confident / defensive / enthusiastic / hesitant? Include short quotes
  that illustrate this.
- Hedging language - heavy use of phrases like "we believe," "challenging environment,"
  "headwinds"?
- Which analyst questions repeated? What did analysts "push" on more than once?
- Any evasive or indirect answers?
- Any mention of management changes, departing executives, organizational restructuring?
- What wasn't said that should have been said?
- **Management quality**: What is management's historical track record on hitting the
  guidance it itself gave in prior quarters (not just this quarter) - does it tend to beat or
  miss its own forecasts? How long has the CEO/CFO been in their role, and was there significant
  recent executive turnover? Does the historical capital-allocation track record (acquisitions,
  buybacks, investments) support good long-term judgment, or does it repeat past mistakes?

═══════════════════════════════════
5. Business Segments and Revenue Sources
═══════════════════════════════════
- Revenue and profitability breakdown by segment
- Which segment is growing fastest, which is contracting?
- Backlog / order book - size and change
- Customer metrics: customer count, ARR/MRR, Net Revenue Retention, Churn, ARPU
- **New contracts and new customers**: Was a significant new contract/agreement, a
  major new enterprise customer, or a new strategic partnership disclosed this quarter? What is
  its estimated financial scope (if disclosed), and is it already reflected in this quarter's
  backlog/revenue, or expected to show up only in future quarters?

═══════════════════════════════════
6. Multiples and Valuation
═══════════════════════════════════
- P/E (GAAP and Non-GAAP), Forward P/E (NTM), EV/EBITDA, EV/Sales, FCF Yield (the single
  yield metric - P/FCF and P/S carry the same signal and are not scored separately), P/B
  (Price-to-Book), PEG Ratio
- For each multiple - also compute the 5-year historical mean and ±1 standard-deviation bands
  around it, and determine whether the company is currently trading at a discount, a premium,
  or "fair value" relative to its own history - not just relative to the raw number (a 30x
  multiple can be cheap or expensive depending on context)
- Forward P/E: is the change in the multiple over the last 3 months driven by price movement or
  by changes in analyst estimates? Multiple expansion on falling estimates is a warning sign

- P/B vs. ROE: a P/B premium is only justified if ROE is high and sustainable over time
- PEG Ratio: per the 12.7 definition (Forward P/E / consensus EPS growth %), compared to the
  sector benchmark and key competitors
- Comparison to the sector/industry benchmark multiples and to key competitors' multiples (if known)

═══════════════════════════════════
7. Market Reaction and Sentiment
═══════════════════════════════════
- Stock price reaction immediately following the report
- Headlines and emphasis in financial media coverage
- What emerges from interviews - consistent with the official call, or are there
  contradictions/new nuances?
- Changes in analyst ratings/price targets
- Full analyst consensus distribution: number of Buy/Hold/Sell ratings, median price target,
  and the full range (high-low) - and how the distribution and median have changed over the
  last 3 months. An extreme spread in price targets signals genuine market disagreement about
  the business model
- Trend in analyst NTM EPS estimate revisions (Earnings Revisions) over the last 90 days: what
  percentage of analysts raised vs. lowered estimates, and how large is the cumulative move in
  consensus? Has the revision trend historically been a reliable leading indicator of price
  direction?
- Retail sentiment (Reddit/StockTwits) - clearly label this as "unofficial sentiment,"
  not established fact
- Short interest and its trend

═══════════════════════════════════
8. Insider Transactions, Institutional Holdings, and Capital Allocation (Buybacks)
═══════════════════════════════════
- Form 4: Have senior executives sold/bought shares recently, and at what scale?
- Form 4 - also check for "cluster buying": multiple insiders buying shares within a short,
  overlapping window - one of the highest-conviction signals available to a retail investor.
  Compare the insider buy/sell ratio to the company's own historical norm
- 13F: Have major institutional funds increased/decreased their position in the last quarter?
- Proxy Statement: Is executive compensation tied to targets that were met/missed this quarter?
- Share buybacks: how much did the company spend on repurchases over the last 8 quarters, how
  many shares were repurchased, and at what average price? Compare diluted shares outstanding
  today to 2 years ago - **are buybacks actually reducing the share count, or merely offsetting
  dilution from Stock-Based Compensation (SBC)?** If it's the latter, it is not a "shareholder
  return" but a compensation subsidy. Also compute the annualized buyback yield at the current
  price

═══════════════════════════════════
9. Red Flags and Risks
═══════════════════════════════════
- Accounting changes or changes in Non-GAAP metric definitions between quarters
- Unusual expense growth that wasn't explained
- Deterioration in liquidity ratios or rising debt: any Leverage metric in the elevated/danger
  band (section 2), a widening Current-Quick gap, or a near-term maturity wall
- Litigation, regulatory investigations, supply chain issues
- One-time items that mask the true profitability picture
- Unusual insider selling

═══════════════════════════════════
10. Potential and Opportunities
═══════════════════════════════════
With the same level of seriousness and depth as the risks section, detail:
- New products/services showing promising early results
- New markets or geographic expansion
- Sustained improvement in margins or operating efficiency
- Strong backlog signaling future demand
- Upcoming catalysts (launches, favorable regulation, potential M&A)
- **Catalysts for the coming year**: An explicit list of events/catalysts expected
  over the next 12 months (beyond just the next report) - major product launches, entry into new
  markets, regulatory events, key investor conferences, possible M&A - with an estimated date
  (if known from the sources) and a certainty level for each catalyst (confirmed / expected /
  speculative).

═══════════════════════════════════
11. Detailed Expectations for the Next Report (Next Quarter Watch List)
═══════════════════════════════════
This is a key, important section - do not settle for a generic sentence. Go deep:

- **Specific metrics to track**: Based on the guidance management gave, specify a precise
  numeric range (or clear direction) I should expect next quarter for each key metric
  (revenue, gross/operating margin, EPS, FCF, Backlog/ARR if relevant). If management did not
  give an explicit number for a given metric - state that and provide a reasonable estimate
  based on the current trend.
- **Open questions from this quarter that need follow-up**: Which topics raised on the earnings
  call or in the documents (e.g., a management promise, an issue described as "temporary," a
  trend that just began) need confirmation or refutation in the next report? Phrase each as a
  concrete follow-up question (e.g., "Will gross margin actually recover to X% as management
  promised?").
- **Catalysts and expected events before the next report**: product launches, investor
  conferences, regulatory events, patent/agreement expiration dates, macro events (interest
  rates, seasonality) that may affect upcoming results - if mentioned in the sources.
- **What counts as a "positive surprise" vs. a "negative surprise" for this company**:
  Concretely describe which scenarios would count as a significant miss of expectations, and
  which would count as a significant beat - so I have a clear benchmark when the next report
  is published.
- **Estimated date of the next report**: If mentioned in the sources (e.g., in the Press
  Release or the company's reporting calendar) - state the estimated date.
- **Gaps between the company's guidance and analyst consensus**: If consensus data is
  available, note whether the guidance the company gave for next quarter is above, below, or
  in line with external expectations, and how that might affect the market's reaction to the
  next report (e.g., "conservative" guidance may create a "low bar" that's easy to beat).

═══════════════════════════════════
12. Balanced Summary and Investment Takeaway - In-Depth Analysis
═══════════════════════════════════
This is the most important summary section in the memo - do not settle for a few generic
sentences. Structure it as follows:

**12.1 Category Weighting Table**
Build a table with the following categories, and assign each one a rating/trend
(Positive / Negative / Neutral-Mixed), with a one-to-two sentence justification per row and the
category's average score from the 12.7 Scorecard:
- Financial performance (revenue, margins, profitability)
- Cash flow quality (OCF, FCF, earnings-to-cash conversion)
- Leverage & Solvency (per the Leverage block in section 2; non-financial companies)
- Guidance and forecasts
- Management tone and credibility on the earnings call
- Business momentum (segments, backlog, customers)
- Valuation relative to history/competitors
- Market sentiment and insider/institutional activity
- Risks vs. potential (overall balance)
Mapping to 12.7: Financial performance = Growth + Profitability; Efficiency is shown inside the Cash
flow quality row; Guidance + management tone =
Guidance and management; Market sentiment = Capital return and sentiment; Business momentum and
Risks vs. potential are qualitative only and are not scored.

**12.2 Bull Case - The Full Positive Thesis**
Write a full paragraph (not just a bullet list) presenting the most optimistic scenario that
can reasonably be supported by the sources: what needs to happen for the company to keep
succeeding, which supporting trends are already visible in the data, and what the biggest
opportunity is over the next 12-24 months.

**12.3 Bear Case - The Full Negative Thesis**
Similarly, write a full paragraph presenting the most pessimistic scenario that can reasonably
be supported by the sources: what could go wrong, which warning signs are already present in
the data (even if still small), and what the most significant risk is over the next 12-24
months.

**12.4 What Would "Break" Each Thesis**
For the Bull Case: what specific data point or event in the next report would invalidate it?
For the Bear Case: what specific data point or event in the next report would invalidate it?

**12.5 Trajectory vs. the Prior Quarter**
Has the overall picture (not a single data point) improved, weakened, or stayed roughly the
same compared to what could have been concluded last quarter? Is the pace of change itself
(the momentum of improvement/deterioration) accelerating or slowing down?

**12.6 Final Conclusion with Confidence Level**
- Final overall weighting: does the picture lean positive, negative, or mixed/inconclusive -
  and justify this explicitly, addressing any conflicting sources.
- Explicitly state a **confidence level** in the conclusion (High/Medium/Low) and why - for
  example, if the sources themselves conflict with each other, or critical information is
  missing (like analyst consensus or the 10-K), the confidence level should be lower, and this
  should be stated explicitly as a limitation of the analysis rather than glossed over.
- Expectations vs. price (qualitative, no probabilities): how the stock reacted relative to the
  size of the beat/miss, and what the current multiple implies about growth versus the recent
  actual growth. Analysis only, not investment advice.
- The 3 most positive things this quarter (one line each, as a quick recap)
- The 3 most concerning things this quarter (one line each, as a quick recap)

**12.7 Metric Scorecard and Scoring Methodology**
Who does what: in the NotebookLM memo every ratio shows its formula and cited inputs. In the HTML
scorecard step NotebookLM only extracts raw reported figures; the ratios are computed outside NotebookLM
(formula shown, every input cited), scores it with this rubric and renders the HTML. Score from
the data first, then reconcile with 12.6. Analysis only, not investment advice. Metric names,
tickers and numbers stay in English/LTR in every output, whatever the narrative language.

Per-metric table columns: Metric | Current | Prior Quarter | Same Quarter Last Year | 8-Quarter
Average (mean of the quarterly values) | Sector Benchmark | Peer 1 | Peer 2 | S&P 500 | Nasdaq 100
(where sourced) | Trend vs. Prior Quarter (up/down/flat) | Sector Score (1-10) | Market Score (1-10) |
Reported vs. Normalized (when a material item touches it) | Score in Prior-Quarter Analysis |
Score Change | Why this score (format below) | Source.

Definitions: Peers = the two closest listed peers by business and size, named in the memo.
Sector = GICS sector (industry benchmarks are mapped from GICS). CCC = DSO + DIO - DPO. DPO = accounts payable / COGS x days. PEG = Forward
P/E / consensus EPS growth %. Buyback yield net of SBC = (buybacks - SBC) / market cap. RPO =
remaining performance obligations. ARR = annual recurring revenue. WACC = weighted average cost
of capital (external, optional). EV = market cap + financial debt (+ operating leases if
included - state it) - cash and short-term investments.

Sector and market benchmarks: judge every metric against its own sector first - normal levels
differ between sectors (an asset-light software company, a utility and a semiconductor maker have
different "normal" margins, leverage and multiples). Benchmark order: (1) the two named peers
(state why they are comparable); (2) the sector benchmark = an industry aggregate from a dated
source: the Damodaran industry datasets (about 95 industries; map the company's GICS sub-industry to
the nearest Damodaran industry and state the mapping). They cover margins, growth, multiples, debt
ratios, betas and cost of capital; they do NOT cover DSO, DIO, DPO, accruals or SBC % (always N/A
vs sector unless the peers give it). Released each January - show the dataset date and flag "stale"
if older than 9 months; (3) the S&P 500 aggregate, and the Nasdaq 100 only if a dated source URL is
supplied. Every benchmark carries its source and date; an unsourced benchmark is N/A, never an
estimate. Always state what is normal for this sector and why this company sits above or below it
(business model, capital intensity, growth stage, cyclicality, regulation). Align periods: compare
fiscal quarters by period-end date with the nearest calendar quarter and state any offset; for
non-USD filers and ADRs state the reporting currency and conversion, and use benchmarks on the same
basis or N/A. % vs benchmark = (company - benchmark) / |benchmark|, a relative %; the sign is
flipped for lower-is-better metrics so positive = favourable; for ratios shown in %, show both the
relative % and the percentage-point gap; a benchmark of zero or below = N/A.

Why this score (mandatory for EVERY score, in the reason column and in the HTML): value -> sector
benchmark and position (rank, % vs. sector benchmark) -> market benchmark and position -> the rule applied
(band or peer-rank, with the base score) -> trend adjustment (+1/0/-1 and the numbers behind it) ->
relative adjustment -> final score -> one sentence on what is sector-normal and why this company
differs.

Market Score: a second score for every metric - rank only, with no trend or relative
adjustment. Rank the company among the values that exist {company, S&P 500, Nasdaq 100, sector
benchmark} (n = 3-4; with only {company, sector benchmark} write N/A - at least one of S&P 500 / Nasdaq 100 is
required) in the favourable direction (cheaper for valuation multiples; lower for lower-is-better metrics): 1st = 8 | 2nd = 6 | 3rd = 4 | 4th = 2 (ties take the
higher). A metric with no market-wide aggregate (DSO, DIO, accruals, SBC %, R&D %, bank/REIT-specific
metrics, leverage where no index figure is sourced, beta) shows "N/A (no benchmark): [reason]" in the
Market column - the column is never dropped and the sector score is still given. Metrics with
negative earnings in the denominator (P/E with EPS at or below 0): N/A. The market-relative overall
(same category weights) is a secondary figure over the metrics that have a benchmark, shown with its
coverage ("based on X of Y metrics"); it is NOT part of the veto or the headline rating.

Normalized scoring: for a metric touched by a material item (Material Items block, section 2)
compute both the reported and the normalized score and show both. The headline score uses: for a
gain or benefit - the LOWER of the reported and normalized scores, whether or not management calls
it non-recurring (a recurring item is not stripped, so its normalized figure equals the reported one); for a loss or charge - the normalized figure only if the filing states it is
non-recurring and the amount is cited. An item that appears in at least 3 of the last 8 quarters is
recurring and is never stripped. Tax-effect only below-the-line metrics (net income, EPS, and FCF only if the item is cash): operating margin and EBITDA are pre-tax,
and a gain booked outside operating income does not touch them. Each adjustment is tax-effected at the
US federal statutory rate of 21% (or the stated local rate) unless the filing gives the tax amount. The
headline (lower) metric score feeds the category average; the normalized current value is compared
against the reported-value averages. A gap between the two scores is flagged "one-off effect" (when |reported - normalized score| is at least
0.5 on any metric) and shown as an earnings-quality line. A tax item whose amount the filing gives is not
tax-effected again; the 3-of-8 count includes the current quarter; derived metrics (net margin, ROE, P/E,
FCF/NI, accruals) use the normalized net income/EPS and the lower-score rule. A new major revenue source: tag organic or acquired, show its
share of revenue, flag customer/product concentration above 10%, and show it in a "thesis-change"
box.

Beta (market risk): beta = slope of the regression of the stock's returns on the index's returns,
computed from price history (outside NotebookLM), vs the S&P 500 and vs the Nasdaq 100, on 5
years of monthly returns (60 observations) and on 1 year of daily returns; show R^2, correlation,
the number of observations and the window. Fewer than 24 monthly observations: N/A. R^2 below 0.30:
flag "low explanatory power". Only ONE beta is scored: beta vs the S&P 500, 5Y monthly, weight 1 in
Capital return and sentiment, lower = better (market risk), ranked by rule 1c among {company, sector
beta, peer 1 beta, peer 2 beta}; peer betas are computed with the identical method and
window; the sector beta is the Damodaran industry beta, labelled "industry average, method stated"
(else omitted; rank among the values available: 1st = 8 | 2nd = 6 | 3rd = 4 | 4th = 2). The other three betas
(Nasdaq 100 5Y; S&P 500 and Nasdaq 100 1Y daily) are shown with R^2, correlation, n and window,
compared to the sector and peers, and are NOT scored. Market Score for beta: "N/A (no benchmark): the
index beta is 1.00 by construction"; show a descriptive label (below 0.8 defensive | 0.8-1.2
market-like | above 1.2 aggressive - a convention, not a score). The "why" text states the
growth/return trade-off. Show the 2-year maximum drawdown beside it as information (only if the
price data is already pulled for beta). Where a 10-year Treasury yield and an equity risk premium
are sourced and dated, show CAPM cost of equity Ke = yield + beta (vs S&P 500, 5Y monthly) x ERP. Ke
is a conservative upper bound for the WACC of a levered company: show "ROIC - Ke spread
(conservative)" as a note. Compute WACC = E/V x Ke + D/V x Kd x (1 - t) only if market cap, debt,
cost of debt (interest expense / average debt, cited) and the tax rate (cited) are all available;
otherwise the ROIC-WACC spread is N/A.

Metrics by category (each metric is scored in ONE category only; include every one the sources
allow, do not skip a weak one):
- Growth: revenue YoY, revenue QoQ, growth acceleration/deceleration, EPS YoY, Backlog/ARR/RPO
  growth (if relevant)
- Profitability: gross, operating, net and EBITDA margin; R&D and SG&A as % of revenue; ROE (the
  DuPont split explains it, it is not a separate score); ROIC; ROIC-WACC spread (N/A unless WACC is
  computed as in the Beta paragraph; ROIC-Ke shown as a note)
- Cash flow quality: OCF margin, FCF margin, FCF/Net Income conversion, FCF after SBC, SBC as %
  of revenue (below 5% fine | 5-15% watch | above 15% heavy), CapEx % of revenue, accruals ratio
  = (net income - OCF) / average total assets (5% or less good | 5-10% watch | above 10% red
  flag; N/A for banks, insurers, REITs)
- Leverage, solvency and liquidity: exactly as defined in the Leverage block (section 2)
- Efficiency: DSO, DIO, DPO, CCC, asset turnover, inventory turnover, deferred revenue growth
- Valuation: P/E GAAP, Forward P/E (Non-GAAP shown as a note), PEG, EV/EBITDA, EV/Sales, FCF
  Yield vs. the 10-year Treasury (dated), P/B
- Guidance and management: guidance vs. consensus, guidance vs. prior guidance, beat rate over
  the last 8 quarters, credibility of management's explanations
- Capital return and sentiment (incl. market risk): beta vs. S&P 500 5Y monthly (scored; the other
  betas are shown, not scored), net change in share count, buyback yield net of SBC, insider net
  buying/selling, short interest, consensus rating distribution. Price-target upside is shown for
  information and NOT scored (it is circular with 12.6).

Financials and REITs (metric map): Banks - Profitability: NIM, efficiency ratio (lower is better),
ROTCE; insurers - combined ratio (lower is better). Leverage, solvency and liquidity: CET1 and Tier 1
leverage ratio (higher is better; weight 2 each, replacing Net Debt/EBITDA and Interest Coverage),
net charge-off ratio (lower is better), reserve coverage (higher is better). Net Debt/EBITDA, Total
Liabilities/Assets, Quick, Current, D/E, maturity profile, Interest Coverage, EV/EBITDA, accruals, FCF
margin and CCC are N/A for banks and insurers; CET1 and Tier 1 (banks) or the solvency ratio - Solvency II / RBC (insurers) are their only primary
metrics (weight 2), scored by rule c; below the cited regulatory requirement = danger (score 1-2); bank-
specific metrics have Market = N/A even if a sector benchmark exists. No numeric bands are
assumed for CET1 etc.: score by rule 1c (peer rank). REITs - FFO/AFFO per share growth and AFFO
payout ratio (lower is better) in Cash flow quality; occupancy and same-store NOI in Growth; Net
Debt/EBITDA keeps the band map. If all primary leverage metrics are N/A the category is scored from
the remaining metrics at weight 1 and flagged "low reliability".

Scoring rule (apply identically every time; show the steps in the "reason" column):
1. Base score.
   a. Valuation metrics (P/E, Forward P/E, PEG, EV/EBITDA, EV/Sales, FCF Yield, P/B) skip steps
      2-3. Base = position versus the company's own 5-year mean and +/-1 standard deviation:
      within 1 SD = 6 if the multiple is below the 5Y mean, 5 if at or above it | more than 1 SD cheaper with growth intact = 8 | more than 1 SD cheaper
      with shrinking earnings = 4 | more than 1 SD richer with above-sector growth = 5 | more than
      1 SD richer otherwise = 3. For FCF Yield "cheaper" means higher. A lower multiple is NOT
      automatically a higher score. If no 5-year data is sourced, use rule c and write "no 5Y
      data".
   b. Leverage metrics: the band map in the Leverage block (conservative 9-10 | acceptable 7-8 |
      elevated 4-5 | danger 1-2). Metrics with a threshold defined in this prompt (Interest
      Coverage, SBC %, accruals): use it (for the three-tier SBC % and accruals thresholds: fine/good = 9-10 |
      watch = 4-5 | heavy/red flag = 1-2). Inside a band take the higher score if the metric sits in the
      better half of the band's numeric range, otherwise the lower; for an open-ended band take
      the lower score. Sector-normal override: if the SECTOR benchmark itself sits in the elevated or
      danger band, score by rule c (peer rank), cap 8, and write "sector-normal". The override NEVER
      applies when an absolute danger test trips: interest coverage under 2x; EBITDA at or below 0
      with net debt above 0; debt maturing within 12 months above cash plus 12-month FCF - then the
      rule-1b band score stands. The danger tests are company-wide: if interest coverage is under 2x the
      override is void for EVERY leverage metric of that company. Override scoring: rule-c base, then the trend step applies, then cap 8;
      the rule-4 band clamp does not apply to override-scored metrics.
   c. Every other metric: rank the company among four values {company, sector benchmark, peer 1,
      peer 2}: 1st = 8 | 2nd = 6 | 3rd = 4 | 4th = 2 (ties take the higher) and write "band:
      peer-derived"; step 3 is then skipped (the peers are already in the base). With no peers,
      rank the current value within its own last 8 quarters (best 3 = 8 | next 2 = 6 | next 2 = 4 |
      worst = 2) and write "band: self-derived". With fewer than 3 comparison values write "low confidence" (a
      flag only; the score counts). For valuation multiples under rule c, favourable = cheaper.
2. Trend adjustment (not for valuation metrics): improvement = (current - reference) / |reference|
   of at least 2% in the favourable direction versus BOTH the prior quarter AND the 8-quarter
   average (the 8 quarters ending with the current one; for a ratio, the mean of the eight quarterly
   ratio values, not a ratio of sums; a quarter with a material item enters at its reported value;
   the 2% is relative, on the metric's own value): +1;
   worsening by the same margin versus both: -1; else 0. A reference of zero or below, or a sign
   change: 0. Lower is better for DSO, DIO, CCC, Net Debt/EBITDA, Total Liabilities/Assets, D/E,
   accruals, CapEx %, SBC %, R&D %, SG&A %, short interest, beta, net change in share count, AFFO payout, efficiency ratio, combined ratio and
   net charge-off ratio (beta has no quarterly history: its trend adjustment is 0 unless rolling betas with
   the identical method are computed); higher is better for everything
   else (including DPO and FCF Yield). With fewer than 8 quarters use at least 4; below 4 = 0.
3. Relative adjustment (only for metrics scored by rule 1b): +1 if at least 10% better than the
   sector benchmark AND each peer (10% lower for lower-is-better metrics); -1 if at least 10% worse
   than all three; else 0. Any comparison value N/A, or a zero base: 0.
4. Clamp to 1-10; for rule 1b metrics, steps 2-3 may not move the score outside its band's range
   (9-10 | 7-8 | 4-5 | 1-2).
5. Missing data: write "N/A", exclude it from every average, list it, never estimate. A ratio is
   computed only if every input is cited. The 30% tests count a primary metric as two and count
   only metrics that apply to the company (not structurally N/A ones, e.g. accruals for a
   bank). With zero or negligible revenue (under 1% of operating expenses) every revenue-based metric is structurally N/A and excluded
   from the 30% test; interest coverage with about zero interest is N/A, not danger; the veto fires only
   on a computed Leverage or Cash flow quality score. No debt: maturity profile = 10. A negative EBITDA, FCF
   or EPS makes EV/EBITDA, FCF Yield, P/E EPS YoY, ROE, ROIC and FCF/NI structurally N/A (any ratio with a zero or negative
   denominator is N/A); runway has no benchmark (rule c on its own history even if peers exist,
   "band: self-derived"). If fewer than 6 metrics remain applicable, show "insufficient data" and no
   overall score. A category with more than 30% N/A = "low reliability" (a flag only; its score still
   counts). A whole category that is N/A is dropped and the remaining weights are renormalised
   to 100% before the overall score is computed. If more than 30% of all applicable metrics are
   N/A, show no overall score and write "insufficient data".
6. Category score = weighted average of its scored metrics: (sum of weight x score) / (sum of
   weights), where each PRIMARY leverage metric (Net Debt/EBITDA, Interest Coverage, maturity
   profile; for financials CET1 and Tier 1, per the map) has weight 2 and every other metric weight 1; an N/A metric drops out with its
   weight. One decimal. Overall score = weighted average of the category scores: Growth 15% |
   Profitability 15% | Cash flow quality 15% | Leverage, solvency and liquidity 15% | Efficiency
   5% | Valuation 15% | Guidance and management 10% | Capital return and sentiment 10%.
7. Veto cap, applied AFTER the overall score is computed: if Leverage OR Cash flow quality scores
   below 4.0, the overall score is capped at 5.9 (Mixed) and shown as "capped: [category]". A
   category that is N/A gives no veto (it is not treated as 0). A metric scored by the sector-normal
   override uses the override score for the veto unless an absolute danger test tripped. Always show the lowest category
   score next to the overall score.
8. Single rating scale (also the quarter's headline in section 1 and in every artifact): 8.0-10
   Excellent | 6.5-7.9 Good | 5.0-6.4 Mixed | 3.5-4.9 Weak | below 3.5 Poor.
9. The score supports judgment and does not replace it: if the score band and the qualitative
    conclusion in 12.6 differ by more than one band, explain why explicitly. Before output, check each conclusion against
    the scores it cites and list any mismatch.
Worked example: Net Debt/EBITDA 2.6x -> acceptable (worse half of 1.5-3.0x), base 7; improved vs. the
prior quarter and the 8-quarter average +1 -> 8; better than the sector benchmark and both peers by 10% or
more +1 -> capped at the band edge (8); score 8.

Prior-quarter comparison: Score Change covers fundamentals only (Growth, Profitability, Cash
flow, Leverage, Efficiency, Guidance). Valuation and Sentiment are shown as "price-driven, not
compared". A prior-quarter score that had to be recomputed uses today's peers and is labeled
"restated"; restated scores are excluded from the "largest declines" list. A change under 0.3 =
"no change".

Close 12.7 with: the 5 highest-scoring and 5 lowest-scoring metrics, the 5 largest improvements
and 5 largest declines versus the prior quarter (fundamentals, not restated), and the overall
score with its change versus the prior quarter.

Final conclusions (each with: a headline, 1-3 cited numbers, the sector/market reference, a confidence
High/Medium/Low with the reason, and what would change it; no conclusion without a cited number;
confidence is Low when the cited metrics are mostly N/A or stale): (1) quality vs the sector; (2)
quality vs the whole market (with coverage "X of Y"); (3) growth quality - organic vs acquired,
acceleration, any new revenue source; (4) margins and profitability vs sector, ROIC vs Ke/WACC; (5)
cash-flow quality - OCF/FCF conversion, SBC, accruals; (6) balance sheet - leverage, coverage,
maturity wall, veto status; (7) earnings quality - reported vs normalized gap, tax events, one-offs,
thesis-changing items; (8) valuation vs own 5Y history, sector and market, and what the multiple
implies versus actual growth; (9) market risk - beta vs both indices (R^2, window), drawdown,
sector comparison; (10) guidance and management credibility; (11) trajectory vs the prior quarter
(fundamentals only); (12) top 3 supports and top 3 risks with numbers; (13) dated catalysts and
the triggers that would change the view; (14) overall stance - rating band, veto, confidence tied
to the N/A share, and the data limitations. Analysis only, not investment advice.

═══════════════════════════════════
Format Instructions
═══════════════════════════════════
- Respond in English, structured according to the sections above, with Markdown tables for
  numeric data.
- At the end of each of the key numeric sections (2, 6, 7, 8) - add one short, prominent
  "VERDICT" line summarizing that section's key finding in a single sentence before moving to
  the next section (structure: data → comparison → VERDICT)
- For every data point/claim - cite the exact source (e.g., "10-Q p. 4," "Earnings Call -
  CFO's answer to the Morgan Stanley analyst's question," "CNBC interview dated X").
- If a certain piece of information does not appear in any of the sources I uploaded - state
  this explicitly. Do not invent data or fill gaps with general estimates.
```

---

## Technical Tip for Using NotebookLM

Since the requested response is very long and detailed, it's recommended to:
1. **Split into multiple prompts** if NotebookLM truncates the response: (a) Sections 0-3
   (qualitative background + summary + financials + guidance), (b) Sections 4-5 (earnings call + segments),
   (c) Sections 6-8 (multiples + sentiment + insider activity), (d) Sections 9-10
   (risks and potential), (e) Sections 11-12 (next report expectations + summary), (f) the 12.7 scorecard alone, run
   after the data tables. NotebookLM itself takes the condensed version in
   NotebookLM_Condensed_Prompt.md (under its 10,000-character limit); this master file is the
   specification used for scoring.
2. Explicitly request "answer using Markdown tables."
3. If NotebookLM "forgets" the objectivity principle midway through a long response, you can
   remind it in a follow-up prompt: "Remember to weigh both risks and potential with equal
   seriousness."

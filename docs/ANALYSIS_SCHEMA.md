# analysis.json

The single input of the dashboard builder. A complete example: [examples/NVDA-Q3-FY2027/analysis.json](../examples/NVDA-Q3-FY2027/analysis.json).

```bash
python3 dashboard/build.py analysis.json scorecard.html
```

Money and share counts are in millions (US dollars); EPS is in dollars. Use `null` for anything not in the sources.

- Releases that report in thousands: divide by 1,000 and set `"sourceScale": 1000` (also per peer).
- Cash-flow statements are year-to-date: quarterly value = year-to-date minus the previous year-to-date (Q4 = full year minus nine months). Record both numbers in `parts`.
- `capex` is positive; `fcf` is the company figure, or `ocf - capex`.
- `cashsec` and peer `cash` include marketable securities and short-term investments.
- `lease` is long-term lease liabilities; `null` if not reported separately (it then adds nothing to debt).
- Growth on a zero or negative base is not computed.

## Required

| Key | Content |
|---|---|
| `company` | `name`, `ticker`, `quarter` (label), `meta` (one line: period end, report date) |
| `quarters` | Quarter labels, oldest first. 9 recommended, at least 5 |
| `series` | One array per line item, same length as `quarters`: `rev cogs gp rd sga oi pretax tax ni eps shares sbc da ocf capex fcf cashsec ar inv ca ap cl std ltd lease tl ta eq`. Optional: `interest` |

## Recommended

| Key | Content |
|---|---|
| `yearAgo` | `rev`, `eps`, `shares` for the four quarters before the first one (for year-over-year growth) |
| `guide` | Revenue outlook midpoint for each quarter (given one quarter earlier) |
| `peers` | List of peers with `name` and latest-quarter figures: `rev rev_prev rev_ya rev_prev_ya eps eps_ya cogs gp rd sga oi pretax tax ni shares shares_ya sbc da ocf capex fcf cash ar inv ca ap cl std ltd lease ta eq cash_p ar_p inv_p ta_p eq_p debt_p ttm_fcf interest guide` (`_p` = prior quarter, `_ya` = year ago) |
| `oneOffGains` | `values` per quarter and `taxRate`, for the normalized view |
| `keySeries` | One highlighted revenue line: `name`, `values` |

## Derived values (`parts`)

For every value that is not printed as such (sums, differences, year-to-date subtraction), list the printed numbers it is made of, in millions and signed. The verifier checks that they add up and that each one appears in the sources.

```json
"sourceScale": 1000,
"parts": {"ocf": [null, [341.477, -162.276]], "sga": [[23.248, 22.866], null]}
```

Each list under `parts` has one entry per quarter. On a peer, `parts` maps a field to one list: `"parts": {"da": [93.1, 214.9]}`.

## External data (optional)

| Key | Content |
|---|---|
| `benchmarks` | `{ "<metric id>": {"sector": n, "market": n, "note": "source, date"} }` |
| `external` | `{ "<metric id>": {"value": n, "peers": {"<peer name>": n}, "sector": n, "market": n, "formula": "", "note": ""} }` |
| `external.valuationTable` | `title`, `head`, `rows`, `note` |
| `external.panels` | Any of `beta`, `returns`, `analysts`, `short`, `insiders`, each with `head`, `rows`, `note` |

Metric ids that need external data: `roic_wacc defrev pe fpe peg evebitda evs fcfy pb gcons gprior cred beta byield insider short consd`. All ids are listed in [dashboard/engine.py](../dashboard/engine.py).

## Text written by the analyst (`text`)

`thesis`, `strengths`, `weaknesses`, `bull`, `bear`, `outlookTitle`, `outlook` (`[label, value]`), `quote`, `call` (`[topic, what was said]`), `scenario` (`revenue revenueMin revenueMax revenueLow revenueHigh grossMargin marginMin marginMax marginLow marginHigh opex`, revenue and opex in billions), `flags` (`["high"|"med"|"low", title, evidence]`), `catalysts` (`[event, timing, certainty]`), `material` (`[item, amount, % revenue, % pre-tax, treatment]`), `thesisItems`, `conclusions` (`[title, evidence]`), `watch` (`[metric, last, guided, bull breaker, bear breaker]`), `leverageNotes`, `method`, `sources` (`[name, url]`), `breakdowns`.

`breakdowns` adds charts to a section:

```json
{"section": "segments", "title": "Revenue by region", "sub": "", "series": ["Q3", "Q2"],
 "items": [["United States", 100, 90]], "unit": "$M"}
```

`section` is `cash`, `balance` or `segments`. `unit` is `$M`, `$B` or `%`. Add `"type": "stacked"` and `"columns": [...]` for a stacked column chart.

## Other flags

| Key | Content |
|---|---|
| `confidence` | `High`, `Medium` or `Low` |
| `notice` | Text for the banner at the top |
| `example`, `hideOverall`, `hiddenCategories` | Used only for the public example, to mark items that are shown in a real output |

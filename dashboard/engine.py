"""Scoring engine: analysis.json -> dashboard data (rubric of section 12.7, condensed to what a script can apply).

Standard library only. Metrics that need data outside the filings are read from analysis["external"].
"""
DAYS = 91
CATEGORIES = [("Growth", 15), ("Profitability", 15), ("Cash flow quality", 15), ("Leverage, solvency and liquidity", 15),
              ("Efficiency", 5), ("Valuation", 15), ("Guidance and management", 10), ("Capital return and sentiment", 10)]
SERIES = "rev cogs gp rd sga oi pretax tax ni eps shares sbc da ocf capex fcf cashsec ar inv ca ap cl std ltd lease tl ta eq".split()

# id, category, name, unit, higher_is_better, method, weight
METRICS = [
    ("rev_yoy", 0, "Revenue growth YoY", "%", True, "rank", 1), ("rev_qoq", 0, "Revenue growth QoQ", "%", True, "rank", 1),
    ("accel", 0, "Change in YoY growth rate", "pts", True, "rank", 1), ("eps_yoy", 0, "GAAP diluted EPS growth YoY", "%", True, "rank", 1),
    ("gm", 1, "Gross margin (GAAP)", "%", True, "rank", 1), ("om", 1, "Operating margin (GAAP)", "%", True, "rank", 1),
    ("nm", 1, "Net margin (GAAP)", "%", True, "rank", 1), ("ebm", 1, "EBITDA margin", "%", True, "rank", 1),
    ("rdp", 1, "R&D as % of revenue", "%", False, "rank", 1), ("sgap", 1, "SG&A as % of revenue", "%", False, "rank", 1),
    ("roe", 1, "Return on equity (annualized)", "%", True, "rank", 1), ("roic", 1, "Return on invested capital (annualized)", "%", True, "rank", 1),
    ("roic_wacc", 1, "ROIC minus WACC", "pts", True, "external", 1),
    ("ocfm", 2, "Operating cash flow margin", "%", True, "rank", 1), ("fcfm", 2, "Free cash flow margin", "%", True, "rank", 1),
    ("conv", 2, "FCF / net income", "%", True, "rank", 1), ("fcfsbc", 2, "FCF after stock-based compensation", "$M", True, "rank", 1),
    ("sbcp", 2, "SBC as % of revenue", "%", False, "sbc", 1), ("capexp", 2, "Capex as % of revenue", "%", False, "rank", 1),
    ("accr", 2, "Accruals ratio (quarter)", "%", False, "accr", 1),
    ("nde", 3, "Net debt / EBITDA (annualized)", "x", False, "nde", 2), ("icov", 3, "Interest coverage (EBIT / interest)", "x", True, "cov", 2),
    ("mat", 3, "Debt due within 12 months / (cash + trailing FCF)", "%", False, "rank", 2), ("quick", 3, "Quick ratio", "x", True, "q", 1),
    ("curr", 3, "Current ratio", "x", True, "cur", 1), ("la", 3, "Total liabilities / total assets", "%", False, "la", 1),
    ("de", 3, "Debt (incl. leases) / equity", "x", False, "de", 1),
    ("dso", 4, "Days sales outstanding", "days", False, "rank", 1), ("dio", 4, "Days inventory outstanding", "days", False, "rank", 1),
    ("dpo", 4, "Days payable outstanding", "days", True, "rank", 1), ("ccc", 4, "Cash conversion cycle", "days", False, "rank", 1),
    ("at", 4, "Asset turnover (annualized)", "x", True, "rank", 1), ("invt", 4, "Inventory turnover (annualized)", "x", True, "rank", 1),
    ("defrev", 4, "Deferred revenue growth", "%", True, "external", 1),
    ("pe", 5, "P/E (GAAP, trailing)", "x", False, "external", 1), ("fpe", 5, "Forward P/E", "x", False, "external", 1),
    ("peg", 5, "PEG", "x", False, "external", 1), ("evebitda", 5, "EV / EBITDA", "x", False, "external", 1),
    ("evs", 5, "EV / Sales", "x", False, "external", 1), ("fcfy", 5, "Free cash flow yield", "%", True, "external", 1),
    ("pb", 5, "Price / book", "x", False, "external", 1),
    ("surp", 6, "Revenue versus own outlook", "%", True, "rank", 1), ("gcons", 6, "Guidance versus consensus", "%", True, "external", 1),
    ("gprior", 6, "Guidance versus prior guidance", "%", True, "external", 1), ("cred", 6, "Credibility of management explanations", "", True, "external", 1),
    ("shchg", 7, "Diluted share count change YoY", "%", False, "rank", 1), ("beta", 7, "Beta vs S&P 500 (5Y monthly)", "x", False, "external", 1),
    ("byield", 7, "Buyback yield net of SBC", "%", True, "external", 1), ("insider", 7, "Insider net buying or selling", "", True, "external", 1),
    ("short", 7, "Short interest (% of float)", "%", False, "external", 1), ("consd", 7, "Buy share of analyst ratings", "%", True, "external", 1),
]
FORMULA = dict(rev_yoy="Revenue / year-ago revenue - 1", rev_qoq="Revenue / prior quarter - 1", accel="YoY growth - prior quarter YoY growth", eps_yoy="EPS / year-ago EPS - 1",
    gm="Gross profit / revenue", om="Operating income / revenue", nm="Net income / revenue", ebm="(Operating income + D&A) / revenue", rdp="R&D / revenue", sgap="SG&A / revenue",
    roe="Net income x 4 / average equity", roic="Operating income x (1 - tax rate) x 4 / average (equity + debt + leases - cash)", ocfm="OCF / revenue", fcfm="FCF / revenue",
    conv="FCF / net income", fcfsbc="FCF - SBC", sbcp="SBC / revenue", capexp="Capex / revenue", accr="(Net income - OCF) / average total assets",
    nde="(Debt + leases - cash) / (EBITDA x 4)", icov="Operating income / interest expense", mat="Short-term debt / (cash + trailing FCF)", quick="(Cash + receivables) / current liabilities",
    curr="Current assets / current liabilities", la="Total liabilities / total assets", de="(Debt + leases) / equity", dso="Receivables / revenue x 91", dio="Inventory / COGS x 91",
    dpo="Payables / COGS x 91", ccc="DSO + DIO - DPO", at="Revenue x 4 / average assets", invt="COGS x 4 / average inventory", surp="Revenue / outlook midpoint - 1", shchg="Diluted shares / year-ago shares - 1")


def _div(a, b):
    return None if a is None or b in (None, 0) else a / b


def compute_series(a):
    """Values of every filing-based metric for every quarter."""
    s = a["series"]; n = len(a["quarters"]); ya = a.get("yearAgo", {}); guide = a.get("guide") or [None] * n; intr = s.get("interest") or [None] * n
    def back(key, i, lag=4):
        if i >= lag: return s[key][i - lag]
        arr = ya.get(key) or []
        j = len(arr) - (lag - i)
        return arr[j] if 0 <= j < len(arr) else None
    def growth(key, i, lag=4):
        b = back(key, i, lag)
        if b is None or b <= 0: return None  # growth on a zero or negative base is not meaningful
        v = _div(s[key][i], b); return None if v is None else (v - 1) * 100
    debt = lambda i: s["std"][i] + s["ltd"][i] + (s["lease"][i] or 0)  # lease: null when not reported separately
    ic = lambda i: s["eq"][i] + debt(i) - s["cashsec"][i]
    avg = lambda k, i: None if i < 1 else (s[k][i] + s[k][i - 1]) / 2
    pct = lambda x, y: lambda i: None if _div(s[x][i], s[y][i]) is None else s[x][i] / s[y][i] * 100
    def roic(i):
        if i < 1 or not s["pretax"][i] or (ic(i) + ic(i - 1)) <= 0: return None
        return s["oi"][i] * (1 - max(s["tax"][i] / s["pretax"][i], 0)) * 4 / ((ic(i) + ic(i - 1)) / 2) * 100
    def yoy(i): return growth("rev", i)
    fn = dict(
        rev_yoy=yoy, rev_qoq=lambda i: None if i < 1 else growth("rev", i, 1), accel=lambda i: None if i < 1 or yoy(i) is None or yoy(i - 1) is None else yoy(i) - yoy(i - 1),
        eps_yoy=lambda i: growth("eps", i), gm=pct("gp", "rev"), om=pct("oi", "rev"), nm=pct("ni", "rev"), ebm=lambda i: (s["oi"][i] + s["da"][i]) / s["rev"][i] * 100,
        rdp=pct("rd", "rev"), sgap=pct("sga", "rev"), roe=lambda i: None if i < 1 or avg("eq", i) <= 0 else s["ni"][i] * 4 / avg("eq", i) * 100, roic=roic,
        ocfm=pct("ocf", "rev"), fcfm=pct("fcf", "rev"), conv=lambda i: None if s["ni"][i] <= 0 else s["fcf"][i] / s["ni"][i] * 100, fcfsbc=lambda i: s["fcf"][i] - s["sbc"][i],
        sbcp=pct("sbc", "rev"), capexp=pct("capex", "rev"), accr=lambda i: None if i < 1 else (s["ni"][i] - s["ocf"][i]) / avg("ta", i) * 100,
        nde=lambda i: _div(debt(i) - s["cashsec"][i], (s["oi"][i] + s["da"][i]) * 4), icov=lambda i: _div(s["oi"][i], intr[i]),
        mat=lambda i: None if i < 3 else _div(s["std"][i] * 100, s["cashsec"][i] + sum(s["fcf"][i - 3:i + 1])),
        quick=lambda i: _div(s["cashsec"][i] + s["ar"][i], s["cl"][i]), curr=lambda i: _div(s["ca"][i], s["cl"][i]), la=pct("tl", "ta"), de=lambda i: None if s["eq"][i] <= 0 else debt(i) / s["eq"][i],
        dso=lambda i: s["ar"][i] / s["rev"][i] * DAYS, dio=lambda i: _div(s["inv"][i] * DAYS, s["cogs"][i]), dpo=lambda i: _div(s["ap"][i] * DAYS, s["cogs"][i]),
        ccc=lambda i: None if not s["cogs"][i] else (s["ar"][i] / s["rev"][i] + (s["inv"][i] - s["ap"][i]) / s["cogs"][i]) * DAYS,
        at=lambda i: None if i < 1 else s["rev"][i] * 4 / avg("ta", i), invt=lambda i: None if i < 1 else _div(s["cogs"][i] * 4, avg("inv", i)),
        surp=lambda i: None if not guide[i] else (s["rev"][i] / guide[i] - 1) * 100, shchg=lambda i: growth("shares", i))
    return {k: [f(i) for i in range(n)] for k, f in fn.items()}


def peer_metrics(p):
    """Latest-quarter metrics of one peer from its reported figures (missing inputs give None)."""
    def g(k): return p.get(k)
    def safe(f):
        try: return f()
        except (TypeError, ZeroDivisionError, KeyError): return None
    debt = lambda: g("std") + g("ltd") + (g("lease") or 0); r = g("rev")
    mean = lambda a, b: (a + b) / 2
    taxr = lambda: max(g("tax") / g("pretax"), 0)
    f = dict(rev_yoy=lambda: (r / g("rev_ya") - 1) * 100, rev_qoq=lambda: (r / g("rev_prev") - 1) * 100,
        accel=lambda: (r / g("rev_ya") - 1) * 100 - (g("rev_prev") / g("rev_prev_ya") - 1) * 100, eps_yoy=lambda: (g("eps") / g("eps_ya") - 1) * 100 if g("eps_ya") > 0 else None,
        gm=lambda: g("gp") / r * 100, om=lambda: g("oi") / r * 100, nm=lambda: g("ni") / r * 100, ebm=lambda: (g("oi") + g("da")) / r * 100, rdp=lambda: g("rd") / r * 100,
        sgap=lambda: g("sga") / r * 100, roe=lambda: g("ni") * 4 / mean(g("eq"), g("eq_p")) * 100,
        roic=lambda: g("oi") * (1 - taxr()) * 4 / mean(g("eq") + debt() - g("cash"), g("eq_p") + g("debt_p") - g("cash_p")) * 100,
        ocfm=lambda: g("ocf") / r * 100, fcfm=lambda: g("fcf") / r * 100, conv=lambda: g("fcf") / g("ni") * 100, fcfsbc=lambda: g("fcf") - g("sbc"), sbcp=lambda: g("sbc") / r * 100,
        capexp=lambda: g("capex") / r * 100, accr=lambda: (g("ni") - g("ocf")) / mean(g("ta"), g("ta_p")) * 100, nde=lambda: (debt() - g("cash")) / ((g("oi") + g("da")) * 4),
        icov=lambda: g("oi") / g("interest"), mat=lambda: g("std") / (g("cash") + sum(g("ttm_fcf"))) * 100, quick=lambda: (g("cash") + g("ar")) / g("cl"),
        curr=lambda: g("ca") / g("cl"), la=lambda: (g("ta") - g("eq")) / g("ta") * 100, de=lambda: debt() / g("eq"), dso=lambda: g("ar") / r * DAYS, dio=lambda: g("inv") / g("cogs") * DAYS,
        dpo=lambda: g("ap") / g("cogs") * DAYS, ccc=lambda: (g("ar") / r + (g("inv") - g("ap")) / g("cogs")) * DAYS, at=lambda: r * 4 / mean(g("ta"), g("ta_p")),
        invt=lambda: g("cogs") * 4 / mean(g("inv"), g("inv_p")), surp=lambda: (r / g("guide") - 1) * 100, shchg=lambda: (g("shares") / g("shares_ya") - 1) * 100)
    return {k: safe(v) for k, v in f.items()}


def score_metric(m, vals, i, comps, sector, peers_complete):
    """Score one metric at quarter i. comps = [(label, value)] for the sector and the peers."""
    mid, cat, _, _, hi, method, _ = m
    v = vals[i]
    if v is None: return None
    window = [x for x in vals[max(0, i - 7):i + 1] if x is not None]
    avg = sum(window) / len(window); prior = vals[i - 1] if i > 0 else None; chain = []; band = None
    if method == "cov": method = "rank_band_cov"
    if method in ("rank", "external"):
        if comps:
            rank = 1 + sum(1 for _, x in comps if (x > v if hi else x < v)); base = [8, 6, 4, 2][min(rank, 4) - 1]
            chain.append(f"band: peer-derived. Rank {rank} of {len(comps) + 1} ({', '.join(f'{a} {x:.2f}' for a, x in comps)}) -> base {base}" + (" [low confidence]" if len(comps) < 2 else ""))
        elif len(window) >= 4:
            rank = 1 + sum(1 for x in window if (x > v + 1e-12 if hi else x < v - 1e-12)); base = 8 if rank <= 3 else 6 if rank <= 5 else 4 if rank <= 7 else 2
            chain.append(f"band: self-derived. Rank {rank} of {len(window)} quarters -> base {base}")
        else: return None
    elif method == "nde":
        base, band = (10, (10, 10)) if v <= 0 else (9, (9, 10)) if v < 1.5 else (7, (7, 8)) if v <= 3 else (4, (4, 5)) if v <= 4 else (1, (1, 2))
        chain.append(("net cash" if v <= 0 else "band") + f" -> base {base}")
    elif method == "rank_band_cov":
        base, band = (9, (9, 10)) if v > 8 else (7, (7, 8)) if v >= 4 else (4, (4, 5)) if v >= 2 else (1, (1, 2)); chain.append(f"coverage band -> base {base}")
    elif method in ("sbc", "accr"):
        t1, t2 = (5, 15) if method == "sbc" else (5, 10)
        base, band, lab = ((10 if v <= t1 / 2 else 9), (9, 10), "good") if v <= t1 else ((5 if v <= (t1 + t2) / 2 else 4), (4, 5), "watch") if v <= t2 else (1, (1, 2), "red flag")
        chain.append(f"threshold: {lab} -> base {base}")
    elif method in ("q", "cur"):
        a, b = (1.0, 0.7) if method == "q" else (1.5, 1.0)
        base, band = (9, (9, 10)) if v >= a else ((8 if v >= (a + b) / 2 else 7), (7, 8)) if v >= b else (4, (4, 5)); chain.append(f"liquidity band -> base {base}")
    else:
        t1, t2 = (40, 60) if method == "la" else (0.5, 1.5)
        base, band = ((10 if v <= t1 / 2 else 9), (9, 10)) if v <= t1 else ((8 if v <= (t1 + t2) / 2 else 7), (7, 8)) if v <= t2 else (4, (4, 5)); chain.append(f"leverage band -> base {base}")
    adj = rel = 0
    if cat != 5 and len(window) >= 4 and prior is not None:
        def imp(ref):
            if ref <= 0 or v * ref < 0: return 0
            d = (v - ref) / abs(ref); return d if hi else -d
        a, b = imp(prior), imp(avg); adj = 1 if a >= .02 and b >= .02 else -1 if a <= -.02 and b <= -.02 else 0
        chain.append(f"trend: vs prior {a * 100:+.1f}%, vs {len(window)}Q average {b * 100:+.1f}% -> {adj:+d}")
    else: chain.append("trend: not applied -> 0")
    if band and sector is not None and peers_complete and comps and all(x != 0 for _, x in comps):
        d = [((v - x) / abs(x)) * (1 if hi else -1) for _, x in comps]; rel = 1 if all(y >= .10 for y in d) else -1 if all(y <= -.10 for y in d) else 0
        chain.append(f"relative to sector and peers -> {rel:+d}")
    final = min(10, max(1, base + adj + rel))
    if band: final = min(band[1], max(band[0], final))
    chain.append(f"final {final}")
    return {"s": final, "chain": chain}


def label(x):
    return "Excellent" if x >= 8 else "Good" if x >= 6.5 else "Mixed" if x >= 5 else "Weak" if x >= 3.5 else "Poor"


def evaluate(a):
    """Return metrics, category scores and headline for an analysis dict."""
    n = len(a["quarters"]); last = n - 1
    for k in SERIES:
        if len(a["series"].get(k, [])) != n: raise ValueError(f"series.{k} must have {n} values")
    series = compute_series(a); peers = a.get("peers", []); pm = {p["name"]: peer_metrics(p) for p in peers}
    bench = a.get("benchmarks", {}); ext = a.get("external", {})
    out = []; res = {}; pres = {}
    for m in METRICS:
        mid, cat, name, unit, hi, method, weight = m
        e = ext.get(mid); b = bench.get(mid, {})
        if e and e.get("value") is not None:
            vals = [None] * last + [e["value"]]; peer_vals = e.get("peers", {})
        else:
            vals = series.get(mid, [None] * n); peer_vals = {name_: v.get(mid) for name_, v in pm.items()}
        if method == "external" and not (e and e.get("value") is not None): peer_vals = {}
        sector = b.get("sector", (e or {}).get("sector")); market = b.get("market", (e or {}).get("market"))
        comps = ([("Sector", sector)] if sector is not None else []) + [(k, v) for k, v in peer_vals.items() if v is not None]
        complete = bool(peers) and all(peer_vals.get(p["name"]) is not None for p in peers)
        for idx, store in ((last, res), (last - 1, pres)):
            r = score_metric(m, vals, idx, comps, sector, complete) if not (method == "external" and idx != last) else None
            if e and e.get("score") is not None and idx == last: r = {"s": e["score"], "chain": [e.get("reason", "score supplied by the analyst")]}
            store[mid] = r
        mscore = None
        if market is not None and vals[last] is not None:
            others = [market] + ([sector] if sector is not None else [])
            mscore = [8, 6, 4][min(sum(1 for x in others if (x > vals[last] if hi else x < vals[last])), 2)]
        out.append(dict(id=mid, cat=cat, name=name, unit=unit, hi=hi, vals=vals, peers=peer_vals, sector=sector, market=market, marketScore=mscore,
                        external=method == "external", weight=weight, formula=FORMULA.get(mid, (e or {}).get("formula")), note=(e or {}).get("note") or b.get("note")))
    cats = []
    for ci, (cname, w) in enumerate(CATEGORIES):
        ms = [m for m in out if m["cat"] == ci]
        def agg(store):
            sc = [(m["weight"], store[m["id"]]["s"]) for m in ms if store[m["id"]]]
            return (round(sum(x * y for x, y in sc) / sum(x for x, _ in sc), 1) if sc else None), sum(x for x, _ in sc)
        score, covered = agg(res); prior, _ = agg(pres); total = sum(m["weight"] for m in ms)
        cats.append(dict(name=cname, weight=w, score=score, prior=None if ci in (5, 7) else prior, naWeight=total - covered, total=total, low=(total - covered) / total > .3))
    na_share = sum(c["naWeight"] for c in cats) / sum(c["total"] for c in cats)
    overall = None
    if na_share <= .30:
        have = [(c["weight"], c["score"]) for c in cats if c["score"] is not None]; overall = round(sum(x * y for x, y in have) / sum(x for x, _ in have), 1)
    veto = [c["name"] for c in (cats[2], cats[3]) if c["score"] is not None and c["score"] < 4]
    if overall is not None and veto: overall = min(overall, 5.9)
    per = {}
    for ci, (cname, w) in enumerate(CATEGORIES):
        l = [m["marketScore"] for m in out if m["cat"] == ci and m["marketScore"]]
        if l: per[ci] = (w, sum(l) / len(l))
    market_overall = round(sum(w * v for w, v in per.values()) / sum(w for w, _ in per.values()), 1) if per else None
    for m in out:
        r, p = res[m["id"]], pres[m["id"]]
        m.update(score=r["s"] if r else None, prior=p["s"] if p else None, chain=r["chain"] if r else None)
    return dict(metrics=out, cats=cats, naShare=na_share, overall=overall, rating=None if overall is None else label(overall), veto=veto,
                marketOverall=market_overall, marketCoverage=sum(1 for m in out if m["marketScore"]))

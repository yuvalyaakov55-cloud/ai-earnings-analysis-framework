#!/usr/bin/env python3
"""Build the interactive dashboard: python3 dashboard/build.py analysis.json scorecard.html"""
import json
import pathlib
import sys

from engine import evaluate

HERE = pathlib.Path(__file__).resolve().parent


def build(analysis):
    r = evaluate(analysis); q = analysis["quarters"]; n = len(q); show = min(8, n - 1); a = n - show
    s = analysis["series"]; last = n - 1; example = bool(analysis.get("example"))
    hidden = set(analysis.get("hiddenCategories", [])) if example else set()
    ext = analysis.get("external", {})
    metrics = []
    for m in r["metrics"]:
        missing = m["external"] and all(v is None for v in m["vals"])
        has = any(v is not None for v in m["vals"])
        metrics.append({**{k: m[k] for k in ("id", "cat", "name", "unit", "hi", "peers", "sector", "market", "marketScore", "score", "prior", "chain", "formula", "note")},
                        "ext": missing, "vals": m["vals"][a:] if has else None})
    cats = [dict(name=c["name"], weight=c["weight"], hidden=c["name"] in hidden, score=None if c["name"] in hidden else c["score"],
                 prior=None if c["name"] in hidden else c["prior"], low=c["low"]) for c in r["cats"]]
    ttm = lambda k: sum(s[k][-4:])
    debt = s["std"][last] + s["ltd"][last] + (s["lease"][last] or 0)
    gains = analysis.get("oneOffGains")
    headline = None
    if not (example and analysis.get("hideOverall")):
        headline = dict(overall=r["overall"], rating=r["rating"], market=r["marketOverall"], marketCoverage=r["marketCoverage"], veto=r["veto"],
                        naShare=round(r["naShare"] * 100), confidence=analysis.get("confidence"))
    names = dict(rev="Revenue", cogs="Cost of revenue", gp="Gross profit", rd="R&D", sga="SG&A", oi="Operating income", pretax="Pre-tax income", tax="Income tax", ni="Net income",
                 eps="Diluted EPS", shares="Diluted shares", sbc="Stock-based compensation", da="D&A", ocf="Operating cash flow", capex="Capex", fcf="Free cash flow",
                 cashsec="Cash and marketable securities", ar="Receivables", inv="Inventory", ca="Current assets", ap="Payables", cl="Current liabilities", std="Short-term debt",
                 ltd="Long-term debt", lease="Long-term lease liabilities", tl="Total liabilities", ta="Total assets", eq="Equity")
    raw = lambda keys: [[names[k]] + s[k] for k in keys.split()]
    peers = analysis.get("peers", [])
    peer_rows = [[names.get(k, k)] + [p.get(k) for p in peers] for k in "rev gp oi ni eps shares sbc ocf capex fcf cash ar inv ap ca cl std ltd lease ta eq".split()]
    data = dict(
        company=analysis["company"], example=example, notice=analysis.get("notice"), text=analysis.get("text", {}),
        q=q[a:], qAll=q, s={k: v[a:] for k, v in s.items() if isinstance(v, list)}, guide=(analysis.get("guide") or [None] * n)[a:],
        gains=gains["values"][a:] if gains else None, keySeries=None if not analysis.get("keySeries") else dict(name=analysis["keySeries"]["name"], v=analysis["keySeries"]["values"][a:]),
        cats=cats, metrics=metrics, headline=headline, peerNames=[p["name"] for p in peers],
        ttm=dict(rev=ttm("rev"), ni=ttm("ni"), eps=round(ttm("eps"), 2), shares=s["shares"][last], gains=sum(gains["values"][-4:]) if gains else None,
                 taxRate=(gains or {}).get("taxRate", .21), accr=(ttm("ni") - ttm("ocf")) / ((s["ta"][last] + s["ta"][last - 4]) / 2) * 100 if n > 4 else None),
        lev=dict(netCash=s["cashsec"][last] - debt, stressDebtEbitda=None if ttm("oi") + ttm("da") <= 0 else (s["std"][last] + s["ltd"][last]) / ((ttm("oi") + ttm("da")) * .7), shortDebt=s["std"][last]),
        raw=dict(A=raw("rev cogs gp rd sga oi pretax tax ni eps shares sbc da ocf capex fcf"), B=raw("cashsec ar inv ca ap cl std ltd lease tl ta eq"), P=peer_rows),
        valuation=ext.get("valuationTable"), marketPanels=ext.get("panels", {}),
    )
    blob = json.dumps(data, separators=(",", ":")).replace("</", "<\\/")
    html = (HERE / "template.html").read_text(encoding="utf-8")
    ticker = str(analysis["company"].get("ticker", "")).replace("<", "")
    html = html.replace("<title>Earnings Scorecard</title>", f"<title>{ticker} Earnings Scorecard</title>")
    return html.replace("/*__DATA__*/null", blob), r


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    analysis = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    html, r = build(analysis)
    pathlib.Path(sys.argv[2]).write_text(html, encoding="utf-8")
    print(f"Wrote {sys.argv[2]}")
    for c in r["cats"]:
        print(f"  {c['name']}: {c['score']}")
    print(f"  N/A share: {r['naShare']:.0%} | overall: {r['overall'] if r['overall'] is not None else 'insufficient data'}")


if __name__ == "__main__":
    main()

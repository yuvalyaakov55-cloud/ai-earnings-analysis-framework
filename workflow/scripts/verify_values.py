#!/usr/bin/env python3
"""Check that every filing value in analysis.json appears in the source texts, and that statements tie out.

Usage: python3 workflow/scripts/verify_values.py analysis.json <folder of .txt/.json source dumps>

Optional keys in analysis.json (see docs/ANALYSIS_SCHEMA.md):
  sourceScale   source units per million: 1000 when the filings are in thousands (also allowed on each peer)
  parts         for values not printed as they are (sums, year-to-date differences): the printed
                numbers, in millions and signed, whose sum is the value (also allowed on each peer)
Outlook midpoints (guide) are not checked.
A text match does not prove a value sits in the right row; review the data as well.
"""
import json
import pathlib
import re
import sys

UNSCALED = ("eps", "eps_ya")


def forms(v):
    a = abs(v)
    if a != int(a) and a < 10:
        return [f"{a:.2f}"] + ([f"{a:.1f}"] if abs(round(a, 1) - a) < 1e-9 else [])
    if a != int(a):
        return [f"{a:,.1f}", f"{a:.1f}", f"{a:,.2f}"] if abs(round(a, 1) - a) < 1e-9 else [f"{a:,.2f}", f"{a:.2f}"]
    return [f"{a:.2f}"] if a < 10 else [f"{int(a):,}", str(int(a))]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    a = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    text = " ".join(p.read_text(encoding="utf-8", errors="ignore") for p in pathlib.Path(sys.argv[2]).rglob("*") if p.suffix in (".txt", ".json", ".md"))
    if not text:
        sys.exit("no source text found")
    found = lambda f: re.search(r"(?<![\d,.])" + re.escape(f) + r"(?!\d|,\d)", text) is not None

    def printed(key, v, scale):
        if key not in UNSCALED:
            v = round(v * scale, 3)
        return any(found(f) for f in forms(v))

    problems = []; checked = 0; derived = 0

    def check(label, key, v, parts, scale):
        nonlocal checked, derived
        if v in (None, 0):
            return
        checked += 1
        if parts:
            derived += 1
            if abs(sum(parts) - v) > 0.0015:
                problems.append(f"parts do not add up: {label} = {v}, parts {parts}")
            problems.extend(f"part not found in sources: {label} = {x}" for x in parts if x and not printed(key, x, scale))
        elif not printed(key, v, scale):
            problems.append(f"not found in sources: {label} = {v}")

    s = a["series"]; parts = a.get("parts", {}); scale = a.get("sourceScale", 1)
    for key, vals in s.items():
        for i, v in enumerate(vals):
            q = a["quarters"][i]; p = (parts.get(key) or [None] * len(vals))[i]
            if key == "fcf" and not p and v is not None and not printed(key, v, scale):
                checked += 1; derived += 1
                if s["ocf"][i] is None or s["capex"][i] is None or abs(s["ocf"][i] - s["capex"][i] - v) > 0.0015:
                    problems.append(f"series.fcf {q} = {v} is not operating cash flow minus capex")
                continue
            check(f"series.{key} {q}", key, v, p, scale)
    for peer in a.get("peers", []):
        for key, v in peer.items():
            if key in ("sourceScale", "guide") or not isinstance(v, (int, float)):  # outlook midpoints: check by hand
                continue
            p = peer.get("parts", {}).get(key)
            if key == "fcf" and not p and not printed(key, v, peer.get("sourceScale", 1)):
                checked += 1; derived += 1
                if abs(peer.get("ocf", 0) - peer.get("capex", 0) - v) > 0.0015:
                    problems.append(f"peers.{peer['name']}.fcf is not operating cash flow minus capex")
                continue
            check(f"peers.{peer['name']}.{key}", key, v, p, peer.get("sourceScale", 1))
    for i, q in enumerate(a["quarters"]):
        g = lambda k: s[k][i]
        for name, left, right in (("gross profit", ("rev", "cogs"), "gp"), ("net income", ("pretax", "tax"), "ni"), ("balance sheet", ("ta", "tl"), "eq")):
            if any(g(k) is None for k in (*left, right)):
                continue
            x = g(left[0]) - g(left[1])
            if abs(x - g(right)) > max(2, abs(g(right)) * 0.002):
                problems.append(f"{q}: {name} does not tie out ({x} vs {g(right)})")
    print(f"checked {checked} values ({derived} derived from printed parts)")
    for p in problems:
        print(" ", p)
    print("OK" if not problems else f"{len(problems)} item(s) to review (confirm each one by hand)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

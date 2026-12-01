#!/usr/bin/env python3
"""Check that every filing value in analysis.json appears in the source texts, and that statements tie out.

Usage: python3 workflow/scripts/verify_values.py analysis.json <folder of .txt/.json source dumps>
A text match does not prove a value sits in the right row; review the data as well.
"""
import json
import pathlib
import re
import sys


def forms(v):
    a = abs(v)
    return [f"{a:.2f}"] if a != int(a) or a < 10 else [f"{int(a):,}", str(int(a))]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    a = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    text = " ".join(p.read_text(encoding="utf-8", errors="ignore") for p in pathlib.Path(sys.argv[2]).rglob("*") if p.suffix in (".txt", ".json", ".md"))
    if not text:
        sys.exit("no source text found")
    found = lambda v: any(re.search(r"(?<![\d,.])" + re.escape(f) + r"(?!\d|,\d)", text) for f in forms(v))
    s = a["series"]; problems = []; checked = 0
    rows = [(f"series.{k}", a["quarters"][i], v) for k, vals in s.items() for i, v in enumerate(vals)]
    rows += [(f"peers.{p['name']}.{k}", "latest", v) for p in a.get("peers", []) for k, v in p.items() if isinstance(v, (int, float))]
    for key, q, v in rows:
        if v in (None, 0):
            continue
        checked += 1
        if not found(v):
            problems.append(f"not found in sources: {key} {q} = {v}")
    for i, q in enumerate(a["quarters"]):
        g = lambda k: s[k][i]
        for name, left, right in (("gross profit", g("rev") - g("cogs"), g("gp")), ("net income", g("pretax") - g("tax"), g("ni")), ("balance sheet", g("ta") - g("tl"), g("eq"))):
            if abs(left - right) > max(2, abs(right) * 0.002):
                problems.append(f"{q}: {name} does not tie out ({left} vs {right})")
    print(f"checked {checked} values")
    for p in problems:
        print(" ", p)
    print("OK" if not problems else f"{len(problems)} item(s) to review (sums of several lines and equity-income lines can appear here)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

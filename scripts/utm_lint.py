#!/usr/bin/env python3
"""Lints links against a UTM convention.
Usage: python3 utm_lint.py links.csv [--values utm-values.csv] [--column url]
links.csv: any CSV with a url column (or one URL per line).
utm-values.csv: columns parameter,value listing allowed values for utm_source and utm_medium."""
import argparse, csv, re, sys
from urllib.parse import urlparse, parse_qs
p = argparse.ArgumentParser()
p.add_argument("links"); p.add_argument("--values"); p.add_argument("--column", default="url")
a = p.parse_args()
allowed = {}
if a.values:
    for r in csv.DictReader(open(a.values)):
        allowed.setdefault(r["parameter"].strip(), set()).add(r["value"].strip())
rows = list(csv.reader(open(a.links)))
if rows and a.column in rows[0]:
    i = rows[0].index(a.column); urls = [r[i] for r in rows[1:] if len(r) > i]
else:
    urls = [r[0] for r in rows if r]
CAMPAIGN = re.compile(r"^\d{4}-\d{2}_[a-z0-9-]+_[a-z0-9-]+$")
bad = 0
for u in urls:
    q = {k: v[0] for k, v in parse_qs(urlparse(u.strip()).query).items()}
    issues = []
    for need in ("utm_source", "utm_medium", "utm_campaign"):
        if need not in q: issues.append(f"missing {need}")
    for k, v in q.items():
        if not k.startswith("utm_"): continue
        if v != v.lower(): issues.append(f"{k} not lowercase")
        if " " in v or "%20" in v: issues.append(f"{k} has a space")
        if "@" in v: issues.append(f"{k} looks like personal data")
        if k in allowed and v not in allowed[k]: issues.append(f"{k}={v} not in allowed values")
    if "utm_campaign" in q and not CAMPAIGN.match(q["utm_campaign"]):
        issues.append("utm_campaign not <yyyy-mm>_<goal>_<theme>")
    if issues:
        bad += 1; print(f"✗ {u}\n    " + "; ".join(issues))
print(f"\n{len(urls) - bad} of {len(urls)} links pass.")
sys.exit(1 if bad else 0)

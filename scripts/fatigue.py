#!/usr/bin/env python3
"""Flag fatiguing ads from a daily per-ad CSV.
Columns (case-insensitive): date, ad (name or id), spend, impressions, clicks, results, frequency
python3 fatigue.py ads.csv [--window 7]
"""
import csv, sys, argparse
from collections import defaultdict
ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--window", type=int, default=7)
a = ap.parse_args()
rows = defaultdict(list)
with open(a.csv, newline="", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        r = {k.strip().lower(): v for k, v in r.items()}
        num = lambda k: float((r.get(k) or "0").replace(",", "") or 0)
        rows[r.get("ad") or r.get("ad name") or r.get("ad id")].append(
            (r["date"], num("spend"), num("impressions"), num("clicks"), num("results"), num("frequency")))
w = a.window
print("ad | days | freq first->last | CTR best->last | cost/result best->last | verdict")
for ad, d in rows.items():
    d.sort()
    if len(d) < w + 3: continue
    def agg(seg):
        sp=sum(x[1] for x in seg); im=sum(x[2] for x in seg); cl=sum(x[3] for x in seg); rs=sum(x[4] for x in seg)
        return (cl/im if im else 0), (sp/rs if rs else float("inf")), sum(x[5] for x in seg)/len(seg)
    wins = [agg(d[i:i+w]) for i in range(0, len(d)-w+1)]
    best_ctr = max(x[0] for x in wins); best_cpr = min(x[1] for x in wins)
    last = wins[-1]; first = wins[0]
    s = 0
    s += last[0] <= 0.8*best_ctr
    s += last[1] >= 1.3*best_cpr
    s += last[2] > first[2]*1.1
    verdict = {3: "REFRESH", 2: "watch"}.get(s, "ok")
    print(f"{ad} | {len(d)} | {first[2]:.1f}->{last[2]:.1f} | {best_ctr:.2%}->{last[0]:.2%} | {best_cpr:.2f}->{last[1]:.2f} | {verdict}")

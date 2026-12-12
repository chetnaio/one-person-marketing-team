#!/usr/bin/env python3
"""Split a CPA change into CPM, CTR and CVR (log-ratio shares; sums to 100%).
python3 cpa_split.py --before SPEND,IMPR,CLICKS,CONV --after SPEND,IMPR,CLICKS,CONV
"""
import argparse, math
ap = argparse.ArgumentParser()
ap.add_argument("--before", required=True); ap.add_argument("--after", required=True)
a = ap.parse_args()
def m(s):
    sp, im, cl, cv = (float(v) for v in s.split(","))
    return dict(cpa=sp/cv, cpm=1000*sp/im, ctr=cl/im, cvr=cv/cl, cpc=sp/cl)
b, f = m(a.before), m(a.after)
tot = math.log(f["cpa"]/b["cpa"])
parts = {"CPM (auction price)": math.log(f["cpm"]/b["cpm"]),
         "CTR (ad earns the click)": -math.log(f["ctr"]/b["ctr"]),
         "CVR (click converts)": -math.log(f["cvr"]/b["cvr"])}
print(f"CPA {b['cpa']:.2f} -> {f['cpa']:.2f} ({f['cpa']/b['cpa']-1:+.1%})")
for k, key in [("CPM", "cpm"), ("CTR", "ctr"), ("CVR", "cvr"), ("CPC", "cpc")]:
    fmt = "{:.2%}" if key in ("ctr", "cvr") else "{:.2f}"
    print(f"  {k}: {fmt.format(b[key])} -> {fmt.format(f[key])}")
if abs(tot) < 1e-9:
    print("CPA unchanged."); raise SystemExit
print("Share of the change:")
for k, v in sorted(parts.items(), key=lambda kv: -abs(kv[1])):
    print(f"  {k}: {v/tot:+.0%}")

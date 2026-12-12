#!/usr/bin/env python3
"""Can this budget judge this many ads/cells?
python3 budget_math.py --cpa 40 --cells 12 --daily 100 [--judge 2]
Rule: each cell needs ~judge x target CPA of spend before a verdict.
"""
import argparse, math
ap = argparse.ArgumentParser()
ap.add_argument("--cpa", type=float, required=True)
ap.add_argument("--cells", type=int, required=True)
ap.add_argument("--daily", type=float, required=True)
ap.add_argument("--judge", type=float, default=2.0)
a = ap.parse_args()
need = a.cells * a.judge * a.cpa
days = need / a.daily
print(f"{a.cells} cells x {a.judge:g} x {a.cpa:g} target CPA = {need:,.0f} to judge them all")
print(f"At {a.daily:,.0f}/day: ~{days:.0f} days")
fit21 = math.floor(a.daily * 21 / (a.judge * a.cpa))
print(f"Cells this budget can judge in 3 weeks: {fit21}")
if days > 21:
    print("VERDICT: too many cells. Test hooks in one format first, then the winner across formats.")
else:
    print("VERDICT: fits.")

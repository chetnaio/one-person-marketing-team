#!/usr/bin/env python3
"""A/B test sample size and result reading. Standard library only.

plan: python3 ab_test.py plan --baseline 0.028 --lift 0.15 --daily 1200 [--variants 2] [--alpha 0.05] [--power 0.8]
read: python3 ab_test.py read --a VISITORS:CONVERSIONS --b VISITORS:CONVERSIONS [--alpha 0.05]
"""
import argparse, math
from statistics import NormalDist

N = NormalDist()

def sample_size(p1, lift, alpha=0.05, power=0.8):
    p2 = p1 * (1 + lift)
    pbar = (p1 + p2) / 2
    za = N.inv_cdf(1 - alpha / 2)
    zb = N.inv_cdf(power)
    num = (za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(num / (p2 - p1) ** 2), p2

def read(a, b, alpha=0.05):
    (na, ca), (nb, cb) = a, b
    pa, pb = ca / na, cb / nb
    pool = (ca + cb) / (na + nb)
    se0 = math.sqrt(pool * (1 - pool) * (1 / na + 1 / nb))
    z = (pb - pa) / se0
    p = 2 * (1 - N.cdf(abs(z)))
    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    zc = N.inv_cdf(1 - alpha / 2)
    lo, hi = (pb - pa) - zc * se, (pb - pa) + zc * se
    # sample ratio mismatch (expects 50/50)
    tot = na + nb
    srm_z = (na - tot / 2) / math.sqrt(tot / 4)
    srm_p = 2 * (1 - N.cdf(abs(srm_z)))
    return pa, pb, z, p, lo, hi, srm_p

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    pl = sub.add_parser("plan")
    pl.add_argument("--baseline", type=float, required=True)
    pl.add_argument("--lift", type=float, required=True, help="relative, 0.15 = +15%")
    pl.add_argument("--daily", type=float, help="daily eligible visitors across all variants")
    pl.add_argument("--variants", type=int, default=2)
    pl.add_argument("--alpha", type=float, default=0.05)
    pl.add_argument("--power", type=float, default=0.8)
    rd = sub.add_parser("read")
    rd.add_argument("--a", required=True); rd.add_argument("--b", required=True)
    rd.add_argument("--alpha", type=float, default=0.05)
    x = ap.parse_args()
    if x.cmd == "plan":
        n, p2 = sample_size(x.baseline, x.lift, x.alpha, x.power)
        print(f"Baseline {x.baseline:.2%} -> {p2:.2%} (+{x.lift:.0%} relative)")
        print(f"Confidence {1-x.alpha:.0%}, power {x.power:.0%}")
        print(f"Sample per variant: {n:,}  (total {n*x.variants:,})")
        if x.daily:
            days = n * x.variants / x.daily
            weeks = math.ceil(days / 7)
            print(f"At {x.daily:,.0f}/day: {days:.1f} days -> run {weeks} full week(s)")
            if weeks > 6:
                print("VERDICT: too long. Test a bigger change, a busier page, an upstream metric, or ship and watch.")
    else:
        a = tuple(int(v) for v in x.a.split(":")); b = tuple(int(v) for v in x.b.split(":"))
        pa, pb, z, p, lo, hi, srm = read(a, b, x.alpha)
        rel = (pb - pa) / pa if pa else float("nan")
        print(f"A {pa:.2%} ({a[1]}/{a[0]:,})   B {pb:.2%} ({b[1]}/{b[0]:,})")
        print(f"Difference {100*(pb-pa):+.2f} pts ({rel:+.1%} relative)")
        print(f"{1-x.alpha:.0%} CI of difference: {100*lo:+.2f} to {100*hi:+.2f} pts")
        print(f"z = {z:.2f}, two-sided p = {p:.3f} -> {'significant' if p < x.alpha else 'NOT significant'} at {1-x.alpha:.0%}")
        if srm < 0.001:
            print(f"WARNING: sample ratio mismatch (p={srm:.1e}). The split is broken; don't trust the result.")

if __name__ == "__main__":
    main()

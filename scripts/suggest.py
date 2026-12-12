#!/usr/bin/env python3
"""Free demand check via Google autocomplete (~50 probes per seed).
python3 suggest.py "ai presentation maker" [--hl en] [--gl in]
Prints distinct completions and a count. 30+ = real demand; under 5 = little.
"""
import argparse, json, string, time, urllib.parse, urllib.request
ap = argparse.ArgumentParser(); ap.add_argument("seed"); ap.add_argument("--hl", default="en"); ap.add_argument("--gl", default="us")
a = ap.parse_args()
probes = [a.seed] + [f"{a.seed} {c}" for c in string.ascii_lowercase] + \
    [f"{q} {a.seed}" for q in ["how", "what", "why", "best", "is", "can", "does", "which"]] + \
    [f"{a.seed} {p}" for p in ["for", "vs", "without", "with", "to", "free", "alternative", "near", "like"]]
seen = []
for p in probes:
    url = "https://suggestqueries.google.com/complete/search?client=firefox&hl=%s&gl=%s&q=%s" % (a.hl, a.gl, urllib.parse.quote(p))
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=10) as r:
            for s in json.loads(r.read().decode("utf-8", "replace"))[1]:
                if s not in seen: seen.append(s)
    except Exception as e:
        print(f"# probe failed (NOT OBSERVED): {p}: {e}")
    time.sleep(0.15)
for s in seen: print(s)
print(f"# {len(seen)} distinct completions for '{a.seed}' (source: Google autocomplete, FETCHED)")

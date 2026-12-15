#!/usr/bin/env python3
"""Local rank grid: where a business shows up for a search across points around it.

  python3 geo_grid.py --lat 19.0760 --lng 72.8777 --km 3 --size 5 --query "dentist" --business "Smile Studio"

With GOOGLE_MAPS_API_KEY set it asks Places Text Search (New) from each point (paid per request
after the free tier, check Google Maps Platform pricing). Without a key it prints a Maps link per
point to check by hand. Writes grid-<query>.csv. Approximation of Maps, not identical to it.
"""
import argparse, csv, json, math, os, re, urllib.parse, urllib.request

def points(lat, lng, km, size):
    step = (2 * km) / (size - 1) if size > 1 else 0
    for r in range(size):
        for c in range(size):
            dy, dx = km - r * step, -km + c * step  # north at the top
            yield r, c, lat + dy / 110.574, lng + dx / (111.320 * math.cos(math.radians(lat)))

def norm(s): return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()

def rank_at(key, query, business, la, lo, radius):
    body = {"textQuery": query, "pageSize": 20,
            "locationBias": {"circle": {"center": {"latitude": la, "longitude": lo}, "radius": radius}}}
    req = urllib.request.Request("https://places.googleapis.com/v1/places:searchText", json.dumps(body).encode(),
          {"Content-Type": "application/json", "X-Goog-Api-Key": key, "X-Goog-FieldMask": "places.displayName"})
    places = json.load(urllib.request.urlopen(req, timeout=20)).get("places", [])
    b = norm(business)
    for i, p in enumerate(places, 1):
        if b in norm(p.get("displayName", {}).get("text", "")): return i, places
    return None, places

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--lat", type=float, required=True); a.add_argument("--lng", type=float, required=True)
    a.add_argument("--km", type=float, default=3); a.add_argument("--size", type=int, default=5)
    a.add_argument("--query", required=True); a.add_argument("--business", required=True)
    a.add_argument("--radius", type=int, default=500, help="bias circle per point, metres")
    x = a.parse_args()
    key = os.environ.get("GOOGLE_MAPS_API_KEY")
    grid = [["?"] * x.size for _ in range(x.size)]; rows = []
    for r, c, la, lo in points(x.lat, x.lng, x.km, x.size):
        link = f"https://www.google.com/maps/search/{urllib.parse.quote(x.query)}/@{la:.5f},{lo:.5f},15z"
        pos, top3 = None, ""
        if key:
            try:
                pos, places = rank_at(key, x.query, x.business, la, lo, x.radius)
                top3 = " | ".join(p.get("displayName", {}).get("text", "") for p in places[:3])
                grid[r][c] = str(pos) if pos else "--"
            except Exception as e:
                grid[r][c] = "err"; top3 = str(e)[:80]
        rows.append([r, c, f"{la:.5f}", f"{lo:.5f}", pos or "", top3, link])
    fn = f"grid-{re.sub(r'[^a-z0-9]+', '-', x.query.lower()).strip('-')}.csv"
    with open(fn, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["row", "col", "lat", "lng", "position", "top3", "maps_link"]); w.writerows(rows)
    print(f'"{x.query}" for {x.business}, {x.size}x{x.size} over {x.km} km (north at top)')
    for line in grid: print("  " + " ".join(f"{v:>4}" for v in line))
    if key:
        found = [int(v) for line in grid for v in line if v.isdigit()]
        print(f"top 3 at {sum(v <= 3 for v in found)}/{x.size**2} points, missing at {sum(v == '--' for l in grid for v in l)}")
    else:
        print("no GOOGLE_MAPS_API_KEY: open the maps_link per point in", fn, "and fill in position by hand (signed out)")
    print("wrote", fn)

if __name__ == "__main__": main()

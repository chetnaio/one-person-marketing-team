---
name: local-seo-grid
description: Local SEO for a business people find on Google Maps: checks where it ranks across a grid of points around the shop (not just from one spot), audits the Business Profile against the top 3 competitors at each weak point, and returns the few fixes that move the map pack: category, profile basics, reviews, photos, local pages and citations. Follows Google's own relevance, distance and prominence guidance and its review rules. Use for "local SEO", "Google Maps ranking", "map pack", "Google Business Profile", "why don't we show up nearby", "geo-grid", or a multi-location business.
when_to_use: local seo, google maps ranking, map pack, local pack, google business profile, gbp audit, near me, geo grid, rank heatmap, local citations, more reviews, multi-location seo
argument-hint: "[business name + address or Maps link] [2-3 searches customers use] [grid size, default 5x5 over 3 km]"
version: 0.1.0
---

# Local SEO grid

Load `../marketing-ground-rules/SKILL.md` and `../marketing-ground-rules/references/search-facts.md`.

"We rank #1" usually means "we rank #1 standing in our own shop". Local results change every
few hundred metres, so measure across the area customers actually search from.

Google says local results come from **relevance, distance and prominence**
([Google Business Profile Help](https://support.google.com/business/answer/7091)). Distance
you can't change. Everything below works on the other two.

## Phase 1: the grid

Pick 2 or 3 searches real customers type ("dentist", "teeth whitening near me", not your brand
name). Then:

```bash
python3 scripts/geo_grid.py --lat 19.0760 --lng 72.8777 --km 3 --size 5 \
  --query "dentist" --business "Smile Studio"
```

With a Google Maps Platform key in `GOOGLE_MAPS_API_KEY` it asks Places Text Search from each
point and records your position (1-20, or `--` when you're not in the top 20). Without a key it
prints a link per point to check by hand. Either way it writes a grid like:

```
      W        ·        E
N   7   4   3   5  --
    4   2   1   2   6
·   3   1   1   1   4
    6   2   1   3   9
S  --   8   4  11  --
```

Label it honestly: the API result is close to Maps but not identical, and a hand check depends
on the checker's signed-in history. Re-run on the same points every 4 weeks.

## Phase 2: who beats you where

At every weak point (4 or worse), note the top 3. For each competitor and for you:

| | Primary category | Extra categories | Reviews | Rating | Last review | Photos | Hours set | Site page for this service |
|---|---|---|---|---|---|---|---|---|

The gap is usually one of: wrong primary category, no page for the service, far fewer recent
reviews, or a thin profile.

## Phase 3: the fix list (top 5, in order)

1. **Primary category** matches the search you want. This is the biggest relevance lever.
2. **Profile complete and accurate**: name exactly as on the sign (no keywords stuffed in),
   address, hours incl. holidays, phone, services, attributes, a real description.
3. **Reviews, asked the right way**: ask every customer with one short link, reply to every
   review. Never pay, discount or gift for reviews, never ask only happy customers, never
   write them yourself. Google removes these and can restrict the profile
   ([Maps content policy](https://support.google.com/contributionpolicy/answer/7400114)).
4. **A page per service and per location** on the site, with the same name, address and phone,
   a map, real photos and LocalBusiness schema. Link it from the profile.
5. **Citations**: the same name, address and phone on the directories that rank for your
   searches. Fix mismatches first, then add the missing ones that rank.

Each fix gets an owner, a date and the grid points it should move.

## Output

`./seo/local/<business>-<date>.md`: the grid per search, the competitor table, the 5 fixes and
the date of the next grid run. Multi-location: one grid per location, worst first.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Why don't we show up for 'dentist' unless you're next door?"

```markdown
Grid "dentist", 5×5 over 3 km: #1 at 4 central points, outside the top 10 on the north-west edge.
Weak points: top 3 there all use "Dentist" as primary; ours is "Cosmetic dentist".
They average 410 reviews (newest 2 days ago); we have 96 (newest 5 weeks ago).
Fixes: 1 primary → Dentist · 2 review ask in the checkout SMS · 3 /teeth-whitening page linked from profile.
Next run: 12 Jan, same 25 points.
```

## What it won't do

- Suggest fake reviews, review gating, keyword-stuffed names, fake addresses or virtual offices.
- Promise a rank. Distance is Google's call, and some points stay out of reach.
- Edit the Business Profile itself. It hands you the changes; a person makes them.

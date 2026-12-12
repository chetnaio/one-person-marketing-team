---
name: creative-fatigue-check
description: Checks which live Meta (or TikTok, YouTube, Google Demand Gen) ads are wearing out, using frequency, CTR and cost-per-result trends plus Meta's own delivery labels, and says which to refresh, how (new format on the winning angle first), and how many new ads the budget can actually judge. Use when someone says my ads are tired, performance is dropping on an old ad, frequency is high, creative fatigue, or "when should I refresh creatives".
when_to_use: creative fatigue, ads are tired, frequency too high, refresh creatives, how often to make new ads, ad performance dropping over time, creative limited
argument-hint: "[ads export or 'connected'] [daily budget] [target CPA]"
version: 0.2.0
---

# Creative fatigue check

Load `../marketing-ground-rules/SKILL.md` and `references/fatigue-facts.md` first.

## The signal

Look at a window of at least three days with spend held roughly flat, and check three lines:

- **frequency** going up (the same people see it again),
- **CTR** going down (they stop reacting),
- **cost per result** going up (you pay for it).

A single bad day proves nothing. Two of the three moving the wrong way: keep an eye on it. All
three together: the ad is worn out and needs replacing. Meta also labels it:
**Creative limited** (cost per result above your past ads, under 2×) and **Creative
fatigue** (2× or more). Those labels count every exposure of that image or video,
including in your other campaigns.

## Steps

1. Pull per-ad daily rows for the last 21 days: spend, impressions, reach, frequency,
   link CTR, cost per result, delivery label, start date.
2. For each ad with real spend (at least 2× target CPA lifetime), compare its last 7 days
   to its best 7-day window. Flag: CTR down ≥ 20%, cost per result up ≥ 30%, frequency
   up. Run `python3 ../../scripts/fatigue.py ads.csv` if the export is a CSV.
3. Check **diversity**: group live ads by concept (angle + format), not by file.
   Meta treats very similar ads as one, so ten crops of one video fatigue together.
4. Decide per flagged ad:
   - **Refresh the format first, keep the angle** (the angle is proven): a still → a
     short video, a founder clip → a UGC-style demo, a feature list → a single bold claim.
   - **New angle** only when a new format on the same angle also fatigues within 2 weeks.
   - **Leave it** if it's still at or under target CPA: fatigue is a cost problem, not an age problem.
5. Size the refresh to the budget (our rule of thumb, see the facts file):

| Daily spend | Live ads to judge | New concepts |
|---|---|---|
| under $50 | 3 to 6 | 2 to 3 every two weeks |
| $50 to 150 | 6 to 10 | 3 to 5 a week |
| above $150 | 10 to 20+ | weekly launches |

## Output

A table: ad · days live · frequency · CTR best → now · cost/result best → now · verdict
(keep / watch / refresh format / new angle) · the brief for its replacement in one line.
End with the creative brief list for the next batch, handed to `ad-testing-matrix`.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Which of my live ads are fatiguing?"

```markdown
| Ad | Days live | Frequency | CTR first 7d → last 7d | CPA trend | Call |
| UGC_founder_v2 | 41 | 4.8 | 1.9% → 0.9% | +58% | replace this week |
| Demo_static_3 | 22 | 2.1 | 1.4% → 1.3% | flat | keep |
Budget can judge 2 new ads a week. Replacement brief: same angle, new hook and first frame.
```

## What it won't do

- Needs daily ad-level data for at least 14 days.
- A CTR drop with steady CPA is a watch, not a kill.

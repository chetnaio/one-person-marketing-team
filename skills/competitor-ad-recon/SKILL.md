---
name: competitor-ad-recon
description: Pulls and reads competitors' live ads from the Meta Ad Library, Google Ads Transparency Center, LinkedIn Ad Library and TikTok Creative Center, sorts them by angle, format and how long they've run, and finds the gaps nobody is using. Use when someone says what are competitors running, spy on ads, ad library research, what ads is <brand> running, find ad ideas from competitors, or before a creative batch.
when_to_use: competitor ads, ad library, what is competitor running, ad spy, meta ad library research, competitor creative analysis, ad inspiration, long running ads
argument-hint: "[competitor names or domains] [country]"
version: 0.2.0
---

# Competitor ad recon

Load `../marketing-ground-rules/SKILL.md` first.

The point isn't a mood board. It's two answers: **what has been running longest** (the
closest public signal that an ad works) and **what nobody is doing** (where we can stand out).

## Phase 1. Pick 3 to 6 competitors

True peers (same buyer, same price band) plus one aspirational leader. Ask once if unclear.

## Phase 2. Collect

| Source | URL | What it tells you |
|---|---|---|
| Meta Ad Library | facebook.com/ads/library (country, "All ads", search the Page) | Every live ad, start date, platforms, variants |
| Google Ads Transparency | adstransparency.google.com | Search, YouTube, Display ads by advertiser |
| LinkedIn Ad Library | linkedin.com/ad-library | B2B creative and copy |
| TikTok Creative Center | ads.tiktok.com/business/creativecenter | Top ads by region/industry |

These pages are JS-heavy: use a browser (or a scraper/API if one is connected). Per ad record:
`brand · ad id · start date · days live · format · hook (first line / first spoken words) ·
angle · offer · CTA · landing URL · variants count`. Save to `./campaigns/recon/<date>.csv`.

## Phase 3. Read it

1. **Long runners.** Ads live 60+ days, and anything the brand cloned into 3+ variants.
   These are the ones the competitor is paying to keep.
2. **Angle map.** Group every ad into 4 to 8 angles (price, speed, quality, fear,
   identity, proof, novelty). Count per brand. A brand with 80% of ads on one angle has found its pitch.
3. **Format map.** Still, UGC, founder, demo, carousel, tier list, podcast clip, meme.
4. **Hooks bank.** Copy the 10 strongest opening lines verbatim, with brand and days live.
5. **Landing pages.** Open the long runners' landing pages: dedicated page or homepage?
6. **Gaps.** Angle × format cells nobody fills, and claims everyone makes (so they no longer differentiate).

## Output

`./campaigns/recon/recon-<date>.md`:

- **The read**: one line on what the market is saying and the one gap to take.
- Long runners table (brand, days, format, hook, angle).
- Angle × brand count table, format × brand count table.
- Hook bank (verbatim, attributed).
- 3 test ideas for `ad-testing-matrix`, each naming the gap it fills.

Never copy a competitor's ad 1:1 for publishing. Borrow the structure, never their
claims, logos, footage or people.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "What have Gamma and Canva been running longest in the Meta Ad Library?"

```markdown
| Advertiser | Ad | Live since | Format | Angle | Why it probably works |
| Gamma | "Make a deck while your coffee brews" | 94 days | screen demo | speed | shows the full flow in 8 s |
| Canva | "Presentations for teams" | 61 days | carousel | collaboration | real team logos |
Gap: nobody runs a founder/investor angle. Hook bank (12) in recon-1214.md.
```

## What it won't do

- Run length hints at what works; the library shows no spend or results.
- It learns the mechanism; it never copies a competitor's creative.

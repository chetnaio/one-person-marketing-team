---
name: ad-testing-matrix
description: Turns one chosen angle into a named grid of ad concepts (4 hooks × 3 formats = 12 cells by default), each with hook, visual, primary text and CTA, cell IDs that carry into file names, UTMs and the results review, and an honest budget check of how many cells the spend can actually judge. Use when planning a creative test, a new batch of ads, a launch campaign, or when someone says what ads should we make, give me ad ideas for this angle, or build a testing plan.
when_to_use: ad testing plan, creative test, what ads should we make, ad concepts, ad matrix, hooks for ads, ad batch, launch ads, new creatives for meta, testing framework
argument-hint: "[angle or product] [platform] [daily budget] [target CPA]"
version: 0.3.0
---

# Ad testing matrix

Load `../marketing-ground-rules/SKILL.md` and `references/format-evidence.md` first.

## Phase 1. Fact sheet and angle

Write the fact sheet (claim gate). Then one **angle**: the single idea the whole batch
argues ("You don't need a designer to ship a deck"). If there are several, pick one and
park the rest. A matrix with mixed angles can't tell you which angle won.

## Phase 2. Four hooks (rows)

| Row | Hook type | Shape | Fits |
|---|---|---|---|
| H1 | Direct | The claim or the offer, plainly | People who already know you (retargeting, branded) |
| H2 | Question | The pain in the buyer's own words | Feel the problem, no solution named yet |
| H3 | Proof | A number, a result, a real customer line | Comparing options |
| H4 | Contrarian | Against the default way of doing it | Cold traffic that doesn't know the problem |

Cold prospecting is mostly H2 to H4. A matrix of only H1 is a retargeting campaign,
whatever the targeting says. Every hook must pass the claim gate. Pull the buyer's words
for H2 from reviews, comments, support tickets or Reddit, quoted, not paraphrased.

## Phase 3. Three formats (columns)

Default columns: **A static**, **B video (9:16)**, **C carousel**. Swap columns for the
platform (for example UGC-style demo, founder to camera, tier list, podcast clip).
Use `references/format-evidence.md` to choose: stills last longest; creator videos burn
out fastest; videos that open on a face or hands and show the product in 2 seconds are the norm.

## Phase 4. Fill each cell

Name each cell `T<hook number><format letter>`, for example `T2B` = hook 2 as a video. Per cell:

- **Hook**: the first line on screen or the first spoken line (≤ 8 words for video overlays).
- **Visual**: one sentence a designer or generator can act on.
- **Primary text**: ≤ 125 characters before "See more", with one customer phrase.
- **CTA** and **landing page**: the page headline should repeat the hook almost word for word.
- **UTM**: `utm_campaign=<campaign>&utm_content=<cell name>`.

Files carry the cell name: `T2B_9x16_v1.mp4`. That's what lets results map back.

## Phase 5. Honest budget check

Minimum to judge = cells × 2 × target CPA. Run
`python3 ../../scripts/budget_math.py --cpa <cpa> --cells 12 --daily <budget>`.
If the budget can't judge 12 within ~3 weeks, cut to the cells that fit and say which:
usually the 4 hooks in one format first (which hook wins), then the winner across formats.

## Output

`./campaigns/<campaign>/test-grid.md` (the 4 × 3 grid, then a card per cell) and `test-grid.json`:

```json
{ "angle": "", "campaign": "", "created": "YYYY-MM-DD",
  "tests": [ { "cell": "T1A", "hook": { "type": "direct", "line": "" }, "format": "static",
               "visual": "", "body": "", "cta": "", "page": "", "utm_content": "T1A" } ] }
```

In chat: the angle, the grid (hooks × formats, hook text in each cell), which cells to run
first given the budget, and the "To make this true" list if any.

## Results review (after ≥ 2× CPA per cell)

Per cell: spend, results, cost per result, CTR, verdict. Read **rows** first (which hook
type won across formats) and **columns** second. Kill a cell only after 2× target CPA with
zero results, or 3+ days at ≥ 1.5× target. Never on under 72 hours of data.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "12-ad test matrix for the angle 'a deck in 2 minutes'."

```markdown
| Hook \ Format | Talking head | Screen demo | Static |
| "Weekend lost to slides?" | A1 | A2 | A3 |
| "2 minutes. 12 slides." | B1 | B2 | B3 |
| "Investors read 3 minutes" | C1 | C2 | C3 |
| "Your designer is on leave" | D1 | D2 | D3 |
Budget check: ₹60k over 10 days judges 4 cells, not 12. Run the A-D hooks on talking head first.
```

## What it won't do

- Honest about budget: it will cut the matrix rather than spread money too thin to read.
- Results read on the business metric, not CTR alone.

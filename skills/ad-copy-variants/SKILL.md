---
name: ad-copy-variants
description: Writes ad copy variants for Google Search (RSA headlines and descriptions), Meta, LinkedIn and X from a winning ad or a brief, changing one element at a time so tests isolate what works, within each platform's character limits, and checked against the claim gate. Use when someone asks for ad copy, headlines, RSA assets, primary text, more variants of a winning ad, or ad copy for a launch.
when_to_use: ad copy, write headlines, rsa headlines, google ads copy, meta primary text, ad variations, more versions of this ad, linkedin ad copy
argument-hint: "[platform] [winning ad or brief] [how many]"
version: 0.2.0
---

# Ad copy variants

Load `../marketing-ground-rules/SKILL.md` first. Write the fact sheet before any line.

## Limits (check with `python3 ../../scripts/char_check.py`)

| Platform | Field | Limit |
|---|---|---|
| Google RSA | Headline ×15 | 30 chars |
| Google RSA | Description ×4 | 90 chars |
| Google RSA | Path ×2 | 15 chars |
| Meta | Primary text | 125 shown before "See more" |
| Meta | Headline | ~40 shown |
| LinkedIn | Intro text | 150 shown before "see more" |
| LinkedIn | Headline | ~70 shown |
| X | Post | 280 (Premium longer) |

## From a winner: change one thing at a time

Name the winner's parts: hook pattern, proof, offer, CTA. Then write variants in groups:

- **Same pattern, new proof** (half the batch): keeps what works, tests the evidence.
- **New hook, same body** (a quarter): question, number-led, contrarian.
- **New offer or CTA** (a quarter).

Label each with what changed: `V3 · hook: question · rest = winner`.

## Google RSA specifics

- Write 15 headlines across these roles so any combination reads well: 3 with the keyword
  theme, 3 benefit, 3 proof (numbers, ratings that are real), 2 offer, 2 CTA, 2 brand.
- Pin only when legally needed (a disclaimer) or for the brand in position 1; pinning cuts combinations.
- No two headlines saying the same thing in other words; Google counts that against "Ad strength".

## Meta and LinkedIn specifics

- First line carries the whole ad; the rest is for the 10% who expand.
- Use a buyer's real phrase (from reviews or comments) at least once per variant.
- One CTA per ad.

## Output

A table: ID · what changed · hook · body · CTA · char counts (all within limits). Then 1 line
on which 2 to test first and why. No hype words (see ground rules).

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "5 Meta primary text variants for our 'deck in 2 minutes' angle."

```markdown
| # | Changed | Primary text (≤125 shown) |
| 1 | control | Your investor deck, drafted in 2 minutes. Edit it like a doc. |
| 2 | hook: pain | Stop losing a weekend to slide formatting. Draft the deck in 2 minutes. |
| 3 | proof | 2 minutes from prompt to a 12-slide investor deck. Try it free. |
All within limits (char_check.py). One change per variant vs the control.
```

## What it won't do

- Every claim must pass the claim gate; "2 minutes" needs to be true for a typical user.
- It writes copy, not the visual. Pair with ad-testing-matrix for what to test first.

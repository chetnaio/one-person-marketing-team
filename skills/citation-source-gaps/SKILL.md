---
name: citation-source-gaps
description: Finds the third-party pages AI answers lean on for a category (roundups, "best X" lists, Reddit threads, review sites, YouTube, Wikipedia, directories) where competitors appear and the brand doesn't, and builds a placement plan with the specific page, who runs it, what it takes to get in, and a ready pitch backed by real proof. Use when someone says get us into best-of lists, why do AI answers cite these sites, digital PR for AI, earn citations, or after ai-visibility-audit finds an outside-source gap.
when_to_use: citation gaps, get listed in roundups, best of lists, digital pr for ai, earn citations, reddit presence, review sites, where does chatgpt get its info
argument-hint: "[brand] [category] [competitors]"
version: 0.2.0
---

# Citation source gaps

Load `../marketing-ground-rules/SKILL.md` first.

## Steps

1. **Collect the cited sources** for the category questions (from the audit notes, or run 10 category
   and comparison questions). List every cited URL with the engine and question.
2. **Classify** each: roundup/list · Reddit/forum · review site (G2, Capterra, Product Hunt) ·
   YouTube · Wikipedia/reference · news · competitor's own page · directory.
3. **Gap list**: sources cited 2+ times that name competitors and not the brand. Rank by times cited × engines.
4. **Per gap, find the path in**:
   - **Roundup**: author, last updated date, how others got in (affiliate? submissions? the author's own test?), contact.
   - **Review site**: is there a profile? How many reviews vs competitors? Real customers to ask.
   - **Reddit/forum**: only where someone at the company has real standing to answer. Disclosed, helpful,
     no fake accounts, ever.
   - **YouTube**: creators who reviewed competitors; what would make a fair review possible.
   - **Wikipedia**: only if notable by independent coverage; never write your own article.
5. **Pitch**: short, specific, with the proof (a number, a customer, a free account for testing).
   Draft only. Never send.

## Output

`./campaigns/ai-search/citation-gaps-<date>.md`: the read (the 3 sources that would move the most answers),
gaps table (source · kind · cited by engines · competitors named · path in · effort), drafted pitches.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Which best-of lists does Perplexity cite for AI presentation tools that leave us out?"

```markdown
| Source cited | Kind | Cited in | We're on it? | Way in |
| zapier.com/blog/best-ai-presentation-makers | roundup | 6 of 12 | no | pitch the editor with the 2-min deck demo |
| r/startups "what do you use for decks" | thread | 4 of 12 | no | a person replies with an honest comparison |
| g2.com/categories/presentation | review site | 3 of 12 | listed, 4 reviews | ask 10 happy users for reviews |
```

## What it won't do

- It finds the gaps and drafts the pitch; getting listed depends on the editor or community.
- Never fakes reviews or seeds threads with sock puppets.

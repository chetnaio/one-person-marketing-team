---
name: citation-source-gaps
description: Finds the third-party pages AI answers lean on for a category (roundups, "best X" lists, Reddit threads, review sites, YouTube, Wikipedia, directories) where competitors appear and the brand doesn't, and builds a placement plan with the specific page, who runs it, what it takes to get in, and a ready pitch backed by real proof. Use when someone says get us into best-of lists, why do AI answers cite these sites, digital PR for AI, earn citations, or after ai-visibility-audit finds an outside-source gap.
when_to_use: citation gaps, get listed in roundups, best of lists, digital pr for ai, earn citations, reddit presence, review sites, where does chatgpt get its info
argument-hint: "[brand] [category] [competitors]"
version: 0.1.0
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

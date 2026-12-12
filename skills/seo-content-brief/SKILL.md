---
name: seo-content-brief
description: Writes a content brief (or the full draft) for one page that should rank in Google and be quoted by AI answers. Reads the current top results and AI citations for the query, then specifies format, the questions as H2s with 40 to 80 word answer blocks, the original data or experience to include, entities to name, and the specific gap to beat. Use when someone asks for a content brief, an SEO article, a blog post that ranks, to rewrite a page for SEO, or after seo-keyword-plan picks a family.
when_to_use: content brief, seo article, blog post for seo, write a page that ranks, rewrite for seo, optimize this article, comparison page, alternatives page
argument-hint: "[target query] [brief | draft] [existing URL, optional]"
version: 0.2.0
---

# SEO content brief

Load `../marketing-ground-rules/SKILL.md` and `../marketing-ground-rules/references/search-facts.md`.

## Steps

1. **Read the results**, not a keyword tool's guess: fetch the top 5 for the query and the
   conversational version, plus any AI Overview citations. Note format, date, depth, and how
   many standalone answers and concrete facts each has.
2. **Match the format, beat the substance.** If the top 5 are comparisons, write a comparison.
3. **Say exactly what's missing**: "none of the top five shows a real before-and-after", not
   vague notes like "go deeper".
4. **Find the advantage**: original data, a screenshot of the real thing, a practitioner's step,
   a quote from a named person. If there's none, the brief says so and asks for one.

## The brief

```markdown
# Brief: <working title>
Target query: · Conversational targets (2–3 AI-style questions):
Intent: · Format (from the results): · Length: match the winners' depth, not a number
Search Console now: <position/impressions or "new page">

## The answer (40–60 words, the opening paragraph)
## H2s (each phrased as the question, each opens with a 40–80 word self-contained answer)
## Must include
- Original data / proof:
- Entities to name (brand, product, competitors, tools):
- Quotes with names:
- Visible "Updated <month year>" and an author with a real bio
## Content gap we beat
## Internal links (to and from)
## Schema: Article + Organization/Person (sameAs). No HowTo. FAQ only for structure.
## Don't
- No claims outside the fact sheet. No filler intro. No "In today's fast-paced world".
```

## Draft mode

Write the page to the brief. Each answer block must make sense if lifted alone: the first
sentence answers, names the entity, and carries a number when there is one. Then self-check:
does every H2 open with its answer? Is there at least one fact nobody else on page 1 has?

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Content brief for 'gamma alternatives'."

```markdown
**Search intent:** switcher comparing 5 to 8 tools; top 5 results are all listicles with a table.
**Beat them on:** real side-by-side test (same prompt in each tool, screenshots, time to first deck).
**Answer-first block:** 2 sentences naming the top 3 picks and who each suits.
**Outline:** comparison table · one H2 per tool (best for, price, a limit) · how we tested · FAQ (4)
**Must not:** claim "best" without the test; trash competitors.
```

## What it won't do

- The test and screenshots have to be real; it will leave a marked placeholder rather than invent them.
- It reads the live results today; a brief older than about 3 months should be refreshed.

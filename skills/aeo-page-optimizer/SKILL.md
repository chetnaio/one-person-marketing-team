---
name: aeo-page-optimizer
description: Rewrites an existing page so AI answers (ChatGPT, Perplexity, AI Overviews) can lift and cite it. Adds answer-first blocks under question headings, original data, named quotes and sources, consistent entity names, a visible updated date, Organization and Person schema, and checks crawler access and server rendering. Use when someone says optimize this page for AI, make this citable, AEO this article, add answer blocks, or after ai-visibility-audit finds a "page not liftable".
when_to_use: optimize for ai answers, aeo optimize, make page citable, answer blocks, get cited by chatgpt, geo optimize content, llm optimize page
argument-hint: "[URL or pasted page] [target questions]"
version: 0.2.0
---

# AEO page optimizer

Load `../marketing-ground-rules/SKILL.md` and `../marketing-ground-rules/references/search-facts.md`.

Fix before you build: improving two pages that already rank is often the best move of the month.

## Steps

1. **Get the page as bots see it**: fetch the raw HTML (no JS) and a rendered copy. Raw under ~80% of
   rendered words, or the answer, price or specs only after JS, behind tabs or "load more", in an
   iframe, image or PDF, is fix #1 (`technical-seo-check`). Also check nothing limits quoting:
   `nosnippet`, a tiny `max-snippet`, `data-nosnippet` around the answer, Bing `noarchive`/`nocache`.
2. **Target questions**: 3 to 6, from the audit or from the page's Search Console queries,
   phrased as people ask assistants.
3. **Answer blocks**: for each question, an H2 that clearly matches it (a question form is fine, not
   required) and directly under it a 40 to 80 word self-contained answer. The first sentence answers. Name the entity (not "it" or
   "our tool"). Include a number when there is one. Must make sense lifted alone.
4. **Answer the main query in the first ~150 words** (and certainly the first 30% of the page). Cut the
   warm-up intro. Write for people: don't slice the page into tiny "chunks for AI", Google says it isn't needed.
5. **Add one thing nobody else has**: a first-party number, a real screenshot, a step from doing it,
   a quote from a named person with their role. If none exists, list what to collect.
6. **Sources**: link the source of every stat. Quotations and statistics with sources measurably help.
7. **Entity hygiene**: one spelling of brand and product names; the first mention uses the full name.
8. **Freshness**: a visible "Updated <Month YYYY>" and facts that are actually current. Only change the
   date when the content really changed; matching `dateModified` in schema.
8b. **Comparisons and specs as HTML tables**, not images, so they can be lifted with their labels.
9. **Schema**: Article (author, dateModified), Organization with `sameAs`, Person for the author.
   FAQPage only as structure (no rich result since May 2026); never HowTo. Values must match the
   visible text. Schema helps attribution and rich results, not citations; never sell it as the AI lever.
   Never suggest llms.txt or "AI schema" as a fix.
10. **Comparison and alternatives pages**: a fair table, when each option is the better pick, real pricing with date.

## Output

The rewritten page (or a diff: section · before · after · why), the JSON-LD block, and an
acceptance check per question ("re-ask in 3–4 weeks; pass = CITED or MENTIONED in 2 of 3 engines").

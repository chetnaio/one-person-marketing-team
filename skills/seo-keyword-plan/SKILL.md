---
name: seo-keyword-plan
description: Builds a decided keyword and topic plan for a site, covering both Google searches and the long conversational questions people ask ChatGPT, Perplexity and AI Overviews. Seeds from six lenses, checks real demand cheaply (Google autocomplete, Search Console, a volume tool if connected), validates each topic family, and returns the one family to commit to now, a short NEXT list, and briefs. Use when someone asks for keyword research, an SEO plan, content strategy, what should we write about, or which topics to rank for.
when_to_use: keyword research, seo plan, content plan, what should we blog about, topics to rank for, seo strategy, find keywords, content gaps, topic clusters
argument-hint: "[site or product] [main buyer] [Search Console export, optional]"
version: 0.3.0
---

# SEO keyword plan

Load `../marketing-ground-rules/SKILL.md` and `../marketing-ground-rules/references/search-facts.md` first.

A plan is a decision, not a spreadsheet. The output commits to **one topic family now**
(two at most), names what would move each NEXT item, and drops the rest with a reason.

## Phase 1. Seed with six lenses (20 to 30 seeds)

1. **What you sell**, in the buyer's words, not internal names.
2. **Problems you solve**, phrased by people who have them.
3. **Outcomes** they want.
4. **Your angle**: seeds where your positioning is the answer.
5. **Adjacent topics** where the buyer already spends attention.
6. **Company you want to keep**: the tools, rivals, frameworks and people you'd like to be listed beside. Assistants recommend by association, so this lens matters more than it used to.

Tag each seed with lens and intent (informational / commercial / transactional). Group into
**4 to 8 topic families**, each big enough for one hub and 3 to 7 supporting pieces.

## Phase 2. Cheap demand check (every family)

- `python3 ../../scripts/suggest.py "<seed>"` (free Google autocomplete, ~50 probes: a–z, questions, prepositions, "vs"). 30+ distinct completions = real demand; 2 = not.
- Search Console: queries and pages with impressions for the family (strongest evidence there is).
- A volume tool if one is connected (Ahrefs, Semrush, DataForSEO, Keyword Planner). Label the source.
- Collect **AI-native questions** (long, conversational, near-zero Google volume) from autocomplete question probes, Reddit, support tickets, sales calls.

Cut families with no evidence in either space here, before anything expensive.

## Phase 3. Look at the results (at most 5 families)

For the 5 to 10 strongest keywords per family: fetch the results page and the top 3 to 5
pages. Record type (guide, list, tool, product page, forum), date, depth, whether an AI
Overview shows and who it cites. Run the conversational version too and note who gets cited.

Then validate each family:

| Check | Pass when |
|---|---|
| Demand | Search Console impressions, a volume source, or rich autocomplete, or observed AI questions |
| Market, not product | People search the problem, not your feature's name |
| Winnable | Thin, dated or forum results in the top 5, or a mix of big and niche sites |
| Advantage | You have original data, a method or practitioner experience others don't |

Two or more misses: shrink it to one article or let it go. If the family flopped but you hold a real
edge on it, fold that edge into a family people do look for and use it as the hook there.

## Phase 4. Decide

Score each surviving family: business value (H/M/L), opportunity (H/M/L, and pages already at
positions 8 to 30 are "striking distance"), and AI visibility:
`answer_eats_click` (yes when the AI Overview already settles the question on its own) and
`can_win_citation` (yes when the pages cited today are weaker than what you could publish, on
format or on data).

Then sort:

- **Do now**: high value with high opportunity, as long as the click isn't eaten or you can win the citation. Also any family with pages already sitting at positions 8 to 30, because improving those beats starting fresh.
- **Queue**: high value, medium opportunity, and you can win the citation.
- **Park**: low value, or the AI answer eats the click and you can't win the citation.

Only one family goes in Do now. Each queued family says which single piece of evidence would move it up.

## Output

`./campaigns/seo/keyword-plan-<date>.md`:

- **The read**: the one family to commit to and why, in one line with the evidence.
- Families table: family · verdict · one-line reason · confidence.
- For the NOW family: hub + spokes backlog (title, target query, conversational targets, type), each routed to `seo-content-brief`.
- Programmatic shapes found ("X vs Y", "X for [industry]") with 2+ observed examples → `programmatic-seo`.
- What wasn't measured, named as gaps.

Never enrich every keyword in the tail. If you're about to fetch results for every row, stop.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Keyword plan for an AI slide maker aimed at founders."

```markdown
**Commit to:** the "pitch deck" family. Highest buyer intent we can win with pages we already have.

| Family | Example queries | Demand check | Intent | Page that owns it |
| pitch deck | pitch deck template, investor deck examples | autocomplete 10/10, Trends steady | buy | /templates/pitch-deck (new) |
| tool comparisons | gamma alternatives, beautiful.ai vs gamma | autocomplete 8/10 | switch | /compare/* |
| AI questions | "how do I make a pitch deck with AI" | asked in 3 of 4 engines | learn → buy | /blog/ai-pitch-deck |
```

## What it won't do

- Free demand checks (autocomplete, Trends, People Also Ask) give direction, not volumes. Volumes need a paid tool export.
- It won't promise rankings; it picks where you can win first.

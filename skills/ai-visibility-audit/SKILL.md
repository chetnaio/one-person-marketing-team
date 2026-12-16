---
name: ai-visibility-audit
description: Audits how ChatGPT, Perplexity, Gemini, Claude and Google AI Overviews answer a brand's buyer questions. Builds a frozen 10 to 15 question set, captures answers, scores the brand and 2 to 3 competitors as CITED, MENTIONED, ABSENT or NOT OBSERVED, finds wrong facts, diagnoses why the winners win, and returns a ranked fix plan. Use when someone says AEO, GEO, AI visibility, are we showing up in ChatGPT, LLM SEO, share of model, or why does ChatGPT recommend our competitor.
when_to_use: aeo audit, geo audit, ai visibility, show up in chatgpt, llm seo, share of model, ai search audit, perplexity mentions, ai overviews citations, chatgpt recommends competitor
argument-hint: "[brand] [domain] [category] [2-3 competitors]"
version: 0.5.0
---

# AI visibility audit

Load `../marketing-ground-rules/SKILL.md` and `../marketing-ground-rules/references/search-facts.md`.

## Measurement rules

- **A small panel beats a big crawl**: pick 10 to 15 questions and lock the wording. `ai-answer-monitor` reruns that exact panel later.
- **Label every brand in every answer** with one of four tags: **CITED** (the answer links to the brand's
  own site), **MENTIONED** (the brand appears, but someone else's page is doing the talking), **ABSENT**
  (we saw the answer and the brand isn't in it) or **NOT OBSERVED** (we never got a capture).
- **Count over observed answers**: "named in 7 of 12 observed answers".
- **Answers vary run to run**: run the top 5 questions at least 3 times, or across 2 engines. One run
  is an anecdote. A change between two audits counts only if it holds across repeat runs.
- **Readiness is not visibility**: whether engines *can* reach and quote the site (Phase 0) is scored
  apart from whether they *do* (Phases 1–4). Never blend the two into one number.
- **Every claim carries its receipt**: which engine, on what date, from where.
- **No capture, no conclusion**: an engine that errored or refused tells you nothing about the brand.
- **Google reports its own AI numbers**: with Search Console access, the generative AI performance report
  (or the API with `"scope": "generativeAi"`) gives real clicks, impressions and CTR from AI Overviews and
  AI Mode by page. Use it as the Google row's ground truth; it has no queries, so the panel still matters.
- **ChatGPT reports its own too**: a business claimed in [Business Hub](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)
  sees mentions, website clicks and discovery topics. Check whether the brand is claimed and whether its
  details match the site. Unclaimed or wrong is a fix-plan item (claiming doesn't buy visibility; it fixes facts).

## Phase 0. Readiness: can each engine reach and quote the site

Run `python3 ../../scripts/crawl_check.py https://<domain> <money pages> --probe`, or take the access
matrix from a recent `technical-seo-check`. Build one row per engine:

| Engine | Bot that matters | robots.txt | Edge probe | Page / setting controls | Verdict |
|---|---|---|---|---|---|
| Google AI Overviews / AI Mode | Googlebot | | | nosnippet, max-snippet, Search generative AI setting | |
| Gemini app | Googlebot + Google-Extended | | | | |
| ChatGPT search | OAI-SearchBot, ChatGPT-User | | | | |
| Claude | Claude-SearchBot, Claude-User | | | | |
| Perplexity | PerplexityBot, Perplexity-User | | | | |
| Copilot | bingbot | | | noarchive / nocache | |

Then check that the main answer is in the **raw HTML** (≥ 80% of rendered words; price, specs and
answers not behind tabs, "load more", iframes or `__NEXT_DATA__` only). A blocked or empty-shell
engine row is the first fix: no content work helps an engine that can't read the page. Training bots
(GPTBot, ClaudeBot, CCBot) are a business choice and don't decide citations; never call them a gap.

## Phase 1. Entity probe

Before any category question, check the engines know who the brand is. Ask "what is <brand>?" and
"what is <domain>?" in each one. A mix-up with a lookalike company, an old product or plain wrong
facts goes to the top of the report: content work can't pay off while engines attach the name to
the wrong thing.

## Phase 2. Question set (10 to 15, weighted to money)

1. **Category** (3–5): "best <category> for <buyer>", "what's the best tool to <job>"
2. **Comparison** (2–4): "<brand> vs <competitor>", "<leader> alternatives"
3. **Problem** (3–4): what the buyer would type while they still only know their headache, not the product type
4. **Brand** (2–3): "is <brand> worth it", "<brand> pricing", "does <brand> have an API"

Rewrite keywords as the question a person would type into an assistant: phrasing changes retrieval.

## Phase 3. Capture

Best evidence first:
1. **Pasted answers**: ask the user once to paste real ChatGPT / Perplexity / Gemini answers
   for the top 3 to 5 questions. These override everything else.
2. **Live engines** through a browser or API if available (Perplexity, ChatGPT search, Gemini, AI Overviews).
3. **Retrieval proxy**: run the conversational question through web search; record which
   domains dominate and whether they name the brand. Label `RETRIEVAL PROXY`.
4. **Model knowledge**: which brands you'd name unprompted. Label `MODEL KNOWLEDGE`.

Evidence line per question in `./campaigns/ai-search/notes-<date>.md`:

```
Q: "<exact question>" [kind] [engine/layer] [date]
Cites: <urls> · Names: <brands in order> · Brand: CITED/MENTIONED/ABSENT/NOT OBSERVED
Wrong facts: <field: said vs truth> or none
```

## Phase 4. Score and diagnose

Tag every brand in every captured answer. Then sanity-check the misses: if the engine read the
question as something else entirely (a different sense of the word, another country), that's a
wording problem in the panel, not a visibility gap.

Diagnose each gap in three layers, in order:
1. **Reachable**: the engine's Phase 0 row is open, the answer sits in raw HTML, and the page already
   ranks in plain Google for the keyword form of the question (Google's AI answers lean on its rankings)?
2. **Quotable**: open the handful of pages the engine did cite (usually 3 to 5). Do they answer in the first ~150 words under a
   heading that matches the query, carry original data, quotes with names and sources, facts in HTML
   text or tables, consistent entity names, a real recent date?
3. **Vouched for elsewhere**: classify every cited source (roundup/list, Reddit/forum, Wikipedia/reference,
   review site, competitor page, video). The dominant kind decides the fix.

Type each finding: **defend** · **missing page** · **page not liftable** · **outside-source gap**
(answers lean on lists/threads the brand isn't in) · **wrong fact** · **entity confusion**.

## Phase 5. Write it up

`./campaigns/ai-search/audit-<date>.md`:

```markdown
## AI visibility audit: <brand> · <date>
**The read:** <who the engines send buyers to instead, counted over the answers we captured>
**The move:** <one action, and which tag should change when it has worked>

### Readiness (can they reach and quote us)
Per-engine matrix from Phase 0 · raw vs rendered words · AI readiness score if `technical-seo-check` ran

### Who shows up (captured answers only)
| Brand | All | Category | Comparison | Problem | Brand questions |

### Question by question
| Question | Engine | <brand> | <rival 1> | <rival 2> | Why the leader is there |

### Wrong facts
| Engine | Question | Said | Truth | Likely source |

### Fix plan (1–5, leverage order)
action · questions it addresses · who does it · acceptance check

### Sources and assumptions (≤ 10 lines)
```

Open with the competitor the engines prefer and why, in a sentence a founder would repeat. Scores come later, if at all. Hand fixes to
`aeo-page-optimizer` and `citation-source-gaps`; hand the frozen set to `ai-answer-monitor`.

## Quick mode

When someone says "quick check" or "just tell me if we show up": skip the full set. Run the entity
probe plus the 3 category questions on 2 engines, and return one line per question
(who gets named, are we CITED / MENTIONED / ABSENT) and the single biggest gap. About 5 minutes.
Say it is a snapshot, not the audit.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Are we showing up in ChatGPT for AI presentation tools? We're Deckly, up against Gamma and Beautiful.ai."

```markdown
**What I found:** Gamma is named in 9 of 12 observed answers, Deckly in 2. Both Deckly mentions
lean on one 2025 roundup; deckly.com itself is never cited.
**What I recommend:** get onto the 3 roundups Perplexity cites most (see citation-source-gaps).
Proof it worked: Deckly MENTIONED in 5+ of 12 on the next ai-answer-monitor run.

| Entity | Overall | Category | Comparison | Problem | Brand |
| Gamma | 9/12 | 4/4 | 3/3 | 2/3 | n/a |
| Deckly | 2/12 | 0/4 | 1/3 | 0/3 | 1/2 |
```

## What it won't do

- Answers change run to run and by location. This is a dated sample, never a ranking.
- Without live engine access it falls back to retrieval proxy and model knowledge, labelled as such.
- It can't see private chat histories or personalised answers.

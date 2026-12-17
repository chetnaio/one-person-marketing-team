---
name: ai-answer-monitor
description: Re-runs a frozen panel of buyer questions in ChatGPT, Perplexity, Gemini and AI Overviews on a schedule (weekly or monthly), diffs answers against the last run, and flags new wrong facts, lost or won mentions, and new competitors, then drafts the correction (publisher email, FAQ entry, changelog or docs line). Use when someone asks to monitor AI answers, track brand mentions in ChatGPT, weekly AEO report, or "what is ChatGPT saying about us now".
when_to_use: monitor ai answers, track chatgpt mentions, weekly aeo report, brand answer monitoring, ai mentions tracking, llm brand monitoring, what does chatgpt say about us
argument-hint: "[path to frozen question set] [engines]"
version: 0.3.1
---

# AI answer monitor

Load `../marketing-ground-rules/SKILL.md` first.

## Setup (once)

Take the frozen question set from the latest `ai-visibility-audit` (or build 10 to 15 with its
Phase 2). Always include the **fact panel**, the questions where wrong answers cost money:

- "What is <brand>?" · "How much does <brand> cost?" · "Does <brand> have <key feature / API / free plan>?"
- "<brand> vs <top competitor>" · "<brand> alternatives" · "Is <brand> safe / legit?"

Save as `./campaigns/ai-search/panel.md` with a **truth sheet**: the correct answer for each fact
question, with its source page.

## Each run

1. Capture each question on each engine (pasted answers, browser, API, or retrieval proxy, labeled).
2. Score each answer CITED / MENTIONED / ABSENT / NOT OBSERVED for the brand and competitors.
3. Compare to the truth sheet: flag every wrong fact (price, features, availability, founding, positioning).
4. Diff against the last run. Report only changes:
   - Won or lost a mention/citation (question, engine).
   - New wrong fact, or an old one fixed.
   - A new competitor appearing.
   - A new top cited source.
5. Trace each wrong fact to its likely source: an old comparison post, a stale directory, our own
   outdated docs page, a Reddit thread. Search for the wrong phrase.
6. Draft the fix (never send it): a correction email to the publisher, a docs/FAQ entry that states
   the truth in one liftable sentence, a changelog line with a date.
7. Pull Google's own numbers when you have Search Console access: the generative AI performance report,
   or the Search Analytics API with `"scope": "generativeAi"`. No Search Console login but GA4 is linked to it?
   The [Generative AI pages report](https://support.google.com/analytics/answer/9164320) in GA4 shows the same
   numbers by page, and splits them by country and device. Log clicks, impressions and CTR from
   AI Overviews and AI Mode for the money pages, plus the query-group impression share if the card shows.
   Label it first-party, keep it next to the panel scores, never blended into them.
8. Pull ChatGPT's own numbers when the business is claimed in [Business Hub](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt):
   mentions, website clicks and discovery topics over 7 or 28 days. A mention means ChatGPT referenced
   the website (or showed the location, for a local business), not just the brand name. No prompts, so the
   panel still matters. Same rule: first-party, logged beside the panel, never blended in.

## Output

`./campaigns/ai-search/monitor-<date>.md`: one-line read ("Lost Perplexity on 2 comparison questions;
ChatGPT still says no API, traced to a 2024 G2 post"), the changes table, wrong facts with drafted fixes,
and the trend (named in N of M observed answers, run over run, next to Google's AI clicks and CTR and ChatGPT's mentions and clicks when pulled). Remember citations churn heavily week to
week: call something a trend only after it holds for 2+ runs.

## Scheduling

Pairs with a weekly routine (Monday morning). The run needs no questions: it reads `panel.md` and the
last monitor file.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Run this week's AI answer check."

```markdown
## AI answers · week of 14 Dec · 12 questions, 11 observed (1 timed out: NOT OBSERVED)
Moved: "best AI slide maker for founders" (Perplexity) ABSENT → MENTIONED, via the new Zapier roundup.
Wrong fact, still live: ChatGPT says the free plan has 3 decks. Pricing page says 10.
Drafted fix: one-line pricing FAQ answer, ready for review in ./campaigns/ai-search/fixes-1214.md
```

## What it won't do

- Only as good as the frozen set: a new question added mid-series starts its own baseline.
- Week-to-week moves of one or two answers are noise until they hold for 2 runs.
- It drafts fixes; a person ships them.

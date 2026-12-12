---
name: community-demand-mining
description: Mines Reddit, Hacker News, Indie Hackers, Discords and niche forums for the questions, complaints and "what do you use for X" threads your buyers post, sorts them into demand themes with real quotes and links, finds the threads that already rank in Google or get cited by AI answers, and drafts honest, helpful replies for a person to post. Use when someone asks for Reddit research, where buyers hang out, community marketing, what people complain about in our category, or threads worth replying to.
when_to_use: Reddit research, Reddit marketing, community research, where do our buyers hang out, what do people complain about, voice of customer, threads to reply to, forum research, Hacker News, Indie Hackers, Discord communities
argument-hint: "[category or product] [competitors] [subreddits or communities if known]"
version: 0.2.0
---

# Community demand mining

Load `../marketing-ground-rules/SKILL.md` first. Read `./brand/buyer.md` and `./brand/competitors.md`.

Communities are where buyers say the thing they won't say on a sales call. This skill collects
it, then finds the few places where a helpful reply is worth a person's time.

## Phase 1: find the rooms

1. Search for the job, not the product: "how do I make a pitch deck fast", "gamma vs",
   "alternative to <competitor>", "<competitor> pricing", "<problem> is killing me".
2. List communities where those posts appear, with size, activity (posts this week) and the
   self-promotion rule from the sidebar. A room that bans links still teaches you the words.

## Phase 2: collect threads with evidence

For each relevant thread keep: url, community, date, upvotes and comments, the post's question
in one line, and the best 1 to 2 quotes **word for word**. 30 to 60 threads is enough to see
the pattern. Skip anything older than 18 months unless it still ranks.

## Phase 3: themes

Group threads into 4 to 8 themes. For each: the job, how often it shows up, the verbatim phrase
buyers use, which competitors get named and what they're praised or blamed for. Add the best
phrases to `./brand/buyer.md` with their source.

## Phase 4: threads that work twice

Mark the threads that also do work outside the community:
- **Ranks in Google** for a buyer query (search the query, see the thread on page 1).
- **Cited by an AI answer** (ask the question in ChatGPT, Perplexity or AI Overviews and look at
  the sources). `citation-source-gaps` covers the AI side in depth.
These are worth a reply even when old, because people still land on them.

## Phase 5: replies a person posts

Draft replies only for threads where you can genuinely help. Rules:
- Answer the question fully first. The product, if mentioned, comes last and says who you are:
  "I work on Runable, so I'm biased, but...".
- Never fake a customer, never post from sock accounts, never ask friends to upvote.
- Follow each community's rules; where links are banned, don't link.
- A person reads, edits and posts every reply. This skill never posts.

## Output

`./campaigns/community/demand-<date>.md`: rooms table, themes with quotes and counts, the
threads that rank or get cited, and drafted replies marked `DRAFT, a person posts`.

End with one line: the read (the theme buyers raise most, in their words) and one move.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "What do founders complain about with pitch deck tools on Reddit?"

```markdown
| Theme | Threads | Example quote (linked) | Ranks in Google? |
| "AI decks all look the same" | 14 | "every Gamma deck has the same gradient" | 2 threads, page 1 |
| export breaks formatting | 9 | "PPTX export wrecked my fonts" | 1 thread |
Reply drafts (3) are honest comparisons a person posts from their own account, with the tie disclosed.
```

## What it won't do

- Counts show what keeps coming up, not how common it is in the market.
- Drafts only; posting, and disclosure of any tie to the product, is on the person.

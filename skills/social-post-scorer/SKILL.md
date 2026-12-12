---
name: social-post-scorer
description: Scores and rewrites a social post (X, LinkedIn, Threads, Instagram caption) on a 100-point rubric (hook, specificity, credibility, rhythm, pattern, platform fit) with deductions for AI tells and fake contrarian slop, and only ships at 70+. Writes in the author's own voice from their past posts. Use when someone asks to write a post, rate this post, make this tweet better, LinkedIn post, thread, caption, or is this post good.
when_to_use: write a post, score this post, improve tweet, linkedin post, x thread, caption, rate my post, social media copy, is this post good
argument-hint: "[platform] [draft or topic] [3-5 past posts for voice, optional]"
version: 0.2.0
---

# Social post scorer

Load `../marketing-ground-rules/SKILL.md` first. Read `./brand/voice.md` or 3 to 5 of the author's past posts.

## Rubric (100)

| Part | Pts | Full marks when |
|---|---|---|
| Hook | 20 | The first line alone makes the reader stop; concrete, not a tease |
| Specificity | 20 | Numbers, names, tools, dates, a real example |
| Credibility | 15 | Shows it was done ("I shipped…"), not said |
| Rhythm | 15 | Varied sentence length, short lines, reads aloud cleanly |
| Pattern | 15 | A clear shape: story, list, before/after, teardown, hot data |
| Platform fit | 15 | Length, format and CTA match the platform (see below) |

**Deduct 5 per AI tell, max −25:** "Let that sink in", "Here's the thing", "game-changer", "unlock",
"in today's world", "Agree?", em-dash chains, reflexive triplets, emoji bullets, "I'm thrilled to announce",
**fake contrarianism** ("Unpopular opinion:", "Hot take:", "X is dead", "Nobody talks about this"), and
a closing question nobody would answer.

## Platform fit

- **X**: ≤ 280 or a thread with each post standing alone; links in a reply; one idea.
- **LinkedIn**: the first 2 lines before "see more" carry it; white space; ~150 to 300 words; no hashtag walls.
- **Threads/IG**: conversational; caption's first line is the hook; CTA to comment or save.

## Steps

1. Score the draft with a line of evidence per part. 2. Rewrite the weakest two parts.
3. Re-score. Ship at 70+; otherwise say what's missing (usually a real number or story).
4. Give 3 hook options for the same post.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Score this LinkedIn post."

```markdown
**64/100.** Hook 14/25 (the point arrives in line 3) · Specifics 18/25 · Readability 20/25 ·
AI-slop deductions -8 ("game-changer", a list of three for rhythm).
**Rewrite of line 1:** "We cut our deck time from 6 hours to 20 minutes. Here's the exact prompt."
```

## What it won't do

- The score predicts readability and clarity, not reach. The feed decides reach.
- Rewrites keep her facts and voice; it won't add numbers she didn't give.

---
name: positioning-angles
description: Finds and ranks the angles a product can sell on (the one idea an ad, page or launch argues) from the buyer's real words, competitors' claims and the product's proof, then picks one with a reason and maps each angle to the awareness stage and hook types it fits. Use when someone asks for angles, positioning, messaging, how should we pitch this, what's our hook, a launch angle, or before an ad batch or a landing page.
when_to_use: angles, positioning, messaging, how to pitch, value proposition, launch angle, what makes us different, hook ideas, marketing angles
argument-hint: "[product or feature] [buyer]"
version: 0.2.0
---

# Positioning angles

Load `../marketing-ground-rules/SKILL.md` and read `./brand/` if it exists.

## Steps

1. **Collect raw material** (cite each):
   - Buyer words: reviews (ours and competitors', especially 3-star ones), Reddit, comments, support tickets.
   - Competitor claims: home page H1s and their long-running ads (`competitor-ad-recon`).
   - Our proof: the fact sheet.
2. **Generate 8 to 12 angles** across these sources of tension:
   speed · cost · quality · skill not needed · control · fear of missing out · identity ("for people who…") ·
   enemy (the old way, never a named competitor in ads) · proof/result · new mechanism (how it works differently).
3. **Score each 1 to 5** on: buyer pain is real (quoted evidence) · we can prove it today ·
   competitors aren't already saying it · fits the goal · works in 3 seconds.
   Any angle with "can prove" = 1 goes to "To make this true".
4. **Map** each surviving angle to an awareness stage and the hooks that fit:

| Stage | The buyer… | Hooks |
|---|---|---|
| Unaware | doesn't see the problem | contrarian |
| Problem-aware | feels the pain | question, contrarian |
| Solution-aware | compares ways to fix it | proof, contrarian |
| Product-aware | knows us, unsure | direct, proof |
| Most-aware | ready, needs a push | direct + offer |

5. **Pick one** with a one-line reason and say what would make you switch.

## Output

`./brand/angles.md`: table (angle · one-line pitch · evidence quote · proof · stage · score),
the pick, the "To make this true" list, and 3 sample headlines per top-3 angle. Hand the pick to
`ad-testing-matrix` or `landing-page-audit`.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Find and rank the angles for our new AI video feature."

```markdown
| Angle | Buyer words it uses | Proof we have | Awareness stage | Score |
| "Skip the editor" | "I hate editing" (14 reviews) | 90-sec demo | problem aware | 8/10 |
| "Ads in your brand" | "off-brand AI look" | brand kit feature | solution aware | 7/10 |
**Pick:** "Skip the editor". Most buyer language and real proof.
```

## What it won't do

- Ranks on evidence in the brand files and reviews; thin evidence gets a lower score, not a guess.
- It picks a direction; testing confirms it (ad-testing-matrix).

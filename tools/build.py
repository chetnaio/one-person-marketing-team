"""Builds the six standalone repos from this source repo into ../growth-repos/<name>/.
Run: python3 tools/build.py   (then commit and push each folder)"""
import os, re, shutil, json, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from packs import COMMON, PACKS, GROWTH
import builtins
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(SRC), "growth-repos")
USER = "chetnaio"
VERSION = "0.4.0"

SHORT = {
 "marketing-ground-rules": "Shared rules: claim gate, data labels, count only what you saw, nothing goes live without a person, dated facts",
 "brand-context": "Start here. Writes `./brand/` (product, buyer words, voice, proof, competitors) that every other skill reads",
 "positioning-angles": "Find and rank the angles you can sell on, map them to awareness stage and hooks, pick one",
 "google-ads-audit": "Measurement first, then the 3 to 5 Google Ads fixes worth the most money this week",
 "google-search-terms": "Waste themes, negative lists ready to paste, new exact-match winners, PMax brand leakage",
 "google-ads-campaign-build": "Search-first build with a budget that can learn, intent structure, RSA assets and a 30-day plan",
 "meta-ads-audit": "Pixel and CAPI first, then creative diversity, fragmentation, learning phase and signal",
 "meta-ads-campaign-build": "A Facebook and Instagram setup that exits learning: broad targeting, 3+ concepts, names, UTMs",
 "cpa-spike-diagnosis": "\"CPA went up\": splits the rise into CPM, CTR and CVR with shares that add to 100%",
 "creative-fatigue-check": "Which ads are wearing out, what replaces them, and how many new ads the budget can judge",
 "ad-testing-matrix": "4 hooks × 3 formats = 12 named cells, an honest budget check and a results review",
 "ad-copy-variants": "RSA, Meta, LinkedIn and X copy, one change per variant, inside character limits",
 "competitor-ad-recon": "Ad libraries read properly: long runners, angle and format maps, a hook bank and gaps",
 "seo-keyword-plan": "Topic families for Google and AI questions, free demand checks, one family to commit to",
 "seo-content-brief": "A brief or draft that matches what ranks, beats it on substance and is easy for AI to quote",
 "programmatic-seo": "Pages at scale from data you already own: 7 patterns, a fit check and a rollout with kill rules",
 "technical-seo-check": "Money pages first, five gates, an AI access grid and a tiered fix list with proof",
 "local-seo-grid": "Where you rank on Google Maps across a grid around the shop, who beats you at each point, and the 5 fixes",
 "ai-visibility-audit": "How ChatGPT, Perplexity, Gemini, Claude and AI Overviews answer your buyers, and why",
 "ai-answer-monitor": "A weekly re-run of a frozen question panel: what changed, wrong facts, drafted fixes",
 "aeo-page-optimizer": "Rewrites a page so AI answers can lift a passage and cite you",
 "citation-source-gaps": "The lists, threads and review sites AI answers cite that leave you out, and how to get in",
 "landing-page-audit": "Phone-first audit against the ad or query that sends the traffic",
 "ab-test-planner": "Correct sample sizes and reads, and an honest no when your traffic can't support a test",
 "social-post-scorer": "A 100-point score and rewrite for X, LinkedIn and Threads, with AI-slop deductions",
 "icp-signal-map": "ICP as gates plus a ladder of public buying signals, points earned from your closed-won deals",
 "signal-lead-list": "Accounts pulled from hiring, ad, funding and job-change signals, verified emails, scored and tiered",
 "cold-email-sequence": "A 4-touch signal-led sequence and the sending plan: domains, inboxes, ramp, SPF/DKIM/DMARC, stop rules",
 "dm-outreach-system": "Instagram, LinkedIn or X DMs that book calls: 3-message opener, reply to booked, safe daily limits",
 "community-demand-mining": "Reddit and forum threads sorted into demand themes with real quotes, plus replies a person posts",
 "tracking-plan": "One UTM convention, a dozen events from visit to paid, server-side money events, a lint check",
 "attribution-reconcile": "Ad platforms vs analytics vs billing in one gap table, blended CAC and an honest range per channel",
 "gtm-stack-audit": "Trace a real lead through the stack, time every handoff, find leaks, owners and the top 3 fixes",
}
SCRIPTS = {
 "ab_test.py": "`plan` sample size and days · `read` z-test, CI and sample-ratio check",
 "budget_math.py": "How many ads or cells a budget can actually judge",
 "cpa_split.py": "CPA change split into CPM, CTR and CVR",
 "fatigue.py": "Flags fatiguing ads from a daily CSV export",
 "char_check.py": "Ad copy character limits per platform",
 "suggest.py": "Free Google autocomplete demand check",
 "crawl_check.py": "robots.txt for AI bots, sitemap, titles, canonicals, raw-HTML words, schema",
 "geo_grid.py": "Google Maps rank grid around a business, by API key or by hand",
 "signal_score.py": "Scores and tiers a lead CSV from dated buying signals, with decay",
 "inbox_math.py": "Domains, inboxes and warm-up ramp for a cold email volume",
 "utm_lint.py": "Checks links against your UTM convention and allowed values",
}
GROUPS = [
 ("Foundation", ["marketing-ground-rules", "brand-context", "positioning-angles"]),
 ("GTM engineering", PACKS["pipeline-on-autopilot"]["skills"]),
 ("AEO · AI search", PACKS["get-cited-by-chatgpt"]["skills"]),
 ("SEO", PACKS["outrank-anyone"]["skills"]),
 ("Google Ads", ["google-ads-audit", "google-search-terms", "google-ads-campaign-build"]),
 ("Meta Ads", ["meta-ads-audit", "meta-ads-campaign-build", "ad-testing-matrix", "creative-fatigue-check", "competitor-ad-recon"]),
 ("Both ad platforms", ["cpa-spike-diagnosis", "ad-copy-variants"]),
 ("Conversion and social", ["landing-page-audit", "ab-test-planner", "social-post-scorer"]),
]
RUNABLE_MODELS = "Opus 5.5, Sonnet 5.5, Haiku 5.5, GPT 6 Astra, GPT 6.1 Sol, Fable 5.2, GLM 5.3 and Runner"

import readme as R
R.__dict__.update(SHORT=SHORT, GROUPS=GROUPS, SCRIPTS=SCRIPTS, PACKS=PACKS, USER=USER, VERSION=VERSION, RUNABLE_MODELS=RUNABLE_MODELS)
art, readme = R.art, R.readme

def packs_line(current):
    allp = [("one-person-marketing-team", "everything")] + [(k, v["title"].replace(" Skills", "")) for k, v in PACKS.items()]
    links = " · ".join(f"[{k}](https://github.com/{USER}/{k})" + ("" if k != current else " (this one)") for k, _ in allp)
    return f"## More packs\n\n{links}\n\nA skill's \"What's next\" can point to a skill in another pack. Install `one-person-marketing-team` to get all of them."

def build(repo, title, tag, c1, c2, skills, scripts, prompts):
    d = os.path.join(OUT, repo)
    if os.path.exists(d):
        for x in os.listdir(d):
            if x != ".git": shutil.rmtree(os.path.join(d, x)) if os.path.isdir(os.path.join(d, x)) else os.remove(os.path.join(d, x))
    os.makedirs(os.path.join(d, "skills"), exist_ok=True)
    for s in skills: shutil.copytree(os.path.join(SRC, "skills", s), os.path.join(d, "skills", s))
    os.makedirs(os.path.join(d, "scripts"), exist_ok=True)
    for s in scripts: shutil.copy(os.path.join(SRC, "scripts", s), os.path.join(d, "scripts", s))
    if repo == "one-person-marketing-team": shutil.copytree(os.path.join(SRC, "tools"), os.path.join(d, "tools"), ignore=shutil.ignore_patterns("__pycache__"))
    art(d, skills, title, tag, c1, c2, repo, scripts)
    open(os.path.join(d, "README.md"), "w").write(readme(repo, title, tag, skills, scripts, prompts, packs_line(repo)))
    for f in ["LICENSE", ".gitignore", "CONTRIBUTING.md"]: shutil.copy(os.path.join(SRC, f), os.path.join(d, f))
    if not os.path.exists(os.path.join(d, "CHANGELOG.md")): open(os.path.join(d, "CHANGELOG.md"), "w").write(f"# Changelog\n\n## {VERSION} (2026-11-21)\n\nFirst release of {title}: {len(skills)} skills, {len(scripts)} scripts.\n")
    os.makedirs(os.path.join(d, ".claude-plugin"), exist_ok=True)
    desc = f"{title} by Chetna Sharma: {tag}."
    kw = ["marketing", "agent-skills", "runable"] + repo.replace("-skills", "").split("-")
    json.dump({"name": repo, "version": VERSION, "description": desc, "author": {"name": "Chetna Sharma"}, "homepage": f"https://github.com/{USER}/{repo}", "keywords": kw},
              open(os.path.join(d, ".claude-plugin", "plugin.json"), "w"), indent=2)
    json.dump({"name": repo, "owner": {"name": "Chetna Sharma"}, "description": desc,
               "plugins": [{"name": repo, "source": "./", "description": desc, "version": VERSION, "keywords": kw}]},
              open(os.path.join(d, ".claude-plugin", "marketplace.json"), "w"), indent=2)
    return d

if __name__ == "__main__":
    for repo, p in PACKS.items():
        build(repo, p["title"], p["tag"], p["c1"], p["c2"], COMMON + p["skills"], p["scripts"], p["prompts"])
    all_sk = sorted(os.listdir(os.path.join(SRC, "skills")))
    prompts = [PACKS[k]["prompts"][0] for k in PACKS]
    build("one-person-marketing-team", GROWTH["title"], GROWTH["tag"], GROWTH["c1"], GROWTH["c2"], all_sk, sorted(SCRIPTS), prompts)
    print("built", OUT)

"""README page and art for each pack. build.py fills in SHORT, GROUPS, SCRIPTS, PACKS, USER, VERSION, RUNABLE_MODELS."""
import os, re, html
import design
from meta import ICON, TRIG, SAMPLE

PACK_ICON = {"get-cited-by-chatgpt": "🤖", "outrank-anyone": "🗺️", "google-ads-autopilot": "🔎", "meta-ads-autopilot": "📱", "fix-my-landing-page": "⚖️", "pipeline-on-autopilot": "🧲"}
PACK_SUB = {"Foundation": "Read first. Every other skill builds on these", "GTM engineering": "Signals, outbound, DMs, tracking and the stack", "AEO · AI search": "Get named and cited in AI answers",
            "SEO": "Rank in Google and get quoted by AI", "Google Ads": "Search, PMax and the money in search terms",
            "Meta Ads": "Facebook and Instagram, creative-led", "Both ad platforms": "Diagnose and write for Google and Meta",
            "Conversion and social": "Turn the traffic into signups"}
HEADS = [("The skills", "Click any card to open the skill"), ("See what you get", "The shape of a real answer, not a chat ramble"),
         ("Run it on Runable", "Where the skills act, not only advise"), ("How they think", "Five rules every skill follows")]

def slug(t): return re.sub(r"[^a-z]+", "-", t.lower()).strip("-")

def art(d, skills, title, tag, c1, c2, repo, scripts):
    a = os.path.join(d, "assets"); os.makedirs(os.path.join(a, "cards"), exist_ok=True)
    packs = [(PACKS[k]["title"].replace(" Skills", ""), len(PACKS[k]["skills"]), PACKS[k]["c1"], PACKS[k]["c2"], PACK_ICON[k]) for k in PACKS]
    if repo == "one-person-marketing-team": stats = [(str(len(skills)), "skills"), (str(len(PACKS)), "packs"), (str(len(scripts)), "scripts")]
    else: stats = [(str(len(skills)), "skills"), (str(len(scripts)), "scripts"), ("MIT", "license")]
    w = lambda p, t: open(os.path.join(a, p), "w").write(t)
    w("hero.svg", design.hero(repo, "AGENT SKILLS · BY CHETNA SHARMA", title, tag, stats, c1, c2, packs, f"npx skills add {USER}/{repo}"))
    for i, s in enumerate(skills, 1):
        w(f"cards/{s}.svg", design.card(s, ICON[s], SHORT[s].replace("`", ""), c1, c2, i, TRIG[s]))
    w("runable.svg", design.runable_card(["Auto"] + RUNABLE_MODELS.replace(" and ", ", ").split(", "), c1, c2))
    for name, sub in HEADS: w(f"h-{slug(name)}.svg", design.section(name, sub, c1, c2))
    if repo == "one-person-marketing-team":
        for g, _ in GROUPS: w(f"h-{slug(g)}.svg", design.section(g, PACK_SUB[g], c1, c2))

def cards(names):
    rows = []
    for i in range(0, len(names), 2):
        rows.append('<p align="center">' + " ".join(
            f'<a href="skills/{n}/SKILL.md"><img src="assets/cards/{n}.svg" width="49%" alt="{n}: {html.escape(SHORT[n].replace("`", ""))}"></a>'
            for n in names[i:i + 2]) + "</p>")
    return "\n".join(rows)

def packs_grid(current):
    allp = [("one-person-marketing-team", "🧩", f"Everything, {len(os.listdir(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'skills')))} skills")] + [(k, PACK_ICON[k], PACKS[k]["tag"]) for k in PACKS]
    cells = "".join(
        f'<td align="center" width="33%"><a href="https://github.com/{USER}/{k}"><b>{ic} {k}</b></a><br><sub>{html.escape(t)}</sub>{"<br><sub><b>← you are here</b></sub>" if k == current else ""}</td>'
        + ("</tr><tr>" if i % 3 == 2 and i < len(allp) - 1 else "") for i, (k, ic, t) in enumerate(allp))
    return f"<table><tr>{cells}</tr></table>"

def readme(repo, title, tag, skills, scripts, prompts, _packs_line=None):
    b = lambda l, m, c="0B0B14": f'<img src="https://img.shields.io/badge/{l}-{m}-{c}?style=for-the-badge&labelColor=1a1a2e">'
    badges = " ".join([b("skills", len(skills)), b("version", VERSION), b("license", "MIT"),
                       f'<a href="https://runable.com">{b("best_on", "Runable", "6D28D9")}</a>'])
    if repo == "one-person-marketing-team":
        body = "\n\n".join(f'<img src="assets/h-{slug(g)}.svg" width="100%" alt="{g}">\n\n' + cards([s for s in names if s in skills]) for g, names in GROUPS)
    else:
        body = cards(skills)
    scr = "\n".join(f"| `scripts/{s}` | {SCRIPTS[s]} |" for s in scripts)
    pr = "\n".join(f"| {i} | *{p}* |" for i, p in enumerate(prompts, 1))
    install = f"npx skills add {USER}/{repo}"
    upd = ("All packs are built from this repo: edit `skills/`, then run `python3 tools/build.py`. " if repo == "one-person-marketing-team"
           else f"This pack is built from [one-person-marketing-team](https://github.com/{USER}/one-person-marketing-team), so changes land there first. ")
    return f'''<p align="center"><img src="assets/hero.svg" alt="{title}: {tag}" width="100%"></p>

<p align="center">{badges}</p>

<h3 align="center">{tag}.</h3>
<p align="center">Skills that make the call, show the number behind it,<br>and never publish, send or spend without a person.</p>

<p align="center"><a href="#-install-in-10-seconds"><b>Install</b></a> &nbsp;·&nbsp; <a href="#the-skills"><b>Skills</b></a> &nbsp;·&nbsp; <a href="#see-what-you-get"><b>Sample output</b></a> &nbsp;·&nbsp; <a href="#run-it-on-runable"><b>Runable</b></a> &nbsp;·&nbsp; <a href="#-all-packs"><b>All packs</b></a></p>

<br>

## ⚡ Install in 10 seconds

```bash
{install}
```

<table>
<tr><td>🟣 <b>Runable</b></td><td>Say <i>"install the skills from github.com/{USER}/{repo}"</i> in any chat. They're saved to your account and used everywhere.</td></tr>
<tr><td>🟠 <b>Claude Code</b></td><td><code>/plugin marketplace add {USER}/{repo}</code> then <code>/plugin install {repo}</code></td></tr>
<tr><td>⚪ <b>Cursor · Codex · Gemini CLI</b></td><td><code>{install}</code>, or copy a folder from <code>skills/</code></td></tr>
</table>

> [!TIP]
> Start with `brand-context`. It writes `./brand/` once and every other skill reads it, so you never explain your product twice.

<br>

<a id="the-skills"></a>
<img src="assets/h-the-skills.svg" width="100%" alt="The skills">

{body}

<details>
<summary><b>🧮 {len(scripts)} script{"s do" if len(scripts) != 1 else " does"} the maths</b>, plain Python with nothing to install</summary>

<br>

| Script | Does |
|---|---|
{scr}

</details>

<br>

<a id="see-what-you-get"></a>
<img src="assets/h-see-what-you-get.svg" width="100%" alt="See what you get">

```markdown
{SAMPLE[repo]}
```

**Say this to your agent:**

| | |
|:-:|---|
{pr}

<br>

<a id="run-it-on-runable"></a>
<img src="assets/h-run-it-on-runable.svg" width="100%" alt="Run it on Runable">

<p align="center"><a href="https://runable.com"><img src="assets/runable.svg" width="100%" alt="Best on Runable: every top model, 3,000+ plugins, a real browser, ad launches, creative and schedules"></a></p>

The skills work in any agent. On [Runable](https://runable.com) they go further: it reads your live ad accounts, checks real AI answers in a browser, launches the campaign it planned, makes the creative straight from the test matrix, and re-runs the monitors every week without you asking.

<br>

<img src="assets/h-how-they-think.svg" width="100%" alt="How they think">

| | Rule | In practice |
|:-:|---|---|
| 🎯 | **Decide, don't list** | Every skill ends with one read and one move, not 40 best practices |
| 🏷️ | **Every number is labelled** | `OBSERVED` from your data · `ESTIMATED` from a tool · `MODEL KNOWLEDGE` unverified |
| 📅 | **Facts expire** | Platform facts carry a `checked` date and a `good-for` window, and stale ones get refreshed first |
| ✋ | **A person ships it** | Campaigns built paused, posts as drafts, fixes proposed. Nothing goes live alone |
| 📁 | **Files, not chat** | Output lands in `./campaigns/` and `./brand/` so the next skill builds on it |

<br>

## 🧩 All packs

{packs_grid(repo)}

## 🔄 Updating

{upd}I use these on real work every week. When one gets something wrong, I fix it, bump its `version`, add a changelog line and commit as `skill-name: what changed`. ⭐ Star or watch to get updates.

<br>

<p align="center"><sub>Made by <a href="https://github.com/{USER}"><b>Chetna Sharma</b></a> · MIT License</sub></p>
'''

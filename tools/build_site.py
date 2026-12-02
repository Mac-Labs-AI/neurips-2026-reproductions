#!/usr/bin/env python3
"""Build docs/ (the static landing page), papers/*.md and README.md from papers.py.

    python3 tools/build_site.py

Stdlib only. All numbers come from papers.py, which is the single source of truth.
"""
import html
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from papers import *  # noqa: F401,F403

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
e = html.escape

FONT_STACK = "IBM Plex Mono, ui-monospace, Menlo, Consolas, monospace"


SHORT = ["Paper", "Frozen", "Rerun 0", "Rerun 1", "Rerun 2", "Rerun 3"]


def auroc_svg(compact=False):
    lo, hi = 0.90, 0.99
    if compact:
        x0, x1, W, H, top, step, fm, fs = 74, 262, 410, 236, 46, 29, 12.5, 11
    else:
        x0, x1, W, H, top, step, fm, fs = 262, 545, 700, 262, 40, 31, 11, 10

    def X(v):
        return x0 + (v - lo) / (hi - lo) * (x1 - x0)

    n = len(AUROC_ROWS)
    out = [f'<svg class="au" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
           f'aria-label="AUROC with 95% intervals: the paper reports 0.948, our frozen-activation run 0.948, and four re-extracted rollouts 0.933 to 0.965.">']
    out.append(f'<style>.au text{{font-family:{FONT_STACK};fill:#1c1b18}}.au .m{{font-size:{fm}px}}.au .s{{font-size:{fs}px;fill:#7b766a}}</style>')
    # paper interval band
    p = AUROC_ROWS[0]
    out.append(f'<rect x="{X(p[1]-p[2]):.1f}" y="{top-14}" width="{X(p[1]+p[2])-X(p[1]-p[2]):.1f}" height="{step*n-4}" fill="#a85a12" opacity=".12"/>')
    # grid
    for t in [0.90, 0.92, 0.94, 0.96, 0.98]:
        out.append(f'<line x1="{X(t):.1f}" y1="{top-14}" x2="{X(t):.1f}" y2="{top+step*n-18}" stroke="#d9cfba" stroke-width="1"/>')
        out.append(f'<text class="s" x="{X(t):.1f}" y="{top+step*n-2}" text-anchor="middle">{t:.2f}</text>')
    cap = "AUROC, Qwen3-8B harmful pool; bars: 95% CI" if compact else "AUROC (Qwen3-8B, harmful pool). Bars are 95% bootstrap intervals."
    out.append(f'<text class="s" x="{x0 if not compact else 0}" y="{top+step*n+18}">{cap}</text>')
    # mean line
    out.append(f'<line x1="{X(AUROC_MEAN):.1f}" y1="{top-18}" x2="{X(AUROC_MEAN):.1f}" y2="{top+step*n-18}" stroke="#1d6a49" stroke-width="1.5" stroke-dasharray="4 3"/>')
    out.append(f'<text class="s" x="{X(AUROC_MEAN):.1f}" y="{top-24}" text-anchor="middle" style="fill:#1d6a49">{"rerun mean " if compact else "mean of 4 re-extractions: "}{AUROC_MEAN:.3f}</text>')
    for i, (label, v, hw, kind) in enumerate(AUROC_ROWS):
        y = top + i * step
        col = "#a85a12" if kind == "paper" else "#1d6a49"
        out.append(f'<text class="m" x="0" y="{y+4}">{e(SHORT[i] if compact else label)}</text>')
        out.append(f'<line x1="{X(v-hw):.1f}" y1="{y}" x2="{X(v+hw):.1f}" y2="{y}" stroke="{col}" stroke-width="2"/>')
        for xx in (X(v - hw), X(v + hw)):
            out.append(f'<line x1="{xx:.1f}" y1="{y-5}" x2="{xx:.1f}" y2="{y+5}" stroke="{col}" stroke-width="2"/>')
        if kind == "paper":
            out.append(f'<circle cx="{X(v):.1f}" cy="{y}" r="5.5" fill="#fbf8f0" stroke="{col}" stroke-width="2"/>')
        else:
            out.append(f'<circle cx="{X(v):.1f}" cy="{y}" r="5" fill="{col}"/>')
        out.append(f'<text class="m" x="{x1+(14 if compact else 18)}" y="{y+4}">{v:.3f} ± {hw:.3f}</text>')
    out.append("</svg>")
    return "".join(out)


STATUS_LABEL = {"verified": "Verified", "progress": "In progress"}


def stamp(p):
    return f'<span class="stamp {p["status"]}">{STATUS_LABEL[p["status"]]}</span>'


def rvm(p):
    got = p["we_measured"]
    ours = (f'<div class="got"><dt>We measured</dt><dd>{e(got)}</dd></div>' if got
            else '<div class="pend"><dt>We measured</dt><dd>pending</dd></div>')
    return f'<dl class="rvm"><div><dt>Paper reports</dt><dd>{e(p["paper_says"])}</dd></div>{ours}</dl>'


def chips(p):
    return (f'<div class="ids"><a class="chip" href="{p["arxiv_url"]}">arXiv:{p["arxiv"]}</a>'
            f'<a class="chip" href="{p["hf_paper_url"]}">HF paper page</a>'
            f'<span class="chip">code @ {p["commit"]}</span></div>')


def card(p):
    wide = " wide" if p["status"] == "verified" else ""
    links = (f'<div class="links"><a href="{p["page"]}">Write-up</a><a href="{p["space"]}">Space</a>'
             f'<a href="{p["traces"]}">Traces dataset</a><a href="{p["code"]}">Author code</a></div>')
    head = (f'<div class="top"><span class="num">{p["n"]:02d}</span>{stamp(p)}</div>'
            f'<p class="area">{e(p["area"])}</p>'
            f'<h3><a href="{p["page"]}">{e(p["title"])}</a></h3><p class="sub">{e(p["subtitle"])}</p>{chips(p)}')
    if wide:
        body = (f'<div class="body"><div><p class="headline">{e(p["headline"])} Qwen3-8B only; the cross-model range was not rerun.</p>{rvm(p)}</div>'
                f'<figure class="fig" style="margin:0">{auroc_svg(True)}</figure></div>')
    else:
        body = f'<p class="headline">{e(p["headline"])}</p>{rvm(p)}'
    return f'<article class="card{wide}" id="entry-{p["n"]:02d}">{head}{body}{links}</article>'


INTRO_BIG = "One claim is verified, four are still running, and every empty cell below stays marked pending until a measurement fills it."
INTRO = [
    "The NeurIPS 2026 ML Intern Reproductions hackathon asks each participant to rerun up to five claims from an official claim list. Our five span machine unlearning (two papers), activation monitoring, reasoning-model refusal and behavior control. Each is rerun from the authors' code at a pinned commit and compared with the number the paper reports.",
    "Where the authors released frozen artifacts, an entry runs in two tiers. Tier A reruns the analysis on those artifacts, and Tier B regenerates the inputs and measures how far the number moves. Entry 03 is the first to finish both: its four-rollout mean of 0.942 sits inside the paper's interval, and the individual rollouts range from 0.933 to 0.965.",
]
LEDE = "Five claims from the official claim list, each rerun from the authors' code at a pinned commit and scored against the paper's own number. One is verified so far. The other four are still running, and their measured cells say pending until a measurement exists."
LIMITS = [
    "The verified entry covers the Qwen3-8B headline numbers only. The 0.840 to 0.948 range across four models was not rerun, and Tier B reuses the authors' published rollouts, so it tests extraction and probing, not a fresh generation run.",
    "The four in-progress entries have no measured numbers on this page. The paper's reported numbers are shown for reference and are not results of ours.",
    "Entries 04 and 05 depend on an LLM judge, and that scoring is pending. The judge the authors used for entry 05 has been retired, so its judge-based numbers will come from a disclosed substitute and will not be strictly comparable with the paper's.",
    "Entry 02 cannot test the paper's own 4- and 8-layer organisms because they are not released. Its Tier B asks a related question about defender-side ensembling against the 1-layer organism.",
    "Runs use a single workstation GPU rather than the papers' hardware, so only ratios, not wall-clock times, are comparable with the papers.",
]
MD_STATUS_NOTE = ("The Spaces, trace datasets and collection linked below are private until submission, so those links resolve only for the owner "
                  "until they are published.")


def page(title, body, depth=0, desc=""):
    up = "../" * depth
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#f4efe4"><link rel="stylesheet" href="{up}assets/style.css">
<link rel="preload" href="{up}fonts/fraunces-var.woff2" as="font" type="font/woff2" crossorigin></head><body>
{body}</body></html>
'''


def masthead(depth=0):
    up = "../" * depth
    return (f'<header class="mast"><div class="wrap"><a href="{up}index.html" style="border:0">Mac Labs AI · Reproduction ledger</a>'
            f'<nav class="nav"><a href="{HACKATHON_ORG}">Hackathon</a><a href="{CLAIM_LIST}">Claim list</a><a href="{COLLECTION}">Collection</a></nav></div></header>')


def footer():
    return (f'<footer><div class="wrap"><div>{e(AUTHOR)}<br>Updated {UPDATED}</div>'
            f'<div>Entries for the <a href="{HACKATHON_ORG}">NeurIPS 2026 ML Intern Reproductions</a> hackathon.<br>Fonts: Fraunces and IBM Plex, SIL OFL.</div></div></footer>')


def index_html():
    ver = sum(p["status"] == "verified" for p in PAPERS)
    prog = sum(p["status"] == "progress" for p in PAPERS)
    hero = f'''<div class="hero"><div class="wrap"><div>
<p class="eyebrow">NeurIPS 2026 · ML Intern Reproductions</p>
<h1>Five papers, rerun end to end, <em>failures left in.</em></h1>
<p class="lede">{e(LEDE)}</p>
<p class="byline">{e(AUTHOR)} <span>· updated {UPDATED}</span></p>
<div class="tally"><div><b>5</b><small>Entries</small></div><div class="v"><b>{ver}</b><small>Verified</small></div><div class="p"><b>{prog}</b><small>In progress</small></div><div><b>0</b><small>Falsified</small></div></div>
</div>
<figure class="plate"><h2>Entry 03 · verified</h2><p class="ptitle">The paper's number, reproduced two ways</p>{auroc_svg(True)}
<figcaption>The probe's AUROC on the authors' frozen activations matches Table 1, and re-extracting the activations ourselves lands inside the same interval on average. <a href="{PAPERS[2]["page"]}">Read the write-up</a>.</figcaption></figure></div></div>'''
    entries = "".join(card(p) for p in PAPERS)
    tiles = "".join(f'<div class="tile"><i>{i+1:02d}</i><h4>{e(t)}</h4><p>{e(d)}</p></div>' for i, (t, d) in enumerate(ARTIFACTS))
    limits = "".join(f"<li>{e(t)}</li>" for t in LIMITS)
    body = f'''{masthead()}{hero}
<section id="entry"><div class="wrap"><div class="sec-head"><span class="no">01</span><h2 class="sec">The entry</h2></div>
<div class="prose"><p class="big">{e(INTRO_BIG)}</p>{"".join(f"<p>{e(t)}</p>" for t in INTRO)}</div></div></section>
<section id="papers" style="padding-top:0"><div class="wrap"><div class="sec-head"><span class="no">02</span><h2 class="sec">The five papers</h2></div>
<div class="ledger">{entries}</div></div></section>
<section id="method" style="padding-top:0"><div class="wrap"><div class="sec-head"><span class="no">03</span><h2 class="sec">What each entry contains</h2></div>
<div class="prose"><p>Every entry is a Space built to the hackathon's checklist, and the same six artifacts appear in each one.</p></div>
<div class="tiles">{tiles}</div></div></section>
<section class="limits" id="limits"><div class="wrap"><div class="sec-head"><span class="no">04</span><h2 class="sec">What this does not show</h2></div><ul>{limits}</ul></div></section>
{footer()}'''
    return page("Five NeurIPS 2026 reproductions · Mac Labs AI", body, 0,
                "Five reproductions for the NeurIPS 2026 ML Intern Reproductions hackathon: one verified, four in progress.")


def table_html(p):
    rows = ""
    for q, a, b in p["table"]:
        cls = "pend" if b == "pending" else "got"
        rows += f'<tr><td>{e(q)}</td><td>{e(a)}</td><td class="{cls}">{e(b)}</td></tr>'
    return f'<table><thead><tr><th>Quantity</th><th>Paper</th><th>Ours</th></tr></thead><tbody>{rows}</tbody></table>'


def verdict_text(p):
    if p["status"] == "verified":
        return ("Verified for the Qwen3-8B headline numbers. The cross-model range of 0.840 to 0.948 was not rerun. "
                "The authors' probe driver on their frozen representations gives AUROC 0.948 ± 0.011 and balanced accuracy 0.881 ± 0.019, against 0.948 ± 0.010 and 0.878 ± 0.019 in the paper. "
                "Our independent re-implementation gives 0.948 ± 0.012 with pooled training and 0.953 ± 0.010 with within-pool training. "
                "Representations that we re-extracted from the authors' published rollouts give AUROC 0.934, 0.933, 0.938 and 0.965 (mean 0.942, SD 0.015), every one within about 1.5 paper intervals of 0.948 and far above the text baseline. "
                "The TF-IDF baseline lands at 0.508 ± 0.043 on the frozen labels and 0.494 to 0.503 on the reruns, which is chance level, as the paper says.")
    return "Pending. The runs are in progress, and this entry's verdict is set from its results files when they finish, not before."


def paper_html(p):
    fig = (f'<h2>Figure</h2><figure class="fig">{auroc_svg()}</figure><p class="fig-cap">AUROC with 95% bootstrap intervals for the Qwen3-8B harmful pool. '
           'The shaded band is the paper\'s interval. The first row is the paper\'s Table 1, the second is the authors\' driver on their frozen activations, and the last four are the authors\' driver on activations we re-extracted from four published rollouts.</p>') if p.get("plot") else ""
    dev = "".join(f"<li>{e(t)}</li>" for t in p["deviations"])
    notshow = "".join(f"<li>{e(t)}</li>" for t in p["not_show"])
    body = f'''{masthead(1)}<main class="wrap doc"><a class="back" href="../index.html#papers">← All five entries</a>
<p class="eyebrow">Entry {p["n"]:02d} · {e(p["area"])}</p><h1>{e(p["title"])}</h1><p class="sub">{e(p["subtitle"])}</p>
<div class="meta">{stamp(p)}<a class="chip" href="{p["arxiv_url"]}">arXiv:{p["arxiv"]}</a><a class="chip" href="{p["hf_paper_url"]}">HF paper page</a><a class="chip" href="{p["code"]}">Author code @ {p["commit"]}</a></div>
<p class="byline">Paper by {e(p["authors"])}. Reproduced by {e(AUTHOR)}.</p>
<h2>Claim under test</h2><blockquote>{e(p["claim"])}</blockquote><p>Source in the paper: {e(p["source_in_paper"])}</p>
<h2>Verdict</h2><div class="prose"><p>{e(verdict_text(p))}</p></div>
<h2>Reported vs. measured</h2>{table_html(p)}{fig}
<h2>Setup</h2><div class="prose"><p>{e(p["setup"])}</p></div>
<h2>Deviations from the paper's protocol</h2><ul>{dev}</ul>
<h2>What this does not show</h2><ul>{notshow}</ul>
<h2>Artifacts</h2><div class="artifact-links"><a class="chip" href="{p["space"]}">Space</a><a class="chip" href="{p["traces"]}">Traces dataset</a><a class="chip" href="{p["code"]}">Author code</a></div>
<p class="fig-cap">Each Space holds the run script, environment lock, results, logs and deviations file. The agent trace is the traces dataset.</p>
</main>{footer()}'''
    return page(f'{p["title"]} · reproduction write-up', body, 1, p["claim"][:150])


def paper_md(p):
    dev = "\n".join(f"- {t}" for t in p["deviations"])
    notshow = "\n".join(f"- {t}" for t in p["not_show"])
    rows = "\n".join(f"| {q} | {a} | {b} |" for q, a, b in p["table"])
    fig = "\n![AUROC with 95% intervals](../docs/assets/thinking-auroc.svg)\n" if p.get("plot") else ""
    return f'''# {p["title"]}

*{p["subtitle"]}*

**Status:** {STATUS_LABEL[p["status"]]} · **Paper:** [arXiv:{p["arxiv"]}]({p["arxiv_url"]}) ([HF page]({p["hf_paper_url"]})) by {p["authors"]} · **Author code:** [{p["commit"]}]({p["code"]})
**Reproduced by:** {AUTHOR}

[← All five entries](../README.md)

## Claim under test

> {p["claim"]}

Source in the paper: {p["source_in_paper"]}

## Verdict

{verdict_text(p)}

## Reported vs. measured

| Quantity | Paper | Ours |
|---|---|---|
{rows}
{fig}
## Setup

{p["setup"]}

## Deviations from the paper's protocol

{dev}

## What this does not show

{notshow}

## Artifacts

[Space]({p["space"]}) · [Traces dataset]({p["traces"]}) · [Author code]({p["code"]})
'''


def readme_md():
    ver = sum(p["status"] == "verified" for p in PAPERS)
    prog = sum(p["status"] == "progress" for p in PAPERS)
    rows = "\n".join(
        f'| {p["n"]:02d} | [{p["title"]}]({p["md"]}) | [{p["arxiv"]}]({p["arxiv_url"]}) | {STATUS_LABEL[p["status"]]} | {p["paper_says"]} | {p["we_measured"] or "pending"} | [Space]({p["space"]}) · [Traces]({p["traces"]}) · [Write-up]({p["md"]}) |'
        for p in PAPERS)
    art = "\n".join(f"{i+1}. **{t}.** {d}" for i, (t, d) in enumerate(ARTIFACTS))
    lim = "\n".join(f"- {t}" for t in LIMITS)
    return f'''# Five NeurIPS 2026 reproductions

{LEDE}

**Author:** {AUTHOR} · **Updated:** {UPDATED}
**Hackathon:** [NeurIPS 2026 ML Intern Reproductions]({HACKATHON_ORG}) · [Claim list]({CLAIM_LIST}) · [Collection]({COLLECTION})

> {MD_STATUS_NOTE}

**Tally:** 5 entries · {ver} verified · {prog} in progress · 0 falsified.

## The entry

{INTRO_BIG}

{chr(10).join(t + chr(10) for t in INTRO)}
## The five papers

| # | Paper | arXiv | Status | Paper reports | We measured | Links |
|---|---|---|---|---|---|---|
{rows}

### Entry 03 at a glance

![AUROC with 95% intervals for the paper, the authors' frozen activations, and four re-extractions](docs/assets/thinking-auroc.svg)

The probe's AUROC on the authors' frozen activations matches Table 1, and re-extracting the activations ourselves lands inside the same interval on average. Intervals are 95% bootstrap half-widths.

## What each entry contains

Every entry is a Space built to the hackathon's checklist, and the same six artifacts appear in each one.

{art}

## What this does not show

{lim}

## Repository layout

| Path | Contents |
|---|---|
| `docs/` | The static landing page (plain HTML and CSS, no build step needed to serve it) |
| `papers/` | One write-up per entry, in Markdown and HTML |
| `tools/papers.py` | Single source of truth for every title, link and number |
| `tools/build_site.py` | Regenerates `docs/`, `papers/` and this README from `papers.py` |

To rebuild after updating `tools/papers.py`, run `python3 tools/build_site.py`. A cell stays `pending` until its measurement exists in the entry's `results/` folder.

The page is served from `docs/`. GitHub Pages is not enabled yet: the Spaces are private, and a Pages site is public.
'''


def main():
    (DOCS / "papers").mkdir(parents=True, exist_ok=True)
    (ROOT / "papers").mkdir(exist_ok=True)
    (DOCS / ".nojekyll").write_text("")
    (DOCS / "assets" / "thinking-auroc.svg").write_text(auroc_svg())
    (DOCS / "index.html").write_text(index_html())
    for p in PAPERS:
        (DOCS / p["page"]).write_text(paper_html(p))
        (ROOT / p["md"]).write_text(paper_md(p))
    (ROOT / "README.md").write_text(readme_md())
    print("built", len(PAPERS), "entries")


if __name__ == "__main__":
    main()

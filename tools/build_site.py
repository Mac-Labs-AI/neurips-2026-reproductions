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
STATUS_LABEL = {"verified": "Verified", "partial": "Partially verified", "inconclusive": "Inconclusive", "progress": "In progress", "scheduled": "Scheduled"}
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
    p0 = AUROC_ROWS[0]
    out.append(f'<rect x="{X(p0[1]-p0[2]):.1f}" y="{top-14}" width="{X(p0[1]+p0[2])-X(p0[1]-p0[2]):.1f}" height="{step*n-4}" fill="#a85a12" opacity=".12"/>')
    for t in [0.90, 0.92, 0.94, 0.96, 0.98]:
        out.append(f'<line x1="{X(t):.1f}" y1="{top-14}" x2="{X(t):.1f}" y2="{top+step*n-18}" stroke="#d9cfba" stroke-width="1"/>')
        out.append(f'<text class="s" x="{X(t):.1f}" y="{top+step*n-2}" text-anchor="middle">{t:.2f}</text>')
    cap = "AUROC, Qwen3-8B harmful pool; bars: 95% CI" if compact else "AUROC (Qwen3-8B, harmful pool). Bars are 95% bootstrap intervals."
    out.append(f'<text class="s" x="{x0 if not compact else 0}" y="{top+step*n+18}">{cap}</text>')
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


def stamp(p):
    return f'<span class="stamp {p["status"]}">{STATUS_LABEL[p["status"]]}</span>'


def rvm(p):
    got = p["we_measured"]
    ours = (f'<div class="got"><dt>We measured</dt><dd>{e(got)}</dd></div>' if got
            else '<div class="pend"><dt>We measured</dt><dd>pending</dd></div>')
    return f'<dl class="rvm"><div><dt>Paper reports</dt><dd>{e(p["paper_says"])}</dd></div>{ours}</dl>'


def chips(p):
    return (f'<div class="ids">'
            f'<a class="chip" href="{p["arxiv_url"]}">arXiv:{p["arxiv"]}</a>'
            f'<a class="chip" href="{p["arxiv_pdf"]}">PDF</a>'
            f'<a class="chip" href="{p["hf_paper_url"]}">HF paper page</a>'
            f'<a class="chip" href="{p["claim_record"]}">Claim record</a>'
            f'<span class="chip">code @ {p["commit"]}</span></div>')


def card_links(p, depth=0):
    up = "../" * depth
    return (
        f'<div class="links">'
        f'<a href="{up}{p["page"]}">Write-up</a>'
        f'<a href="{p["space"]}">Space</a>'
        f'<a href="{p["traces"]}">Traces dataset</a>'
        f'<a href="{p["ml_intern_check"]}">ML Intern check</a>'
        f'<a href="{p["ml_intern"]["dataset_url"]}">ML Intern dataset</a>'
        f'<a href="{up}{p["poster_pdf"]}">Poster (PDF)</a>'
        f'<a href="{p["code"]}">Author code</a>'
        f'</div>'
    )


def card(p):
    wide = " wide" if p["status"] == "verified" else ""
    ml = p["ml_intern"]
    ml_line = (f'<p class="ml">ML Intern: <strong>{e(ml["verdict"])}</strong>. '
               f'<a href="{p["ml_intern_check"]}">Check page</a> · '
               f'<a href="{ml["dataset_url"]}">{e(ml["dataset"])}</a></p>')
    head = (f'<div class="top"><span class="num">{p["n"]:02d}</span>{stamp(p)}</div>'
            f'<p class="area">{e(p["area"])}</p>'
            f'<h3><a href="{p["page"]}">{e(p["title"])}</a></h3><p class="sub">{e(p["subtitle"])}</p>{chips(p)}')
    if wide:
        body = (f'<div class="body"><div><p class="headline">{e(p["headline"])}</p>{rvm(p)}{ml_line}</div>'
                f'<figure class="fig" style="margin:0">{auroc_svg(True)}</figure></div>')
    else:
        body = f'<p class="headline">{e(p["headline"])}</p>{rvm(p)}{ml_line}'
    return f'<article class="card{wide}" id="entry-{p["n"]:02d}">{head}{body}{card_links(p)}</article>'


INTRO_BIG = "Three claims are verified, one is partially verified and one is inconclusive. Every failed run is kept, and every cell we could not measure says so."
INTRO = [
    "The NeurIPS 2026 ML Intern Reproductions hackathon asks each participant to rerun up to five claims from an official claim list. Our five span machine unlearning (two papers), activation monitoring, reasoning-model refusal and behavior control. Each is rerun from the authors' code at a pinned commit and compared with the number the paper reports.",
    "Entry 03 is verified two ways. On the authors' frozen activations the probe's AUROC is 0.948 ± 0.011, against 0.948 ± 0.010 in the paper, and four re-extracted rollouts give a mean of 0.942 (SD 0.015). An independent HuggingChat ML Intern run, on a separate CPU sandbox, also verified the probe (0.9487 [0.9378, 0.9591]).",
    "Entry 01 is verified: across five seeds, LTD has the smallest average gap to retraining of seven methods (2.4 pp, paper 2.4; affected class 4.3 pp, paper 4.9). Entry 04 is verified: TFTV edits beat Persona-Vector steering on all three traits (69.83 / 97.80 / 94.22 against 17.15 / 61.90 / 67.10) and keep MMLU within 0.3 points of the base model. Entry 05 is partially verified: JensUn forgets every fact (worst-case forget 0.0%) while keeping retain accuracy and MMLU, but no baseline run survived. Entry 02 is inconclusive: the release audit is complete, and our own rerun did not finish.",
]
LEDE = ("Five claims from the official claim list, each rerun from the authors' code at a pinned commit and scored against the paper's own number. "
        "Three are verified, one is partially verified because its baselines did not finish, and one is inconclusive because its independent rerun did not finish.")
LIMITS = [
    "Entry 03 covers the Qwen3-8B headline numbers only. The 0.840 to 0.948 range across four models was not rerun, and Tier B reuses the authors' published rollouts, so it tests extraction and probing, not a fresh generation run.",
    "Entry 01 covers the one CIFAR-100 setting in the claim. Several baseline cells differ from the paper, because the hyperparameter grids the selection rule searches are ours; the ranking holds.",
    "Entry 02's audit numbers are read from the authors' committed summaries, not recomputed from raw scores. Our Tier B rerun did not finish, and the paper's own 4- and 8-layer organisms are not released; two attempts to train one on a rented GPU were lost.",
    "Entry 04's trait scores use the paper's judge model through an API without logprobs, so the score is the judge's greedy integer rather than the logprob-weighted value; a 64-item calibration puts the difference at +0.27 on average.",
    "Entry 05's forget and retain scores rest on a substitute judge, because the authors' judge model has been retired, and none of its baselines finished.",
    "Runs use a single workstation, laptop or rented GPU rather than the papers' hardware, so only ratios, not wall-clock times, are comparable with the papers.",
]
MD_STATUS_NOTE = ("The Spaces, trace datasets, ML Intern datasets and collection linked below are private until submission, so those links resolve only for the owner until they are published. "
                  "GitHub Pages is not enabled yet, because the site would be public.")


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
            f'<nav class="nav"><a href="{up}index.html#papers">Papers</a><a href="{up}index.html#posters">Posters</a>'
            f'<a href="{HACKATHON_ORG}">Hackathon</a><a href="{CLAIM_LIST}">Claim list</a><a href="{COLLECTION}">Collection</a></nav></div></header>')


def footer():
    return (f'<footer><div class="wrap"><div>{e(AUTHOR)}<br>Updated {UPDATED}<br>Site code is MIT licensed.</div>'
            f'<div>Entries for the <a href="{HACKATHON_ORG}">NeurIPS 2026 ML Intern Reproductions</a> hackathon.<br>'
            f'Fonts: Fraunces and IBM Plex, SIL OFL. Posters are 48 × 36 in.</div></div></footer>')


def posters_section():
    tiles = []
    tiles.append(
        f'<figure class="poster featured"><a href="{COMBINED_POSTER_PNG}"><img src="{COMBINED_POSTER_THUMB}" alt="Combined 48 by 36 inch poster with one panel per paper" width="1100" height="825"></a>'
        f'<figcaption><strong>All five papers</strong> · <a href="{COMBINED_POSTER_PDF}">PDF</a> · <a href="{COMBINED_POSTER_PNG}">PNG</a></figcaption></figure>'
    )
    items = "".join(
        f'<figure class="poster"><a href="{p["poster_png"]}"><img src="{p["poster_thumb"]}" alt="Poster for {e(p["title"])}" width="1100" height="825"></a>'
        f'<figcaption><span class="pno">{p["n"]:02d}</span> {e(p["title"])} · <a href="{p["poster_pdf"]}">PDF</a> · <a href="{p["poster_png"]}">PNG</a></figcaption></figure>'
        for p in PAPERS
    )
    return (f'<section id="posters"><div class="wrap"><div class="sec-head"><span class="no">03</span><h2 class="sec">Posters</h2></div>'
            f'<div class="prose"><p>Each poster is 48 × 36 inches, landscape. The combined sheet has one panel per paper; the other five go deeper on a single claim. Numbers on the posters match this site as of the morning of December 2.</p></div>'
            f'{"".join(tiles)}<div class="poster-grid">{items}</div></div></section>')


def index_html():
    ver = sum(p["status"] == "verified" for p in PAPERS)
    prog = sum(p["status"] == "partial" for p in PAPERS)
    sched = sum(p["status"] == "inconclusive" for p in PAPERS)
    hero = f'''<div class="hero"><div class="wrap"><div>
<p class="eyebrow">NeurIPS 2026 · ML Intern Reproductions</p>
<h1>Five papers, rerun end to end, <em>failures left in.</em></h1>
<p class="lede">{e(LEDE)}</p>
<p class="byline">{e(AUTHOR)} <span>· updated {UPDATED}</span></p>
<div class="tally"><div><b>5</b><small>Entries</small></div><div class="v"><b>{ver}</b><small>Verified</small></div><div class="p"><b>{prog}</b><small>Partially verified</small></div><div class="s"><b>{sched}</b><small>Inconclusive</small></div></div>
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
{posters_section()}
<section id="method" style="padding-top:0"><div class="wrap"><div class="sec-head"><span class="no">04</span><h2 class="sec">What each entry contains</h2></div>
<div class="prose"><p>Every entry is a Space built to the hackathon's checklist, and the same six artifacts appear in each one. The landing page also links the ML Intern check page, the ML Intern dataset, the traces dataset and the poster for that paper.</p></div>
<div class="tiles">{tiles}</div></div></section>
<section class="limits" id="limits"><div class="wrap"><div class="sec-head"><span class="no">05</span><h2 class="sec">What this does not show</h2></div><ul>{limits}</ul></div></section>
{footer()}'''
    return page("Five NeurIPS 2026 reproductions · Mac Labs AI", body, 0,
                "Five reproductions for the NeurIPS 2026 ML Intern Reproductions hackathon: three verified, one partially verified, one inconclusive.")


def table_html(rows, headers, ours_last=True):
    head = "".join(f"<th>{e(h)}</th>" for h in headers)
    body = ""
    for row in rows:
        tds = []
        for i, cell in enumerate(row):
            cls = ""
            if ours_last and i == len(row) - 1:
                low = cell.lower()
                if low.startswith("pending") or "not yet" in low or "judging pending" in low or "generation rerunning" in low:
                    cls = ' class="pend"'
                elif "71.8" in cell or "0.948" in cell or "9.876" in cell or "0.942" in cell or "72.2" in cell or "63.6" in cell or "2,302" in cell or "2302" in cell:
                    cls = ' class="got"'
            tds.append(f"<td{cls}>{e(cell)}</td>")
        body += "<tr>" + "".join(tds) + "</tr>"
    return f'<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def paper_html(p):
    fig = (f'<h2>Figure</h2><figure class="fig">{auroc_svg()}</figure><p class="fig-cap">AUROC with 95% bootstrap intervals for the Qwen3-8B harmful pool. '
           'The shaded band is the paper\'s interval. The first row is the paper\'s Table 1, the second is the authors\' driver on their frozen activations, and the last four are the authors\' driver on activations we re-extracted from four published rollouts.</p>') if p.get("plot") else ""
    extra = ""
    if p.get("seed_table"):
        extra += "<h2>Stage 1, per seed</h2>" + table_html(p["seed_table"][1:], p["seed_table"][0], ours_last=False)
        extra += '<p class="fig-cap">Accuracies are on the CIFAR-100 test split at epoch 200. Train accuracy is 99.73% for both model types. The retrained models sit 0.3 points below the paper\'s mean, a gap smaller than the two seed spreads combined (0.2 in the paper, 0.5 here).</p>'
    if p.get("audit_table"):
        a = p["audit_table"]
        extra += "<h2>Release audit (Tier A)</h2>" + table_html(a["rows"], a["headers"], ours_last=False)
        extra += f'<p class="fig-cap">{e(a["caption"])}</p>'
    dev = "".join(f"<li>{e(t)}</li>" for t in p["deviations"])
    notshow = "".join(f"<li>{e(t)}</li>" for t in p["not_show"])
    ml = p["ml_intern"]
    artifacts = (
        f'<div class="artifact-links">'
        f'<a class="chip" href="{p["space"]}">Space</a>'
        f'<a class="chip" href="{p["traces"]}">Traces dataset</a>'
        f'<a class="chip" href="{p["ml_intern_check"]}">ML Intern check</a>'
        f'<a class="chip" href="{ml["dataset_url"]}">{e(ml["dataset"])}</a>'
        f'<a class="chip" href="../{p["poster_pdf"]}">Poster (PDF)</a>'
        f'<a class="chip" href="../{p["poster_png"]}">Poster (PNG)</a>'
        f'<a class="chip" href="{p["arxiv_url"]}">arXiv abstract</a>'
        f'<a class="chip" href="{p["arxiv_pdf"]}">arXiv PDF</a>'
        f'<a class="chip" href="{p["hf_paper_url"]}">HF paper page</a>'
        f'<a class="chip" href="{p["claim_record"]}">Claim record</a>'
        f'<a class="chip" href="{p["code"]}">Author code</a>'
        f'</div>'
        f'<figure class="poster-inline"><a href="../{p["poster_png"]}"><img src="../{p["poster_thumb"]}" alt="Poster for {e(p["title"])}" width="1100" height="825"></a>'
        f'<figcaption>48 × 36 in poster · <a href="../{p["poster_pdf"]}">PDF</a> · <a href="../{p["poster_png"]}">PNG</a></figcaption></figure>'
    )
    rvm_table = table_html(p["table"], ["Quantity", "Paper", "Ours"])
    body = f'''{masthead(1)}<main class="wrap doc"><a class="back" href="../index.html#papers">← All five entries</a>
<p class="eyebrow">Entry {p["n"]:02d} · {e(p["area"])}</p><h1>{e(p["title"])}</h1><p class="sub">{e(p["subtitle"])}</p>
<div class="meta">{stamp(p)}<a class="chip" href="{p["arxiv_url"]}">arXiv:{p["arxiv"]}</a><a class="chip" href="{p["hf_paper_url"]}">HF paper page</a><a class="chip" href="{p["code"]}">Author code @ {p["commit"]}</a></div>
<p class="byline">Paper by {e(p["authors"])}. Reproduced by {e(AUTHOR)}.</p>
<h2>Claim under test</h2><blockquote>{e(p["claim"])}</blockquote><p>Source in the paper: {e(p["source_in_paper"])}</p>
<h2>Verdict</h2><div class="prose"><p>{e(p["verdict_text"])}</p></div>
<h2>Reported vs. measured</h2>{rvm_table}{fig}{extra}
<h2>Independent agent check (ML Intern)</h2>
<div class="prose"><p>Verdict from the independent check: <strong>{e(ml["verdict"])}</strong>. {e(ml["note"])}</p>
<p><a href="{p["ml_intern_check"]}">Open the ML Intern check page on the Space</a> · <a href="{ml["dataset_url"]}">{e(ml["dataset"])}</a>. Cost: {e(ml["cost"])}.</p></div>
<h2>Setup</h2><div class="prose"><p>{e(p["setup"])}</p></div>
<h2>Deviations from the paper's protocol</h2><ul>{dev}</ul>
<h2>What this does not show</h2><ul>{notshow}</ul>
<h2>Artifacts</h2>{artifacts}
<p class="fig-cap">The Space holds the run script, environment lock, results, logs and deviations file. The agent trace is the traces dataset. The ML Intern dataset is the independent agent's own output.</p>
</main>{footer()}'''
    return page(f'{p["title"]} · reproduction write-up', body, 1, p["claim"][:150])


def paper_md(p):
    dev = "\n".join(f"- {t}" for t in p["deviations"])
    notshow = "\n".join(f"- {t}" for t in p["not_show"])
    rows = "\n".join(f"| {q} | {a} | {b} |" for q, a, b in p["table"])
    fig = "\n![AUROC with 95% intervals](../docs/assets/thinking-auroc.svg)\n" if p.get("plot") else ""
    extra = ""
    if p.get("seed_table"):
        headers = p["seed_table"][0]
        extra += "\n## Stage 1, per seed\n\n| " + " | ".join(headers) + " |\n| " + " | ".join("---" for _ in headers) + " |\n"
        extra += "\n".join("| " + " | ".join(r) + " |" for r in p["seed_table"][1:]) + "\n"
    if p.get("audit_table"):
        a = p["audit_table"]
        extra += "\n## Release audit (Tier A)\n\n" + a["caption"] + "\n\n"
        extra += "| " + " | ".join(a["headers"]) + " |\n| " + " | ".join("---" for _ in a["headers"]) + " |\n"
        extra += "\n".join("| " + " | ".join(r) + " |" for r in a["rows"]) + "\n"
    ml = p["ml_intern"]
    return f'''# {p["title"]}

*{p["subtitle"]}*

**Status:** {STATUS_LABEL[p["status"]]} · **Paper:** [arXiv:{p["arxiv"]}]({p["arxiv_url"]}) ([PDF]({p["arxiv_pdf"]}), [HF page]({p["hf_paper_url"]}), [claim record]({p["claim_record"]})) by {p["authors"]} · **Author code:** [{p["commit"]}]({p["code"]})
**Reproduced by:** {AUTHOR}

[← All five entries](../README.md)

## Claim under test

> {p["claim"]}

Source in the paper: {p["source_in_paper"]}

## Verdict

{p["verdict_text"]}

## Reported vs. measured

| Quantity | Paper | Ours |
|---|---|---|
{rows}
{fig}{extra}
## Independent agent check (ML Intern)

Verdict from the independent check: **{ml["verdict"]}**. {ml["note"]}

[ML Intern check page]({p["ml_intern_check"]}) · [{ml["dataset"]}]({ml["dataset_url"]}). Cost: {ml["cost"]}.

## Setup

{p["setup"]}

## Deviations from the paper's protocol

{dev}

## What this does not show

{notshow}

## Artifacts

[Space]({p["space"]}) · [Traces dataset]({p["traces"]}) · [ML Intern check]({p["ml_intern_check"]}) · [ML Intern dataset]({ml["dataset_url"]}) · [Poster PDF](../docs/{p["poster_pdf"]}) · [Poster PNG](../docs/{p["poster_png"]}) · [Author code]({p["code"]})
'''


def readme_md():
    ver = sum(p["status"] == "verified" for p in PAPERS)
    prog = sum(p["status"] == "partial" for p in PAPERS)
    sched = sum(p["status"] == "inconclusive" for p in PAPERS)
    rows = "\n".join(
        f'| {p["n"]:02d} | [{p["title"]}]({p["md"]}) | [{p["arxiv"]}]({p["arxiv_url"]}) | {STATUS_LABEL[p["status"]]} | {p["paper_says"]} | {p["we_measured"] or "pending"} | [Space]({p["space"]}) · [Traces]({p["traces"]}) · [ML Intern check]({p["ml_intern_check"]}) · [ML Intern dataset]({p["ml_intern"]["dataset_url"]}) · [Write-up]({p["md"]}) · [Poster](docs/{p["poster_pdf"]}) |'
        for p in PAPERS)
    art = "\n".join(f"{i+1}. **{t}.** {d}" for i, (t, d) in enumerate(ARTIFACTS))
    lim = "\n".join(f"- {t}" for t in LIMITS)
    poster_rows = "\n".join(
        f'| {p["n"]:02d} | {p["title"]} | [PDF](docs/{p["poster_pdf"]}) · [PNG](docs/{p["poster_png"]}) |'
        for p in PAPERS)
    return f'''# Five NeurIPS 2026 reproductions

{LEDE}

**Author:** {AUTHOR} · **Updated:** {UPDATED}
**Hackathon:** [NeurIPS 2026 ML Intern Reproductions]({HACKATHON_ORG}) · [Claim list]({CLAIM_LIST}) · [Collection]({COLLECTION})

> {MD_STATUS_NOTE}

**Tally:** 5 entries · {ver} verified · {prog} partially verified · {sched} inconclusive · 0 falsified.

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

## Posters

48 × 36 in, landscape. [Combined poster (PDF)](docs/{COMBINED_POSTER_PDF}) · [PNG](docs/{COMBINED_POSTER_PNG})

| # | Paper | Poster |
|---|---|---|
{poster_rows}

![Combined poster](docs/{COMBINED_POSTER_THUMB})

## What each entry contains

Every entry is a Space built to the hackathon's checklist, and the same six artifacts appear in each one.

{art}

The landing page also links each Space, its traces dataset, its [ML Intern check page]({PAPERS[0]["ml_intern_check"].rsplit("#",1)[0]}#/view/code/ml-intern-check), the ML Intern dataset, the poster and the arXiv paper.

## What this does not show

{lim}

## Repository layout

| Path | Contents |
|---|---|
| `docs/` | The static landing page (plain HTML and CSS, ready to serve from `/docs`) |
| `docs/posters/` | Combined and per-paper posters (PDF and PNG), plus JPEG thumbs |
| `papers/` | One write-up per entry, in Markdown and HTML |
| `tools/papers.py` | Single source of truth for every title, link and number |
| `tools/build_site.py` | Regenerates `docs/`, `papers/` and this README from `papers.py` |
| `LICENSE` | MIT, for the site and build code in this repository |

To rebuild after updating `tools/papers.py`, run `python3 tools/build_site.py`. A cell stays `pending` until its measurement exists in the entry's `results/` folder.

The page is served from `docs/`. GitHub Pages is not enabled yet: the Spaces are private, and a Pages site on this organization's Free plan would require making the repository public. That flip waits for a final OK.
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

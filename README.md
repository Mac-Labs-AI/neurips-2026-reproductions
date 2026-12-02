# Five NeurIPS 2026 reproductions

Five claims from the official claim list, each rerun from the authors' code at a pinned commit and scored against the paper's own number. Three are verified, one is partially verified because its baselines did not finish, and one is inconclusive because its independent rerun did not finish.

**Author:** Mackenzie O'Brien, Mac Labs AI · **Updated:** December 2, 2026
**Hackathon:** [NeurIPS 2026 ML Intern Reproductions](https://huggingface.co/Neurips-2026-MLIntern-Repro) · [Claim list](https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/papers) · [Collection](https://huggingface.co/collections/mackenzietechdocs/neurips-2026-reproduction-6b0f53c461a49af48c98ee2e)

> The Spaces, trace datasets, ML Intern datasets and collection linked below are private until submission, so those links resolve only for the owner until they are published. GitHub Pages is not enabled yet, because the site would be public.

**Tally:** 5 entries · 3 verified · 1 partially verified · 1 inconclusive · 0 falsified.

## The entry

Three claims are verified, one is partially verified and one is inconclusive. Every failed run is kept, and every cell we could not measure says so.

The NeurIPS 2026 ML Intern Reproductions hackathon asks each participant to rerun up to five claims from an official claim list. Our five span machine unlearning (two papers), activation monitoring, reasoning-model refusal and behavior control. Each is rerun from the authors' code at a pinned commit and compared with the number the paper reports.

Entry 03 is verified two ways. On the authors' frozen activations the probe's AUROC is 0.948 ± 0.011, against 0.948 ± 0.010 in the paper, and four re-extracted rollouts give a mean of 0.942 (SD 0.015). An independent HuggingChat ML Intern run, on a separate CPU sandbox, also verified the probe (0.9487 [0.9378, 0.9591]).

Entry 01 is verified: across five seeds, LTD has the smallest average gap to retraining of seven methods (2.4 pp, paper 2.4; affected class 4.3 pp, paper 4.9). Entry 04 is verified: TFTV edits beat Persona-Vector steering on all three traits (69.83 / 97.80 / 94.22 against 17.15 / 61.90 / 67.10) and keep MMLU within 0.3 points of the base model. Entry 05 is partially verified: JensUn forgets every fact (worst-case forget 0.0%) while keeping retain accuracy and MMLU, but no baseline run survived. Entry 02 is inconclusive: the release audit is complete, and our own rerun did not finish.

## The five papers

| # | Paper | arXiv | Status | Paper reports | We measured | Links |
|---|---|---|---|---|---|---|
| 01 | [Forgetting Has Neighbors](papers/forgetting-neighbors.md) | [2605.31317](https://arxiv.org/abs/2605.31317) | Verified | LTD average gap 2.4 pp (affected class 4.9 pp) | LTD average gap 2.4 pp (affected class 4.3 pp), lowest of 7 methods, 5 seeds | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2605.31317-forgetting-has-neighbors) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2605.31317-forgetting-has-neighbors-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2605.31317-forgetting-has-neighbors#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/mlintern-repro-2605-31317) · [Write-up](papers/forgetting-neighbors.md) · [Poster](docs/posters/forgetting-neighbors.pdf) |
| 02 | [Neural Chameleons](papers/chameleons.md) | [2512.11949](https://arxiv.org/abs/2512.11949) | Inconclusive | TPR@1%FPR, synthetic harm: .746 / .877 / .795 (1 / 4 / 8 layers) | Release audit complete (Tier A). Tier B smoke 8 of 8; full rerun not finished. ML Intern: partially verified. | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2512.11949-neural-chameleons) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2512.11949-neural-chameleons-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2512.11949-neural-chameleons#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/mlintern-repro-2512-11949) · [Write-up](papers/chameleons.md) · [Poster](docs/posters/chameleons.pdf) |
| 03 | [Do Thinking Tokens Help with Safety?](papers/thinking.md) | [2606.25013](https://arxiv.org/abs/2606.25013) | Verified | AUROC 0.948 ± 0.010 | AUROC 0.948 ± 0.011 (frozen); 0.942, SD 0.015 over four re-extracted rollouts | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2606.25013-thinking-tokens-safety) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2606.25013-thinking-tokens-safety-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2606.25013-thinking-tokens-safety#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/probe-repro-2606-25013-qwen3-8b) · [Write-up](papers/thinking.md) · [Poster](docs/posters/thinking.pdf) |
| 04 | [Training-Free Task Vectors for LLM Behavioral Control](papers/tftv.md) | [2609.09054](https://arxiv.org/abs/2609.09054) | Verified | TFTV 63.26 / 98.55 / 94.64; steering 14.06 / 61.51 / 63.86; MMLU base 68.26 | TFTV 69.83 / 97.80 / 94.22; steering 17.15 / 61.90 / 67.10; MMLU base 68.28, TFTV 67.99 to 68.22, steering 67.28 to 67.61 | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2609.09054-training-free-task-vectors) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2609.09054-training-free-task-vectors-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2609.09054-training-free-task-vectors#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/mlintern-repro-2609-09054) · [Write-up](papers/tftv.md) · [Poster](docs/posters/tftv.pdf) |
| 05 | [Unlearning That Lasts](papers/jensun.md) | [2509.02820](https://arxiv.org/abs/2509.02820) | Partially verified | Worst-case forget 76.0 → 0.0 (%); MMLU 59.6 → 59.9 | Forget 77.0 → 0.0; retain 52.3 → 53.3; JensUn MMLU 58.0. Baselines not run. | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2509.02820-jensun) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2509.02820-jensun-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2509.02820-jensun#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/mlintern-repro-2509-02820) · [Write-up](papers/jensun.md) · [Poster](docs/posters/jensun.pdf) |

### Entry 03 at a glance

![AUROC with 95% intervals for the paper, the authors' frozen activations, and four re-extractions](docs/assets/thinking-auroc.svg)

The probe's AUROC on the authors' frozen activations matches Table 1, and re-extracting the activations ourselves lands inside the same interval on average. Intervals are 95% bootstrap half-widths.

## Posters

48 × 36 in, landscape. [Combined poster (PDF)](docs/posters/combined.pdf) · [PNG](docs/posters/combined.png)

| # | Paper | Poster |
|---|---|---|
| 01 | Forgetting Has Neighbors | [PDF](docs/posters/forgetting-neighbors.pdf) · [PNG](docs/posters/forgetting-neighbors.png) |
| 02 | Neural Chameleons | [PDF](docs/posters/chameleons.pdf) · [PNG](docs/posters/chameleons.png) |
| 03 | Do Thinking Tokens Help with Safety? | [PDF](docs/posters/thinking.pdf) · [PNG](docs/posters/thinking.png) |
| 04 | Training-Free Task Vectors for LLM Behavioral Control | [PDF](docs/posters/tftv.pdf) · [PNG](docs/posters/tftv.png) |
| 05 | Unlearning That Lasts | [PDF](docs/posters/jensun.pdf) · [PNG](docs/posters/jensun.png) |

![Combined poster](docs/posters/thumbs/combined.jpg)

## What each entry contains

Every entry is a Space built to the hackathon's checklist, and the same six artifacts appear in each one.

1. **One script.** A single run.sh takes the entry from setup to aggregated results.
2. **Environment lock.** Exact package versions and the Python and CUDA versions used.
3. **Reported vs. measured.** The paper's numbers beside ours, with intervals, in one table.
4. **Every log.** Full output of every run, including the ones that failed.
5. **A verdict.** Verified, falsified or inconclusive, stated against the claim as written.
6. **The agent trace.** The redacted session log, published as a Hub dataset.

The landing page also links each Space, its traces dataset, its [ML Intern check page](https://huggingface.co/spaces/mackenzietechdocs/repro-2605.31317-forgetting-has-neighbors#/view/code/ml-intern-check), the ML Intern dataset, the poster and the arXiv paper.

## What this does not show

- Entry 03 covers the Qwen3-8B headline numbers only. The 0.840 to 0.948 range across four models was not rerun, and Tier B reuses the authors' published rollouts, so it tests extraction and probing, not a fresh generation run.
- Entry 01 covers the one CIFAR-100 setting in the claim. Several baseline cells differ from the paper, because the hyperparameter grids the selection rule searches are ours; the ranking holds.
- Entry 02's audit numbers are read from the authors' committed summaries, not recomputed from raw scores. Our Tier B rerun did not finish, and the paper's own 4- and 8-layer organisms are not released; two attempts to train one on a rented GPU were lost.
- Entry 04's trait scores use the paper's judge model through an API without logprobs, so the score is the judge's greedy integer rather than the logprob-weighted value; a 64-item calibration puts the difference at +0.27 on average.
- Entry 05's forget and retain scores rest on a substitute judge, because the authors' judge model has been retired, and none of its baselines finished.
- Runs use a single workstation, laptop or rented GPU rather than the papers' hardware, so only ratios, not wall-clock times, are comparable with the papers.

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

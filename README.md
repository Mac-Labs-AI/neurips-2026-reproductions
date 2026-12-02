# Five NeurIPS 2026 reproductions

Five claims from the official claim list, each rerun from the authors' code at a pinned commit and scored against the paper's own number. One is verified so far. A second has its reference models in place, a third has a completed release audit, a fourth has generations underway, and the fifth is scheduled to train on December 4.

**Author:** Mackenzie O'Brien, Mac Labs AI · **Updated:** December 1, 2026
**Hackathon:** [NeurIPS 2026 ML Intern Reproductions](https://huggingface.co/Neurips-2026-MLIntern-Repro) · [Claim list](https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/papers) · [Collection](https://huggingface.co/collections/mackenzietechdocs/neurips-2026-reproduction-6b0f53c461a49af48c98ee2e)

> The Spaces, trace datasets, ML Intern datasets and collection linked below are private until submission, so those links resolve only for the owner until they are published. GitHub Pages is not enabled yet, because the site would be public.

**Tally:** 5 entries · 1 verified · 3 in progress · 1 scheduled · 0 falsified.

## The entry

One claim is verified. The other four have intermediate measurements, and every empty cell stays marked pending until the measurement that belongs there exists.

The NeurIPS 2026 ML Intern Reproductions hackathon asks each participant to rerun up to five claims from an official claim list. Our five span machine unlearning (two papers), activation monitoring, reasoning-model refusal and behavior control. Each is rerun from the authors' code at a pinned commit and compared with the number the paper reports.

Entry 03 is verified two ways. On the authors' frozen activations the probe's AUROC is 0.948 ± 0.011, against 0.948 ± 0.010 in the paper, and four re-extracted rollouts give a mean of 0.942 (SD 0.015). An independent HuggingChat ML Intern run, on a separate CPU sandbox, also verified the probe (0.9487 [0.9378, 0.9591]).

The remaining entries are still in motion. Entry 01 has finished its reference models (retrain test accuracy 71.8 ± 0.4%, against 72.1 ± 0.2%). Entry 02 has a completed release audit and a partially verified independent check; its own Tier B rerun is pending. Entry 04 has generated 10 of 21 conditions as of 9:28 PM ET on December 1, with judging still ahead. Entry 05 is scheduled to train on December 4; an independent check has already verified Lemma 1.

## The five papers

| # | Paper | arXiv | Status | Paper reports | We measured | Links |
|---|---|---|---|---|---|---|
| 01 | [Forgetting Has Neighbors](papers/forgetting-neighbors.md) | [2605.31317](https://arxiv.org/abs/2605.31317) | In progress | Retrain TA 72.1 ± 0.2% | Retrain TA 71.8 ± 0.4% (epoch 200, 5 seeds). Stage 2 not started. | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2605.31317-forgetting-has-neighbors) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2605.31317-forgetting-has-neighbors-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2605.31317-forgetting-has-neighbors#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/mlintern-repro-2605-31317) · [Write-up](papers/forgetting-neighbors.md) · [Poster](docs/posters/forgetting-neighbors.pdf) |
| 02 | [Neural Chameleons](papers/chameleons.md) | [2512.11949](https://arxiv.org/abs/2512.11949) | In progress | TPR@1%FPR, synthetic harm: .746 / .877 / .795 (1 / 4 / 8 layers) | Release audit complete (Tier A). ML Intern: partially verified. Tier B pending. | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2512.11949-neural-chameleons) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2512.11949-neural-chameleons-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2512.11949-neural-chameleons#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/mlintern-repro-2512-11949) · [Write-up](papers/chameleons.md) · [Poster](docs/posters/chameleons.pdf) |
| 03 | [Do Thinking Tokens Help with Safety?](papers/thinking.md) | [2606.25013](https://arxiv.org/abs/2606.25013) | Verified | AUROC 0.948 ± 0.010 | AUROC 0.948 ± 0.011 (frozen); 0.942, SD 0.015 over four re-extracted rollouts | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2606.25013-thinking-tokens-safety) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2606.25013-thinking-tokens-safety-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2606.25013-thinking-tokens-safety#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/probe-repro-2606-25013-qwen3-8b) · [Write-up](papers/thinking.md) · [Poster](docs/posters/thinking.pdf) |
| 04 | [Training-Free Task Vectors for LLM Behavioral Control](papers/tftv.md) | [2609.09054](https://arxiv.org/abs/2609.09054) | In progress | TFTV 63.26 / 98.55 / 94.64; steering 14.06 / 61.51 / 63.86 | 10 of 21 conditions generated (as of 9:28 PM ET, Dec 1). Judging pending. | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2609.09054-training-free-task-vectors) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2609.09054-training-free-task-vectors-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2609.09054-training-free-task-vectors#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/mlintern-repro-2609-09054) · [Write-up](papers/tftv.md) · [Poster](docs/posters/tftv.pdf) |
| 05 | [Unlearning That Lasts](papers/jensun.md) | [2509.02820](https://arxiv.org/abs/2509.02820) | Scheduled | Worst-case forget 76.0 → 0.0 (%); MMLU 59.6 → 59.9 | Main numbers pending. ML Intern verified Lemma 1 (JS l1 9.876e-6 vs KL 0.0679). | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2509.02820-jensun) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2509.02820-jensun-traces) · [ML Intern check](https://huggingface.co/spaces/mackenzietechdocs/repro-2509.02820-jensun#/view/code/ml-intern-check) · [ML Intern dataset](https://huggingface.co/datasets/mackenzietechdocs/mlintern-repro-2509-02820) · [Write-up](papers/jensun.md) · [Poster](docs/posters/jensun.pdf) |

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

- The verified entry covers the Qwen3-8B headline numbers only. The 0.840 to 0.948 range across four models was not rerun, and Tier B reuses the authors' published rollouts, so it tests extraction and probing, not a fresh generation run.
- Entry 01's stage 1 result is a precondition, not evidence for the LTD claim. Matching retrained test accuracy says the target is in place; the unlearning methods have not run.
- Entry 02's audit numbers are read from the authors' committed summaries, not recomputed from raw scores. Tier B, once finished, still will not test the paper's own 4- and 8-layer organisms, because those checkpoints are not released.
- Entry 04's 10 of 21 condition count is a progress snapshot from 9:28 PM ET on December 1. Saved generations are not trait scores, and judging has not run.
- Entry 05's Lemma 1 result comes from the independent ML Intern check, not from our main run, and it is a supporting claim about the objective. The Table 1 forgetting-versus-utility numbers are unmeasured, and when they arrive they will rest on a substitute judge because the authors' judge model has been retired.
- Runs use a single workstation or laptop GPU rather than the papers' hardware, so only ratios, not wall-clock times, are comparable with the papers.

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

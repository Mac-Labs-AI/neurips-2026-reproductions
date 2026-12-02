# Five NeurIPS 2026 reproductions

Five claims from the official claim list, each rerun from the authors' code at a pinned commit and scored against the paper's own number. One is verified so far. The other four are still running, and their measured cells say pending until a measurement exists.

**Author:** Mackenzie O'Brien, Mac Labs AI · **Updated:** December 1, 2026
**Hackathon:** [NeurIPS 2026 ML Intern Reproductions](https://huggingface.co/Neurips-2026-MLIntern-Repro) · [Claim list](https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/papers) · [Collection](https://huggingface.co/collections/mackenzietechdocs/neurips-2026-reproduction-6b0f53c461a49af48c98ee2e)

> The Spaces, trace datasets and collection linked below are private until submission, so those links resolve only for the owner until they are published.

**Tally:** 5 entries · 1 verified · 4 in progress · 0 falsified.

## The entry

One claim is verified, four are still running, and every empty cell below stays marked pending until a measurement fills it.

The NeurIPS 2026 ML Intern Reproductions hackathon asks each participant to rerun up to five claims from an official claim list. Our five span machine unlearning (two papers), activation monitoring, reasoning-model refusal and behavior control. Each is rerun from the authors' code at a pinned commit and compared with the number the paper reports.

Where the authors released frozen artifacts, an entry runs in two tiers. Tier A reruns the analysis on those artifacts, and Tier B regenerates the inputs and measures how far the number moves. Entry 03 is the first to finish both: its four-rollout mean of 0.942 sits inside the paper's interval, and the individual rollouts range from 0.933 to 0.965.

## The five papers

| # | Paper | arXiv | Status | Paper reports | We measured | Links |
|---|---|---|---|---|---|---|
| 01 | [Forgetting Has Neighbors](papers/forgetting-neighbors.md) | [2605.31317](https://arxiv.org/abs/2605.31317) | In progress | 2.4 pp average gap (LTD); 6.6 to 21.2 pp (baselines) | pending | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2605.31317-forgetting-has-neighbors) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2605.31317-forgetting-has-neighbors-traces) · [Write-up](papers/forgetting-neighbors.md) |
| 02 | [Neural Chameleons](papers/chameleons.md) | [2512.11949](https://arxiv.org/abs/2512.11949) | In progress | TPR@1%FPR, synthetic harm: .746 / .877 / .795 (1 / 4 / 8 layers) | pending | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2512.11949-neural-chameleons) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2512.11949-neural-chameleons-traces) · [Write-up](papers/chameleons.md) |
| 03 | [Do Thinking Tokens Help with Safety?](papers/thinking.md) | [2606.25013](https://arxiv.org/abs/2606.25013) | Verified | AUROC 0.948 ± 0.010 | AUROC 0.948 ± 0.011 (frozen); 0.942, SD 0.015 over four re-extracted rollouts | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2606.25013-thinking-tokens-safety) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2606.25013-thinking-tokens-safety-traces) · [Write-up](papers/thinking.md) |
| 04 | [Training-Free Task Vectors for LLM Behavioral Control](papers/tftv.md) | [2609.09054](https://arxiv.org/abs/2609.09054) | In progress | TFTV 63.26 / 98.55 / 94.64; steering 14.06 / 61.51 / 63.86 | pending | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2609.09054-training-free-task-vectors) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2609.09054-training-free-task-vectors-traces) · [Write-up](papers/tftv.md) |
| 05 | [Unlearning That Lasts](papers/jensun.md) | [2509.02820](https://arxiv.org/abs/2509.02820) | In progress | Worst-case forget 76.0 → 0.0 (%); MMLU 59.6 → 59.9 | pending | [Space](https://huggingface.co/spaces/mackenzietechdocs/repro-2509.02820-jensun) · [Traces](https://huggingface.co/datasets/mackenzietechdocs/repro-2509.02820-jensun-traces) · [Write-up](papers/jensun.md) |

### Entry 03 at a glance

![AUROC with 95% intervals for the paper, the authors' frozen activations, and four re-extractions](docs/assets/thinking-auroc.svg)

The probe's AUROC on the authors' frozen activations matches Table 1, and re-extracting the activations ourselves lands inside the same interval on average. Intervals are 95% bootstrap half-widths.

## What each entry contains

Every entry is a Space built to the hackathon's checklist, and the same six artifacts appear in each one.

1. **One script.** A single run.sh takes the entry from setup to aggregated results.
2. **Environment lock.** Exact package versions and the Python and CUDA versions used.
3. **Reported vs. measured.** The paper's numbers beside ours, with intervals, in one table.
4. **Every log.** Full output of every run, including the ones that failed.
5. **A verdict.** Verified, falsified or inconclusive, stated against the claim as written.
6. **The agent trace.** The redacted session log, published as a Hub dataset.

## What this does not show

- The verified entry covers the Qwen3-8B headline numbers only. The 0.840 to 0.948 range across four models was not rerun, and Tier B reuses the authors' published rollouts, so it tests extraction and probing, not a fresh generation run.
- The four in-progress entries have no measured numbers on this page. The paper's reported numbers are shown for reference and are not results of ours.
- Entries 04 and 05 depend on an LLM judge, and that scoring is pending. The judge the authors used for entry 05 has been retired, so its judge-based numbers will come from a disclosed substitute and will not be strictly comparable with the paper's.
- Entry 02 cannot test the paper's own 4- and 8-layer organisms because they are not released. Its Tier B asks a related question about defender-side ensembling against the 1-layer organism.
- Runs use a single workstation GPU rather than the papers' hardware, so only ratios, not wall-clock times, are comparable with the papers.

## Repository layout

| Path | Contents |
|---|---|
| `docs/` | The static landing page (plain HTML and CSS, no build step needed to serve it) |
| `papers/` | One write-up per entry, in Markdown and HTML |
| `tools/papers.py` | Single source of truth for every title, link and number |
| `tools/build_site.py` | Regenerates `docs/`, `papers/` and this README from `papers.py` |

To rebuild after updating `tools/papers.py`, run `python3 tools/build_site.py`. A cell stays `pending` until its measurement exists in the entry's `results/` folder.

The page is served from `docs/`. GitHub Pages is not enabled yet: the Spaces are private, and a Pages site is public.

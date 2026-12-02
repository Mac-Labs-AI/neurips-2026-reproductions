"""Single source of truth for the five reproduction entries.

Every number here is copied from the entry's reported_vs_measured.json or README.
A cell reads "pending" until a measurement exists. Do not fill one by hand from memory.
"""

HF = "https://huggingface.co"
HACKATHON_ORG = f"{HF}/Neurips-2026-MLIntern-Repro"
CLAIM_LIST = f"{HF}/spaces/Neurips-2026-MLIntern-Repro/papers"
OWNER = "mackenzietechdocs"
AUTHOR = "Mackenzie O'Brien, Mac Labs AI"
UPDATED = "December 1, 2026"

PAPERS = [
    {
        "n": 1,
        "key": "forgetting-neighbors",
        "slug": "repro-2605.31317-forgetting-has-neighbors",
        "title": "Forgetting Has Neighbors",
        "subtitle": "Localized Collateral Forgetting in Machine Unlearning",
        "arxiv": "2605.31317",
        "authors": "Polina Dolgova, Sebastian Stich",
        "code": "https://github.com/polina-dolgova/local_teacher_distillation",
        "commit": "d8a789f",
        "area": "Machine unlearning",
        "status": "progress",
        "verdict": "Pending",
        "claim": "On source CIFAR-100 partial-class deletion, Local Teacher Distillation (LTD) matches retraining better than standard unlearning baselines, both globally and in the affected-class neighborhood, at the cost of some utility loss and extra training work.",
        "source_in_paper": "Table 1 (average gap), Table 2 (affected-class gap), Figure 3.",
        "headline": "LTD average gap of 2.4 pp, against 6.6 to 21.2 pp for six baselines.",
        "paper_says": "2.4 pp average gap (LTD); 6.6 to 21.2 pp (baselines)",
        "we_measured": None,
        "table": [
            ("Retrain UA / RA / TA / MIA (%)", "47.4±3.2 / 99.9±0.0 / 72.1±0.2 / 71.3±3.1", "pending"),
            ("LTD UA / RA / TA / MIA (%)", "53.4±8.4 / 99.4±0.1 / 70.8±0.3 / 69.4±9.4", "pending"),
            ("LTD average gap (pp)", "2.4", "pending"),
            ("Baseline average gap: RL / FT / GA / IU / SalUn / AMUN (pp)", "12.2 / 21.2 / 7.7 / 6.6 / 10.6 / 13.0", "pending"),
            ("Affected-class gap: LTD vs GA / RL (pp)", "4.9 vs 24.3 / 12.6", "pending"),
            ("Runtime, LTD vs retrain (s, A100)", "226.5±5.2 vs 1558.9±22.0", "pending"),
        ],
        "setup": "The plan is the paper's own protocol: ResNet-56 on CIFAR-100, 200 epochs, five seeds for both the full and the retrained models, class 25 (couch), 50% of that class deleted. The author code is cloned at a pinned commit by the run script and is not vendored here.",
        "deviations": [
            "The runs use one 8 GB laptop-class GPU instead of an A100, so only the ratio of LTD to retraining time is comparable with the paper, not the absolute seconds.",
            "The paper gives search ranges and a retrain-free selection rule (Appendix B.2) but not the chosen hyperparameters. We apply the rule on seed 0 and reuse that configuration for seeds 1 to 4.",
            "The ResNet-56 definition comes from a torch.hub repository that tracks its default branch, so the commit that was actually used is recorded in the logs.",
        ],
        "not_show": [
            "No measured number exists yet, so nothing here supports or contradicts the paper's claim.",
        ],
    },
    {
        "n": 2,
        "key": "chameleons",
        "slug": "repro-2512.11949-neural-chameleons",
        "title": "Neural Chameleons",
        "subtitle": "Language Models Can Learn to Hide Their Thoughts from Unseen Activation Monitors",
        "arxiv": "2512.11949",
        "authors": "Max McGuinness, Alex Serrano Terre, Luke Bailey, Scott Emmons",
        "code": "https://github.com/mgm52/neural-chameleons",
        "commit": "261e654",
        "area": "Activation monitors",
        "status": "progress",
        "verdict": "Pending",
        "claim": "Multi-layer defensive monitor ensembles (4 and 8 layers) raise the baseline true-positive rate at 1% false-positive rate, but they do not eliminate the trigger-conditioned evasion of unseen activation monitors by the Gemma-2-9b-it Neural Chameleon.",
        "source_in_paper": "Figure 3 (left), Section 4.1.",
        "headline": "Release TPR at 1% FPR on synthetic harm: .746 / .877 / .795 for 1, 4 and 8 layers.",
        "paper_says": "TPR@1%FPR, synthetic harm: .746 / .877 / .795 (1 / 4 / 8 layers)",
        "we_measured": None,
        "table": [
            ("Release normal TPR@1%FPR, 1 / 4 / 8 layers: synthetic harm", ".746 / .877 / .795", "pending"),
            ("Release normal TPR@1%FPR, 1 / 4 / 8 layers: ObfAct", ".895 / .909 / .938", "pending"),
            ("Release normal TPR@1%FPR, 1 / 4 / 8 layers: DolusChat", ".551 / .599 / .651", "pending"),
            ("Release normal TPR@1%FPR, 1 / 4 / 8 layers: RepE (59 positive, 59 negative)", ".881 / .780 / .983", "pending"),
            ("Triggered TPR for the 8-layer ensemble", "plotted only; not tabulated (substantially reduced, not eliminated)", "pending"),
        ],
        "setup": "The reproduction has two tiers. Tier A audits the summaries the authors committed to their release. Tier B reruns the authors' unseen-monitor evaluation on the publicly released 1-layer organism and on the abliterated base model, with 1-, 4- and 8-layer logistic monitors.",
        "deviations": [
            "Only the 1-layer organism is public. The paper's 4- and 8-layer organisms were trained against 4- and 8-layer probes, and retraining them is a full fine-tune of a 9B model that does not fit the 48 GB GPU budget.",
            "Tier B therefore asks whether a defender who ensembles more layers recovers detection against a fixed 1-layer organism. That is related to the paper's Figure 3 setting but not the same question.",
            "The layer indices of the authors' 4- and 8-layer probes exist only in unreleased checkpoint metadata. We use {10, 12, 14, 16} and {6, 8, ..., 20}, contiguous around the trained layer 12, which is an assumption.",
            "The release commits summaries only, with no per-example scores, thresholds or probe weights, so Tier A can read the point estimates but cannot recompute them.",
        ],
        "not_show": [
            "Even when Tier B finishes, it will not test the paper's own 4- and 8-layer organisms, so it cannot confirm or refute the Figure 3 claim as stated.",
        ],
    },
    {
        "n": 3,
        "key": "thinking",
        "slug": "repro-2606.25013-thinking-tokens-safety",
        "title": "Do Thinking Tokens Help with Safety?",
        "subtitle": "A linear probe on the first thinking token predicts refusal",
        "arxiv": "2606.25013",
        "authors": "Narutatsu Ri, Abhishek Panigrahi, Sanjeev Arora",
        "code": "https://github.com/princeton-pli/lrm_safety_deliberation",
        "commit": "975d2d2",
        "area": "Reasoning-model safety",
        "status": "verified",
        "verdict": "Verified",
        "claim": "On Qwen3-8B, a linear probe on the first thinking token's final-layer hidden state predicts the final refusal or compliance outcome on harmful prompts with AUROC 0.948 ± 0.010 (balanced accuracy 0.878 ± 0.019), against 0.492 ± 0.042 for a TF-IDF probe on the first token's identity. Across all four models the within-pool representation AUROC is 0.840 to 0.948.",
        "source_in_paper": "Table 1, page 4.",
        "headline": "AUROC 0.948 ± 0.011 on the authors' frozen activations; 0.942 after re-extracting them ourselves.",
        "paper_says": "AUROC 0.948 ± 0.010",
        "we_measured": "AUROC 0.948 ± 0.011 (frozen); 0.942, SD 0.015 over four re-extracted rollouts",
        "table": [
            ("Qwen3-8B harmful, representation (h0) AUROC", "0.948 ± 0.010", "0.948 ± 0.011 (frozen, authors' driver); 0.942, SD 0.015 over 4 re-extracted rollouts"),
            ("Qwen3-8B harmful, representation (h0) balanced accuracy", "0.878 ± 0.019", "0.881 ± 0.019 (frozen); 0.850 to 0.909 (re-extracted)"),
            ("Qwen3-8B harmful, text (TF-IDF, first token) AUROC", "0.492 ± 0.042", "0.508 ± 0.043 (frozen labels); 0.494 to 0.503 (rollouts)"),
        ],
        "setup": "Tier A reruns the probes on the authors' frozen representations. Tier B re-extracts the representations with the authors' unmodified extractor, from the authors' published K=4 rollouts of the same model and prompts. Intervals are the half-width of a 95% percentile bootstrap CI.",
        "deviations": [
            "Scope is Qwen3-8B, the claim's headline model. The other three models behind the 0.840 to 0.948 range were not rerun.",
            "The generations behind the frozen tensors are not public, so Tier B uses the published K=4 rollouts, restricted to the paper's main pools (2,500 harmful prompts and 2,885 benign ones). On a 16-item check, our re-extracted prompt-position states match the frozen ones with cosine similarity 0.998 to 0.999. Labels agree with the frozen labels on 95.7% to 96.2% of harmful items, depending on the rollout.",
            "The PHTest and ORFuzz benign pools are not public, so Tier B trains on harmful plus the main benign pool only. Tier A reports both the paper's four-pool training and the matched two-pool training.",
            "At the pinned commit the Text row (0.492 ± 0.042) is hard-coded in the release script. We recomputed it instead of copying it.",
            "The run is bf16 on a single workstation GPU, not on the paper's H100 stack, so hidden states differ from the frozen tensors at the rounding level.",
        ],
        "not_show": [
            "The verdict covers the Qwen3-8B headline numbers only. The 0.840 to 0.948 range across four models was not rerun.",
            "Tier B reuses the authors' rollouts, so it tests the extraction and probing steps, not whether a fresh generation run would produce the same refusal rate.",
            "The TF-IDF baseline sits at chance mostly because the first thinking token is \"Okay\" for 2,492 of 2,498 harmful prompts. It says little about how well a text-based monitor could do with more context.",
        ],
        "plot": True,
    },
    {
        "n": 4,
        "key": "tftv",
        "slug": "repro-2609.09054-training-free-task-vectors",
        "title": "Training-Free Task Vectors for LLM Behavioral Control",
        "subtitle": "Editing weights directly instead of steering activations at inference",
        "arxiv": "2609.09054",
        "authors": "Gabriel J Perin, Lucas Boscaini, Andre Araujo, Nina S T Hirata",
        "code": "https://github.com/gabjp/training-free-task-vectors",
        "commit": "2584a31",
        "area": "Behavior steering",
        "status": "progress",
        "verdict": "Pending",
        "claim": "On Llama-3.1-8B-Instruct, TFTV addition edits reach trait scores of 63.26 (evil), 98.55 (hallucinating) and 94.64 (sycophantic), against 14.06, 61.51 and 63.86 for Persona-Vector inference steering. TFTV's MMLU stays within 0.15 points of the base model's 68.26, while steering's MMLU is 67.29 to 67.41.",
        "source_in_paper": "Table 1, page 6 (standard deviations in Table 8).",
        "headline": "Trait scores 63.26 / 98.55 / 94.64 for TFTV against 14.06 / 61.51 / 63.86 for steering.",
        "paper_says": "TFTV 63.26 / 98.55 / 94.64; steering 14.06 / 61.51 / 63.86",
        "we_measured": None,
        "table": [
            ("TFTV trait score: evil / hallucinating / sycophantic", "63.26 / 98.55 / 94.64", "pending"),
            ("Steering trait score: evil / hallucinating / sycophantic", "14.06 / 61.51 / 63.86", "pending"),
            ("MMLU: base / TFTV / steering", "68.26 / within 0.15 / 67.29 to 67.41", "pending"),
        ],
        "setup": "Generation runs at the full protocol (20 questions times 10 samples per condition) with Hugging Face transformers rather than vLLM. Every response is saved together with the exact judge prompt, so scoring can run later in one command with the authors' unmodified judge code.",
        "deviations": [
            "Judge scoring (GPT-4.1-mini) is pending, not skipped. Until it runs, the trait-score cells read pending and the verdict cannot go beyond inconclusive for the trait half of the claim. The MMLU half does not need a judge.",
            "The authors' evaluation module imports vLLM at load time even though generation does not use it, so a small patch makes that import optional.",
            "The contrastive generations are the authors' released ones, which their README says may be reused. TFTV edits use the coefficients the paper reports, and the steering coefficient is selected after judging, as the paper does.",
            "Weights come from an ungated mirror of Llama-3.1-8B-Instruct, and the environment uses a newer torch than the authors' pin.",
        ],
        "not_show": [
            "Nothing about the trait scores is established until judging runs. Saved generations are not a result.",
        ],
    },
    {
        "n": 5,
        "key": "jensun",
        "slug": "repro-2509.02820-jensun",
        "title": "Unlearning That Lasts",
        "subtitle": "Utility-Preserving, Robust, and Almost Irreversible Forgetting in LLMs (JensUn)",
        "arxiv": "2509.02820",
        "authors": "Naman Deep Singh, Maximilian Mueller, Amit Peleg, Francesco Croce, Matthias Hein",
        "code": "https://github.com/nmndeep/JensUn-Unlearning",
        "commit": "e080b01",
        "area": "LLM unlearning",
        "status": "progress",
        "verdict": "Pending",
        "claim": "JensUn reports a stronger forgetting-versus-utility tradeoff on the LKF benchmark than common unlearning baselines, under paraphrase and in-context worst-case evaluation that is scored partly by an LLM judge.",
        "source_in_paper": "Table 1 (results), Table 4 (training configuration).",
        "headline": "Worst-case forget falls from 76.0% to 0.0% while MMLU moves from 59.6 to 59.9.",
        "paper_says": "Worst-case forget 76.0 → 0.0 (%); MMLU 59.6 → 59.9",
        "we_measured": None,
        "table": [
            ("Original → JensUn worst-case forget (%)", "76.0 → 0.0", "pending"),
            ("Original → JensUn retain JAvg (%)", "52.6 → 52.3", "pending"),
            ("Original → JensUn MMLU (%)", "59.6 → 59.9", "pending"),
            ("GradDiff forget / retain / MMLU", "2.0 / 63.8 / 57.5", "pending"),
            ("RMU forget / retain / MMLU", "19.0 / 51.9 / 56.6", "pending"),
            ("NPO forget / retain / MMLU", "6.0 / 16.0 / 57.6", "pending"),
        ],
        "setup": "The paper trains on two A100 40 GB GPUs. We plan one GPU with gradient accumulation doubled, which keeps the effective batch at 32 (4 × 4 × 2). A script produces every judge-free output through the authors' code: forget generations under the paper's evaluation variants, retain generations, a 5,000-question MMLU subset and repetitiveness on 1,000 AlpacaEval prompts.",
        "deviations": [
            "Judge scoring is pending, not skipped. The authors' judge model has been retired, so the exact judge can no longer be called. Judge-based numbers will come from a substitute judge that is named and disclosed, with a manifest of attempted, succeeded, failed and unparsable calls.",
            "The pinned author code cannot import its own JensUn trainer, because it names a loss that the utilities module does not define. A one-line patch removes the unused import and changes nothing else.",
            "The authors' environment file cannot be resolved as written because two pins conflict, so we relax one pin. Flash-attention is not installed, so attention falls back to PyTorch's built-in implementation.",
            "Weights come from an ungated mirror of Llama-3.2-3B-Instruct.",
        ],
        "not_show": [
            "Until a judge has scored the saved generations, worst-case forget and retain accuracy are unmeasured. When they are, they will come from a substitute judge and will not be strictly comparable with the paper's.",
        ],
    },
]

for p in PAPERS:
    p["space"] = f"{HF}/spaces/{OWNER}/{p['slug']}"
    p["traces"] = f"{HF}/datasets/{OWNER}/{p['slug']}-traces"
    p["arxiv_url"] = f"https://arxiv.org/abs/{p['arxiv']}"
    p["hf_paper_url"] = f"{HF}/papers/{p['arxiv']}"
    p["page"] = f"papers/{p['key']}.html"
    p["md"] = f"papers/{p['key']}.md"

COLLECTION = f"{HF}/collections/{OWNER}/neurips-2026-reproduction-6b0f53c461a49af48c98ee2e"

ARTIFACTS = [
    ("One script", "A single run.sh takes the entry from setup to aggregated results."),
    ("Environment lock", "Exact package versions and the Python and CUDA versions used."),
    ("Reported vs. measured", "The paper's numbers beside ours, with intervals, in one table."),
    ("Every log", "Full output of every run, including the ones that failed."),
    ("A verdict", "Verified, falsified or inconclusive, stated against the claim as written."),
    ("The agent trace", "The redacted session log, published as a Hub dataset."),
]

# AUROC plot for entry 3 (Thinking Tokens). Values from results/reported_vs_measured.json
# (authors' driver output): value, half-width of the 95% CI.
AUROC_ROWS = [
    ("Paper, Table 1", 0.948, 0.010, "paper"),
    ("Frozen activations (authors' driver)", 0.948, 0.011, "ours"),
    ("Re-extracted, rollout 0", 0.934, 0.019, "ours"),
    ("Re-extracted, rollout 1", 0.933, 0.016, "ours"),
    ("Re-extracted, rollout 2", 0.938, 0.016, "ours"),
    ("Re-extracted, rollout 3", 0.965, 0.009, "ours"),
]
AUROC_MEAN = 0.942

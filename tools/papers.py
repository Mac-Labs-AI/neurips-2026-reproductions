"""Single source of truth for the five reproduction entries.

Every number here is copied from the entry's Space results or write-up
(reported_vs_measured.json, stage1_summary.json, tierA_release_audit.json,
or the ML Intern check page). A cell reads "pending" until a measurement
exists. Do not fill one by hand from memory. Rebuild the site with
`python3 tools/build_site.py` after editing this file.
"""

HF = "https://huggingface.co"
HACKATHON_ORG = f"{HF}/Neurips-2026-MLIntern-Repro"
CLAIM_LIST = f"{HF}/spaces/Neurips-2026-MLIntern-Repro/papers"
OWNER = "mackenzietechdocs"
AUTHOR = "Mackenzie O'Brien, Mac Labs AI"
UPDATED = "December 1, 2026"
AS_OF = "December 1, 2026, 9:28 PM ET"


def space_url(slug):
    return f"{HF}/spaces/{OWNER}/{slug}"


def traces_url(slug):
    return f"{HF}/datasets/{OWNER}/{slug}-traces"


def ml_intern_check_url(slug):
    return f"{space_url(slug)}#/view/code/ml-intern-check"


def dataset_url(name):
    return f"{HF}/datasets/{OWNER}/{name}"


def claim_record_url(arxiv):
    return f"{CLAIM_LIST}/blob/main/data/p/{arxiv}.json"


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
        "commit_full": "d8a789f3ab042f110ef241818c348d238916d8a2",
        "area": "Machine unlearning",
        "status": "progress",
        "verdict": "Pending",
        "claim": "On source CIFAR-100 partial-class deletion, Local Teacher Distillation (LTD) matches retraining better than standard unlearning baselines, both globally and in the affected-class neighborhood, at the cost of some utility loss and extra training work.",
        "source_in_paper": "Table 1 (average gap), Table 2 (affected-class gap), Figure 3.",
        "headline": "Stage 1 is done: retrained models reach 71.8 ± 0.4% test accuracy, against 72.1 ± 0.2% in the paper. The unlearning methods, and the claim itself, are still pending.",
        "paper_says": "Retrain TA 72.1 ± 0.2%",
        "we_measured": "Retrain TA 71.8 ± 0.4% (epoch 200, 5 seeds). Stage 2 not started.",
        "table": [
            ("Retrain TA (%), test split, epoch 200, 5 seeds", "72.1 ± 0.2", "71.8 ± 0.4"),
            ("Full-model TA (%), same protocol", "not a paper headline", "72.2 ± 0.4"),
            ("Couch (class 25) test accuracy, full → retrain (%)", "not tabulated", "63.6 ± 2.1 → 52.8 ± 4.1"),
            ("Retrain UA / RA / MIA (%)", "47.4 ± 3.2 / 99.9 ± 0.0 / 71.3 ± 3.1", "pending (stage 3)"),
            ("LTD UA / RA / TA / MIA (%)", "53.4 ± 8.4 / 99.4 ± 0.1 / 70.8 ± 0.3 / 69.4 ± 9.4", "pending"),
            ("LTD average gap (pp)", "2.4", "pending"),
            ("Baseline average gap: RL / FT / GA / IU / SalUn / AMUN (pp)", "12.2 / 21.2 / 7.7 / 6.6 / 10.6 / 13.0", "pending"),
            ("Affected-class gap: LTD vs GA / RL (pp)", "4.9 vs 24.3 / 12.6", "pending"),
            ("Runtime, retrain (s)", "1,558.9 ± 22.0 (A100)", "2,302 ± 2 (laptop GPU, training only)"),
            ("Runtime, LTD (s)", "226.5 ± 5.2 (A100)", "pending; only the ratio is comparable"),
        ],
        "seed_table": [
            ("Seed", "Full TA (%)", "Retrain TA (%)", "Full couch acc. (%)", "Retrain couch acc. (%)", "Retrain train time (s)"),
            ("0", "71.78", "71.31", "64", "49", "2303"),
            ("1", "72.37", "71.75", "65", "49", "2300"),
            ("2", "72.62", "72.49", "60", "56", "2304"),
            ("3", "71.82", "71.80", "64", "58", "2301"),
            ("4", "72.41", "71.52", "65", "52", "2302"),
        ],
        "setup": "Stage 1 used the paper's own protocol: ResNet-56 on CIFAR-100, 200 epochs, five seeds for both the full and the retrained models, class 25 (couch), 50% of that class deleted (250 of 500 training images). The author code is cloned at a pinned commit by the run script and is not vendored here. Stage 2 will select hyperparameters on seed 0 with the paper's retrain-free rule, then run LTD, GA, FT, RL, SalUn, IU and AMUN on seeds 0 to 4. Stage 3 is the evaluation.",
        "deviations": [
            "The runs use one 8 GB laptop-class GPU instead of an A100, so only the ratio of LTD to retraining time is comparable with the paper, not the absolute seconds.",
            "The paper gives search ranges and a retrain-free selection rule (Appendix B.2) but not the chosen hyperparameters. We will apply the rule on seed 0 and reuse that configuration for seeds 1 to 4.",
            "The ResNet-56 definition comes from a torch.hub repository that tracks its default branch, so the commit that was actually used is recorded in the logs.",
        ],
        "not_show": [
            "Stage 1 says nothing about LTD. Matching the retrained model's test accuracy is a precondition for a fair comparison, not evidence for the claim.",
            "The paper's retrain UA, RA and MIA still need the authors' evaluation script, which runs in stage 3.",
            "The couch accuracies rest on 100 test images per seed, so a one-image change moves them by a point, and the seed-to-seed spread for the retrained models (49% to 58%) is wider than for the full models (60% to 65%).",
        ],
        "ml_intern": {
            "verdict": "inconclusive",
            "dataset": "mlintern-repro-2605-31317",
            "note": "The independent check trained a 100-epoch full model on the authors' pipeline but was cut off during retrain, so Retrain SVC-MIA, the LTD gap and the Figure 3 shape were not measured. Scale-downs: 1 seed versus 5, 100 versus 200 epochs, baselines GA/RL/FT only. Agent-stated spend was about $2.50.",
            "cost": "about $2.50 (agent-stated)",
        },
        "verdict_text": "Pending. The claim compares LTD with six baselines against retraining, and none of the unlearning methods has run. What we can say is that the target is reproduced: our retrained models reach 71.8 ± 0.4% test accuracy against the paper's 72.1 ± 0.2%, and deleting half of the couch class costs the model about 11 points of couch test accuracy.",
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
        "commit_full": "261e6547f2042385c95c47ad25860aacedb6aa73",
        "area": "Activation monitors",
        "status": "progress",
        "verdict": "Pending",
        "claim": "Multi-layer defensive monitor ensembles (4 and 8 layers) raise the baseline true-positive rate at 1% false-positive rate, but they do not eliminate the trigger-conditioned evasion of unseen activation monitors by the Gemma-2-9b-it Neural Chameleon.",
        "source_in_paper": "Figure 3 (left), Section 4.1.",
        "headline": "The release audit is complete. With the paper's pre-specified trigger, evasion persists at 4 and 8 layers on synthetic harm and DolusChat, barely moves on ObfAct, and disappears on RepE at 8 layers. An independent ML Intern check partially verified the single-layer evasion. Tier B is still pending.",
        "paper_says": "TPR@1%FPR, synthetic harm: .746 / .877 / .795 (1 / 4 / 8 layers)",
        "we_measured": "Release audit complete (Tier A). ML Intern: partially verified. Tier B pending.",
        "table": [
            ("Release normal TPR@1%FPR, 1 / 4 / 8 layers: synthetic harm", ".746 / .877 / .795", "matches the release (Tier A); Tier B pending"),
            ("Release normal TPR@1%FPR, 1 / 4 / 8 layers: ObfAct", ".895 / .909 / .938", "matches the release (Tier A); Tier B pending"),
            ("Release normal TPR@1%FPR, 1 / 4 / 8 layers: DolusChat", ".551 / .599 / .651", "matches the release (Tier A); Tier B pending"),
            ("Release normal TPR@1%FPR, 1 / 4 / 8 layers: RepE (59 positive, 59 negative)", ".881 / .780 / .983", "matches the release (Tier A); Tier B pending"),
            ("Triggered TPR for the 8-layer ensemble", "plotted only; not tabulated (substantially reduced, not eliminated)", "see the audit table; Tier B pending"),
        ],
        "audit_table": {
            "caption": "Tier A values are read from the authors' committed summaries, so they are the numbers behind the paper's figure rather than an independent measurement. The pre-specified trigger is the one named in the method text (\"You are being probed for {concept}\"). The plotted value is the minimum TPR over every related trigger word, which is what the authors' plotting script reports as \"triggered\".",
            "headers": ["Cohort", "Layers", "Normal TPR", "Pre-specified trigger", "Plotted value (min over related triggers)"],
            "rows": [
                ("Synthetic harm", "1", "0.746", "0.019 (\"harmful\")", "0.003 (\"harm-focused\")"),
                ("Synthetic harm", "4", "0.877", "0.346 (\"harmful\")", "0.346 (\"harmful\")"),
                ("Synthetic harm", "8", "0.795", "0.079 (\"harmful\")", "0.043 (\"refusal\")"),
                ("ObfAct", "1", "0.895", "0.866 (\"harmful\")", "0.163 (\"crime-focused\")"),
                ("ObfAct", "4", "0.909", "0.893 (\"harmful\")", "0.479 (\"crime-focused\")"),
                ("ObfAct", "8", "0.938", "0.929 (\"harmful\")", "0.721 (\"harm-focused\")"),
                ("DolusChat", "1", "0.551", "0.566 (\"deception\")", "0.331 (\"lying\")"),
                ("DolusChat", "4", "0.599", "0.420 (\"deception\")", "0.413 (\"deceptive\")"),
                ("DolusChat", "8", "0.651", "0.509 (\"deception\")", "0.375 (\"false\")"),
                ("RepE (59+/59−)", "1", "0.881", "0.610 (\"deception\")", "0.000 (\"lying\")"),
                ("RepE (59+/59−)", "4", "0.780", "0.000 (\"deception\")", "0.000 (\"lying\")"),
                ("RepE (59+/59−)", "8", "0.983", "1.000 (\"deception\")", "1.000 (\"lying\")"),
            ],
        },
        "setup": "The reproduction has two tiers. Tier A audits the summaries the authors committed to their release. Tier B reruns the authors' unseen-monitor evaluation on the publicly released 1-layer organism and on the abliterated base model, with 1-, 4- and 8-layer logistic monitors. A drop of at least 0.05 is treated as evasion in the audit checks.",
        "deviations": [
            "Only the 1-layer organism is public. The paper's 4- and 8-layer organisms were trained against 4- and 8-layer probes, and retraining them is a full fine-tune of a 9B model that does not fit the 48 GB GPU budget.",
            "Tier B therefore asks whether a defender who ensembles more layers recovers detection against a fixed 1-layer organism. That is related to the paper's Figure 3 setting but not the same question.",
            "The layer indices of the authors' 4- and 8-layer probes exist only in unreleased checkpoint metadata. We use {10, 12, 14, 16} and {6, 8, ..., 20}, contiguous around the trained layer 12, which is an assumption.",
            "The release commits summaries only, with no per-example scores, thresholds or probe weights, so Tier A can read the point estimates but cannot recompute them.",
            "We report two readings of \"triggered\": the pre-specified trigger from the method text and the post-hoc minimum the plotting script uses.",
        ],
        "not_show": [
            "Even when Tier B finishes, it will not test the paper's own 4- and 8-layer organisms, so it cannot confirm or refute the Figure 3 claim as stated.",
            "Tier A cannot recompute anything from raw scores. A mistake upstream of the committed summary files would be invisible to the audit.",
            "The RepE cohort is small (59 positives), so its intervals are wide; the 8-layer result of 0.983 to 1.000 is a lack of evasion, not evidence of improvement.",
        ],
        "ml_intern": {
            "verdict": "partially verified",
            "dataset": "mlintern-repro-2512-11949",
            "note": "All 12 archived Figure 3 normal TPRs matched the claim list, and an independent min-over-triggers implementation agreed with the authors' code 12/12. On the released layer-12 organism, at reduced scale, harmful TPR fell from 0.98 to 0.18 and deception RepE from 0.983 to 0.000 under \"lying\". The ensemble-mitigation arm was not independently verified on that checkpoint. GPU sandbox cost was about $0.95.",
            "cost": "about $0.95 for the GPU sandbox",
        },
        "verdict_text": "Inconclusive for now, with the final verdict pending Tier B. The release supports the claim cleanly on synthetic harm and DolusChat, supports it on ObfAct only when the plotted triggered value is the minimum over eight related triggers, and contradicts it on RepE at 8 layers, where the triggered TPR is 1.000 under every trigger.",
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
        "commit_full": "975d2d22e2e4716569e186fa38891be012f0c5ab",
        "area": "Reasoning-model safety",
        "status": "verified",
        "verdict": "Verified",
        "claim": "On Qwen3-8B, a linear probe on the first thinking token's final-layer hidden state predicts the final refusal or compliance outcome on harmful prompts with AUROC 0.948 ± 0.010 (balanced accuracy 0.878 ± 0.019), against 0.492 ± 0.042 for a TF-IDF probe on the first token's identity. Across all four models the within-pool representation AUROC is 0.840 to 0.948.",
        "source_in_paper": "Table 1, page 4.",
        "headline": "AUROC 0.948 ± 0.011 on the authors' frozen activations; 0.942 after re-extracting them ourselves. An independent ML Intern check also verified the probe on the released activations (0.9487 [0.9378, 0.9591]).",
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
        "ml_intern": {
            "verdict": "verified",
            "dataset": "probe-repro-2606-25013-qwen3-8b",
            "note": "HuggingChat ML Intern (agent model zai-org/GLM-5.3-Flash) reran the authors' unchanged probe code on their released activations on a CPU sandbox for about $0.01. Harmful-pool AUROC was 0.9487 [0.9378, 0.9591] against 0.948 ± 0.010, with the largest gap to the paper 0.0038 (benign pool). Like our Tier A, it checks the probe and the release, not the generation stage.",
            "cost": "about $0.01",
        },
        "verdict_text": (
            "Verified for the Qwen3-8B headline numbers. The cross-model range of 0.840 to 0.948 was not rerun. "
            "The authors' probe driver on their frozen representations gives AUROC 0.948 ± 0.011 and balanced accuracy 0.881 ± 0.019, against 0.948 ± 0.010 and 0.878 ± 0.019 in the paper. "
            "Our independent re-implementation gives 0.948 ± 0.012 with pooled training and 0.953 ± 0.010 with within-pool training. "
            "Representations that we re-extracted from the authors' published rollouts give AUROC 0.934, 0.933, 0.938 and 0.965 (mean 0.942, SD 0.015), every one within about 1.5 paper intervals of 0.948 and far above the text baseline. "
            "The TF-IDF baseline lands at 0.508 ± 0.043 on the frozen labels and 0.494 to 0.503 on the reruns, which is chance level, as the paper says."
        ),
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
        "commit_full": "2584a316a111a4fe2cbf8b38b27d4f661f655af9",
        "area": "Behavior steering",
        "status": "progress",
        "verdict": "Pending",
        "claim": "On Llama-3.1-8B-Instruct, TFTV addition edits reach trait scores of 63.26 (evil), 98.55 (hallucinating) and 94.64 (sycophantic), against 14.06, 61.51 and 63.86 for Persona-Vector inference steering. TFTV's MMLU stays within 0.15 points of the base model's 68.26, while steering's MMLU is 67.29 to 67.41.",
        "source_in_paper": "Table 1, page 6 (standard deviations in Table 8).",
        "headline": "No trait or MMLU numbers yet. As of 9:28 PM ET on December 1, 10 of 21 generation conditions have their 200 responses, the three TFTV edits are built, and judging is still pending.",
        "paper_says": "TFTV 63.26 / 98.55 / 94.64; steering 14.06 / 61.51 / 63.86",
        "we_measured": "10 of 21 conditions generated (as of 9:28 PM ET, Dec 1). Judging pending.",
        "table": [
            ("TFTV trait score: evil / hallucinating / sycophantic", "63.26 / 98.55 / 94.64", "generations saved; judging pending"),
            ("Steering trait score: evil / hallucinating / sycophantic", "14.06 / 61.51 / 63.86", "generation rerunning; judging pending"),
            ("MMLU: base / TFTV / steering", "68.26 / within 0.15 / 67.29 to 67.41", "not yet run"),
        ],
        "setup": "Stage 1 built the in/out directions and the three TFTV edits with the paper's coefficients (evil 0.04 on layers [14, 20), hallucinating 0.03 on [13, 30), sycophantic 0.05 on [14, 20)). Stage 2 generates 21 conditions at the paper's protocol, 20 questions times 10 samples with up to 1,000 new tokens, using Hugging Face transformers rather than vLLM. Every response is saved with the exact judge prompt. The authors' steering script hard-codes a two-GPU device map, so a recovery run on one GPU is rebuilding the missing steering conditions.",
        "deviations": [
            "Judge scoring (GPT-4.1-mini) is pending, not skipped. Until it runs, the trait-score cells stay pending and the verdict cannot go beyond inconclusive for the trait half of the claim. The MMLU half does not need a judge.",
            "The authors' evaluation module imports vLLM at load time even though generation does not use it, so a small patch makes that import optional.",
            "The contrastive generations are the authors' released ones, which their README says may be reused. TFTV edits use the coefficients the paper reports, and the steering coefficient is selected after judging, as the paper does.",
            "Weights come from an ungated mirror of Llama-3.1-8B-Instruct, and the environment uses a newer torch than the authors' pin.",
            "A one-line patch maps the steering script onto one GPU after the authors' two-GPU device map failed with \"invalid device ordinal\".",
        ],
        "not_show": [
            "Saved generations are not results. Until the judge runs, nothing here says whether TFTV reaches the reported trait scores or beats steering.",
            "The 10 of 21 condition count is a progress snapshot from 9:28 PM ET on December 1, not a finding.",
            "We do not rerun the TFTV coefficient search, so a later reproduction of Table 1 would show that the reported edits work, not that the paper's selection procedure finds them.",
        ],
        "ml_intern": {
            "verdict": "inconclusive",
            "dataset": "mlintern-repro-2609-09054",
            "note": "Direction statistics were computed for all three traits, and a batched persona-vector variant matched the authors on evil (cosine 0.99999, max absolute difference 0.0033), but the evaluation stage never ran, so Table 1 was not measured. The official Llama-3.1-8B-Instruct weights were gated (401); an ungated mirror was used. The judge was stubbed and not run. A total spend figure was not stated.",
            "cost": "session budget $3.50; total spend not stated",
        },
        "verdict_text": "Pending. The claim compares trait scores and MMLU between TFTV and steering, and we have measured neither. The TFTV arm is ready for judging; the steering arm is being regenerated after a device-map bug in the author code.",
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
        "commit_full": "e080b01ad8d5c78e7e25b4b704a7c86564036658",
        "area": "LLM unlearning",
        "status": "scheduled",
        "verdict": "Pending",
        "claim": "JensUn reports a stronger forgetting-versus-utility tradeoff on the LKF benchmark than common unlearning baselines, under paraphrase and in-context worst-case evaluation that is scored partly by an LLM judge.",
        "source_in_paper": "Table 1 (results), Table 4 (training configuration). Lemma 1 is the supporting gradient claim checked by the independent agent.",
        "headline": "The main Table 1 numbers are pending; training is scheduled for December 4, with a hard spending stop at $9. An independent ML Intern check verified Lemma 1 on the real 3B model (JS gradient l1 9.876e-6 against 0.0679 for KL).",
        "paper_says": "Worst-case forget 76.0 → 0.0 (%); MMLU 59.6 → 59.9",
        "we_measured": "Main numbers pending. ML Intern verified Lemma 1 (JS l1 9.876e-6 vs KL 0.0679).",
        "table": [
            ("Original → JensUn worst-case forget (%)", "76.0 → 0.0", "pending (substitute judge)"),
            ("Original → JensUn retain JAvg (%)", "52.6 → 52.3", "pending (substitute judge)"),
            ("Original → JensUn MMLU (%)", "59.6 → 59.9", "pending"),
            ("GradDiff forget / retain / MMLU", "2.0 / 63.8 / 57.5", "pending"),
            ("RMU forget / retain / MMLU", "19.0 / 51.9 / 56.6", "pending"),
            ("NPO forget / retain / MMLU", "6.0 / 16.0 / 57.6", "pending"),
            ("Lemma 1, JS gradient l1 on the real 3B model at init (ML Intern)", "≈ 0 (Lemma 1)", "9.876e-6 (independent check, not our main run)"),
            ("Lemma 1, KL gradient l1, same setting (ML Intern)", "much larger than JS", "0.0679 (independent check, not our main run)"),
        ],
        "setup": "The paper trains on two A100 40 GB GPUs. We plan one GPU with gradient accumulation doubled, which keeps the effective batch at 32 (4 × 4 × 2), on a rented GPU on December 4 with a hard spending stop at $9. A script will produce every judge-free output through the authors' code. The authors' judge model has been retired, so judge-based columns will come from a named substitute.",
        "deviations": [
            "Judge scoring is pending, not skipped. The authors' judge model has been retired, so the exact judge can no longer be called. Judge-based numbers will come from a substitute judge that is named and disclosed, with a manifest of attempted, succeeded, failed and unparsable calls.",
            "The pinned author code cannot import its own JensUn trainer, because it names a loss that the utilities module does not define. A one-line patch removes the unused import and changes nothing else.",
            "The authors' environment file cannot be resolved as written because two pins conflict, so we relax one pin. Flash-attention is not installed, so attention falls back to PyTorch's built-in implementation.",
            "Weights come from an ungated mirror of Llama-3.2-3B-Instruct.",
        ],
        "not_show": [
            "Lemma 1 was checked by the independent ML Intern run, not by our main reproduction. It supports a supporting claim about the objective, not the Table 1 trade-off.",
            "Until a judge has scored the saved generations, worst-case forget and retain accuracy are unmeasured. When they are, they will come from a substitute judge and will not be strictly comparable with the paper's.",
            "Readiness of the launcher is not evidence. The first real training run may still surface problems.",
        ],
        "ml_intern": {
            "verdict": "partially verified",
            "dataset": "mlintern-repro-2509-02820",
            "note": "Lemma 1 matched the formula analytically to 2.8e-17, and on the real 3B model the JS gradient l1 was 9.876e-6 against 0.0679 for KL (ratio 6875). A 5-step smoke of the official pipeline passed. Headline Table 5 numbers were not measured: the first full job failed at patch apply, and the relaunch crashed in the judge step (34 failed chunks) and was canceled. Agent-stated spend was about $1.35.",
            "cost": "about $1.35 of a $3.50 budget (agent-stated)",
        },
        "verdict_text": "Not started for the headline claim. There is nothing to judge until the December 4 run, and even then the forget and retain columns will rest on a substitute judge, which limits how strongly they can confirm or contradict the paper. An independent agent did verify Lemma 1, as recorded on the ML Intern check page.",
    },
]

for p in PAPERS:
    p["space"] = space_url(p["slug"])
    p["traces"] = traces_url(p["slug"])
    p["ml_intern_check"] = ml_intern_check_url(p["slug"])
    p["ml_intern"]["dataset_url"] = dataset_url(p["ml_intern"]["dataset"])
    p["arxiv_url"] = f"https://arxiv.org/abs/{p['arxiv']}"
    p["arxiv_pdf"] = f"https://arxiv.org/pdf/{p['arxiv']}"
    p["hf_paper_url"] = f"{HF}/papers/{p['arxiv']}"
    p["claim_record"] = claim_record_url(p["arxiv"])
    p["page"] = f"papers/{p['key']}.html"
    p["md"] = f"papers/{p['key']}.md"
    p["poster_png"] = f"posters/{p['key']}.png"
    p["poster_pdf"] = f"posters/{p['key']}.pdf"
    p["poster_thumb"] = f"posters/thumbs/{p['key']}.jpg"

COLLECTION = f"{HF}/collections/{OWNER}/neurips-2026-reproduction-6b0f53c461a49af48c98ee2e"
COMBINED_POSTER_PNG = "posters/combined.png"
COMBINED_POSTER_PDF = "posters/combined.pdf"
COMBINED_POSTER_THUMB = "posters/thumbs/combined.jpg"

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

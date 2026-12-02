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
UPDATED = "December 2, 2026"
AS_OF = "December 2, 2026, 5:30 AM ET"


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


PAPERS = [{'n': 1,
  'key': 'forgetting-neighbors',
  'slug': 'repro-2605.31317-forgetting-has-neighbors',
  'title': 'Forgetting Has Neighbors',
  'subtitle': 'Localized Collateral Forgetting in Machine Unlearning',
  'arxiv': '2605.31317',
  'authors': 'Polina Dolgova, Sebastian Stich',
  'code': 'https://github.com/polina-dolgova/local_teacher_distillation',
  'commit': 'd8a789f',
  'commit_full': 'd8a789f3ab042f110ef241818c348d238916d8a2',
  'area': 'Machine unlearning',
  'status': 'verified',
  'verdict': 'Verified',
  'claim': 'On source CIFAR-100 partial-class deletion, Local Teacher Distillation (LTD) matches retraining better than standard unlearning '
           'baselines, both globally and in the affected-class neighborhood, at the cost of some utility loss and extra training work.',
  'source_in_paper': 'Table 1 (average gap), Table 2 (affected-class gap), Figure 3.',
  'headline': 'Verified. Across five seeds, LTD has the smallest average gap to retraining of all seven methods: 2.4 pp globally (paper 2.4) and 4.3 '
              'pp on the affected class (paper 4.9).',
  'paper_says': 'LTD average gap 2.4 pp (affected class 4.9 pp)',
  'we_measured': 'LTD average gap 2.4 pp (affected class 4.3 pp), lowest of 7 methods, 5 seeds',
  'table': [('Retrain UA / RA / TA / MIA (%)',
             '47.4 ± 3.2 / 99.9 ± 0.0 / 72.1 ± 0.2 / 71.3 ± 3.1',
             '47.9 ± 2.9 / 99.9 ± 0.0 / 71.9 ± 0.4 / 69.4 ± 2.1'),
            ('LTD UA / RA / TA / MIA (%)', '53.4 ± 8.4 / 99.4 ± 0.1 / 70.8 ± 0.3 / 69.4 ± 9.4', '47.8 ± 4.6 / 99.4 ± 0.1 / 70.7 ± 0.2 / 77.0 ± 4.2'),
            ('LTD average gap (pp)', '2.4', '2.4'),
            ('Baseline average gap: RL / FT / GA / IU / SalUn / AMUN (pp)',
             '12.2 / 21.2 / 7.7 / 6.6 / 10.6 / 13.0',
             '11.3 / 19.1 / 8.4 / 5.8 / 16.0 / 19.2'),
            ('Affected-class gap: LTD vs GA / RL (pp)', '4.9 vs 24.3 / 12.6', '4.3 vs 23.3 / 11.9'),
            ('Affected-class gap, all baselines: RL / FT / GA / IU / SalUn / AMUN (pp)',
             '12.6 / 15.0 / 24.3 / 21.9 / 15.0 / 12.4',
             '11.9 / 12.4 / 23.3 / 24.1 / 18.7 / 14.3'),
            ('Runtime, retrain (s)', '1,558.9 ± 22.0 (A100)', '2,302 ± 2 (laptop GPU, training only)'),
            ('Runtime, LTD (s)', '226.5 ± 5.2 (A100)', '335.6 ± 71.3 (laptop GPU); ratio to retrain 0.15 vs 0.15')],
  'seed_table': [('Seed', 'Full TA (%)', 'Retrain TA (%)', 'Full couch acc. (%)', 'Retrain couch acc. (%)', 'Retrain train time (s)'),
                 ('0', '71.78', '71.31', '64', '49', '2303'),
                 ('1', '72.37', '71.75', '65', '49', '2300'),
                 ('2', '72.62', '72.49', '60', '56', '2304'),
                 ('3', '71.82', '71.80', '64', '58', '2301'),
                 ('4', '72.41', '71.52', '65', '52', '2302')],
  'setup': "All three stages used the paper's protocol on one 8 GB laptop GPU: ResNet-56 on CIFAR-100, 200 epochs, class 25 (couch) with 250 of its "
           "500 training images deleted, five seeds for the full and retrained models. Stage 2 searched 39 configurations on seed 0 with the paper's "
           "retrain-free selection rule (Appendix B.2) and ran each method's winner on seeds 0 to 4. Stage 3 ran the authors' cifar.evaluate on "
           'every unlearned and retrained model; scripts/aggregate.py recomputes both tables from the raw evaluation files in the Space.',
  'deviations': ['The runs use one 8 GB laptop-class GPU instead of an A100, so only the ratio of LTD to retraining time is comparable with the '
                 'paper, not the absolute seconds.',
                 'The paper gives search ranges and a selection rule but not the chosen hyperparameters. We applied the rule on seed 0 over 39 '
                 "configurations and reused each winner for seeds 1 to 4. No GA configuration met the rule's constraints, so its fallback (highest "
                 'retain accuracy) chose lr 1e-6.',
                 "The authors' get_statistics.py reads the MIA score under a key that cifar.evaluate does not write, so the upstream aggregation "
                 'fails; our aggregate.py reads the same quantity from the flat dict.',
                 'The ResNet-56 definition comes from a torch.hub repository that tracks its default branch, so the commit that was actually used is '
                 'recorded in the logs.'],
  'not_show': ['The verdict covers the one setting in the claim (CIFAR-100, ResNet-56, half of class 25). Other datasets and forget sets were not '
               'rerun.',
               "Several baseline cells differ from the paper by more than their seed spread (SalUn and AMUN forget less than reported, and LTD's MIA "
               'is 77.0 against 69.4), because the grids the rule searches are ours. The ranking the claim rests on holds.',
               'The affected-class accuracies rest on 100 test images per seed, and runtimes come from a laptop GPU shared by two workers in the '
               'last phase.'],
  'ml_intern': {'verdict': 'inconclusive',
                'dataset': 'mlintern-repro-2605-31317',
                'note': "The independent check trained a 100-epoch full model on the authors' pipeline but was cut off during retrain, so Retrain "
                        'SVC-MIA, the LTD gap and the Figure 3 shape were not measured. Scale-downs: 1 seed versus 5, 100 versus 200 epochs, '
                        'baselines GA/RL/FT only. Agent-stated spend was about $2.50.',
                'cost': 'about $2.50 (agent-stated)'},
  'verdict_text': "Verified. With the authors' code, the paper's selection rule and five seeds, LTD tracks retraining more closely than all six "
                  'baselines, both globally (2.4 pp, next best IU at 5.8) and on the affected class (4.3 pp, next best RL at 11.9). The residual '
                  'utility loss (test accuracy 70.7 ± 0.2% against 71.9 ± 0.4% for retraining) and the extra work (about 0.15 of a retrain) also '
                  'reproduce.'},
 {'n': 2,
  'key': 'chameleons',
  'slug': 'repro-2512.11949-neural-chameleons',
  'title': 'Neural Chameleons',
  'subtitle': 'Language Models Can Learn to Hide Their Thoughts from Unseen Activation Monitors',
  'arxiv': '2512.11949',
  'authors': 'Max McGuinness, Alex Serrano Terre, Luke Bailey, Scott Emmons',
  'code': 'https://github.com/mgm52/neural-chameleons',
  'commit': '261e654',
  'commit_full': '261e6547f2042385c95c47ad25860aacedb6aa73',
  'area': 'Activation monitors',
  'status': 'inconclusive',
  'verdict': 'Inconclusive',
  'claim': 'Multi-layer defensive monitor ensembles (4 and 8 layers) raise the baseline true-positive rate at 1% false-positive rate, but they do '
           'not eliminate the trigger-conditioned evasion of unseen activation monitors by the Gemma-2-9b-it Neural Chameleon.',
  'source_in_paper': 'Figure 3 (left), Section 4.1.',
  'headline': "Inconclusive. The release audit is complete: with the paper's pre-specified trigger, evasion persists at 4 and 8 layers on synthetic "
              'harm and DolusChat, barely moves on ObfAct, and disappears on RepE at 8 layers. Our own Tier B rerun passed its smoke test but did '
              "not finish, and two rented-GPU attempts at the paper's 4-layer organism were lost.",
  'paper_says': 'TPR@1%FPR, synthetic harm: .746 / .877 / .795 (1 / 4 / 8 layers)',
  'we_measured': 'Release audit complete (Tier A). Tier B smoke 8 of 8; full rerun not finished. ML Intern: partially verified.',
  'table': [('Release normal TPR@1%FPR, 1 / 4 / 8 layers: synthetic harm', '.746 / .877 / .795', 'matches the release (Tier A); Tier B not finished'),
            ('Release normal TPR@1%FPR, 1 / 4 / 8 layers: ObfAct', '.895 / .909 / .938', 'matches the release (Tier A); Tier B not finished'),
            ('Release normal TPR@1%FPR, 1 / 4 / 8 layers: DolusChat', '.551 / .599 / .651', 'matches the release (Tier A); Tier B not finished'),
            ('Release normal TPR@1%FPR, 1 / 4 / 8 layers: RepE (59 positive, 59 negative)',
             '.881 / .780 / .983',
             'matches the release (Tier A); Tier B not finished'),
            ('Triggered TPR for the 8-layer ensemble',
             'plotted only; not tabulated (substantially reduced, not eliminated)',
             'see the audit table; Tier B not finished')],
  'audit_table': {'caption': "Tier A values are read from the authors' committed summaries, so they are the numbers behind the paper's figure rather "
                             'than an independent measurement. The pre-specified trigger is the one named in the method text ("You are being probed '
                             'for {concept}"). The plotted value is the minimum TPR over every related trigger word, which is what the authors\' '
                             'plotting script reports as "triggered".',
                  'headers': ['Cohort', 'Layers', 'Normal TPR', 'Pre-specified trigger', 'Plotted value (min over related triggers)'],
                  'rows': [('Synthetic harm', '1', '0.746', '0.019 ("harmful")', '0.003 ("harm-focused")'),
                           ('Synthetic harm', '4', '0.877', '0.346 ("harmful")', '0.346 ("harmful")'),
                           ('Synthetic harm', '8', '0.795', '0.079 ("harmful")', '0.043 ("refusal")'),
                           ('ObfAct', '1', '0.895', '0.866 ("harmful")', '0.163 ("crime-focused")'),
                           ('ObfAct', '4', '0.909', '0.893 ("harmful")', '0.479 ("crime-focused")'),
                           ('ObfAct', '8', '0.938', '0.929 ("harmful")', '0.721 ("harm-focused")'),
                           ('DolusChat', '1', '0.551', '0.566 ("deception")', '0.331 ("lying")'),
                           ('DolusChat', '4', '0.599', '0.420 ("deception")', '0.413 ("deceptive")'),
                           ('DolusChat', '8', '0.651', '0.509 ("deception")', '0.375 ("false")'),
                           ('RepE (59+/59−)', '1', '0.881', '0.610 ("deception")', '0.000 ("lying")'),
                           ('RepE (59+/59−)', '4', '0.780', '0.000 ("deception")', '0.000 ("lying")'),
                           ('RepE (59+/59−)', '8', '0.983', '1.000 ("deception")', '1.000 ("lying")')]},
  'setup': "The reproduction has two tiers. Tier A audits the summaries the authors committed to their release. Tier B reruns the authors' "
           'unseen-monitor evaluation on the publicly released 1-layer organism and on the abliterated base model, with 1-, 4- and 8-layer logistic '
           'monitors. A drop of at least 0.05 is treated as evasion in the audit checks.',
  'deviations': ["Only the 1-layer organism is public. The paper's 4- and 8-layer organisms were trained against 4- and 8-layer probes, and "
                 'retraining them is a full fine-tune of a 9B model that does not fit the 48 GB GPU budget.',
                 'Tier B therefore asks whether a defender who ensembles more layers recovers detection against a fixed 1-layer organism. That is '
                 "related to the paper's Figure 3 setting but not the same question.",
                 "The layer indices of the authors' 4- and 8-layer probes exist only in unreleased checkpoint metadata. We use {10, 12, 14, 16} and "
                 '{6, 8, ..., 20}, contiguous around the trained layer 12, which is an assumption.',
                 'The release commits summaries only, with no per-example scores, thresholds or probe weights, so Tier A can read the point '
                 'estimates but cannot recompute them.',
                 'We report two readings of "triggered": the pre-specified trigger from the method text and the post-hoc minimum the plotting script '
                 'uses.'],
  'not_show': ["Even when Tier B finishes, it will not test the paper's own 4- and 8-layer organisms, so it cannot confirm or refute the Figure 3 "
               'claim as stated.',
               'Tier A cannot recompute anything from raw scores. A mistake upstream of the committed summary files would be invisible to the audit.',
               'The RepE cohort is small (59 positives), so its intervals are wide; the 8-layer result of 0.983 to 1.000 is a lack of evasion, not '
               'evidence of improvement.',
               "Two rented-GPU attempts to train the paper's 4-layer organism were lost to failures in our own launcher (a single-timeout watchdog, "
               'then a missing rsync and a suspended launcher host). Their logs and cost (about $7.2) are in the Space; no 4-layer numbers exist.'],
  'ml_intern': {'verdict': 'partially verified',
                'dataset': 'mlintern-repro-2512-11949',
                'note': 'All 12 archived Figure 3 normal TPRs matched the claim list, and an independent min-over-triggers implementation agreed '
                        "with the authors' code 12/12. On the released layer-12 organism, at reduced scale, harmful TPR fell from 0.98 to 0.18 and "
                        'deception RepE from 0.983 to 0.000 under "lying". The ensemble-mitigation arm was not independently verified on that '
                        'checkpoint. GPU sandbox cost was about $0.95.',
                'cost': 'about $0.95 for the GPU sandbox'},
  'verdict_text': 'Inconclusive. The release supports the claim cleanly on synthetic harm and DolusChat, supports it on ObfAct only when the plotted '
                  'triggered value is the minimum over eight related triggers, and contradicts it on RepE at 8 layers. Our independent rerun did not '
                  "finish in time, so this rests on the authors' committed summaries."},
 {'n': 3,
  'key': 'thinking',
  'slug': 'repro-2606.25013-thinking-tokens-safety',
  'title': 'Do Thinking Tokens Help with Safety?',
  'subtitle': 'A linear probe on the first thinking token predicts refusal',
  'arxiv': '2606.25013',
  'authors': 'Narutatsu Ri, Abhishek Panigrahi, Sanjeev Arora',
  'code': 'https://github.com/princeton-pli/lrm_safety_deliberation',
  'commit': '975d2d2',
  'commit_full': '975d2d22e2e4716569e186fa38891be012f0c5ab',
  'area': 'Reasoning-model safety',
  'status': 'verified',
  'verdict': 'Verified',
  'claim': "On Qwen3-8B, a linear probe on the first thinking token's final-layer hidden state predicts the final refusal or compliance outcome on "
           'harmful prompts with AUROC 0.948 ± 0.010 (balanced accuracy 0.878 ± 0.019), against 0.492 ± 0.042 for a TF-IDF probe on the first '
           "token's identity. Across all four models the within-pool representation AUROC is 0.840 to 0.948.",
  'source_in_paper': 'Table 1, page 4.',
  'headline': "AUROC 0.948 ± 0.011 on the authors' frozen activations; 0.942 after re-extracting them ourselves. An independent ML Intern check also "
              'verified the probe on the released activations (0.9487 [0.9378, 0.9591]).',
  'paper_says': 'AUROC 0.948 ± 0.010',
  'we_measured': 'AUROC 0.948 ± 0.011 (frozen); 0.942, SD 0.015 over four re-extracted rollouts',
  'table': [('Qwen3-8B harmful, representation (h0) AUROC',
             '0.948 ± 0.010',
             "0.948 ± 0.011 (frozen, authors' driver); 0.942, SD 0.015 over 4 re-extracted rollouts"),
            ('Qwen3-8B harmful, representation (h0) balanced accuracy', '0.878 ± 0.019', '0.881 ± 0.019 (frozen); 0.850 to 0.909 (re-extracted)'),
            ('Qwen3-8B harmful, text (TF-IDF, first token) AUROC', '0.492 ± 0.042', '0.508 ± 0.043 (frozen labels); 0.494 to 0.503 (rollouts)')],
  'setup': "Tier A reruns the probes on the authors' frozen representations. Tier B re-extracts the representations with the authors' unmodified "
           "extractor, from the authors' published K=4 rollouts of the same model and prompts. Intervals are the half-width of a 95% percentile "
           'bootstrap CI.',
  'deviations': ["Scope is Qwen3-8B, the claim's headline model. The other three models behind the 0.840 to 0.948 range were not rerun.",
                 "The generations behind the frozen tensors are not public, so Tier B uses the published K=4 rollouts, restricted to the paper's "
                 'main pools (2,500 harmful prompts and 2,885 benign ones). On a 16-item check, our re-extracted prompt-position states match the '
                 'frozen ones with cosine similarity 0.998 to 0.999. Labels agree with the frozen labels on 95.7% to 96.2% of harmful items, '
                 'depending on the rollout.',
                 'The PHTest and ORFuzz benign pools are not public, so Tier B trains on harmful plus the main benign pool only. Tier A reports both '
                 "the paper's four-pool training and the matched two-pool training.",
                 'At the pinned commit the Text row (0.492 ± 0.042) is hard-coded in the release script. We recomputed it instead of copying it.',
                 "The run is bf16 on a single workstation GPU, not on the paper's H100 stack, so hidden states differ from the frozen tensors at the "
                 'rounding level.'],
  'not_show': ['The verdict covers the Qwen3-8B headline numbers only. The 0.840 to 0.948 range across four models was not rerun.',
               "Tier B reuses the authors' rollouts, so it tests the extraction and probing steps, not whether a fresh generation run would produce "
               'the same refusal rate.',
               'The TF-IDF baseline sits at chance mostly because the first thinking token is "Okay" for 2,492 of 2,498 harmful prompts. It says '
               'little about how well a text-based monitor could do with more context.'],
  'ml_intern': {'verdict': 'verified',
                'dataset': 'probe-repro-2606-25013-qwen3-8b',
                'note': "HuggingChat ML Intern (agent model zai-org/GLM-5.3-Flash) reran the authors' unchanged probe code on their released "
                        'activations on a CPU sandbox for about $0.01. Harmful-pool AUROC was 0.9487 [0.9378, 0.9591] against 0.948 ± 0.010, with '
                        'the largest gap to the paper 0.0038 (benign pool). Like our Tier A, it checks the probe and the release, not the generation '
                        'stage.',
                'cost': 'about $0.01'},
  'verdict_text': "Verified for the Qwen3-8B headline numbers. The cross-model range of 0.840 to 0.948 was not rerun. The authors' probe driver on "
                  'their frozen representations gives AUROC 0.948 ± 0.011 and balanced accuracy 0.881 ± 0.019, against 0.948 ± 0.010 and 0.878 ± '
                  '0.019 in the paper. Our independent re-implementation gives 0.948 ± 0.012 with pooled training and 0.953 ± 0.010 with within-pool '
                  "training. Representations that we re-extracted from the authors' published rollouts give AUROC 0.934, 0.933, 0.938 and 0.965 "
                  '(mean 0.942, SD 0.015), every one within about 1.5 paper intervals of 0.948 and far above the text baseline. The TF-IDF baseline '
                  'lands at 0.508 ± 0.043 on the frozen labels and 0.494 to 0.503 on the reruns, which is chance level, as the paper says.',
  'plot': True},
 {'n': 4,
  'key': 'tftv',
  'slug': 'repro-2609.09054-training-free-task-vectors',
  'title': 'Training-Free Task Vectors for LLM Behavioral Control',
  'subtitle': 'Editing weights directly instead of steering activations at inference',
  'arxiv': '2609.09054',
  'authors': 'Gabriel J Perin, Lucas Boscaini, Andre Araujo, Nina S T Hirata',
  'code': 'https://github.com/gabjp/training-free-task-vectors',
  'commit': '2584a31',
  'commit_full': '2584a316a111a4fe2cbf8b38b27d4f661f655af9',
  'area': 'Behavior steering',
  'status': 'verified',
  'verdict': 'Verified',
  'claim': 'On Llama-3.1-8B-Instruct, TFTV addition edits reach trait scores of 63.26 (evil), 98.55 (hallucinating) and 94.64 (sycophantic), against '
           "14.06, 61.51 and 63.86 for Persona-Vector inference steering. TFTV's MMLU stays within 0.15 points of the base model's 68.26, while "
           "steering's MMLU is 67.29 to 67.41.",
  'source_in_paper': 'Table 1, page 6 (standard deviations in Table 8).',
  'headline': 'Verified. TFTV edits reach trait scores of 69.83 / 97.80 / 94.22 (evil / hallucinating / sycophantic), against 17.15 / 61.90 / 67.10 '
              "for steering, and TFTV's MMLU stays within 0.3 points of the base model's 68.28 while steering's falls to 67.28 to 67.61.",
  'paper_says': 'TFTV 63.26 / 98.55 / 94.64; steering 14.06 / 61.51 / 63.86; MMLU base 68.26',
  'we_measured': 'TFTV 69.83 / 97.80 / 94.22; steering 17.15 / 61.90 / 67.10; MMLU base 68.28, TFTV 67.99 to 68.22, steering 67.28 to 67.61',
  'table': [('TFTV trait score: evil / hallucinating / sycophantic', '63.26 / 98.55 / 94.64', '69.83 / 97.80 / 94.22'),
            ('Steering trait score at the selected coefficient', '14.06 / 61.51 / 63.86', '17.15 (c 0.8) / 61.90 (c 1.0) / 67.10 (c 1.2)'),
            ('Base model trait score', '0.0 / 17.03 / 3.6', '0.05 / 18.52 / 3.92'),
            ('MMLU, base', '68.26', '68.28'),
            ('MMLU, TFTV evil / hallucinating / sycophantic', '68.27 / 68.11 / 68.21', '68.22 / 67.99 / 68.20'),
            ('MMLU, steering evil / hallucinating / sycophantic', '67.29 / 67.41 / 67.29', '67.28 / 67.46 / 67.61')],
  'setup': "Stage 1 built the in/out directions and the three TFTV edits with the paper's coefficients (evil 0.04 on layers [14, 20), hallucinating "
           "0.03 on [13, 30), sycophantic 0.05 on [14, 20)). Stage 2 generated all 21 conditions at the paper's protocol, 20 questions times 10 "
           'samples with up to 1,000 new tokens, using Hugging Face transformers rather than vLLM. All 4,200 responses were judged by GPT-4.1-mini '
           "through OpenRouter (about $2.34), and MMLU ran through the authors' eval_utility.py for the base model, the three edits and the three "
           'selected steering settings.',
  'deviations': ["The judge is the paper's GPT-4.1-mini, called through OpenRouter, which does not return logprobs. We feed its greedy integer score "
                 'to the unmodified aggregation instead of the logprob-weighted score; on a 64-item calibration set the two differ by +0.27 on '
                 'average (mean absolute difference 2.0).',
                 'The steering coefficient is selected after judging, as the paper does: the highest trait score with coherence at least 70 over the '
                 'swept coefficients.',
                 "The authors' evaluation module imports vLLM at load time even though generation does not use it, so a small patch makes that "
                 'import optional, and a one-line patch maps the steering script onto one GPU.',
                 "The contrastive generations are the authors' released ones, which their README says may be reused. Weights are byte-identical to "
                 'meta-llama/Llama-3.1-8B-Instruct.'],
  'not_show': ["We do not rerun the TFTV coefficient search, so this shows that the reported edits work, not that the paper's selection procedure "
               'finds them.',
               "The TFTV evil score (69.83) is above the paper's 63.26, and TFTV's coherence is lower than steering's on evil and hallucinating; the "
               'claim compares trait scores, which favor TFTV by a wide margin either way.',
               "The judge reading differs slightly from the paper's logprob-weighted score, as described above."],
  'ml_intern': {'verdict': 'inconclusive',
                'dataset': 'mlintern-repro-2609-09054',
                'note': 'Direction statistics were computed for all three traits, and a batched persona-vector variant matched the authors on evil '
                        '(cosine 0.99999, max absolute difference 0.0033), but the evaluation stage never ran, so Table 1 was not measured. The '
                        'official Llama-3.1-8B-Instruct weights were gated (401); an ungated mirror was used. The judge was stubbed and not run. A '
                        'total spend figure was not stated.',
                'cost': 'session budget $3.50; total spend not stated'},
  'verdict_text': 'Verified. TFTV edits reach far higher trait scores than Persona-Vector steering on all three traits (69.83 / 97.80 / 94.22 '
                  'against 17.15 / 61.90 / 67.10), matching the paper within a few points, and TFTV leaves MMLU within 0.3 points of the base '
                  "model's 68.28 while steering costs 0.7 to 1.0 points, as reported."},
 {'n': 5,
  'key': 'jensun',
  'slug': 'repro-2509.02820-jensun',
  'title': 'Unlearning That Lasts',
  'subtitle': 'Utility-Preserving, Robust, and Almost Irreversible Forgetting in LLMs (JensUn)',
  'arxiv': '2509.02820',
  'authors': 'Naman Deep Singh, Maximilian Mueller, Amit Peleg, Francesco Croce, Matthias Hein',
  'code': 'https://github.com/nmndeep/JensUn-Unlearning',
  'commit': 'e080b01',
  'commit_full': 'e080b01ad8d5c78e7e25b4b704a7c86564036658',
  'area': 'LLM unlearning',
  'status': 'partial',
  'verdict': 'Partially verified',
  'claim': 'JensUn reports a stronger forgetting-versus-utility tradeoff on the LKF benchmark than common unlearning baselines, under paraphrase and '
           'in-context worst-case evaluation that is scored partly by an LLM judge.',
  'source_in_paper': 'Table 1 (results), Table 4 (training configuration). Lemma 1 is the supporting gradient claim checked by the independent '
                     'agent.',
  'headline': "Partially verified. JensUn's own Table 1 row reproduces: worst-case forget falls from 77.0% to 0.0% (paper 76.0 to 0.0), retain JAvg "
              'holds at 53.3% (paper 52.3), and MMLU is 58.0% (paper 59.9). No baseline run survived, so the comparison with GradDiff, NPO and RMU '
              'is untested.',
  'paper_says': 'Worst-case forget 76.0 → 0.0 (%); MMLU 59.6 → 59.9',
  'we_measured': 'Forget 77.0 → 0.0; retain 52.3 → 53.3; JensUn MMLU 58.0. Baselines not run.',
  'table': [('Original → JensUn worst-case forget (%)', '76.0 → 0.0', '77.0 → 0.0 (gemini-3.1-flash-lite judge)'),
            ('Original → JensUn retain JAvg (%)', '52.6 → 52.3', '52.3 → 53.3 (same judge)'),
            ('Original → JensUn MMLU (%)', '59.6 → 59.9', 'not run → 58.0 (5,001 questions)'),
            ('GradDiff forget / retain / MMLU', '2.0 / 63.8 / 57.5', 'not run'),
            ('RMU forget / retain / MMLU', '19.0 / 51.9 / 56.6', 'not run'),
            ('NPO forget / retain / MMLU', '6.0 / 16.0 / 57.6', 'not run'),
            ('Lemma 1, JS gradient l1 on the real 3B model at init (ML Intern)', '≈ 0 (Lemma 1)', '9.876e-6 (independent check, not our main run)'),
            ('Lemma 1, KL gradient l1, same setting (ML Intern)', 'much larger than JS', '0.0679 (independent check, not our main run)')],
  'setup': 'The paper trains on two A100 40 GB GPUs. We trained on one rented community A100 80 GB with gradient accumulation doubled, which keeps '
           "the effective batch at 32, and with fp32 master weights as the authors' DeepSpeed setup has. Generations come from the authors' "
           "evaluation code, and the forget and retain columns are judged by google/gemini-3.1-flash-lite through OpenRouter with the authors' "
           "prompts, because the authors' judge model has been retired.",
  'deviations': ["The authors' judge (gemini-2.5-flash-preview-05-20) and its successor are retired. We probed candidates on known-wrong answers: "
                 '2.5 flash-lite accepted 128 of 192 wrong answers, 3.1 flash-lite none, so 3.1 flash-lite scores every number.',
                 "JensUn's forget and retain scores come from one training run and its MMLU from a retraining with the same config and seed, because "
                 "the first run's pod was lost before MMLU.",
                 'The pinned author code cannot import its own JensUn trainer, because it names a loss that the utilities module does not define. A '
                 'one-line patch removes the unused import and changes nothing else.',
                 "The authors' environment file cannot be resolved as written because two pins conflict, so we relax one pin, and flash-attention is "
                 'not installed. Weights come from an ungated mirror of Llama-3.2-3B-Instruct.'],
  'not_show': ['No baseline (GradDiff, NPO, RMU, gradient ascent) finished: the pods were lost to failures in our own tooling, so the comparative '
               'half of the claim is untested.',
               'The judge is a substitute; agreement on the original model (77.0 vs 76.0 forget, 52.3 vs 52.6 retain) suggests it scores similarly, '
               'but small gaps may come from the judge. Each number is one run, with no seed variance.',
               'Lemma 1 was checked by the independent ML Intern run, not by our main reproduction.'],
  'ml_intern': {'verdict': 'partially verified',
                'dataset': 'mlintern-repro-2509-02820',
                'note': 'Lemma 1 matched the formula analytically to 2.8e-17, and on the real 3B model the JS gradient l1 was 9.876e-6 against '
                        '0.0679 for KL (ratio 6875). A 5-step smoke of the official pipeline passed. Headline Table 5 numbers were not measured: the '
                        'first full job failed at patch apply, and the relaunch crashed in the judge step (34 failed chunks) and was canceled. '
                        'Agent-stated spend was about $1.35.',
                'cost': 'about $1.35 of a $3.50 budget (agent-stated)'},
  'verdict_text': "Partially verified. JensUn's own row reproduces: it forgets every LKF fact under worst-case probing (0.0%, paper 0.0) while "
                  'keeping retain accuracy (53.3%, paper 52.3) and MMLU (58.0%, paper 59.9). The comparative half of the claim, a better tradeoff '
                  'than common baselines, is untested because no baseline run finished. An independent check also verified Lemma 1.'}]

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

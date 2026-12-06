---
license: cc-by-sa-4.0
language: [en]
pretty_name: Geometry of Mathematics in LLMs — concepts, families, activations
tags: [interpretability, representation-geometry, mathematics, llm, activations]
---

# Geometry of Mathematics in LLMs: dataset card

These are the data behind [github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms) (paper: [`paper/paper.pdf`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/paper/paper.pdf); interactive explorer: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/>). The project asks whether LLM residual streams encode three kinds of geometry:
- a *map of mathematical fields*;
- *shapes* for ordered mathematical families;
- *axiom profiles* for algebraic structures.

## Scientific audits (26 November & 6 December 2026)

The primary field map tracks arXiv cross-listing on the fixed confirmatory sample. The ring-chain Holm decision changes when the field-map slot is reserved. The original full-space circle tests failed for angles, weekdays and months. One-bit offsets are measured on a sampled partially ordered set. The current Mathlib comparison uses the retained senses and independently checked module import depths (retaining the module-level `Schwarz lemma` entry gives ρ = 0.468 on 33 matches). Historical candidate depths are preserved in the CSV. The [26 November review](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-11-26_scientific_audit.md) and [6 December fact-check & statistical sensitivity audit](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-12-06_independent_audit.md) give the hypothesis decisions, field coverage, implementation sensitivities and evidence limits. See the [recalculations](https://huggingface.co/datasets/BurnyCoder/geometry-of-mathematics-in-llms/blob/main/results/scientific_audit/verification.json) and [annotated matches](https://huggingface.co/datasets/BurnyCoder/geometry-of-mathematics-in-llms/blob/main/mathlib_review.tsv).

<!-- VERIFIED:START -->
Qwen3.5-2B gave field ρ = 0.38735 versus -0.11846 in the twin (paired Δ CI [0.27652, 0.57572]). The ring-chain Holm values are 0.0420 and 0.0525. The rating–depth association changes from ρ = 0.373 on 39 candidate matches to 0.507 on 32 retained matches spanning 12 fields. The reviewed 95% concept-bootstrap interval is [0.195, 0.740]. Every checked depth shifted by +6. Their ranks are unchanged, so the change in Spearman ρ comes from the semantic exclusions.

The archived automatic-match results and the reviewed results each give the per-judge correlations, the frequency-adjusted estimate, matching sources and coverage by field. [Original validation](https://huggingface.co/datasets/BurnyCoder/geometry-of-mathematics-in-llms/blob/main/results/mvp/mathlib.json) · [Reviewed validation and match decisions](https://huggingface.co/datasets/BurnyCoder/geometry-of-mathematics-in-llms/blob/main/results/scientific_audit/verification.json).
<!-- VERIFIED:END -->

## Contents

| File | What it holds | Source / licence |
|---|---|---|
| `concepts.csv` | One row per concept, with these columns: <ul><li>`concept` (the cleaned term), `field`, `kind` (math/control), `pa` (pure/applied)</li><li>flags: `leak_own`, `eponym`, `polysemous`, and `primary` (none of these three); also `leak_any` (the name contains any math field's root word; reported, does not exclude) and `multi_field` (always false here: terms listed under more than one field are dropped before this table is written)</li><li>`head` noun and `zipf` frequency ([wordfreq](https://doi.org/10.5281/zenodo.7199437))</li><li>`split` (pilot/confirmatory)</li><li>`page` and `revid` of the source Wikipedia page</li></ul> | Wikipedia glossaries at pinned revisions, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| `wiki_revisions.json` | Page title → revision id | Wikipedia |
| `fields.yaml` | The 17 math and 4 control fields: source pages, arXiv categories, pure/applied label, super-tree branch, leak root words | Hand-written config |
| `field_distance.json` | Field × field [Otsuka–Ochiai](https://doi.org/10.2331/suisan.22.526) distance from arXiv cross-listing, with the dataset commit and per-field paper counts | [`librarian-bots/arxiv-metadata-snapshot`](https://huggingface.co/datasets/librarian-bots/arxiv-metadata-snapshot), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| `families.yaml` | Chains, angles, n-gons, and axiom profiles with ground-truth bits; most entries cite their source | Wikipedia, nLab, [Crans 2004](https://arxiv.org/abs/math/0409602), [Munkres 2000](https://openlibrary.org/isbn/0131816292) |
| `infinigram_counts.json` | Per-concept n-gram counts from the [infini-gram API](https://infini-gram.readthedocs.io/en/latest/api.html) ([Liu et al. 2024](https://arxiv.org/abs/2401.17377); index `v4_dolma-v1_7_llama`, i.e. [Dolma v1.7](https://arxiv.org/abs/2402.00159)), a pretraining-scale frequency covariate | infini-gram API |
| `judge_ratings.csv` | 1–7 abstraction ratings from three judge LLMs, each the expectation over digit probabilities | Model outputs |
| `mathlib_depth.csv` | Historical candidate table before sense review. Per math concept: candidate Mathlib declaration and module (if any), match source (curated YAML or CamelCase), module import depth, mean judge rating | [Mathlib4](https://github.com/leanprover-community/mathlib4) at the commit in `configs/mvp.yaml`, [Apache-2.0](https://github.com/leanprover-community/mathlib4/blob/master/LICENSE) |
| `mathlib_review.tsv` | Manual sense-by-sense review of all 39 Mathlib candidate matches against their pinned glossary definitions and Lean declarations (32 retained, 7 excluded) | Hand-reviewed table ([26 Nov audit](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-11-26_scientific_audit.md)) |
| `audit_inputs/` | Archived Wikipedia HTML snapshots and Lean module headers used by `mathgeom.verification.run` to reproduce the Mathlib sense review offline | Wikipedia ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)) & Mathlib4 ([Apache-2.0](https://github.com/leanprover-community/mathlib4/blob/master/LICENSE)) |
| `acts/family_index.json` | Which rows of the `family` activations belong to which family item. The last 24 rows (family `nonce_modifier`: six heads, each also with "commutative", "wooden" and the nonce word "zorbic") were appended by the independent audit; all earlier rows are unchanged | Computed |
| `acts/<model>/<condition>.npz` | float16 arrays of shape `[items × (layers+1) × d_model]`. Keys: <ul><li>`last`: concept's last token, averaged over 8 templates</li><li>`last_a` / `last_b`: averages over the two template halves</li><li>`pool`: mean over the concept's tokens</li><li>`n_tokens`</li></ul> | Computed |
| `logs/*_prompts.jsonl` | Extraction records include prompt text, concept tokens and a greedy next token. Judge records include digit probabilities, expected and argmax ratings, and total probability on the rating digits. Intervention records give both continuations, their log-probabilities and whether the intended answer scored higher (`correct`). [Inspect the original logs](https://huggingface.co/datasets/BurnyCoder/geometry-of-mathematics-in-llms/tree/697c42459a738db888157e9d1fd1aee49a4d030c/logs) | Computed |
| `results/<config>/*.json` | Archived statistics and model-free recalculations (the files the README, paper and site read their numbers from) | Computed |
| `paper/paper.pdf` | Compiled research paper built from `paper/template.md` and `results/*/*.json` | Generated |

`<model>` is a model key from the run config. `<model>__random` is its random-init twin: the same architecture and tokenizer, with weights redrawn using seed 0. `qwen3.5-2b__random_s1` … `qwen3.5-2b__random_s4` are four more random-init twins of the confirmatory model, with seeds 1–4 (`field_neutral` and `family` only), added in the earlier lexical-control study to measure how much twin statistics depend on the random draw (`configs/twin_seeds.yaml`; `results/twin_seeds/twins.json`).

**Models** (base checkpoints): [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base) (confirmatory), [Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base), [Qwen2.5-1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B), [Qwen2.5-Math-1.5B](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B) and [Gemma-4-E2B](https://huggingface.co/google/gemma-4-E2B), all Apache-2.0. Judges: [granite-4.0-micro](https://huggingface.co/ibm-granite/granite-4.0-micro) and [SmolLM3-3B](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) (Apache-2.0), [Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) (MIT).

## How the data were built

The full pipeline is `run.py`:
1. Fetch glossaries at pinned revisions.
2. Clean the terms and flag leakage.
3. Sample at most 30 primary concepts per field.
4. Draw a random pilot split (each concept with probability 0.2, 19.6% of the table); the rest is confirmatory.
5. Compute arXiv field distances.
6. Run 8 templates per item through each model and its random-init twin.

## Intended use and limitations

The data are for interpretability research on representation geometry. Known limitations:
- Glossary terms are a convenience sample of each field. Some junk terms survive the cleaning rules.
- Abstraction ratings come from LLM judges, not from humans.
- The `eponym` flag missed at least 21 primary concepts named after people or places or formed from such names (e.g. hardy space, tate curve, clifford algebra, boolean), because cleaning lowercases a term's first word when it is also a common word and the capital-letter check does not look past a hyphen ("quasi-Frobenius"); three entries are not concept names ("other glossaries", "quasi", "coCoA"); and `leak_own` misses field roots inside compounds ("subgroup"). The hand-checked list is [`configs/flag_audit.yaml`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/configs/flag_audit.yaml) (second independent audit, 2026-11-22). They are flagged `eponym = False` in `concepts.csv` and stay in the primary set, which was frozen at the preregistration tag.
- The template-averaged residuals at the concept's last token are one specific read-out; others may behave differently.
- A random-init twin is not a control for word form: it can scramble even exact word composition (strongly in the Qwen3.5 twins, hardly in Gemma's). The [independent audit](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/audit_lexical.md) therefore compares the field-map, family-order and axiom-offset statistics with word-form baselines (character 3-grams, word bags, and the sum of the input embeddings over a name's tokens, which is `pool[:, 0] · n_tokens` in these arrays).

---
title: "Do LLMs Organize Mathematics Geometrically? Field Maps, Ordered Chains and Axiom Profiles in Residual Streams"
author: "Libor \"Burny\" Burian, Hypercurious Lab (burian.lib@gmail.com)"
date: "Study October 2026 · Revised 6 December 2026"
abstract: |
  Engels et al. (2024) found circular calendar representations in selected models and subspaces. We ask whether *abstract mathematics* is organized geometrically too. We evaluate a preregistered field map, shape predictions and axiom offsets on one confirmatory checkpoint and four robustness checkpoints (the Qwen models have at most 1.9B text parameters; Gemma-4-E2B has 2.3B effective, 5.1B with embeddings) and compare every model with a random-init twin (same architecture and tokenizer, no learning). An independent post-hoc audit then evaluated field maps, ordered families and axiom offsets on baselines built from the concept names alone, without context (their spelling, and the model's own context-free token embeddings), because the twin turned out not to control word form: the Qwen3.5 twins scramble even exact word composition.

  **(A) Field map, the primary hypothesis.** Centroids of 17 mathematical fields are computed from concepts drawn from Wikipedia glossaries, using the frozen filters for field-name leakage, eponyms and polysemy. In Qwen3.5-2B-Base, their geometry correlates with field relatedness measured by arXiv cross-listing over {{num:mvp.science.arxiv.papers:,}} scanned papers: Spearman ρ = {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.trained:.2f}}, against ρ = {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.random_init:.2f}} for the random-init twin (paired bootstrap 95% CI of the difference [{{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa_boot.delta_vs_random_init.ci.0:.2f}}, {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa_boot.delta_vs_random_init.ci.1:.2f}}]). With the same glossary and target, the association also appears in Qwen3.5-0.8B (ρ = {{num:robustness.map_fields.qwen3.5-0.8b.math_primary.rsa.trained:.2f}}), Qwen2.5-1.5B (ρ = {{num:robustness.map_fields.qwen2.5-1.5b.math_primary.rsa.trained:.2f}}), Qwen2.5-Math-1.5B (ρ = {{num:robustness.map_fields.qwen2.5-math-1.5b.math_primary.rsa.trained:.2f}}) and Gemma-4-E2B (ρ = {{num:gemma.map_fields.gemma-4-e2b.math_primary.rsa.trained:.2f}}). In the tested name-only representations, their character 3-grams give ρ = {{num:mvp.lexical.qwen3.5-2b.field_map.rsa.char3:.2f}}, the model's own context-free input embeddings of the names a weaker but significant ρ = {{num:mvp.lexical.qwen3.5-2b.field_map.rsa.layer0_bag:.2f}}, and the trained map exceeds all three name-only baselines in {{fact:field_beyond_lexical}}. A second independent audit found that the frozen flag rules let through eponyms, non-concepts and field roots inside compounds ("subgroup"); without them, H-A1 still holds in {{fact:strict_ha1.strict}}. It is not a clean hierarchy (our preregistered cophenetic test does not beat the twin), the difference from Qwen3-Embedding-0.6B is unresolved, and the Qwen2.5 checkpoint comparison does not establish an increase (Δρ CI [{{num:robustness.compare.qwen2.5-math-1.5b_vs_qwen2.5-1.5b.boot.delta_vs_qwen2.5-1.5b.ci.0:.2f}}, {{num:robustness.compare.qwen2.5-math-1.5b_vs_qwen2.5-1.5b.boot.delta_vs_qwen2.5-1.5b.ci.1:.2f}}]).

  **(B) Shapes.** The space chain (T0 space through Hilbert space) is ordered under the full preregistered test (Robinson score and leave-one-out order, Holm-corrected, above the twin) in {{fact:chain_ordered.space_chain}}; spelling baselines do not order it, and it stays ordered within its metrizable … Hilbert block in {{fact:space_block.1}}. The ring chain (rng ⊃ ring ⊃ … ⊃ algebraically closed field) passes the published calculation in {{fact:chain_ordered.ring_chain}}, but its order is confounded with its head nouns (rng | ring | … domain | field): clusters of head nouns with no order at all pass the test in up to {{num:mvp.lexical.block_only_simulation.2.reject_rate:.0%}} of simulations, and the six "… domain" items are ordered among themselves in {{fact:ring_within}}. The confirmatory ring-chain Holm value is {{num:mvp.science.multiplicity.ring_chain.published:.4f}} in the published calculation and {{num:mvp.science.multiplicity.ring_chain.reserved:.4f}} when H-A1 keeps its slot without bootstrap rejection credit. The preregistered full-space angle rule failed in every trained checkpoint. Angle distances fit a line better than a circle. Weekdays and months also failed their full-space positive control in every trained checkpoint. A circular angle component in another subspace remains unresolved.

  **(B2) Axiom profiles.** For each axiom of the group-like structures (magma … abelian group), difference vectors between structures that differ only in that axiom are more parallel than random pairs: in Qwen3.5-2B, offset consistency is {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.commutative.consistency:.2f}} for commutativity and {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.associative.consistency:.2f}} for associativity, against {{num:mvp.lattice.qwen3.5-2b__random.group_like.offsets.commutative.consistency:.2f}} and {{num:mvp.lattice.qwen3.5-2b__random.group_like.offsets.associative.consistency:.2f}} in the twin (Holm-significant for associativity in {{fact:axiom_holm.associative}} and for commutativity in {{fact:axiom_holm.commutative}}). The same offset statistic can be large on names alone. Character 3-grams of the names, with no model, pass the same test for all four axioms. "X → wooden X" and the nonsense "X → zorbic X" are about as consistent as "X → commutative X"; "commutative" is the most consistent of the three in {{fact:nonce_above}}. Two signs of more than word form remain. Associativity exceeds every word-form baseline and its lexically disjoint pairs pass the null in {{fact:axiom_beyond_lexical.associative}}. The "commutative" direction predicts *abelian group − group*, a pair that shares no word with it, in {{fact:abelian_transfer}}, but a nonce modifier on the same head (*zorbic group − group*) already gets most of the way, so this is weak evidence. Group-object parallelograms (Lie group − topological group ≈ smooth manifold − topological space) also occur for spelling-only vectors.

  Both calendar families failed the preregistered full-space control; in post-hoc tests, days close into a loop in the top-2 principal-component plane in {{fact:closes_top2.days}} and months in a lower plane in {{fact:closes_lower_plane.months}}. Methodologically, the simulated partial distance-matrix regression showed type-I error inflation under the specified proxy-confounder scenarios, and a random-init twin is not a control for word form: studies of concept geometry need name-only baselines.
---

# 1 Introduction

Interpretability research has found that LLMs encode some concepts as low-dimensional geometric objects rather than isolated directions:
- circles for days and months, which the models causally use for modular arithmetic ([Engels et al., 2024](https://arxiv.org/abs/2405.14860));
- a helix for numbers ([Kantamneni & Tegmark, 2025](https://arxiv.org/abs/2502.00873));
- a spiral for the periodic table ([Lei & Cooper, 2025](https://arxiv.org/abs/2502.10871));
- linear "crystals" of analogies among sparse-autoencoder features ([Li et al., 2024](https://arxiv.org/abs/2410.19750)).

[Karkada et al. (2026)](https://arxiv.org/abs/2602.15029) explain such shapes with symmetries of co-occurrence statistics: cyclic latents give circles, and ordered latents give 1-D curved manifolds.

Mathematics is an unusually good test bed for these ideas, because its concepts carry *exact* external structure. The selected algebraic structures have binary axiom profiles, and several families come with a mathematically motivated order. The field comparison has a different kind of target, observed cross-listing between arXiv categories. In our literature search we found no earlier study jointly testing field-centroid distances against cross-listing, prespecified concept orders, and same-axiom offsets in LLM residual streams. Related results include the "math/code lobe" of [Li et al. (2024)](https://arxiv.org/abs/2410.19750), which does not resolve fields or structures, and [Berlioz (2021)](https://arxiv.org/abs/2109.02801), who embedded arXiv mathematical terms with static (standard and hyperbolic) word embeddings and asked whether their dependency structure shows in the vectors.

**Contributions.**

1. At the specified layer, centroid distances track arXiv cross-listing in Qwen3.5-2B and four robustness checkpoints on the same concepts. The tested word-form baselines give weaker maps.
2. Evidence that the space chain of separation axioms through normed, Banach and Hilbert spaces is an ordered path, also within its metric block (metrizable … Hilbert) in {{fact:space_block.1}}; within its separation-axiom block the order holds in {{fact:space_block.0}}. The ring chain's order is not established beyond the head nouns of its names.
3. Character trigrams alone yield consistent axiom offsets. Associativity and the held-out abelian-group comparison supply narrower evidence beyond individual lexical controls. A nonsense modifier on the same head noun gives nearly as large a cosine as the abelian-group comparison (§4.4).
4. A preregistered test (`docs/prereg.md`, git tag `prereg-v1`) with random-init twins, leakage flags, permutation nulls and paired bootstrap contrasts, followed by an independent post-hoc audit (`reports/prereg_addendum_lexical.md`) with word-form baselines, nonce modifiers, exact within-block tests and extra twin seeds.
5. The angle prediction and both calendar controls fail in full space. The math-checkpoint contrast includes zero. Consistent group-object offsets also occur in name-only baselines. In simulations with the specified proxy confounders, partial distance-matrix regression exceeded its nominal false-positive rate (§3.5).

# 2 Related work

**Feature geometry.**
- *Low-dimensional and circular features:* [Engels et al. (2024)](https://arxiv.org/abs/2405.14860), [Kantamneni & Tegmark (2025)](https://arxiv.org/abs/2502.00873); linear representations of space and time: [Gurnee & Tegmark (2023)](https://arxiv.org/abs/2310.02207).
- *Manifolds:* [Modell et al. (2025)](https://arxiv.org/abs/2505.18235), and supervised MDS for discovering them ([Tiblias et al., 2025](https://arxiv.org/abs/2510.01025)).
- *A statistical account:* [Karkada et al. (2026)](https://arxiv.org/abs/2602.15029).

**Hierarchy and categories.** [Park et al. (2024)](https://arxiv.org/abs/2406.01506) proposed orthogonality between hierarchical concepts. Golechha et al., *Intricacies of Feature Geometry in Large Language Models* ([ICLR 2025 blog track](https://iclr.cc/virtual/2025/poster/31349); [long version](https://www.greaterwrong.com/posts/eczwWrmX5XNEo7JsS/intricacies-of-feature-geometry-in-large-language-models)), showed that the same geometry appears for random concepts and random unembeddings after whitening. We therefore avoid whitening and compare every statistic with an untrained twin.

**Science and mathematics concepts.** [Lei & Cooper (2025)](https://arxiv.org/abs/2502.10871) found a periodic-table spiral. Before LLMs, [Berlioz (2021)](https://arxiv.org/abs/2109.02801) embedded mathematical terms from arXiv with standard and hyperbolic word embeddings and showed how their dependency and entailment structure is reflected in the vectors. Mathematical "world models" in LLMs have been reported as local and not robust ([Kvinge et al., 2025](https://openreview.net/forum?id=aMaSHy8IgK), *Probing the Limits of Mathematical World Models in LLMs*, ICML 2025 workshop poster).

**Offsets and word form.** Analogies with vector offsets of word embeddings ([Mikolov, Yih & Zweig, 2013](https://aclanthology.org/N13-1090/)) are scored with a cosine criterion that mixes offset consistency with plain neighbourhood similarity, and baselines that ignore the offset come close to the offset method in some categories, such as plurals ([Linzen, 2016](https://aclanthology.org/W16-2503/)). With simple additive composition (p = u + v), "modifier + noun" is a fixed offset by construction ([Mitchell & Lapata, 2010](https://doi.org/10.1111/j.1551-6709.2010.01106.x)). Our audit therefore compares axiom offsets with nonce modifiers and with spelling-only baselines.

**Statistics.** Partial Mantel tests ([Smouse, Long & Sokal, 1986](https://doi.org/10.2307/2413122), extending the Mantel test of [Mantel, 1967](https://pubmed.ncbi.nlm.nih.gov/6018555/)) are known to be invalid, with inflated false positives, when the data are autocorrelated ([Guillot & Rousset, 2013](https://doi.org/10.1111/2041-210X.12018)). We test Freedman–Lane permutation ([Freedman & Lane, 1983](https://doi.org/10.1080/07350015.1983.10509354); compared with alternatives by [Anderson & Legendre, 1999](https://doi.org/10.1080/00949659908811936)) in our setting (Section 3.5).

# 3 Methods

![**Study architecture and data flow.** Pinned Wikipedia glossaries, `configs/families.yaml` and arXiv cross-listing distances feed 8 prompt templates per item; five base models and their random-init twins are read at the concept's last token at relative depth 0.5, evaluated by four preregistered test families plus controls and name-only baselines, and compiled directly from `results/*/*.json`.]({{fig:architecture}}){width=100%}

## 3.1 Concepts and fields

**Field map (H-A).**
- **Source.** Concepts come from 20 Wikipedia "Glossary of …" pages covering 16 mathematical fields, plus "List of numerical analysis topics" for the 17th, at pinned revisions ([`configs/fields.yaml`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/configs/fields.yaml), [`data/wiki_revisions.json`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/data/wiki_revisions.json)). A 21st configured glossary page (22nd math page overall), "Glossary of differential geometry and topology", uses list markup that the parser does not read and contributes no terms. Four non-math control fields (biology, chemistry, geology, astronomy) go through the same pipeline, except that they have no field root words, so the `leak_own` flag cannot fire for them.
- **Cleaning.** Terms keep 1–4 alphabetic words. Fragments, prefixes and adverbs are dropped.
- **Flags.** These exclude a concept from the *primary* set:
  - `leak_own`: the name contains its field's root word, e.g. "topological space". The frozen code matches a root only at the start of a word, so roots inside compounds ("subgroup", "submodule", "subgraph") are not flagged: {{num:mvp.recheck.n_compound}} primary concepts, including {{fact:compound_share.group_theory}} group-theory concepts (second independent audit, §4.1);
  - `eponym`: a proper name, detected as a capitalized word in the name; a capitalized first word counts only if it is not a common English word (`wordfreq` Zipf ≥ 3 counts as common; [Speer, 2022](https://doi.org/10.5281/zenodo.7199437)) and the page never uses it in lowercase mid-sentence. Most surnames are common words by `wordfreq`, so this let through at least {{fact:flag_list_n.people_and_places}} names of people or places (e.g. "hardy space", "tate curve") and {{fact:flag_list_n.adjectives}} adjectives formed from names ("boolean", "cartesian closed"), plus {{fact:flag_list_n.non_concepts}} entries that are not concept names ("other glossaries", a navigation heading); the hand-checked list is [`configs/flag_audit.yaml`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/configs/flag_audit.yaml);
  - `polysemous`: a single everyday word with `wordfreq` Zipf ≥ 4.
- **Sampling.** At most 30 primary concepts per field.
- **Split.** A random pilot split (each concept drawn with probability 0.2) was used only for debugging. Field-map statistics use the confirmatory glossary split. Curated shape and axiom families are separate fixed lists without a pilot split. The primary field-map sample contains {{num:mvp.map_fields.qwen3.5-2b.math_primary.n}} primary math concepts across {{num:mvp.map_fields.qwen3.5-2b.math_primary.n_fields}} fields. The judge ratings and their Mathlib validation (§4.5) cover all {{num:mvp.mathlib.n_math_concepts}} math concepts.

## 3.2 Ground-truth field distance

The Mathematics Subject Classification ([MSC2020](https://msc2020.org/)) is flat above its two-digit codes, so we measure field relatedness from practice instead. For fields A and B, with S_A the set of arXiv papers listing any of A's categories, the distance is 1 − |S_A∩S_B|/√(|S_A||S_B|), i.e. one minus the Otsuka–Ochiai similarity ([Ochiai, 1957](https://doi.org/10.2331/suisan.22.526), who credits the coefficient to Otsuka). This is computed over the CC0 arXiv metadata snapshot ([`librarian-bots/arxiv-metadata-snapshot`](https://huggingface.co/datasets/librarian-bots/arxiv-metadata-snapshot), pinned commit `{{num:mvp.science.arxiv.revision}}`; {{num:mvp.science.arxiv.papers:,}} scanned arXiv papers yielding 652,461 category-to-field assignments across the 17 fields; [`data/field_distance.json`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/data/field_distance.json)).

## 3.3 Concept families

Every family lists its ground truth and source in `configs/families.yaml`.

**Ordered families:**
- days and months, as positive controls;
- a ring chain (11 items);
- a space chain of separation axioms through normed, Banach and Hilbert spaces (11 items);
- number systems (7 items, exploratory);
- n-gons (3–12) and n-dimensional spaces (0–10), each with a number-word reference;
- angles 0°–330°, with a digit reference.

**Group-like axiom profile diagram.** Thirteen structures with bits (associative, identity, divisible, commutative): seven of the eight total structures of Wikipedia's group-like structures table ([Magma (algebra)](https://en.wikipedia.org/wiki/Magma_(algebra)); [table revision 1372036401](https://en.wikipedia.org/w/index.php?title=Template:Group-like_structures&oldid=1372036401), current at the preregistration): magma, quasigroup, unital magma, loop, semigroup, monoid and group. The eighth, the associative quasigroup, is a group when non-empty, so it is analysed separately as a probe (§4.4). The table has no commutativity column; we add commutative versions of six of the seven. The self-distributive family (shelf, rack, spindle, quandle, kei; [Crans, 2004](https://arxiv.org/abs/math/0409602), §3.1.1) is exploratory. The sampled binary profiles form a partially ordered set. Commutative magma and unital magma have two incomparable minimal upper bounds in this sample, commutative loop and commutative monoid. The pair lacks a join. One-bit directed offsets remain defined. [Gotti, Intro to Lattices](https://math.mit.edu/~fgotti/docs/Courses/C.%20Combinatorial%20Analysis/37.%20Intro%20to%20Lattices/Intro%20to%20Lattices.pdf).

## 3.4 Models and representations

| Model | Role |
|---|---|
| [`Qwen/Qwen3.5-2B-Base`](https://huggingface.co/Qwen/Qwen3.5-2B-Base) (Qwen3.5 series announced Feb 2026; [Qwen3.5 blog](https://qwen.ai/blog?id=qwen3.5)) | **Confirmatory**; official Qwen-Scope SAEs ([Deng et al., 2026](https://arxiv.org/abs/2605.11887)) |
| [`Qwen/Qwen3.5-0.8B-Base`](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base) | Scale |
| [`Qwen/Qwen2.5-1.5B`](https://huggingface.co/Qwen/Qwen2.5-1.5B) ([Qwen2.5 report](https://arxiv.org/abs/2412.15115)) vs [`Qwen/Qwen2.5-Math-1.5B`](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B) | Released general and mathematical checkpoints. The report describes initialization from Qwen2.5 and a corpus exceeding 1T tokens ([Qwen2.5-Math report, §1–2 and Fig. 2](https://arxiv.org/abs/2409.12122)) |
| [`google/gemma-4-E2B`](https://huggingface.co/google/gemma-4-E2B) ([Gemma 4 report](https://arxiv.org/abs/2607.02770)) | Second model family; 2.3B effective parameters, 5.1B with embeddings |

Each model has a random-init twin with weights redrawn using seed 0.

- **Read point.** Each item is embedded in 8 templates ending with the concept, e.g. "In mathematics, the notion of *X*". Field-map templates name the domain ("mathematics" or "science") but never a sub-field. Family templates use one fixed domain per family, which can be a sub-field ("In abstract algebra, consider *X*"), so the domain is constant across the items being compared. The representation is the residual stream at the concept's last token, averaged over templates.
- **Preprocessing.** Mean-centering, with no whitening. A few "rogue" dimensions with large mean and variance dominate cosine similarity in transformer representations ([Timkey & van Schijndel, 2021](https://arxiv.org/abs/2109.04404)); centering removes their shared mean, though not their variance (the authors recommend standardization, which we did not use).
- **Distances.** Cosine distance for the field map. Euclidean distance for families: cosine distance on a small, centered, collinear family is degenerate, which our synthetic tests showed.
- **Layer.** The primary layer is fixed in advance at relative depth 0.5.

## 3.5 Statistics: why paired twin contrasts

Before analysing any LLM data, we simulated regression on distance matrices with Freedman–Lane permutation:

{{table:calibration:mvp}}

In the exact-nuisance simulation the rejection rate is near the nominal level. It rejects far too often when the nuisance only approximates the confounder, a plausible scenario for lexical form and frequency. We therefore made **paired contrasts against the random-init twin** the primary tests. We intended the twin to measure form-only similarity on the same concepts; the audit (§3.6) shows that it does not, because a random network can scramble even exact word composition. Uncertainty comes from a stratified concept bootstrap with identical resamples for both models: 2,000 resamples for H-A1 and H-A3, and 1,000 for the hierarchy, baseline and tree-distance contrasts.

- **Field map.** We use field-level representational similarity analysis (RSA; [Kriegeskorte, Mur & Bandettini, 2008](https://doi.org/10.3389/neuro.06.004.2008)), i.e. the Spearman ρ between the centroid RDM and the arXiv distance, with a Mantel permutation over field labels ([Mantel, 1967](https://pubmed.ncbi.nlm.nih.gov/6018555/); 10,000 permutations) and a max-over-layers null for layer curves.
- **Families.** Every statistic is unsupervised or leave-one-out, and every one except the closure ratio, which the preregistered rules use as a fixed threshold (< 2), is tested against an order-permutation null using the plus-one estimator ([Phipson & Smyth, 2010](https://doi.org/10.2202/1544-6115.1585)). The Robinson score is the fraction of item triples whose distances agree with a 1-D order, after [Robinson (1951)](https://doi.org/10.2307/276978); chains combine Robinson and leave-one-out order as an intersection-union test ([Berger, 1982](https://doi.org/10.1080/00401706.1982.10487790)). With n ≤ 13 items in more than 1,000 dimensions, a supervised fit can impose any order. As a negative control, 100 random 11-item lists of math concepts must be rejected at about 5%; this checks the code, since a permutation test is exact under exchangeability by construction, and it cannot detect confounds such as spelling. The leave-one-out order null has 10,000 permutations at the preregistered layer (300 before the audit).
- **Multiplicity.** The protocol reserves eight MVP slots. Both calculations reserve the deterministic angle slot at one. The published calculation uses the nonpositive tail fraction of the ordinary paired bootstrap with a plus-one adjustment for H-A1. That distribution is centered on the sample estimate. We also show Holm with H-A1 reserved at one, keeping its prespecified CI and field-label permutation decision separate. [Holm (1979)](https://www.jstor.org/stable/4615733) and [Hall & Wilson (1991)](https://doi.org/10.2307/2532163).
- **Figures, including 3-D views.** Field maps use metric multidimensional scaling (MDS; [Kruskal, 1964](https://doi.org/10.1007/BF02289565)). Their cross-listing statistic uses the full field-distance matrices. To measure layout distortion, we multiply every displayed pairwise distance by the same factor chosen to minimize squared error against the target distances, then report the residual norm divided by the target norm. Zero means the layout preserves all distances up to a common scale. PCA panels use each layer’s own axes, preserve the proportions and report variance per axis. Rotations between MDS panels and sign choices for 3-D PCA affect only the display. The PC1 order statistic and post-hoc cycle tests use numerical projected coordinates. The addendum specified its search over pairs of the leading five PCs before it ran (§4.3). [MDS stress](https://doi.org/10.1007/BF02289565) · [Layout calculation](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/src/mathgeom/report/figdata.py).

## 3.6 Independent audit: word-form controls (post-hoc)

After all preregistered results were known, an independent audit found that no control measured word form directly. In the Qwen3.5-2B twin, the pairs magma → semigroup and commutative magma → commutative semigroup, which differ only by the literal word "commutative", have difference vectors with cosine {{num:mvp.lexical.qwen3.5-2b.group_like.decomposition.twin.associative.dup_mean:.2f}}; the trained model gives {{num:mvp.lexical.qwen3.5-2b.group_like.decomposition.trained.associative.dup_mean:.2f}}, and a bag of words gives 1. How much a twin keeps such exact compositions depends on the architecture (cosines of these duplicated pairs, range over three axioms: {{fact:twin_dup_by_model}}). We pre-specified the following in an addendum committed before the analyses ran ([`reports/prereg_addendum_lexical.md`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/prereg_addendum_lexical.md)); all of it is post-hoc.
- **Word-form baselines.** Every test is rerun, with the same statistic, centring, type of null and seed, on (i) counts of the names' character 3-grams, (ii) a bag of words and (iii) the sum of the model's trained input embeddings over the name's tokens, which carries token meaning but no context. Two nulls are smaller for the baselines: their leave-one-out order null has 300 permutations and their field-map Δ bootstrap 1,000 resamples. The chain, within-block and nonce tests skip the bag of words, whose one-word items give a constant RDM.
- **Where the axiom offsets come from.** Same-axiom pairs that coincide after deleting "commutative" are *lexical duplicates*; the remaining, disjoint cosines are tested against the same null. We also test the 8 names without "commutative", and whether the "commutative" direction predicts *abelian group − group*, the one commutativity pair that shares no word with it (exact null over the 72 ordered pairs that do not change commutativity). A nonce-modifier family calibrates plain composition: X → wooden X and X → zorbic X for six heads.
- **Chains.** Exact within-block order tests (the six "… domain" items of the ring chain; the separation-axiom and metric blocks of the space chain) and a simulation of how often head-noun clusters without any order pass the preregistered chain test.
- **Precision.** 10,000 leave-one-out permutations for the trained models and twins (a kernel-form ridge identical to the preregistered one), a scale-relative ridge penalty as sensitivity, the 8-test Holm family, BCa bootstrap intervals ([Efron, 1987](https://doi.org/10.1080/01621459.1987.10478410)) and four extra random-init seeds for the confirmatory model's twin.

An effect counts as *beyond word form* if it exceeds every word-form baseline and, for the axioms, its lexically disjoint pairs also pass the null.

# 4 Results

The results follow how well they survive the audit's word-form controls: the field map (H-A1, the primary preregistered hypothesis, §4.1) and its robustness (§4.2), the shapes of ordered families (H-B, §4.3), the axiom profiles (H-B2, §4.4) and the secondary analyses (§4.5). Every test keeps its preregistered status (confirmatory, secondary or exploratory); analyses added later are labelled as added, post-hoc or audit. Where a 3-D and a 2-D view of the same data exist, the 3-D view comes first.

![**Results at a glance.** Blue: trained model; grey: its random-init twin (same architecture and tokenizer, no learning); × and +: word-form baselines (the names' character 3-grams; the model's own input embeddings summed over the name's tokens). The starred model is the preregistered confirmatory model, Qwen3.5-2B. *Top row, the field map.* Left: field-centroid geometry correlates with arXiv cross-listing in every model (dots: ρ; lines: 95% bootstrap CI), well above the twins and both word-form baselines; the token-embedding baseline (+) shows a weak map of its own. Right: 3-D field maps (metric MDS) for arXiv cross-listing, the confirmatory model and its twin; grey edges join each field to its two nearest arXiv neighbours. *Middle row, axiom offsets.* Left: every pair of structures that differ only in commutativity, drawn as an arrow from one common origin in the top-3 principal components; the model's arrows point roughly one way, and the note gives the consistency of X → wooden X for comparison. Right: offset consistency per axiom for every model and twin, against the confirmatory model's random-pair null (grey bar: mean to 95th percentile); diamonds: the confirmatory model with the token-count direction removed; ×: the names' character 3-grams, which need no model. *Bottom row, shapes.* Days of the week go round in order (PC-plane cycle score; positive control). The full-space angle and calendar rules failed; the orange edge is the 330° → 0° closure the preregistration predicted. The space chain is an ordered path, also within both of its blocks in Qwen3.5-2B (and within its metric block in all 5 models); the ring chain is grouped by its head nouns, and its six "… domain" items are not ordered among themselves (exact p under the panel). Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#s-glance>.]({{fig:hero}}){width=100%}

**Every test in every model.** The table below summarizes the confirmatory and secondary tests for all five models.

{{table:scorecard:all}}

## 4.1 H-A1: a map of mathematical fields

![**Effect sizes with 95% bootstrap CIs (unadjusted).** Blue: CI excludes 0. "Added" marks analyses added by the plan audits and "audit" those of the independent audit, rather than the preregistration. The field map beats the twin in {{fact:field_map_beats_twin}} and the names' character 3-grams in {{fact:field_beats_baseline.char3}}; in Qwen3.5-2B it beats fastText, but not the Qwen3-Embedding text embedder. The Judges-vs-Mathlib line is a plain bootstrap of one correlation. Math pretraining (H-A3) and the hierarchy test (H-A2) are nulls. Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-forest>.]({{fig:forest}}){width=82%}

{{table:field_map:mvp}}

![**The map is present at every depth in the Qwen models, and at most depths in Gemma.** ρ between the field-centroid RDM and the arXiv distance at each layer (x: relative depth). Blue: trained; grey: twin. The horizontal line is the 95th percentile of the max-over-layers permutation null; the vertical line marks the preregistered layer. {{fact:clears_null_every_layer}} clear the null at every layer; Gemma-4-E2B is at or below it in {{fact:below_null_runs.gemma-4-e2b}}. Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-depth>.]({{fig:depth_curves}}){width=100%}

**The trained model's field geometry tracks arXiv relatedness, and the random-init twin's does not.** For primary concepts at the preregistered layer, ρ = {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.trained:.3f}} with Mantel p = {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa_perm_p:.4f}}. The twin gives ρ = {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.random_init:.3f}} and layer-0 embeddings give ρ = {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.layer0:.3f}}. The difference from the twin has 95% CI [{{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa_boot.delta_vs_random_init.ci.0:.3f}}, {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa_boot.delta_vs_random_init.ci.1:.3f}}].

**Layer profile.** The map emerges in the first blocks and peaks at layer {{num:mvp.map_fields.qwen3.5-2b.math_primary.layer_curve.best_layer}}. It stays above the 95% max-over-layers null ({{num:mvp.map_fields.qwen3.5-2b.math_primary.layer_curve.max_null95:.2f}}) at every layer.

**Clustering.** Leave-one-out nearest-centroid field accuracy is {{num:mvp.map_fields.qwen3.5-2b.math_primary.loo_acc.trained.acc:.3f}}, against {{num:mvp.map_fields.qwen3.5-2b.math_primary.loo_acc.random_init.acc:.3f}} for the twin and {{num:mvp.map_fields.qwen3.5-2b.math_primary.loo_acc.chance:.3f}} chance.

**Reliability.** Split-half template reliability of the field RDM (Spearman–Brown corrected; [Spearman, 1910](https://doi.org/10.1111/j.2044-8295.1910.tb00206.x); [Brown, 1910](https://doi.org/10.1111/j.2044-8295.1910.tb00207.x)) is {{num:mvp.map_fields.qwen3.5-2b.math_primary.split_half:.3f}} ([`results/mvp/map_fields.json`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/results/mvp/map_fields.json)).

![**Related fields stay close in the trained model, and the twin scrambles them.** Metric MDS of three 17 × 17 distance matrices: arXiv cross-listing (ground truth), Qwen3.5-2B field centroids at layer {{num:mvp.map_fields.qwen3.5-2b.primary_layer}}, and the random-init twin. Panels are rotated or reflected onto the arXiv layout for display only. Grey edges join each field to its two nearest arXiv neighbours and are drawn in every panel: short edges mean the neighbourhood is preserved. Blue: pure; orange: applied. ρ is computed on the full matrices, not on the 2-D layout. Interactive version, with a layer slider: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-map>.]({{fig:field_maps_qwen3.5-2b}}){width=100%}

![**The same matrices, ranked.** Colour is the rank of each distance within its matrix (Spearman RSA compares ranks), with rows in one fixed order grouped by the five super-tree branches. The trained matrix partly reproduces the arXiv block structure; the twin's does not. Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-rdm>.]({{fig:field_rdms_qwen3.5-2b}}){width=100%}

**Sensitivity to removing dominant directions (post-hoc).** The preregistered all-but-the-top variant ([Mu & Viswanath, 2018](https://arxiv.org/abs/1702.01417)) removes the top d/100 principal components (20 for Qwen3.5-2B at d = 2,048; 10 for Qwen3.5-0.8B; 15 for Qwen2.5-1.5B, Qwen2.5-Math-1.5B and Gemma-4-E2B), and it reverses the correlation in Qwen3.5-2B (ρ = {{num:mvp.posthoc.qwen3.5-2b.abtt_sweep.20:.2f}}). A post-hoc sweep explains why:

{{table:posthoc:mvp}}

- Removing the top component *raises* ρ to {{num:mvp.posthoc.qwen3.5-2b.abtt_sweep.1:.2f}}.
- After removing ten components, ρ falls to {{num:mvp.posthoc.qwen3.5-2b.abtt_sweep.10:.2f}}. The association survives removal of PC1 and is sensitive to removing several leading directions. For every one of the first ten PCs, field labels explain a larger fraction of variance (η²) in the trained coordinates than in the twin coordinates at the same PC rank. For PC2 the fractions are {{num:mvp.posthoc.qwen3.5-2b.eta2_field_pc1_20.1:.2f}} and {{num:mvp.posthoc.qwen3.5-2b__random.eta2_field_pc1_20.1:.2f}}, respectively. Each representation has its own axes. [Per-PC values](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/results/mvp/posthoc.json).

**H-A2: hierarchy is not supported as preregistered.** The preregistered measure is the cophenetic correlation ([Sokal & Rohlf, 1962](https://doi.org/10.2307/1217208)) between an average-linkage (UPGMA; Sokal & Michener, 1958) dendrogram of the field centroids and the five-branch super-tree.

{{table:hierarchy:mvp}}

{{table:hierarchy:robustness}}

{{table:hierarchy:gemma}}

- **Against shuffled trees:** the trained model's dendrogram matches the super-tree better (ρ = {{num:mvp.hierarchy.qwen3.5-2b.coph_match.trained:.3f}}, p = {{num:mvp.hierarchy.qwen3.5-2b.coph_match_p_shuffled_tree:.3f}}).
- **Against the twin:** the paired difference CI includes zero ([{{num:mvp.hierarchy.qwen3.5-2b.coph_match_delta_vs_random_ci.0:.3f}}, {{num:mvp.hierarchy.qwen3.5-2b.coph_match_delta_vs_random_ci.1:.3f}}]); models whose CI excludes zero: {{fact:hierarchy_beats_twin}}. The preregistered criterion requires beating both, so it fails.
- **Intrinsic tree-likeness:** the cophenetic correlation of the representation with its own dendrogram ({{num:mvp.hierarchy.qwen3.5-2b.coph_c.trained:.3f}}) is not significantly higher than for a spectrum-matched Gaussian cloud (95th percentile {{num:mvp.hierarchy.qwen3.5-2b.gaussian_null.coph_c_95:.3f}}, p = {{num:mvp.hierarchy.qwen3.5-2b.gaussian_null.coph_c_p:.3f}}; recentering each Gaussian draw before cosine RDM leaves the null conclusion unchanged in all 5 models, [6 Dec audit](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-12-06_independent_audit.md)); models where it is: {{fact:gaussian_more_treelike.coph_c}}.
- **Gromov δ** (relative δ = 2δ/diameter, as in [Khrulkov et al., 2019](https://arxiv.org/abs/1904.02239)): relative δ is lower (more tree-like) than the Gaussian cloud's in {{fact:gaussian_more_treelike.delta_rel}}, but δ is lower still in {{fact:twin_delta_rel_lower}} ({{fact:delta_rel_range.random_init}}, against {{fact:delta_rel_range.trained}} in the trained models), so δ gives no support for a hierarchy beyond the twin.

A tree-distance RSA we first reported, the Spearman correlation of the centroid RDM with the super-tree distance, did beat the twin (trained {{num:mvp.map_fields.qwen3.5-2b.math_primary.hierarchy.rho.trained:.3f}} vs twin {{num:mvp.map_fields.qwen3.5-2b.math_primary.hierarchy.rho.random_init:.3f}}). It is *not* the preregistered measure, so it is post-hoc. It largely restates H-A1: fields that mathematicians relate are close.

**Specificity.** The non-math control fields (biology, chemistry, geology, astronomy) are also clustered by the trained model and not by its twin:

{{table:clustering:mvp}}

The pre-registered comparison confounds domain with the number of fields: 17 for math, 4 for the control. We therefore ran a post-hoc matched comparison over 200 random 4-field subsets of the math fields:
- **Math subsets:** mean leave-one-out accuracy {{num:mvp.posthoc.qwen3.5-2b.matched_clustering.math_subsets_mean:.3f}} (95% range {{num:mvp.posthoc.qwen3.5-2b.matched_clustering.math_subsets_ci.0:.3f}}–{{num:mvp.posthoc.qwen3.5-2b.matched_clustering.math_subsets_ci.1:.3f}}).
- **Control fields:** {{num:mvp.posthoc.qwen3.5-2b.matched_clustering.control_acc:.3f}}.
- **Overlap:** {{num:mvp.posthoc.qwen3.5-2b.matched_clustering.frac_math_subsets_ge_control:.2f}} of the math subsets reach or exceed the control value.

The control fields cluster more strongly than most matched math subsets in {{fact:control_beats_most_math_subsets}} (Gemma: {{num:gemma.posthoc.gemma-4-e2b.matched_clustering.frac_math_subsets_ge_control:.2f}} of the subsets reach the control value). This does not show that the map is unspecific to mathematics: the controls are four whole sciences, while the math fields are sub-fields of one discipline, so the comparison confounds domain with granularity (audit). A granularity-matched control, sub-fields of another science, was not run, and specificity remains open.

**Baselines (plan; added after the first report; Qwen3.5-2B only).** We compare against two non-generative representations of the same concepts:
- **fastText** wiki-news-300d-1M vectors, averaged over words ([Mikolov et al., 2018](https://arxiv.org/abs/1712.09405)), and **[Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B)** ([Zhang et al., 2025](https://arxiv.org/abs/2506.05176)), a contrastively trained text embedder built on an LLM.
- **vs fastText:** the LLM's field map is stronger (Δ CI [{{num:mvp.baselines.qwen3.5-2b.fasttext_covered.boot.delta_vs_fasttext.ci.0:.2f}}, {{num:mvp.baselines.qwen3.5-2b.fasttext_covered.boot.delta_vs_fasttext.ci.1:.2f}}] on the {{num:mvp.baselines.qwen3.5-2b.fasttext_covered.n}} concepts that fastText covers).
- **vs Qwen3-Embedding:** the paired interval includes zero; the embedder reaches ρ = {{num:mvp.baselines.qwen3.5-2b.all_primary.rsa.qwen3_embedding:.3f}} against the LLM's {{num:mvp.baselines.qwen3.5-2b.all_primary.rsa.llm_trained:.3f}} (Δ CI [{{num:mvp.baselines.qwen3.5-2b.all_primary.boot.delta_vs_qwen3_embedding.ci.0:.2f}}, {{num:mvp.baselines.qwen3.5-2b.all_primary.boot.delta_vs_qwen3_embedding.ci.1:.2f}}]).

The Qwen3 embedder also produces a positive field map. The paired interval includes zero. This single comparison between pretrained checkpoints leaves equivalence and the effect of the training objective unresolved.

{{table:baselines:mvp}}

**Beyond word form (audit).** Could the map follow from the spelling of the concept names, for example suffixes shared within a glossary? Character 3-grams, a bag of words and the model's own input embeddings of the names give field maps of ρ = {{num:mvp.lexical.qwen3.5-2b.field_map.rsa.char3:.2f}}, {{num:mvp.lexical.qwen3.5-2b.field_map.rsa.word_bag:.2f}} and {{num:mvp.lexical.qwen3.5-2b.field_map.rsa.layer0_bag:.2f}} in Qwen3.5-2B, far below the trained model's {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.trained:.2f}}. The paired bootstrap Δ CIs exclude zero against all three baselines in {{fact:field_beyond_lexical}}. Spelling alone gives no significant map (character 3-grams: Mantel p = {{num:mvp.lexical.qwen3.5-2b.field_map.mantel_p.char3:.2f}}), but the context-free token embeddings already carry a weak one: ρ = {{fact:lexical_field_range.layer0_bag}}, Mantel p = {{fact:lexical_field_p_range.layer0_bag}} (unadjusted), significant in {{fact:lexical_field_significant.layer0_bag}}. Processing the names in context roughly doubles that ρ; the map is not read off their spelling.

{{table:lexical_field:all}}

**Bootstrap bias (audit).** Resampling concepts with replacement duplicates some of them, which makes resampled centroids noisier and pulls resampled ρ toward zero. The preregistered percentile intervals therefore sit below the point estimates: in Qwen3.5-2B, ρ = {{num:mvp.lexical.qwen3.5-2b.bootstrap.trained.point:.3f}} but the bootstrap mean is {{num:mvp.lexical.qwen3.5-2b.bootstrap.trained.boot_mean:.3f}}. BCa intervals ([Efron, 1987](https://doi.org/10.1080/01621459.1987.10478410)) correct for this bias (the acceleration factor uses an unstratified delete-one jackknife; stratified jackknife shifts 95% endpoints by at most 0.002 and changes no decision, [6 Dec audit](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-12-06_independent_audit.md)): the trained and Δ intervals move up, and the twins' intervals (whose ρ is negative) move down; the twin's BCa interval lies entirely below 0 in {{fact:bca_twin_below_zero}}. No hypothesis decision changes, because the bias works against H-A1 and cancels in the H-A3 contrast:

{{table:bootstrap:all}}

**Stricter concept sets (second independent audit, post-hoc).** The frozen flag rules let through concepts that the preregistration's own definitions exclude (§3.1): {{num:mvp.recheck.n_named}} eponyms and non-concepts, and {{num:mvp.recheck.n_compound}} concepts whose name contains their field's root word inside a compound ({{fact:compound_share.group_theory}} group-theory concepts contain "subgroup"). We recomputed H-A1 with the preregistered statistics, nulls and seeds without them; this was specified in `docs/deviations.md` before the full run, after a scratch run of two of the four sets for Qwen3.5-2B. Without both groups ({{num:mvp.recheck.qwen3.5-2b.flag_sensitivity.strict.n}} concepts; the smallest field keeps {{num:mvp.recheck.qwen3.5-2b.flag_sensitivity.strict.min_per_field}}), ρ = {{fact:strict_rho_range.strict}} across models (change from the primary set {{fact:strict_rho_change_range.strict}}). H-A1 holds as preregistered (Mantel p < .05 and the Δρ CI vs the twin above 0) in {{fact:strict_ha1.strict}}, and the map stays above the character-3-gram and token-embedding baselines in {{fact:strict_beyond.strict}}.

{{table:flag_sensitivity:all}}

## 4.2 Robustness: scale, model family, math training, templates

{{table:field_map:robustness}}

{{table:field_map:gemma}}

**H-A3.** The predicted advantage was unresolved for these two released checkpoints ([`results/robustness/compare.json`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/results/robustness/compare.json)). Field-map ρ = {{num:robustness.compare.qwen2.5-math-1.5b_vs_qwen2.5-1.5b.rho.qwen2.5-math-1.5b:.3f}} vs {{num:robustness.compare.qwen2.5-math-1.5b_vs_qwen2.5-1.5b.rho.qwen2.5-1.5b:.3f}}, and the paired CI of the difference is [{{num:robustness.compare.qwen2.5-math-1.5b_vs_qwen2.5-1.5b.boot.delta_vs_qwen2.5-1.5b.ci.0:.3f}}, {{num:robustness.compare.qwen2.5-math-1.5b_vs_qwen2.5-1.5b.boot.delta_vs_qwen2.5-1.5b.ci.1:.3f}}]. Corpus size and model lineage are documented by the [Qwen2.5-Math authors](https://arxiv.org/abs/2409.12122). This comparison does not isolate a training intervention or establish equivalence.

**Twin seeds (audit).** Every twin contrast above uses one random draw (seed 0). Four more draws of the confirmatory model's twin ([`results/twin_seeds/twins.json`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/results/twin_seeds/twins.json); 1,000 paired bootstrap draws per seed, so seed 0's CI differs by ≤ 0.005 from the 2,000-draw `map_fields.json` CI) show how much the twin statistics vary. The trained model exceeds all {{num:twin_seeds.twins.qwen3.5-2b.summary.n_seeds}} draws for the field ρ, and the lowest lower bound of the H-A1 Δ CI over the draws is {{num:twin_seeds.twins.qwen3.5-2b.summary.field_delta_ci_lowest_lower:+.3f}}; the last column gives the same comparison for the other statistics:

{{table:twins:twin_seeds}}

**Template variants (exploratory; Qwen3.5-2B).** We reran the field-map, shape, axiom-offset, group-object, post-hoc and chain-frequency analyses with two other template sets (not the hierarchy, baseline, SMDS, axis, causal or SAE analyses).

*Field-revealing concept templates* name the field, e.g. "In group theory, the notion of X":
- The graded field map barely changes (ρ = {{num:mvp_variants.map_fields.qwen3.5-2b.math_primary.rsa.trained:.3f}}, against {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.trained:.3f}} with neutral templates).
- Leave-one-out field accuracy jumps to {{num:mvp_variants.map_fields.qwen3.5-2b.math_primary.loo_acc.trained.acc:.3f}}, and the twin also rises to {{num:mvp_variants.map_fields.qwen3.5-2b.math_primary.loo_acc.random_init.acc:.3f}}. This is exactly the label leakage the preregistration excluded from the primary analysis.

*No-domain family templates* drop the shared context, e.g. "Consider X":
- Axiom offsets (§4.4) weaken but persist for commutativity ({{num:mvp_variants.lattice.qwen3.5-2b.group_like.offsets.commutative.consistency:.2f}}, p = {{num:mvp_variants.lattice.qwen3.5-2b.group_like.offsets.commutative.p:.4f}}) and associativity ({{num:mvp_variants.lattice.qwen3.5-2b.group_like.offsets.associative.consistency:.2f}}, p = {{num:mvp_variants.lattice.qwen3.5-2b.group_like.offsets.associative.p:.4f}}).
- Group-object parallelograms persist ({{num:mvp_variants.structures.qwen3.5-2b.group_objects.parallelograms.cos:.2f}}, p = {{num:mvp_variants.structures.qwen3.5-2b.group_objects.parallelograms.p:.4f}}).
- The top-two-PC order score remains perfect for weekdays and drops for months. The original full-space rule gives a different result under these exploratory prompts. Weekdays still fail, while months pass (closure {{num:mvp_variants.shapes.qwen3.5-2b.months.closure:.2f}}, circle ρ {{num:mvp_variants.shapes.qwen3.5-2b.months.circle_rho:.2f}}, line ρ {{num:mvp_variants.shapes.qwen3.5-2b.months.line_rho:.2f}}, Robinson p {{num:mvp_variants.shapes.qwen3.5-2b.months.robinson_p:.4f}}).
- The chains' Robinson scores stay above their nulls before correction (p = {{num:mvp_variants.shapes.qwen3.5-2b.ring_chain.robinson_p:.3f}} and {{num:mvp_variants.shapes.qwen3.5-2b.space_chain.robinson_p:.3f}}), but the ring chain's leave-one-out order does not (p = {{num:mvp_variants.shapes.qwen3.5-2b.ring_chain.loo_order_p:.3f}}), and neither chain survives Holm correction in this run. Angles remain line-like.

- *Audit, same template variants:* the word-form controls give the same verdicts. The field map stays above the names' character 3-grams (Δρ CI [{{num:mvp_variants.lexical.qwen3.5-2b.field_map.boot.delta_vs_char3.ci.0:.2f}}, {{num:mvp_variants.lexical.qwen3.5-2b.field_map.boot.delta_vs_char3.ci.1:.2f}}]), X → commutative X is no more consistent than X → wooden X ({{num:mvp_variants.lexical.qwen3.5-2b.nonce_modifier.commutative.trained.consistency:.2f}} vs {{num:mvp_variants.lexical.qwen3.5-2b.nonce_modifier.wooden.trained.consistency:.2f}}), and the "commutative" direction still predicts abelian group − group (cos {{num:mvp_variants.lexical.qwen3.5-2b.group_like.abelian_heldout.trained.cos:.2f}}, p = {{num:mvp_variants.lexical.qwen3.5-2b.group_like.abelian_heldout.trained.p:.3f}}).

Full tables: `reports/mvp_variants_results.md`.

## 4.3 H-B: shapes of ordered families

{{table:shapes:mvp}}

![**Selected three-dimensional projections after the original angle and calendar rules failed.** Days, months and angles in their top-3 principal components at the preregistered layer. Each axis is that model's own PC, labelled with its share of variance, with true proportions and one fixed camera for every panel. Top row: Qwen3.5-2B; bottom row: its random-init twin. Below each panel: the share of variance in PC1–3 (for example {{num:mvp.views.qwen3.5-2b.angles.cum3.11:.0%}} for the angles, {{num:mvp.views.qwen3.5-2b__random.angles.cum3.11:.0%}} in the twin), and the best plane among PC1–5 where the loop closes, with its p (the closed-cycle test below): days and months close in some plane, while the angle statistic misses the threshold in all ten tested coordinate planes (best score {{num:mvp.posthoc.qwen3.5-2b.pc_planes_cycle.angles.11.score:.2f}}, p = {{num:mvp.posthoc.qwen3.5-2b.pc_planes_cycle.angles.11.p:.2f}}). A single camera angle can shorten or lengthen any edge; the evidence is the test, not the picture. Interactive 3-D version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-families>.]({{fig:families3d_qwen3.5-2b}}){width=82%}

![**Post-hoc angular order in the displayed top-two-PC planes.** Top-2 principal-component plane of each family at the preregistered layer (unsupervised; no labels are used to fit it). Colour runs light to dark along the true order; the grey path joins consecutive items. For angles, the orange edge is the 330° → 0° closure the preregistration predicted. Below each panel: the post-hoc PC-plane cycle score (1 = perfect cyclic order) with its order-permutation p. The score also gives 1 to an open arc: here the months' Dec → Jan step is {{num:mvp.posthoc.qwen3.5-2b.pc_planes_cycle.months.11.planes.0.3:.1f}}× a neighbour step, so in this plane they are an open arc. Bottom row: the random-init twin. Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-families>.]({{fig:cyclic_qwen3.5-2b}}){width=82%}

![**Post-hoc angular order across depth.** Days (top) and months (bottom) at fixed relative depths, each plane rotated onto the preregistered layer's plane for display, plus the cycle score at every layer for the trained model and the twin (right). Post-hoc and unadjusted. Animated version: `reports/figures/circle_depth_qwen3.5-2b.gif`; interactive: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-families>.]({{fig:circle_depth_qwen3.5-2b}}){width=100%}

**Positive control.** With our preregistered full-space statistics, days and months show significant circle-template correlation and closure ratios near 1. They nevertheless fail "circle ρ > line ρ" at layer {{num:mvp.shapes.qwen3.5-2b.primary_layer}}; across models, line ρ exceeds circle ρ for days in {{fact:line_beats_circle.days}} and for months in {{fact:line_beats_circle.months}}. The frozen protocol required debugging before further interpretation. The full battery therefore lacks a passing preregistered calendar control. The following projection checks were added after seeing the failure. In the top-2 principal-component plane, where [Engels et al. (2024)](https://arxiv.org/abs/2405.14860) show their raw-activation circles (arXiv v3, Figs. 4 and 9; their SAE-cluster circles are usually in PCs 2–3, §4, and their circular probe uses the top 5 PCs, §5.1), days and months are in *perfect* cyclic order in the trained model and in none in the twin:

{{table:cycles:mvp}}

**Beyond the top-2 plane (post-hoc, pre-specified addendum).** The cycle score above counts a point's angular successor, so an open arc scores 1 too, and PCA bends lines into such arcs ([Diaconis, Goel & Holmes 2008](https://arxiv.org/abs/0811.1477)). After adding 3-D views we tested every plane (PCi, PCj), i < j ≤ 5, for a loop that also *closes* in the plane. A plane counts only if its in-plane closure ratio is below 2, the preregistered threshold. The p-value is a permutation p of the maximum over the 10 planes.
- **Pre-specification.** The rule was written down before the run ([`reports/prereg_addendum_3d.md`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/prereg_addendum_3d.md)), with two amendments made from unit tests before any real data was run.
- **Days:** close in the top-2 plane in {{fact:closes_top2.days}}.
- **Months:** close in a lower plane (PC2–PC3 or PC4–PC5; p < .05 each, unadjusted) in {{fact:closes_lower_plane.months}}.
- **Twin:** a closed months loop also appears in {{fact:twin_closes.months}}, so the test is not fully specific.

{{table:planes:all}}

This statistic is post-hoc. The projections recover some calendar ordering after the specified control failed. The relative contributions of variance outside a circular subspace and other explanations remain unresolved. Spelling contributes to the order statistics of the positive control too: character 3-grams of the month names alone order the months (Robinson p = {{num:mvp.lexical.qwen3.5-2b.chains.months.char3.robinson_p:.4f}}; the "-ber" and "-uary" endings; Appendix A).

**Chains.** In the confirmatory model the ring and space chains are ordered beyond permutation nulls and beyond the twin (Robinson p = {{num:mvp.shapes.qwen3.5-2b.ring_chain.robinson_p:.3f}} and {{num:mvp.shapes.qwen3.5-2b.space_chain.robinson_p:.4f}}; leave-one-out order p = {{num:mvp.shapes.qwen3.5-2b.ring_chain.loo_order_p:.3f}} and {{num:mvp.shapes.qwen3.5-2b.space_chain.loo_order_p:.4f}}). Across models, the published Holm calculation passes for the space chain in {{fact:chain_ordered.space_chain}} and for the ring chain in {{fact:chain_ordered.ring_chain}}; the leave-one-out order fails (p ≥ .05) for the ring chain in {{fact:loo_fails.ring_chain}}, with p = {{num:robustness.shapes.qwen3.5-0.8b.ring_chain.loo_order_p:.3f}} and {{num:gemma.shapes.gemma-4-e2b.ring_chain.loo_order_p:.3f}}. Robinson scores {{num:mvp.shapes.qwen3.5-2b.ring_chain.robinson:.2f}} and {{num:mvp.shapes.qwen3.5-2b.space_chain.robinson:.2f}}, against 1/3 for chance and {{num:mvp.shapes.qwen3.5-2b__random.ring_chain.robinson:.2f}} and {{num:mvp.shapes.qwen3.5-2b__random.space_chain.robinson:.2f}} for the twin. The confirmatory ring-chain Holm value is {{num:mvp.science.multiplicity.ring_chain.published:.4f}} in the published calculation and {{num:mvp.science.multiplicity.ring_chain.reserved:.4f}} when H-A1 keeps its slot without bootstrap rejection credit. Random-list rejection fractions are reported below.

{{table:negative_control:mvp}}

![**In 3-D, the ring and space chains run from general to special in the trained model; in the twin they collapse.** The ordered families (ring chain, space chain, number systems, n-gons, dimensions) in their top-3 principal components at the preregistered layer, with true proportions and one fixed camera; the path joins items in their true order, and its grey shadow on the floor is a depth cue. Top row: Qwen3.5-2B; bottom row: its twin. Below each panel: the share of variance in PC1–3 (ring chain {{num:mvp.views.qwen3.5-2b.ring_chain.cum3.11:.0%}}, twin {{num:mvp.views.qwen3.5-2b__random.ring_chain.cum3.11:.0%}}). The order statistics are computed in the full space and printed under the 2-D version (next figure). Interactive 3-D version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-families>.]({{fig:chains3d_qwen3.5-2b}}){width=100%}

![**Prespecified sequences of structures are ordered paths; the twin's are tangles.** PC planes of the ordered families at the preregistered layer. Below each panel: the Robinson score (fraction of item triples consistent with the order; chance 1/3) with its permutation p, and for the line-type chains (ring chain, space chain, number systems) the p of the frequency control. Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-families>.]({{fig:chains_qwen3.5-2b}}){width=100%}

**Frequency control (plan; added in the second audit).** Could the chain order just be a frequency or word-length order? We removed wordfreq Zipf frequency and model token count from both the representation and the ranks, fitting that regression inside each leave-one-out fold (cross-validated confound regression, [Snoek et al., 2019](https://doi.org/10.1016/j.neuroimage.2018.09.074)), because a regression fitted on all items leaked the held-out item into the training span (below), then predicted the residual order.
- *Result.* Both preregistered chains stay ordered: ring chain ρ = {{num:mvp.chain_frequency.qwen3.5-2b.ring_chain.loo_order_beyond:.2f}} (p = {{num:mvp.chain_frequency.qwen3.5-2b.ring_chain.p:.3f}}), space chain ρ = {{num:mvp.chain_frequency.qwen3.5-2b.space_chain.loo_order_beyond:.2f}} (p = {{num:mvp.chain_frequency.qwen3.5-2b.space_chain.p:.3f}}). The twin gives {{num:mvp.chain_frequency.qwen3.5-2b__random.ring_chain.loo_order_beyond:.2f}} and {{num:mvp.chain_frequency.qwen3.5-2b__random.space_chain.loo_order_beyond:.2f}}.
- *Replication (Appendix A).* The ring chain stays ordered beyond frequency in {{fact:chain_beyond_frequency.ring_chain}} and the space chain in {{fact:chain_beyond_frequency.space_chain}} (Gemma-4-E2B: ring p = {{num:gemma.chain_frequency.gemma-4-e2b.ring_chain.p:.2f}}, space p = {{num:gemma.chain_frequency.gemma-4-e2b.space_chain.p:.3f}}).
- *Word form carries part of the ring-chain order.* The ring chain is also ordered beyond frequency in {{fact:twin_chain_beyond_frequency.ring_chain}}, with p = {{num:robustness.chain_frequency.qwen2.5-1.5b__random.ring_chain.p:.3f}} and {{num:gemma.chain_frequency.gemma-4-e2b__random.ring_chain.p:.3f}}. A plausible lexical cue is that the middle items all end in "domain". The space chain is ordered beyond frequency in {{fact:twin_chain_beyond_frequency.space_chain}}; the closest are the two Qwen2.5 twins (p = {{num:robustness.chain_frequency.qwen2.5-1.5b__random.space_chain.p:.3f}} and {{num:robustness.chain_frequency.qwen2.5-math-1.5b__random.space_chain.p:.3f}}).
- *Caveat.* The fold-wise version was adopted post-hoc. A first, whole-sample version leaked the held-out item into the training span and was degenerate in the twin. Both versions are reported in `docs/deviations.md`.

{{table:chain_frequency:mvp}}

**Within-block order and the head-noun confound (audit).** The ring chain's names end in four head nouns that form contiguous blocks of its order: rng | ring, commutative ring | six "… domain" items | field, algebraically closed field. A representation that groups items by head noun therefore tends to score above chance on both preregistered order statistics, even with no order between or within the groups, once the clusters are distinct. In a simulation with equidistant head-noun clusters and no order, the preregistered conjunction rejected in {{num:mvp.lexical.block_only_simulation.0.reject_rate:.1%}}, {{num:mvp.lexical.block_only_simulation.1.reject_rate:.0%}} and {{num:mvp.lexical.block_only_simulation.2.reject_rate:.0%}} of simulations at three cluster strengths (signal-to-noise {{num:mvp.lexical.block_only_simulation.0.snr}}, {{num:mvp.lexical.block_only_simulation.1.snr}} and {{num:mvp.lexical.block_only_simulation.2.snr}}; at the weakest the mean leave-one-out ρ is {{num:mvp.lexical.block_only_simulation.0.mean_loo:.2f}}). Within the six "… domain" items, where the head noun is constant, the order is significant in {{fact:ring_within}} (exact test over all 720 orders). The space chain, whose items all end in "space", is ordered within its separation-axiom block (T0 … normal) in {{fact:space_block.0}} and within its metric block (metrizable … Hilbert) in {{fact:space_block.1}}, and its spelling does not order it (Appendix A). We therefore count the space chain as ordered, and the ring chain's order as not established beyond its head nouns.

{{table:blocks:all}}

{{table:block_simulation:mvp}}

**Test precision and the ridge penalty (audit).** The trained models' and twins' leave-one-out order nulls have 10,000 permutations (300 before the audit; the word-form baselines keep 300, and the four extra-seed twins of the twin-seed check use 2,000). Together with the 8-test Holm family (§3.5), this changes three decisions: Gemma-4-E2B's space chain becomes Holm-significant, and identity and divisibility lose Holm significance in Qwen2.5-Math-1.5B. The preregistered ridge penalty α = 10 is not scale-invariant: the residual streams of the trained Qwen3.5 models have much smaller norms than those of Qwen2.5, Gemma and every twin, so their leave-one-out fits shrink toward the training mean, whose ranks are anti-correlated with the held-out ranks. This is why leave-one-out ρ is strongly negative for some families in those models (Qwen3.5-0.8B days: {{num:robustness.shapes.qwen3.5-0.8b.days.loo_order:.2f}} with α = 10, {{num:robustness.shapes.qwen3.5-0.8b.days.loo_order_rel:.2f}} with the scale-relative α). The twins' strongly negative values have another cause: with no order to recover, the held-out prediction stays near the training mean whatever the penalty (Qwen3.5-2B twin, days: {{num:mvp.shapes.qwen3.5-2b__random.days.loo_order:.2f}} and {{num:mvp.shapes.qwen3.5-2b__random.days.loo_order_rel:.2f}}). Neither kind of value is an effect size. The scale-relative penalty is reported in Appendix A as a sensitivity analysis.

**Angle prediction.** The preregistered full-space angle rule failed in every trained checkpoint. Weekdays and months also failed their full-space positive control in every trained checkpoint. A circular angle component in another subspace remains unresolved. At their primary layers, the trained checkpoints have closure ratios of {{fact:angles_closure_range}} and line-template correlations of {{fact:angles_range.line_rho}}. In Qwen3.5-2B the closure ratio is {{num:mvp.shapes.qwen3.5-2b.angles.closure:.2f}}, and the line and circle fits are ρ = {{num:mvp.shapes.qwen3.5-2b.angles.line_rho:.3f}} and {{num:mvp.shapes.qwen3.5-2b.angles.circle_rho:.3f}}, respectively. The same numerals appear in both prompts. The angle–bare-numeral distance correlation is {{num:mvp.shapes.qwen3.5-2b.angles.beyond_reference.rho_fam_ref:.2f}} in the confirmatory model, {{fact:angles_range.rho_fam_ref}} across trained checkpoints and {{fact:twin_angles_range.rho_fam_ref}} across twins.

**What the untrained controls show.** The measurements from {{fact:twins_meet_angles_rule}} meet the two angle-side thresholds. For the Qwen3.5-2B twin, closure is {{num:mvp.shapes.qwen3.5-2b__random.angles.closure:.2f}}, circle ρ is {{num:mvp.shapes.qwen3.5-2b__random.angles.circle_rho:.2f}} and line ρ is {{num:mvp.shapes.qwen3.5-2b__random.angles.line_rho:.2f}}. Across twins, line fits span {{fact:twin_angles_range.line_rho}} and circle fits span {{fact:twin_angles_range.circle_rho}} (unadjusted p ≤ {{fact:twin_circle_p_max}}). A closure ratio near one can arise when all pairwise distances are similar. The protocol also expected a line-like bare-numeral reference. In every twin, the bare numerals fit the circle template better than the line (Qwen3.5-2B twin: circle ρ {{num:mvp.science.checkpoints.qwen3.5-2b.random_init.families.digits_0_330.circle_rho:.2f}}, line ρ {{num:mvp.science.checkpoints.qwen3.5-2b.random_init.families.digits_0_330.line_rho:.2f}}). This comparison of twin shapes was post-hoc.

{{table:beyond_reference:mvp}}

A circle template beyond the digit reference (partial regression, table above) reaches p < .05 in some trained models but also in several twins (Appendix A); §3.5 shows that this regression rejects too often when the nuisance is only a proxy, so we do not read it as evidence of a circle.

The addendum's decision rule for "angles have a circular component beyond PC1–2" requires all four conditions:

{{table:planes_decision:all}}

![**Predicted vs found for angles.** Panel 1: the preregistered prediction, a circle on which 330° neighbours 0° (orange edge). Panel 2: Qwen3.5-2B's PC plane, where that edge spans the whole layout. Panel 3: the bare numbers 0–330, whose geometry the angles follow. Panel 4: the random-init twin control. Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-families>.]({{fig:angles_qwen3.5-2b}}){width=90%}

**SMDS (plan, secondary).** Supervised MDS fits a projection to a line or a discrete-circle template, and each fit is tested against refits on shuffled labels.

{{table:smds:mvp}}

- **The twin shows why the shuffle null is necessary.** Its line fit scores {{num:mvp.smds.qwen3.5-2b__random.days.euclidean.score:.2f}} on *every* family, a perfect fit to any ordering, yet never beats its shuffled null.
- **Trained model:**
  - Days prefer the circle template: circle p = {{num:mvp.smds.qwen3.5-2b.days.discrete_circular.p:.3f}}, line p = {{num:mvp.smds.qwen3.5-2b.days.euclidean.p:.3f}}.
  - The chains and angles prefer the line template.
  - Months fit both templates beyond the null.

These saved SMDS fits describe the tested orderings. With both calendar controls failing the original rule, they cannot exclude other circular components.

<a name="44-h-b2-axiom-lattices"></a>

## 4.4 H-B2: axiom profiles

**The test.** The 13 sampled class labels have four-bit profiles of required axioms (associativity, identity, unique division and commutativity), placing them at selected vertices of a 4-cube (§3.3). For each axiom we take every pair of structures that differ only in that axiom, for example monoid → commutative monoid and group → abelian group for commutativity ({{num:mvp.lattice.qwen3.5-2b.group_like.offsets.commutative.n_pairs}} pairs), and compute their difference vectors at the preregistered layer. *Offset consistency* is the mean pairwise cosine of these difference vectors in the full residual stream: 1 if they are parallel, about 0 if they are unrelated. The null draws the same number of random pairs from the same 13 structures (2,000 draws, sampled with replacement rather than vertex-disjoint matchings; an endpoint-preserving permutation sensitivity gives smaller p-values where divisibility clears Holm in 5/5 models and identity in 3/5, while word-form baselines still account for all but associativity and divisibility in Gemma, [6 Dec audit](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-12-06_independent_audit.md)), and p = (1 + the number of null draws at least as large as the observed value)/(1 + 2,000). The next figure walks through the procedure on real data.

![**Adding an axiom moves a structure in a consistent direction in the trained model, and not in its random-init twin; the word-form controls below show that the names' spelling produces such bundles too.** The test on Qwen3.5-2B at the preregistered layer, in four steps. (1) Each structure is a set of axioms, so the 13 group-like structures form a partially ordered set (ground truth). (2) Every pair of structures that differ only in commutativity, drawn as an arrow in the model's top-3 principal components. (3) The same arrows moved to one common origin: in the model they form a bundle (offset consistency {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.commutative.consistency:.2f}}), in the twin they point every way ({{num:mvp.lattice.qwen3.5-2b__random.group_like.offsets.commutative.consistency:.2f}}). (4) A compass for every axiom, measured in the full residual stream: the angle between each same-axiom difference vector and the mean of the others (leave-one-out); the model is drawn above the dashed line, the twin below; 0° means the same direction and 90° unrelated. Steps 2 and 3 are pictures; the statistic and the compass are computed in the full space, and the compass is a visual aid rather than a test. Interactive version, step by step: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-axiom-how>.]({{fig:axioms_explainer_qwen3.5-2b}}){width=100%}

{{table:lattice:mvp}}

![**In 3-D, the trained model's same-axiom arrows stay roughly parallel; the twin's point every way.** The 13 structures in their top-3 principal components ({{num:mvp.views.qwen3.5-2b.group_like.cum3.11:.0%}} of their variance; twin {{num:mvp.views.qwen3.5-2b__random.group_like.cum3.11:.0%}}), with true proportions and one fixed camera. In each facet, the arrows (blue; grey in the twin) are the pairs that differ only in that axiom. Top row: Qwen3.5-2B; bottom row: its twin. A 3-D view can still hide or exaggerate parallelism; the cosine matrices below are the evidence. Interactive 3-D version, with the analogy query b − a + c placed exactly: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-lattice>.]({{fig:lattice3d_qwen3.5-2b}}){width=100%}

![**The same facets in the top-2 plane.** Left: the ideal geometry, in which each axiom is one fixed step. Other panels: the same unsupervised PCA plane of the 13 group-like structures, one panel per axiom, with the pairs that differ only in that axiom drawn as arrows (blue; grey in the twin). Parallel arrows mean a consistent direction. Below each panel: offset consistency and its random-pair p. Bottom row: the twin. Interactive version, with an analogy playground: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-lattice>.]({{fig:lattice_axes_qwen3.5-2b}}){width=100%}

![**The direction evidence, unprojected.** Cosine between every pair of single-axiom difference vectors in the full residual space, grouped by axiom. Red diagonal blocks mean a consistent direction. Hatched cells are cross-axiom pairs that share a structure; isotropic noise alone puts these near ±0.5, so they carry no evidence. The self-cosines on the diagonal are masked. Right: offset consistency per axiom for the trained model, the trained model with the token-count direction removed, the twin and the names' character 3-grams (×), against the random-pair null. Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-cosines>.]({{fig:lattice_cosines_qwen3.5-2b}}){width=100%}

For every group-like axiom, difference vectors between structures that differ only in that axiom are more parallel than random pairs (raw p < .05):

| Axiom | Consistency | Null 95th percentile | p |
|---|---|---|---|
| Associativity | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.associative.consistency:.2f}} | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.associative.null95:.2f}} | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.associative.p:.4f}} |
| Identity | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.identity.consistency:.2f}} | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.identity.null95:.2f}} | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.identity.p:.4f}} |
| Divisibility | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.divisible.consistency:.2f}} | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.divisible.null95:.2f}} | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.divisible.p:.4f}} |
| Commutativity | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.commutative.consistency:.2f}} | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.commutative.null95:.2f}} | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.commutative.p:.4f}} |

In this model's random-init twin, the four consistencies are {{fact:twin_offset_range.qwen3.5-2b}}.

**Analogies.** Analogy completion is top-1 for {{num:mvp.lattice.qwen3.5-2b.group_like.analogy.top1:.2f}} of {{num:mvp.lattice.qwen3.5-2b.group_like.analogy.n}} parallelograms (chance {{num:mvp.lattice.qwen3.5-2b.group_like.analogy.chance_top1:.2f}}). The twin reaches {{num:mvp.lattice.qwen3.5-2b__random.group_like.analogy.top1:.2f}} and the names' character 3-grams {{num:mvp.lexical.qwen3.5-2b.group_like.analogy_top1.char3:.2f}}, so much of the analogy accuracy is lexical. So is much of the offset consistency (word-form controls below).

**Caveats.** The gender-offset positive control passes. Multiplicity across the preregistered confirmatory tests is handled by Holm correction:

{{table:holm:mvp}}

- **After correction:** {{fact:holm_axioms.qwen3.5-2b}} remain significant; {{fact:holm_axioms_not.qwen3.5-2b}} do not.
- **Across the replication models (Appendix A):** the offsets are positive for associativity in {{fact:axiom_positive.associative}}, identity in {{fact:axiom_positive.identity}}, divisibility in {{fact:axiom_positive.divisible}} and commutativity in {{fact:axiom_positive.commutative}}. The twins are weaker but not always null: raw p < .05 for commutativity in {{fact:twin_axiom_raw.commutative}}, with consistency ≈ {{num:robustness.lattice.qwen2.5-1.5b__random.group_like.offsets.commutative.consistency:.2f}} in Qwen2.5-1.5B's twin; for associativity in {{fact:twin_axiom_raw.associative}} and for divisibility in {{fact:twin_axiom_raw.divisible}}; these twins keep more of the names' word composition (§3.6). Divisibility reaches raw p < .05 in {{fact:axiom_raw.divisible}}, identity in {{fact:axiom_raw.identity}}.
**Word-form controls (audit).** The names encode the axioms. Five of the six commutativity pairs add the word "commutative". Most associativity and divisibility pairs end in "-group" on one side only (magma → semigroup, loop → group; magma → quasigroup, monoid → group). Several pairs of pairs repeat the same head-noun change with and without "commutative". A representation that knew only the spelling would therefore show consistent offsets, and it does: character 3-grams of the names pass the same random-pair test for every axiom (associativity {{num:mvp.lexical.qwen3.5-2b.group_like.offsets.char3.associative.consistency:.2f}}, identity {{num:mvp.lexical.qwen3.5-2b.group_like.offsets.char3.identity.consistency:.2f}}, divisibility {{num:mvp.lexical.qwen3.5-2b.group_like.offsets.char3.divisible.consistency:.2f}}, commutativity {{num:mvp.lexical.qwen3.5-2b.group_like.offsets.char3.commutative.consistency:.2f}}; p ≤ {{num:mvp.lexical.qwen3.5-2b.group_like.offsets.char3.divisible.p:.3f}}).

{{table:lexical_offsets:all}}

- *Commutativity is largely composition with a modifier.* For six heads, X → wooden X and X → zorbic X are about as consistent as X → commutative X; "commutative" is the most consistent of the three modifiers in {{fact:nonce_above}}. Plain composition with any modifier gives offsets of this size.

{{table:nonce:all}}

- *The commutative direction reaches "abelian group", mostly as a modifier direction.* The direction of the five pairs that add the word "commutative" predicts *abelian group − group*, which shares no word with it, in {{fact:abelian_transfer}} (cosine {{fact:abelian_range}}). Character 3-grams and a bag of words give about 0, and the token-embedding bag stays below the trained models.

{{table:abelian:all}}

- *Second independent audit (post-hoc): a matched-modifier control.* The one null pair of this test that lies closer to the "commutative" direction than *abelian group − group*, in {{fact:abelian_beaten_by_null}}, is {{fact:abelian_null_top_pairs}} (cosine {{fact:abelian_null_top_range}}), itself an "X → modifier X" pair. The nonce family, extracted with the same templates and domain, gives the matched control: *wooden group − group* and *zorbic group − group* reach {{fact:nonce_group_range}} (the larger of the two per model). *Abelian group − group* exceeds both in {{fact:abelian_beats_nonce}}, by {{fact:abelian_margin_range}}. Most of its alignment is therefore what any modifier on "group" produces; what remains is a small excess, from one pair per model and without an uncertainty estimate.

{{table:abelian_modifiers:all}}

- *Identity is lexical duplication.* Identity's two duplicated pairs (quasigroup → loop vs commutative quasigroup → commutative loop; semigroup → monoid vs commutative semigroup → commutative monoid) have cosines {{fact:dup_range.identity}}; its eight disjoint cosines average {{fact:disjoint_range.identity}}. On the 8 names without "commutative" its consistency is {{fact:sublattice_range.identity}}.
- *Associativity goes beyond word form most clearly.* It exceeds every word-form baseline and its disjoint pairs pass the null in {{fact:axiom_beyond_lexical.associative}} (divisibility: {{fact:axiom_beyond_lexical.divisible}}; identity: {{fact:axiom_beyond_lexical.identity}}; commutativity: {{fact:axiom_beyond_lexical.commutative}}). On the 8-name subset it is {{fact:sublattice_range.associative}}, above every baseline in {{fact:sublattice_beyond.associative}}, but with three pairs per model no single value is significant.

{{table:lexical_sublattice:all}}

- **Our reading:** most of the offset geometry follows from the names. The evidence for axioms as directions beyond word form is suggestive for associativity and weak for commutativity, whose generalization to "abelian group" is mostly a modifier direction.

**Lie groups and other group objects (exploratory).** A Lie group is a group that is also a smooth manifold; topological and algebraic groups are defined analogously. We tested three parallelograms:
- topological group − group ≈ topological space − set;
- Lie group − topological group ≈ smooth manifold − topological space;
- algebraic group − group ≈ algebraic variety − set.

{{table:structures:mvp}}

{{table:structures:robustness}}

{{table:structures:gemma}}

![**The group-object parallelograms clear their null, but the names' spelling is more parallel.** Left: mean cosine of the three parallelograms (for example, Lie group − topological group vs smooth manifold − topological space) for each model (blue), its twin (grey) and the names' character 3-grams (×), against the 95th percentile of each model's random-quadruple null (dark tick) and of the twin's own null (small grey tick); p values from those nulls. Right: the nearest-neighbour rank of "group" (circle) and "smooth manifold" (diamond) among the family items around "Lie group", trained vs twin (log scale). Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-groups>.]({{fig:group_objects}}){width=88%}

**Group objects: spelling-only vectors also align.**
- The parallelograms clear their null in {{fact:parallelograms}}: mean cosine {{num:mvp.structures.qwen3.5-2b.group_objects.parallelograms.cos:.2f}} in Qwen3.5-2B (p = {{num:mvp.structures.qwen3.5-2b.group_objects.parallelograms.p:.4f}}). The twins are weaker; the parallelograms pass the twin's own null in {{fact:twin_parallelograms}}, with p = {{num:robustness.structures.qwen2.5-1.5b__random.group_objects.parallelograms.p:.3f}} and {{num:robustness.structures.qwen2.5-math-1.5b__random.group_objects.parallelograms.p:.3f}}.
- Trained models place "Lie group" close to *both* parents: "group" and "smooth manifold" rank {{num:mvp.structures.qwen3.5-2b.group_objects.parent_ranks.Lie group.0}} and {{num:mvp.structures.qwen3.5-2b.group_objects.parent_ranks.Lie group.1}} among the {{num:mvp.structures.qwen3.5-2b.group_objects.pool_size}} other family items (the pooled family list includes 4 repeated `(concept, domain)` algebra entries and 1 cross-domain duplicate; deduplicating leaves these ranks virtually unchanged, [6 Dec audit](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-12-06_independent_audit.md)).
- The twins rank "group" {{fact:parent_rank_range.random_init.0}}, likely because of the shared token. They rank "smooth manifold" {{fact:parent_rank_range.random_init.1}} (trained models: {{fact:parent_rank_range.trained.1}}); Gemma is the exception, whose twin ranks it {{num:gemma.structures.gemma-4-e2b__random.group_objects.parent_ranks.Lie group.1}} and whose trained model {{num:gemma.structures.gemma-4-e2b.group_objects.parent_ranks.Lie group.1}}.
- *Audit.* Every parallelogram shares "topological" or "algebraic" on both sides, and the names' character 3-grams give a mean cosine of {{num:mvp.lexical.qwen3.5-2b.group_objects.char3.cos:.2f}} and the token-embedding bag {{num:mvp.lexical.qwen3.5-2b.group_objects.layer0_bag.cos:.2f}}, above Qwen3.5-2B's {{num:mvp.structures.qwen3.5-2b.group_objects.parallelograms.cos:.2f}}. Models whose cosine exceeds every word-form baseline: {{fact:group_objects_beyond}}. The parallelograms therefore show composition of the names, not knowledge of group objects.

{{table:lexical_group_objects:all}}

**Axiom transfer: inconclusive.**
- The commutativity direction learned on group-like pairs transfers only weakly to ring → commutative ring and division ring → field ({{num:mvp.structures.qwen3.5-2b.transfer.commutative.cos:.2f}}, p = {{num:mvp.structures.qwen3.5-2b.transfer.commutative.p:.3f}}).
- Some Qwen twins show similar values. "Commutative ring" literally contains the token "commutative", so we consider transfer not established.
- Identity transfer, from the single pair rng → ring, is null.

**Other preregistered families and later exploratory checks.**

{{table:lattice_probes:mvp}}

{{table:lattice_variants:mvp}}

- *No semantic collapse.* A non-empty associative quasigroup is a group ([Quasigroup](https://en.wikipedia.org/wiki/Quasigroup)), but the model does not place it there (models where it sits closer to "group" than to "quasigroup": {{fact:aq_collapse}}). It is {{num:mvp.lattice.qwen3.5-2b.audit2.associative_quasigroup.ratio:.1f}}× farther from "group" than from "quasigroup" (twin {{num:mvp.lattice.qwen3.5-2b__random.audit2.associative_quasigroup.ratio:.1f}}×), and its nearest neighbours are quasigroup-like. The representation follows the name's parts, not this theorem.
- *Inverse semigroup* sits next to semigroup, commutative semigroup and monoid in the trained model, which is sensible.
- *Token-count sensitivity.* Removing the token-count direction (fitted on all family items) leaves the group-like offsets intact: commutativity {{num:mvp.lattice.qwen3.5-2b.audit2.group_like_offsets.length_projected.commutative.consistency:.2f}} (p = {{num:mvp.lattice.qwen3.5-2b.audit2.group_like_offsets.length_projected.commutative.p:.4f}}), associativity {{num:mvp.lattice.qwen3.5-2b.audit2.group_like_offsets.length_projected.associative.consistency:.2f}} (p = {{num:mvp.lattice.qwen3.5-2b.audit2.group_like_offsets.length_projected.associative.p:.4f}}). Across the five models (Appendix A), after this projection the offsets stay significant before correction for associativity in {{fact:axiom_length_projected.associative}}, commutativity in {{fact:axiom_length_projected.commutative}}, divisibility in {{fact:axiom_length_projected.divisible}} and identity in {{fact:axiom_length_projected.identity}}. In Qwen3.5-2B, mean-pooling the concept's tokens gives a similar pattern, with divisibility no longer significant (table above). This is a one-direction analogue of the LDA distractor removal of [Li et al. (2024)](https://arxiv.org/abs/2410.19750).
- *Partial-operation family* (models with any axis below p = .05: {{fact:partial_any}}). The "total operation" offset (semigroupoid → semigroup, small category → monoid, groupoid → group) is {{num:mvp.lattice.qwen3.5-2b.audit2.partial_operation.offsets.total.consistency:.2f}}, below its null's 95th percentile ({{num:mvp.lattice.qwen3.5-2b.audit2.partial_operation.offsets.total.null95:.2f}}). With 6 items and 2–3 pairs per axis, the test is weak.
- *Identity transfer to lattice-like pairs* (semilattice → bounded semilattice, lattice → bounded lattice) is null too: cos = {{num:mvp.structures.qwen3.5-2b.transfer.identity_lattice.cos:.2f}}, p = {{num:mvp.structures.qwen3.5-2b.transfer.identity_lattice.p:.2f}} (models with p < .05: {{fact:identity_lattice_transfer}}).

![**A negative result: no consistent "make the operation total" direction.** Offset consistency for the partial-operation family (semigroupoid, small category, groupoid vs semigroup, monoid, group): the confirmatory model (filled), the other four models (open) and the five twins (grey), against the confirmatory model's random-pair null (grey bar: mean to 95th percentile). With 6 items and 2–3 pairs per axis the test has little power. Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-partial>.]({{fig:partial_operation}}){width=70%}

## 4.5 Secondary analyses

### H-A4: the top principal axes correlate with abstraction and with pure ↔ applied

**Ratings.** Three judge LLMs rated every math concept's abstraction from 1 to 7: IBM [Granite-4.0-micro](https://huggingface.co/ibm-granite/granite-4.0-micro), [SmolLM3-3B](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) and Phi-4-mini-instruct ([Abouelenin et al., 2025](https://arxiv.org/abs/2503.01743)), none from a model family we probe. We read each rating as the expectation over next-token digit probabilities.
- Rank agreement is moderate (mean pairwise Spearman {{num:mvp.judges.mean_pairwise_spearman:.2f}}).
- Absolute agreement is low ([Shrout & Fleiss, 1979](https://doi.org/10.1037/0033-2909.86.2.420); ICC(2,1) = {{num:mvp.judges.icc2_1:.2f}}; ICC(2,k) = {{num:mvp.judges.icc2_k:.2f}}), because the judges use the scale with different offsets.
- The least abstract concepts include "trivial group", "bar chart" and "dot plot"; the most abstract include étale cohomology, Artin stacks and generalized cohomology theories.

**Validation against Mathlib (plan; specified before computing, `docs/deviations.md`).** As an external, non-LLM measure, we matched concepts to declarations in [Mathlib4](https://github.com/leanprover-community/mathlib4) (commit `{{num:mvp.mathlib.mathlib_rev}}`).
- *Matching.* First through Mathlib's curated English-name maps (`docs/overview.yaml`, `docs/undergrad.yaml`), then through exact CamelCase names for multi-word concepts ("compact space" → `CompactSpace`). We independently compared every candidate with its pinned glossary sense and Lean declaration. The [row-level crosswalk](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-11-26_scientific_audit.md) records exclusions and their reasons.
- *Depth.* Longest chain of Mathlib imports below the defining module, in an inventory of {{num:mvp.mathlib.n_modules}} modules. The independent header scan handles comments on module commands. This corrected the absolute depths of {{num:mvp.science.mathlib.depth_disagreements}} original candidates. The scatter and estimates use the checked depths.
- *Reviewed estimate.* The original {{num:mvp.science.mathlib.original_n}} name matches gave ρ = {{num:mvp.science.mathlib.original_rho:.3f}} (original 95% CI [{{num:mvp.science.mathlib.original_ci.0:.3f}}, {{num:mvp.science.mathlib.original_ci.1:.3f}}]). Retaining {{num:mvp.mathlib.n_matched}} sense matches gave ρ = {{num:mvp.mathlib.rho_mean_rating_depth:.3f}}, with a concept-bootstrap 95% CI of [{{num:mvp.mathlib.ci95.0:.3f}}, {{num:mvp.mathlib.ci95.1:.3f}}]. Retaining the module-level `Schwarz lemma` entry (`Mathlib.Analysis.Complex.Schwarz`, which proves both parts of the lemma in the same file, parallel to the retained module-level `simply connected` entry) shifts the reviewed estimate to ρ = 0.468 on n = 33 concepts (Δ = −0.039; [6 Dec audit](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-12-06_independent_audit.md)). The target is module import depth, a software dependency measure.
- *Caveat.* Only {{num:mvp.mathlib.n_matched}} of {{num:mvp.mathlib.n_math_concepts}} concepts could be matched, and coverage is uneven across fields (table below). The judges also differ: the correlation is larger for Phi-4-mini (ρ = {{num:mvp.mathlib.rho_per_judge.microsoft/Phi-4-mini-instruct:.2f}}) than for SmolLM3 (ρ = {{num:mvp.mathlib.rho_per_judge.HuggingFaceTB/SmolLM3-3B:.2f}}).

{{table:mathlib:mvp}}

![**The top axis of the math-concept cloud correlates with judged abstraction.** Left and middle: PC1 × PC2 of the {{num:mvp.map_fields.qwen3.5-2b.math_primary.n}} primary concepts, both residualized on frequency and token count exactly as in the statistic. Left is coloured by judge abstraction, with the most and least abstract concepts labelled; middle is coloured pure/applied. The PC signs are flipped for display so that abstract and applied point right and up. Right: mean judge rating vs Mathlib import depth for the matched concepts. Interactive version: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/#fig-abstraction>.]({{fig:abstraction_qwen3.5-2b}}){width=100%}

**Axes.** We take the principal components of the centred math-concept cloud and residualize both the PC scores and the labels on word frequency and token count. The top principal component then correlates with abstraction (ρ = {{num:mvp.axes.qwen3.5-2b.pcs.0.rho_abstraction:.2f}}), and the second with the pure/applied label (ρ = {{num:mvp.axes.qwen3.5-2b.pcs.1.rho_applied:.2f}}). In the twin these correlations are {{num:mvp.axes.qwen3.5-2b__random.pcs.0.rho_abstraction:.2f}} and {{num:mvp.axes.qwen3.5-2b__random.pcs.1.rho_applied:.2f}}. A 5-fold cross-validated linear readout predicts abstraction with ρ = {{num:mvp.axes.qwen3.5-2b.cv_ridge_rho_abstraction:.2f}}, against {{num:mvp.axes.qwen3.5-2b__random.cv_ridge_rho_abstraction:.2f}} in the twin (the archived readout uses unshuffled field-ordered folds and whole-sample target residualization; shuffled fold-wise confound regression gives ρ = 0.740, [6 Dec audit](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-12-06_independent_audit.md)). We also partialled out pretraining-scale frequency: [infini-gram](https://infini-gram.readthedocs.io/en/latest/api.html) counts in Dolma v1.7 ([Liu et al., 2024](https://arxiv.org/abs/2401.17377); index `v4_dolma-v1_7_llama`; corpus: [Soldaini et al., 2024](https://arxiv.org/abs/2402.00159)), which correlate ρ = {{num:mvp.baselines.infinigram.rho_zipf_vs_log_count:.2f}} with wordfreq. The axes are essentially unchanged: PC1 ↔ abstraction ρ = {{num:mvp.axes.qwen3.5-2b.pcs_with_infinigram.0.rho_abstraction:.2f}}, PC2 ↔ applied ρ = {{num:mvp.axes.qwen3.5-2b.pcs_with_infinigram.1.rho_applied:.2f}}. Treating pure/applied as a field label gives exact PC2 p = {{num:mvp.science.checkpoints.qwen3.5-2b.applied_labels.pc_specific_exact_p.1:.4f}} and p = {{num:mvp.science.checkpoints.qwen3.5-2b.applied_labels.max_five_pc_p.1:.4f}} allowing selection among five PCs.

**Interpretation.** In this model, the largest axis of variation among mathematical concepts covaries with the judges’ abstraction ratings: PC1 holds {{num:mvp.axes.qwen3.5-2b.explained_var.0:.1%}} of the variance, and ρ = {{num:mvp.axes.qwen3.5-2b.pcs.0.rho_abstraction:.2f}} describes a rank association (abstraction also correlates with PC2, PC3 and PC5, |ρ| {{num:mvp.axes.qwen3.5-2b.pcs.2.rho_abstraction:.2f}} to {{num:mvp.axes.qwen3.5-2b.pcs.1.rho_abstraction:.2f}}). PC signs are arbitrary, so only the size of each ρ is meaningful. This is a correlational, model-rated finding: abstraction ratings come from LLM judges, not humans.

### Causal test of chain geometry: inconclusive

The causal test is a plan item, not part of `docs/prereg.md`; its gate, fixed before the test ran (`docs/deviations.md`), requires baseline accuracy ≥ 0.70 on "which is more general, a A or a B?". The noise subspace is fitted on the other chain items, not on the tested pair, and compared with random subspaces of the same size, because a subspace can look causally relevant by accident ([Makelov et al., 2023](https://arxiv.org/abs/2311.17030)). Candidate scores sum token log probabilities, so unequal answer lengths can affect the gate and the measured accuracy. The two candidate continuations received independent Gaussian draws from the same subspace at the same scale. The saved scores cannot reconstruct a comparison under one shared perturbation.
- **Ring chain:** it failed the gate (accuracy {{num:mvp.causal.qwen3.5-2b.ring_chain.baseline_acc:.3f}}), so no intervention was run.
- **Space chain:** it passed ({{num:mvp.causal.qwen3.5-2b.space_chain.baseline_acc:.3f}}).

At noise scale s = 4, noise injected into the chain's 2-D subspace lowered accuracy to {{num:mvp.causal.qwen3.5-2b.space_chain.scales.4.0.acc_chain_subspace:.3f}}. Noise in random 2-D subspaces gave a mean of {{num:mvp.causal.qwen3.5-2b.space_chain.scales.4.0.acc_random_subspace_mean:.3f}}. At s = 2 the values were {{num:mvp.causal.qwen3.5-2b.space_chain.scales.2.0.acc_chain_subspace:.3f}} and {{num:mvp.causal.qwen3.5-2b.space_chain.scales.2.0.acc_random_subspace_mean:.3f}}; at s = 1, chain-subspace noise hurt *less* than random noise ({{num:mvp.causal.qwen3.5-2b.space_chain.scales.1.0.acc_chain_subspace:.3f}} vs {{num:mvp.causal.qwen3.5-2b.space_chain.scales.1.0.acc_random_subspace_mean:.3f}}). At the two larger scales the direction matches the prediction, but the effect is small and five random draws cannot establish significance. We report it as inconclusive.

### SAE features (exploratory)

At block {{num:mvp.sae.qwen3.5-2b.sae_block}}, we encoded the template-averaged residuals with the official Qwen-Scope TopK SAE (k = 50; k-sparse autoencoders as in [Gao et al., 2024](https://arxiv.org/abs/2406.04093)). We keep the top 50 pre-activations and apply a ReLU to them, as in Gao et al.'s reference code; the Qwen-Scope card's snippet keeps them without one, so the two differ only where a kept pre-activation is negative (none were negative here: `mean_active = 50.0` across all items, [`results/mvp/sae.json`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/results/mvp/sae.json)).
- **Graded map:** the SAE code preserves the field map only weakly (ρ = {{num:mvp.sae.qwen3.5-2b.math.rsa_sae:.2f}}, against {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.trained:.2f}} for the dense residual).
- **Clustering:** field clustering is largely preserved (LOO accuracy {{num:mvp.sae.qwen3.5-2b.math.loo_acc_sae:.2f}}).
- **Field-selective features.** In Qwen3.5-2B, {{fact:sae_example.game_theory}}. We chose the feature with the largest difference in mean activation between those groups. Firing means a positive code value. The counts describe the concepts used to select the feature. [Saved feature scores](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/results/mvp/sae.json) · [Selection and scoring](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/src/mathgeom/analyses/sae.py).
- **Feature sets:** {{num:mvp.sae.qwen3.5-2b.features_math_only}} features fire only on math concepts, {{num:mvp.sae.qwen3.5-2b.features_control_only}} only on control concepts, and {{num:mvp.sae.qwen3.5-2b.features_shared}} on both. The sample sizes are unequal, so this is only suggestive of the "math lobe" of [Li et al. (2024)](https://arxiv.org/abs/2410.19750).


# 5 Discussion

**Axiom offsets.** The offsets of group-like structures behave like the man → woman offset of word embeddings ([Mikolov, Yih & Zweig, 2013](https://aclanthology.org/N13-1090/)), and like those offsets they mix structure with word form ([Linzen, 2016](https://aclanthology.org/W16-2503/)). With simple additive composition, "modifier + noun" is a fixed vector by construction ([Mitchell & Lapata, 2010](https://doi.org/10.1111/j.1551-6709.2010.01106.x)), and the models compose "wooden" and "zorbic" about as consistently as "commutative". What survives the word-form controls is narrower: an associativity direction above every spelling baseline, and a commutativity direction that also points from "group" to "abelian group", though only a little more than a nonce modifier on "group" does. One divergence between naming and definition is that "associative quasigroup" stays with the quasigroups, although a non-empty one is a group. Whether the model uses these directions in reasoning, for example to decide that a monoid with inverses is a group, needs causal tests, which we did not run for the axioms (§6).

**The field map.** All five checkpoint-specific maps covary with cross-listing on the same glossary sample at the primary layer. The pattern varies with depth. For example, Gemma is at or below the layer curve’s null threshold in {{fact:below_null_runs.gemma-4-e2b}} (§4.1). Field granularity differs between the mathematical and non-mathematical controls. The data cannot identify which parts of pretraining produced the association. Co-occurrence is a possible account. [Karkada et al. (2026)](https://arxiv.org/abs/2602.15029).

**Controls for concept geometry.** A random-init twin controls for architecture and tokenization, but not for word form: it can scramble even exact word composition (strongly in the Qwen3.5 twins, hardly in Gemma's), so a trained model can "beat the twin" with geometry that any spelling-based representation would show. Spelling-only baselines and nonce controls are cheap and should accompany studies of concept geometry, especially for multi-word names that encode their own structure, as mathematical names often do.

**Angles.** The line template fit the saved angle distances better in every trained checkpoint. The motivation for looking beyond the leading plane came from a study of integer representations that found a linear coordinate and several periodic components. An angle phrase could in principle contain both. Our post-hoc search covered the coordinate planes of the first five PCs and leaves other subspaces unresolved. [Kantamneni & Tegmark (2025)](https://arxiv.org/abs/2502.00873).

# 6 Limitations

- **Concept sample.** Glossary terms are a convenience sample. Field labels come from one glossary per term. The frozen flag rules let through {{num:mvp.recheck.n_named}} eponyms and non-concepts and {{num:mvp.recheck.n_compound}} concepts with their field's root inside a compound (second independent audit, §4.1); H-A1 holds without them in {{fact:strict_ha1.strict}}, but the published primary set still contains them.
- **Ground truth.** Ochiai cross-listing is one operationalization of field relatedness, and two fields are matched to broader arXiv categories: graph theory to math.CO (all of combinatorics) and game theory to cs.GT. The space chain is a chain only if "regular" and "normal" include T1 (T3 and T4, as in Munkres, §31); the prompts use the plain words.
- **Read point.** A single read-out: last token, averaged over templates. Template wording affects absolute values, though split-half reliability is high.
- **Model size.** The Qwen models have at most 1.9B text parameters and Gemma-4-E2B 2.3B effective parameters, because of the 8 GB GPU.
- **Positive control.** It passed only under post-hoc statistics. In the plane where its loop closes, it holds for days in {{fact:closes_top2.days}} and for months in {{fact:closes_lower_plane.months}}.
- **Family size.** Families are small (n = 5–13), so shape claims rest on permutation tests with limited resolution.
- **Word form.** Our preregistered control, the random-init twin, did not control the spelling of names; the audit's word-form baselines do, post-hoc. Lexical cues beyond character 3-grams, bags of words and context-free token embeddings are not ruled out.
- **Twin seeds.** Five random draws for the confirmatory model's twin; one for each other model.
- **Specificity.** The non-math control fields are whole sciences; a granularity-matched control was not run.
- **Bootstrap intervals.** Concept resampling duplicates concepts and pulls resampled field ρ toward zero, so the preregistered percentile intervals sit below the point estimates; BCa intervals are reported next to them (§4.1). The bias works against H-A1 and cancels in the H-A3 contrast.
- **Ridge penalty.** The preregistered α = 10 is not scale-invariant, so the leave-one-out order test has different power in different models (§4.3).
- **Correlation, not mechanism.** Every test except the noise-injection test on the chains (§4.5) is correlational, including the axiom offsets (§4.4).
- **Abstraction ground truth.** Abstraction ratings come from LLM judges. Their validation against Mathlib import depth rests on only {{num:mvp.mathlib.n_matched}} of {{num:mvp.mathlib.n_math_concepts}} concepts that could be matched to Mathlib, and import depth also differs systematically between areas of Mathlib.
- **Implementation sensitivities.** An independent audit ([6 December 2026](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-12-06_independent_audit.md)) quantified six minor statistical and curation sensitivities in the frozen pipeline — with-replacement random-pair sampling in `offsets.py`, unstratified delete-one jackknife in `bootstrap.py`, unshuffled whole-sample target residualization in `phase_axes` CV ridge, 4 duplicate family entries in `phase_structures`, uncentered Gaussian draws in `phase_hierarchy`, and module-level inclusion of `Schwarz lemma` in `configs/mathlib_review.tsv` — and confirmed none reverses any headline conclusion.
- **Not run.** Three planned items were not run; reasons are in [`docs/deviations.md`](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/docs/deviations.md):
  - Qwen3.5-4B in 8-bit, whose random-init twin cannot be held in 8 GB;
  - the optional OctoThinker pair;
  - persistent homology, since no family has ≥30 points.
- **Baseline scope.** The fastText and Qwen3-Embedding baselines, SMDS and the template variants were run for the confirmatory model only; the audit's word-form baselines cover all five models.

# 7 Conclusion

The primary field map survives reconstruction from cached activations and categories. The fixed space sequence meets its order rule. The ring sequence is sensitive to multiplicity and to shared head nouns. Axiom offsets are measurable on these profiles and also occur in spelling-only representations. The angle prediction failed alongside both calendar controls. The two Qwen2.5 checkpoints do not resolve a training advantage. The study establishes associations on these items and checkpoints. [Independent evidence and hypothesis decisions, 26 November 2026](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-11-26_scientific_audit.md) · [Independent fact-check & statistical audit, 6 December 2026](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/master/reports/reviews/2026-12-06_independent_audit.md).

# References

Every source cited in the text, with the identifier we checked (arXiv, Crossref, PubMed, Zenodo or JSTOR; rechecked 2026-12-06):

- Abouelenin, A. et al. (2025). Phi-4-Mini Technical Report: Compact yet Powerful Multimodal Language Models via Mixture-of-LoRAs. [arXiv:2503.01743](https://arxiv.org/abs/2503.01743)
- Anderson, M. J. & Legendre, P. (1999). An empirical comparison of permutation methods for tests of partial regression coefficients in a linear model. *J. Stat. Comput. Simul.* 62. [doi:10.1080/00949659908811936](https://doi.org/10.1080/00949659908811936)
- Berger, R. L. (1982). Multiparameter hypothesis testing and acceptance sampling. *Technometrics* 24:295–300 (intersection-union test, used for the chain conjunction). [doi:10.1080/00401706.1982.10487790](https://doi.org/10.1080/00401706.1982.10487790)
- Berlioz, L. (2021). ArGoT: A Glossary of Terms extracted from the arXiv. *EPTCS* 342:14–21. [arXiv:2109.02801](https://arxiv.org/abs/2109.02801)
- Brown, W. (1910). Some experimental results in the correlation of mental abilities. *British Journal of Psychology* 3(3):296–322. [doi:10.1111/j.2044-8295.1910.tb00207.x](https://doi.org/10.1111/j.2044-8295.1910.tb00207.x)
- Crans, A. S. (2004). *Lie 2-Algebras* (PhD thesis, UC Riverside; §3.1.1 Def. 55 for shelves, racks, spindles, quandles and keis). [arXiv:math/0409602](https://arxiv.org/abs/math/0409602)
- Deng, B. et al. (2026). Qwen-Scope: Turning Sparse Features into Development Tools for Large Language Models. [arXiv:2605.11887](https://arxiv.org/abs/2605.11887)
- Diaconis, P., Goel, S. & Holmes, S. (2008). Horseshoes in multidimensional scaling and local kernel methods. *Ann. Appl. Stat.* 2(3). [arXiv:0811.1477](https://arxiv.org/abs/0811.1477)
- Efron, B. (1987). Better bootstrap confidence intervals. *J. Am. Stat. Assoc.* 82(397):171–185 (BCa intervals). [doi:10.1080/01621459.1987.10478410](https://doi.org/10.1080/01621459.1987.10478410)
- Engels, J., Michaud, E. J., Liao, I., Gurnee, W. & Tegmark, M. (2024). Not All Language Model Features Are One-Dimensionally Linear. ICLR 2025. [arXiv:2405.14860](https://arxiv.org/abs/2405.14860) (v3)
- Freedman, D. & Lane, D. (1983). A nonstochastic interpretation of reported significance levels. *J. Bus. Econ. Stat.* 1:292–298. [doi:10.1080/07350015.1983.10509354](https://doi.org/10.1080/07350015.1983.10509354)
- Gao, L. et al. (2024). Scaling and evaluating sparse autoencoders. [arXiv:2406.04093](https://arxiv.org/abs/2406.04093)
- Gemma Team (2026). Gemma 4 Technical Report. [arXiv:2607.02770](https://arxiv.org/abs/2607.02770)
- Golechha, S., Bushnaq, L., Ong, E., Kayal, N. & Schoots, N. (2025). Intricacies of Feature Geometry in Large Language Models. ICLR 2025 blog track. [iclr.cc/virtual/2025/poster/31349](https://iclr.cc/virtual/2025/poster/31349)
- Gotti, F. *Intro to Lattices*, Lecture 37, Combinatorial Analysis (MIT). [PDF](https://math.mit.edu/~fgotti/docs/Courses/C.%20Combinatorial%20Analysis/37.%20Intro%20to%20Lattices/Intro%20to%20Lattices.pdf)
- Guillot, G. & Rousset, F. (2013). Dismantling the Mantel tests. *Methods Ecol. Evol.* 4. [doi:10.1111/2041-210X.12018](https://doi.org/10.1111/2041-210X.12018)
- Gurnee, W. & Tegmark, M. (2023). Language Models Represent Space and Time. [arXiv:2310.02207](https://arxiv.org/abs/2310.02207)
- Hall, P. & Wilson, S. R. (1991). Two guidelines for bootstrap hypothesis testing. *Biometrics* 47(2):757–762. [doi:10.2307/2532163](https://doi.org/10.2307/2532163)
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scand. J. Stat.* 6(2):65–70. [JSTOR 4615733](https://www.jstor.org/stable/4615733)
- Kantamneni, S. & Tegmark, M. (2025). Language Models Use Trigonometry to Do Addition. [arXiv:2502.00873](https://arxiv.org/abs/2502.00873)
- Karkada, D., Korchinski, D. J., Nava, A., Wyart, M. & Bahri, Y. (2026). Symmetry in language statistics shapes the geometry of model representations. ICML 2026. [arXiv:2602.15029](https://arxiv.org/abs/2602.15029)
- Khrulkov, V., Mirvakhabova, L., Ustinova, E., Oseledets, I. & Lempitsky, V. (2019). Hyperbolic Image Embeddings (relative Gromov δ). [arXiv:1904.02239](https://arxiv.org/abs/1904.02239)
- Kriegeskorte, N., Mur, M. & Bandettini, P. (2008). Representational similarity analysis: connecting the branches of systems neuroscience. *Front. Syst. Neurosci.* 2:4. [doi:10.3389/neuro.06.004.2008](https://doi.org/10.3389/neuro.06.004.2008)
- Kruskal, J. B. (1964). Multidimensional scaling by optimizing goodness of fit to a nonmetric hypothesis. *Psychometrika* 29:1–27 (multidimensional scaling and stress). [doi:10.1007/BF02289565](https://doi.org/10.1007/BF02289565)
- Kvinge, H. et al. (2025). Probing the Limits of Mathematical World Models in LLMs. ICML 2025 workshop *Assessing World Models*. [icml.cc/virtual/2025/49128](https://icml.cc/virtual/2025/49128); [OpenReview](https://openreview.net/forum?id=aMaSHy8IgK)
- Lei, G. & Cooper, S. J. (2025). Layerwise Recall and the Geometry of Interwoven Knowledge in LLMs. [arXiv:2502.10871](https://arxiv.org/abs/2502.10871)
- Li, Y., Michaud, E. J., Baek, D. D., Engels, J., Sun, X. & Tegmark, M. (2024). The Geometry of Concepts: Sparse Autoencoder Feature Structure. *Entropy* 27(4):344 (2025), [doi:10.3390/e27040344](https://doi.org/10.3390/e27040344). [arXiv:2410.19750](https://arxiv.org/abs/2410.19750)
- Linzen, T. (2016). Issues in evaluating semantic spaces using word analogies. *Proc. 1st Workshop on Evaluating Vector-Space Representations for NLP (RepEval)*, 13–18. [aclanthology.org/W16-2503](https://aclanthology.org/W16-2503/)
- Liu, J., Min, S., Zettlemoyer, L., Choi, Y. & Hajishirzi, H. (2024). Infini-gram: Scaling Unbounded n-gram Language Models to a Trillion Tokens. [arXiv:2401.17377](https://arxiv.org/abs/2401.17377)
- Makelov, A., Lange, G. & Nanda, N. (2023). Is This the Subspace You Are Looking for? An Interpretability Illusion for Subspace Activation Patching. [arXiv:2311.17030](https://arxiv.org/abs/2311.17030)
- Mantel, N. (1967). The detection of disease clustering and a generalized regression approach. *Cancer Res.* 27(2):209–220. [PMID 6018555](https://pubmed.ncbi.nlm.nih.gov/6018555/)
- Mathematics Subject Classification 2020 (MSC2020). <https://msc2020.org/>
- Mikolov, T., Yih, W. & Zweig, G. (2013). Linguistic Regularities in Continuous Space Word Representations. NAACL-HLT 2013. [aclanthology.org/N13-1090](https://aclanthology.org/N13-1090/)
- Mikolov, T., Grave, E., Bojanowski, P., Puhrsch, C. & Joulin, A. (2018). Advances in Pre-Training Distributed Word Representations (fastText vectors). [arXiv:1712.09405](https://arxiv.org/abs/1712.09405)
- Mitchell, J. & Lapata, M. (2010). Composition in distributional models of semantics. *Cognitive Science* 34(8):1388–1429. [doi:10.1111/j.1551-6709.2010.01106.x](https://doi.org/10.1111/j.1551-6709.2010.01106.x)
- Modell, A., Rubin-Delanchy, P. & Whiteley, N. (2025). The Origins of Representation Manifolds in Large Language Models. [arXiv:2505.18235](https://arxiv.org/abs/2505.18235)
- Mu, J. & Viswanath, P. (2018). All-but-the-Top: Simple and Effective Postprocessing for Word Representations. ICLR 2018 (arXiv v1–v2 also list S. Bhat). [arXiv:1702.01417](https://arxiv.org/abs/1702.01417); [OpenReview](https://openreview.net/forum?id=HkuGJ3kCb)
- Munkres, J. R. (2000). *Topology*, 2nd ed., §31 (regular and normal spaces assume one-point sets closed). [Open Library](https://openlibrary.org/isbn/0131816292)
- Ochiai, A. (1957). Zoogeographical studies on the soleoid fishes found in Japan and its neighbouring regions-II. *Nippon Suisan Gakkaishi* 22(9):526–530 (the coefficient is credited there to Otsuka). [doi:10.2331/suisan.22.526](https://doi.org/10.2331/suisan.22.526)
- Park, K., Choe, Y. J., Jiang, Y. & Veitch, V. (2024). The Geometry of Categorical and Hierarchical Concepts in Large Language Models. [arXiv:2406.01506](https://arxiv.org/abs/2406.01506)
- Phipson, B. & Smyth, G. K. (2010). Permutation P-values should never be zero: calculating exact P-values when permutations are randomly drawn. *Stat. Appl. Genet. Mol. Biol.* 9(1):Article 39. [doi:10.2202/1544-6115.1585](https://doi.org/10.2202/1544-6115.1585)
- Qwen Team (2024). Qwen2.5 Technical Report. [arXiv:2412.15115](https://arxiv.org/abs/2412.15115)
- Qwen Team (2026). Qwen3.5: Towards Native Multimodal Agents (blog). <https://qwen.ai/blog?id=qwen3.5>
- Robinson, W. S. (1951). A method for chronologically ordering archaeological deposits. *American Antiquity* 16(4):293–301. [doi:10.2307/276978](https://doi.org/10.2307/276978)
- Shrout, P. E. & Fleiss, J. L. (1979). Intraclass correlations: uses in assessing rater reliability. *Psychol. Bull.* 86:420–428. [doi:10.1037/0033-2909.86.2.420](https://doi.org/10.1037/0033-2909.86.2.420)
- Smouse, P. E., Long, J. C. & Sokal, R. R. (1986). Multiple regression and correlation extensions of the Mantel test of matrix correspondence. *Systematic Zoology* 35(4):627–632 (partial Mantel test). [doi:10.2307/2413122](https://doi.org/10.2307/2413122)
- Snoek, L., Miletić, S. & Scholte, H. S. (2019). How to control for confounds in decoding analyses of neuroimaging data. *NeuroImage* 184. [doi:10.1016/j.neuroimage.2018.09.074](https://doi.org/10.1016/j.neuroimage.2018.09.074)
- Sokal, R. R. & Michener, C. D. (1958). A statistical method for evaluating systematic relationships. *Univ. Kansas Sci. Bull.* 38:1409–1438 (UPGMA). [Biodiversity Heritage Library](https://www.biodiversitylibrary.org/item/23745)
- Sokal, R. R. & Rohlf, F. J. (1962). The comparison of dendrograms by objective methods. *Taxon* 11. [doi:10.2307/1217208](https://doi.org/10.2307/1217208)
- Soldaini, L. et al. (2024). Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research. [arXiv:2402.00159](https://arxiv.org/abs/2402.00159)
- Spearman, C. (1910). Correlation calculated from faulty data. *British Journal of Psychology* 3(3):271–295. [doi:10.1111/j.2044-8295.1910.tb00206.x](https://doi.org/10.1111/j.2044-8295.1910.tb00206.x)
- Speer, R. (2022). `rspeer/wordfreq`: v3.0 (v3.0.2). Zenodo. [doi:10.5281/zenodo.7199437](https://doi.org/10.5281/zenodo.7199437)
- Tiblias, F., Bigoulaeva, I., Niu, J., Balloccu, S. & Gurevych, I. (2025). Hypothesis-Driven Feature Manifold Analysis in LLMs via Supervised Multi-Dimensional Scaling (v1: "Shape Happens"). *TMLR* 2026. [arXiv:2510.01025](https://arxiv.org/abs/2510.01025)
- Timkey, W. & van Schijndel, M. (2021). All Bark and No Bite: Rogue Dimensions in Transformer Language Models Obscure Representational Quality. [arXiv:2109.04404](https://arxiv.org/abs/2109.04404)
- Wikipedia contributors. *Magma (algebra)*, its group-like structures table ([Template:Group-like structures, revision 1372036401](https://en.wikipedia.org/w/index.php?title=Template:Group-like_structures&oldid=1372036401)) and *[Quasigroup](https://en.wikipedia.org/wiki/Quasigroup)* ("a nonempty associative quasigroup is a group").
- Yang, A. et al. (2024). Qwen2.5-Math Technical Report: Toward Mathematical Expert Model via Self-Improvement. [arXiv:2409.12122](https://arxiv.org/abs/2409.12122)
- Zhang, Y. et al. (2025). Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models. [arXiv:2506.05176](https://arxiv.org/abs/2506.05176)
- Models and data: [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base), [Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base), [Qwen2.5-1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B), [Qwen2.5-Math-1.5B](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B), [Gemma-4-E2B](https://huggingface.co/google/gemma-4-E2B), [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B), the judges [granite-4.0-micro](https://huggingface.co/ibm-granite/granite-4.0-micro), [SmolLM3-3B](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) and [Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct); the arXiv metadata mirror [`librarian-bots/arxiv-metadata-snapshot`](https://huggingface.co/datasets/librarian-bots/arxiv-metadata-snapshot) (CC0); [Mathlib4](https://github.com/leanprover-community/mathlib4).

Code, data, preregistration and every number: <https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms>. Interactive explorer: <https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/>. Data and activations: <https://huggingface.co/datasets/BurnyCoder/geometry-of-mathematics-in-llms>.

<a name="appendix-a-replication-of-lattices-and-shapes"></a>

# Appendix A: Axiom profiles and shapes across checkpoints

**Qwen3.5-0.8B, Qwen2.5-1.5B and Qwen2.5-Math-1.5B**, each with its twin:

{{table:lattice:robustness}}

{{table:lattice_probes:robustness}}

{{table:lattice_variants:robustness}}

{{table:shapes:robustness}}

{{table:cycles:robustness}}

{{table:chain_frequency:robustness}}

**Gemma-4-E2B** with its twin:

{{table:lattice:gemma}}

{{table:lattice_probes:gemma}}

{{table:lattice_variants:gemma}}

{{table:shapes:gemma}}

{{table:cycles:gemma}}

**Structure beyond the number reference, every model** (partial RDM regression; anticonservative when the nuisance is only a proxy, §3.5, so the twins' small p-values are expected):

{{table:beyond_reference:robustness}}

{{table:beyond_reference:gemma}}

{{table:chain_frequency:gemma}}

**Word-form baselines on the ordered families** (audit; the token-embedding bag uses Qwen3.5-2B's embeddings):

{{table:lexical_chains:mvp}}

**Leave-one-out order with 10,000 permutations: the preregistered α = 10 and a scale-relative α** (audit, sensitivity):

{{table:loo_alpha:mvp}}

{{table:loo_alpha:robustness}}

{{table:loo_alpha:gemma}}

Matched 4-field clustering in Gemma-4-E2B:
- math subsets: mean {{num:gemma.posthoc.gemma-4-e2b.matched_clustering.math_subsets_mean:.3f}};
- control fields: {{num:gemma.posthoc.gemma-4-e2b.matched_clustering.control_acc:.3f}}.

# Appendix B: Deviations from the preregistration

See `docs/deviations.md`. Every post-hoc statistic in this paper is labelled post-hoc. The two post-hoc addenda, each committed before its analyses ran, are `reports/prereg_addendum_3d.md` (cycles beyond PC1–2) and `reports/prereg_addendum_lexical.md` (the independent audit).

# AI statement

The original codebase and manuscript were written with Claude Code from Libor Burian’s specification. The [original author statement](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/blob/43dcda70a7f6093e946fbc975c88cd65a7d12e5f/paper/paper.md#ai-statement) identifies the model as Claude Opus 5.5. Codex wrote the November 2026 independent verification code and revised the paper from his audit specification. Antigravity carried out the December 2026 independent fact-check, citation, UI, and statistical sensitivity audit and applied the corresponding updates to the codebase and paper from Libor Burian’s specification. Human cleanup and rewriting are in progress.

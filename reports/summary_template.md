# Summary of all experiments

*This file is generated from `reports/summary_template.md` by `python run.py paper`. Every statistic and every count of models comes from `results/*/*.json`; repository creation dates come from the Hugging Face API (a repository can be created before its public release), and sizes from the model cards, the checkpoints' safetensors headers (text-only sizes exclude the vision tower and Qwen3.5's multi-token-prediction head) and the extraction logs. For what we tried, why, and what went wrong, see [`experiments.md`](experiments.md).*

[Independent fact-check & statistical audit (6 Dec 2026)](reviews/2026-12-06_independent_audit.md) · [Independent review and model-free reproduction instructions (26 Nov 2026)](reviews/2026-11-26_scientific_audit.md)

## In plain words

LLMs store words as long lists of numbers (vectors), and related ideas end up near each other. Earlier work ([Engels et al. 2024](https://arxiv.org/abs/2405.14860)) found that the days of the week sit on a *circle* inside an LLM. We asked whether mathematics has a shape too. After the main results, an independent check (an "audit") asked a question we had missed: could each pattern come just from how the names are spelled? We list the results in the order of how well they survive that check; our main prediction written down in advance was the map of fields (question 1).

1. **Do math fields form a map?** Yes, moderately (ρ ≈ {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.trained:.1f}}). Fields that mathematicians often combine on arXiv tend to sit closer together in the model. For example, probability's nearest field is numerical analysis in {{fact:nearest_field.probability_statistics.numerical_analysis}}, and numerical analysis is also among its three nearest on arXiv ({{fact:arxiv_neighbours.probability_statistics.3}}). The match is far from perfect: on arXiv, algebraic geometry's nearest fields are {{fact:arxiv_neighbours.algebraic_geometry.2}}, but its nearest field is set theory & logic in {{fact:nearest_field.algebraic_geometry.set_theory_logic}}. A copy of the same network with random, untrained weights shows no such map, and neither do the letters of the concept names; the model's own input vectors of the names' tokens, without context, show only a weak one, so the map is mostly built by the trained model reading the names in context. Comparing the released math-specialized checkpoint (`Qwen2.5-Math-1.5B`, continued-pretrained on over a trillion math tokens; [Qwen2.5-Math report](https://arxiv.org/abs/2409.12122)) with its base checkpoint (`Qwen2.5-1.5B`) showed **no** detectable sharpening of the map ([`compare.json`](../results/robustness/compare.json)). Whether the map is special to mathematics is still open: our comparison topics (biology, chemistry, geology, astronomy) cluster even more cleanly, but they are whole sciences, which are easier to tell apart than parts of one science.
2. **Do ordered families have shapes?** Partly.
   - The sequence from T0 space to Hilbert space is laid out in order. It combines separation properties with added structure, including the choice of a compatible metric. The full pre-registered test holds in {{fact:chain_ordered.space_chain}}, and the order also holds inside its parts (for example metric space → normed space → Banach space → Hilbert space, in {{fact:space_block.1}}).
   - "rng ⊃ ring ⊃ … ⊃ field ⊃ algebraically closed field" passes the same test in {{fact:chain_ordered.ring_chain}}, but the check shows a shortcut: its names end in "rng", "ring", "domain" or "field", in that order, and simply grouping items by that last word already passes the test often. Among the six names ending in "domain", the order holds in {{fact:ring_within}}. So we do not count it as shown. The confirmatory ring-chain Holm value is {{num:mvp.science.multiplicity.ring_chain.published:.4f}} in the published calculation and {{num:mvp.science.multiplicity.ring_chain.reserved:.4f}} when H-A1 keeps its slot without bootstrap rejection credit.
   - Days go round in order in the two most important directions in {{fact:top2_cycle_perfect.days}}, months in {{fact:top2_cycle_perfect.months}}. A stricter test, which also needs the loop to close, finds a closed days loop in {{fact:closes_top2.days}} and a closed months loop (in other directions) in {{fact:closes_lower_plane.months}}. Our pre-registered test for circles, which uses all directions at once, failed.
   - **Angle prediction and calendar controls.** The preregistered full-space angle rule failed in every trained checkpoint. Weekdays and months also failed their full-space positive control in every trained checkpoint. A circle would put 330° next to 0°. Instead the distances fit their straight numerical order better. The untrained twins pass the two thresholds on angle phrases even though their bare numerals fit the circle template better than the line. A circular angle component in another subspace remains unresolved.
3. **Are axioms directions?** Names alone produce several of these effects. Each class label specifies which of the four rules it requires, so we compared pairs of structures that differ in exactly one rule and drew the change as an arrow. Same-rule arrows are more parallel than random ones, and the untrained copy shows no such pattern. But the names carry the rules: "commutative monoid" is "monoid" with one extra word. Counting the letter triples of the names, with no model at all, gives arrows that are just as parallel, and adding an unrelated word ("wooden monoid") or a made-up one ("zorbic monoid") gives about as parallel arrows as adding "commutative". Two hints of more than spelling remain: "adding associativity" beats every spelling-only version in {{fact:axiom_beyond_lexical.associative}}, and the "commutative" arrow also points from "group" to "abelian group", which share no word with it, in {{fact:abelian_transfer}} — though a nonce modifier on the same head ("zorbic group" − "group") reaches {{fact:nonce_group_range}}, leaving only a small excess ({{fact:abelian_margin_range}}; [22 Nov audit](reviews/2026-11-22_independent_audit.md)). These are suggestive, not conclusive.

## Key terms

| Term | Meaning |
|---|---|
| Residual stream | The running vector the model updates layer by layer. We read it at the concept's last token. |
| Random-init twin | The same network architecture and tokenizer with random weights. It shows what geometry the architecture and tokenizer produce without learning. It does **not** show what spelling alone produces: random weights can scramble even exact word combinations, strongly in the Qwen3.5 twins (audit). |
| Word-form baseline | A representation built only from a name, with no context: counts of its letter triples (character 3-grams) or of its words (spelling), or the model's own input vectors of its tokens added up (learned word meanings, but no context). A pattern the spelling versions show needs no understanding; one the input vectors show needs no context (audit). |
| Nonce modifier | A made-up word ("zorbic") used like a real one ("zorbic monoid"), to see how parallel "adding a word" is by itself. |
| Difference vector (arrow) | The representation of one structure minus that of another, e.g. "abelian group" − "group". |
| Offset consistency | The mean cosine between difference vectors of pairs that differ by one axiom. 0 means the mean pairwise cosine is zero; 1 means parallel. |
| RDM | Representational dissimilarity matrix: all pairwise distances between items ([Kriegeskorte et al. 2008](https://doi.org/10.3389/neuro.06.004.2008)). |
| RSA, field ρ | Spearman correlation between the model's field-centroid RDM and the arXiv-derived field distance. |
| Ochiai cross-listing distance | 1 − (papers in both fields) / √(papers in A × papers in B) ([Ochiai 1957](https://doi.org/10.2331/suisan.22.526)), over {{num:mvp.science.arxiv.papers:,}} scanned arXiv papers ([`data/field_distance.json`](../data/field_distance.json)). |
| LOO field accuracy | How often a concept is closest to its own field's centroid, computed without that concept. |
| Robinson score | The fraction of item triples whose distances agree with a 1-D ordering ([Robinson 1951](https://doi.org/10.2307/276978)). Chance is 1/3. |
| PC-plane cycle score | The fraction of items whose neighbour around the 2-D principal-component plane is the true next item. 1 means the items go round in order; an open arc (a horseshoe) can also score 1. |
| Closed-cycle test | The cycle score counted only when the loop also closes in the plane (the last item is less than two average neighbour steps from the first), checked in every plane of the top-5 principal components. Post-hoc, but written down before it ran. |
| Post-hoc | An analysis added after seeing data. It is labelled as such and is not confirmatory. |
| Audit | An independent check, added after all pre-registered results were known; its tests were written down and committed before they ran ([addendum](prereg_addendum_lexical.md); [report](audit_lexical.md)). |

## Models and headline numbers

All models are base (pretrained) checkpoints, measured at relative depth 0.5. Field ρ uses primary concepts from the confirmatory split.

| Model | Hugging Face repo created | Params | Role | Commutativity offset trained / random-init | Field ρ trained | Field ρ random-init | Field ρ, spelling only (letter triples) | LOO field acc (chance {{num:mvp.map_fields.qwen3.5-2b.math_primary.loo_acc.chance:.3f}}) |
|---|---|---|---|---|---|---|---|---|
| [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base) | Feb 2026 | 1.88B text-only (2.21B with vision) | confirmatory | {{num:mvp.lattice.qwen3.5-2b.group_like.offsets.commutative.consistency:.2f}} / {{num:mvp.lattice.qwen3.5-2b__random.group_like.offsets.commutative.consistency:.2f}} | {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.trained:.3f}} | {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.random_init:.3f}} | {{num:mvp.lexical.qwen3.5-2b.field_map.rsa.char3:.3f}} | {{num:mvp.map_fields.qwen3.5-2b.math_primary.loo_acc.trained.acc:.3f}} |
| [Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base) | Feb 2026 | 0.75B text-only (0.85B with vision) | scale | {{num:robustness.lattice.qwen3.5-0.8b.group_like.offsets.commutative.consistency:.2f}} / {{num:robustness.lattice.qwen3.5-0.8b__random.group_like.offsets.commutative.consistency:.2f}} | {{num:robustness.map_fields.qwen3.5-0.8b.math_primary.rsa.trained:.3f}} | {{num:robustness.map_fields.qwen3.5-0.8b.math_primary.rsa.random_init:.3f}} | {{num:robustness.lexical.qwen3.5-0.8b.field_map.rsa.char3:.3f}} | {{num:robustness.map_fields.qwen3.5-0.8b.math_primary.loo_acc.trained.acc:.3f}} |
| [Qwen2.5-1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B) | Sep 2024 | 1.54B | math ablation, base | {{num:robustness.lattice.qwen2.5-1.5b.group_like.offsets.commutative.consistency:.2f}} / {{num:robustness.lattice.qwen2.5-1.5b__random.group_like.offsets.commutative.consistency:.2f}} | {{num:robustness.map_fields.qwen2.5-1.5b.math_primary.rsa.trained:.3f}} | {{num:robustness.map_fields.qwen2.5-1.5b.math_primary.rsa.random_init:.3f}} | {{num:robustness.lexical.qwen2.5-1.5b.field_map.rsa.char3:.3f}} | {{num:robustness.map_fields.qwen2.5-1.5b.math_primary.loo_acc.trained.acc:.3f}} |
| [Qwen2.5-Math-1.5B](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B) | Sep 2024 | 1.54B | math ablation, >1T math tokens ([report](https://arxiv.org/abs/2409.12122)) | {{num:robustness.lattice.qwen2.5-math-1.5b.group_like.offsets.commutative.consistency:.2f}} / {{num:robustness.lattice.qwen2.5-math-1.5b__random.group_like.offsets.commutative.consistency:.2f}} | {{num:robustness.map_fields.qwen2.5-math-1.5b.math_primary.rsa.trained:.3f}} | {{num:robustness.map_fields.qwen2.5-math-1.5b.math_primary.rsa.random_init:.3f}} | {{num:robustness.lexical.qwen2.5-math-1.5b.field_map.rsa.char3:.3f}} | {{num:robustness.map_fields.qwen2.5-math-1.5b.math_primary.loo_acc.trained.acc:.3f}} |
| [Gemma-4-E2B](https://huggingface.co/google/gemma-4-E2B) | Mar 2026 | 2.3B effective; 5.1B with embeddings | second model family | {{num:gemma.lattice.gemma-4-e2b.group_like.offsets.commutative.consistency:.2f}} / {{num:gemma.lattice.gemma-4-e2b__random.group_like.offsets.commutative.consistency:.2f}} | {{num:gemma.map_fields.gemma-4-e2b.math_primary.rsa.trained:.3f}} | {{num:gemma.map_fields.gemma-4-e2b.math_primary.rsa.random_init:.3f}} | {{num:gemma.lexical.gemma-4-e2b.field_map.rsa.char3:.3f}} | {{num:gemma.map_fields.gemma-4-e2b.math_primary.loo_acc.trained.acc:.3f}} |

## Hypotheses: what was tested, supported, falsified

Results that survive the audit's word-form controls come first; the "Pre-registered?" column gives each test's status.

| Hypothesis | Pre-registered? | Outcome | Evidence type |
|---|---|---|---|
| H-A1 field map tracks arXiv relatedness beyond the random-init twin (the primary preregistered hypothesis) | yes | **supported**: Δρ CI [{{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa_boot.delta_vs_random_init.ci.0:.2f}}, {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa_boot.delta_vs_random_init.ci.1:.2f}}] | correlation; paired control |
| H-A2 hierarchy (super-tree, cophenetic correlation) | yes (branch membership fixed after the tag, before analysis) | **not supported**: beats shuffled trees (p = {{num:mvp.hierarchy.qwen3.5-2b.coph_match_p_shuffled_tree:.3f}}; {{fact:beats_shuffled_trees}}) but not the random-init twin (Δ CI [{{num:mvp.hierarchy.qwen3.5-2b.coph_match_delta_vs_random_ci.0:.2f}}, {{num:mvp.hierarchy.qwen3.5-2b.coph_match_delta_vs_random_ci.1:.2f}}]; {{fact:hierarchy_beats_twin}} beat it). More tree-like than a spectrum-matched Gaussian by cophenetic correlation in {{fact:gaussian_more_treelike.coph_c}}, but by relative Gromov δ in {{fact:gaussian_more_treelike.delta_rel}}; by δ the twins are more tree-like still ({{fact:delta_rel_range.random_init}} vs {{fact:delta_rel_range.trained}}; lower in {{fact:twin_delta_rel_lower}}) | correlation |
| Field map stronger than embedding baselines (fastText; Qwen3-Embedding, an LLM-based embedder), Qwen3.5-2B only | added (plan) | **vs fastText: yes** (Δ CI [{{num:mvp.baselines.qwen3.5-2b.fasttext_covered.boot.delta_vs_fasttext.ci.0:.2f}}, {{num:mvp.baselines.qwen3.5-2b.fasttext_covered.boot.delta_vs_fasttext.ci.1:.2f}}]). **vs Qwen3-Embedding: no** (ρ {{num:mvp.baselines.qwen3.5-2b.all_primary.rsa.qwen3_embedding:.2f}} vs LLM {{num:mvp.baselines.qwen3.5-2b.all_primary.rsa.llm_trained:.2f}}; Δ CI [{{num:mvp.baselines.qwen3.5-2b.all_primary.boot.delta_vs_qwen3_embedding.ci.0:.2f}}, {{num:mvp.baselines.qwen3.5-2b.all_primary.boot.delta_vs_qwen3_embedding.ci.1:.2f}}]) | baseline comparison |
| H-A3 math pretraining sharpens the map | yes | **not supported (null)**: Δρ CI [{{num:robustness.compare.qwen2.5-math-1.5b_vs_qwen2.5-1.5b.boot.delta_vs_qwen2.5-1.5b.ci.0:.2f}}, {{num:robustness.compare.qwen2.5-math-1.5b_vs_qwen2.5-1.5b.boot.delta_vs_qwen2.5-1.5b.ci.1:.2f}}] | ablation (paired models) |
| Field map beyond word form | audit (post-hoc) | **yes** in {{fact:field_beyond_lexical}}: ρ with arXiv for the names' letter triples {{num:mvp.lexical.qwen3.5-2b.field_map.rsa.char3:.2f}}, words {{num:mvp.lexical.qwen3.5-2b.field_map.rsa.word_bag:.2f}}, input-token vectors {{num:mvp.lexical.qwen3.5-2b.field_map.rsa.layer0_bag:.2f}} vs the model's {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.trained:.2f}} (Qwen3.5-2B); the input-token vectors' weak map is itself significant in {{fact:lexical_field_significant.layer0_bag}} | baseline comparison |
| Field map specific to math | yes (specificity check) | **undecided**: the control fields cluster more strongly than most random sets of four math fields in {{fact:control_beats_most_math_subsets}}, but they are whole sciences, not sub-fields, so the comparison confounds domain with granularity (audit) | correlation |
| Days/months circle (positive control) | yes | **full-space criterion failed** (line ρ > circle ρ for days in {{fact:line_beats_circle.days}} and months in {{fact:line_beats_circle.months}}); post-hoc PC-plane cycle = {{num:mvp.posthoc.qwen3.5-2b.pc_plane_cycle.days.11.score:.2f}} (days) and {{num:mvp.posthoc.qwen3.5-2b.pc_plane_cycle.months.11.score:.2f}} (months); a loop that closes: days in {{fact:closes_top2.days}} (top-2 plane), months in {{fact:closes_lower_plane.months}} (a lower plane) | correlation |
| Ring/space chains ordered (Robinson and LOO order, Holm, above the twin) | yes | **space passes both adjustments, ring passes only the published adjustment** (the ring chain's order is not established beyond its head nouns; audit row above): Robinson p = {{num:mvp.shapes.qwen3.5-2b.ring_chain.robinson_p:.4f}} / {{num:mvp.shapes.qwen3.5-2b.space_chain.robinson_p:.4f}}, LOO order p = {{num:mvp.shapes.qwen3.5-2b.ring_chain.loo_order_p:.4f}} / {{num:mvp.shapes.qwen3.5-2b.space_chain.loo_order_p:.4f}}; twin ≈ chance. Across models: ring chain in {{fact:chain_ordered.ring_chain}}, space chain in {{fact:chain_ordered.space_chain}} | correlation |
| Space chain ordered within its blocks; ring chain ordered within its six "… domain" items | audit (post-hoc) | **space: yes** (metrizable … Hilbert in {{fact:space_block.1}}; T0 … normal in {{fact:space_block.0}}). **ring: no** ({{fact:ring_within}}); clusters of head nouns without order pass the pre-registered chain test in up to {{num:mvp.lexical.block_only_simulation.2.reject_rate:.0%}} of simulations | exact permutation test; simulation |
| Chain order survives removing word frequency and token count | added (plan) | **ring chain in {{fact:chain_beyond_frequency.ring_chain}}, space chain in {{fact:chain_beyond_frequency.space_chain}}**: ring/space ρ = {{num:mvp.chain_frequency.qwen3.5-2b.ring_chain.loo_order_beyond:.2f}} / {{num:mvp.chain_frequency.qwen3.5-2b.space_chain.loo_order_beyond:.2f}} in Qwen3.5-2B (p = {{num:mvp.chain_frequency.qwen3.5-2b.ring_chain.p:.3f}} / {{num:mvp.chain_frequency.qwen3.5-2b.space_chain.p:.3f}}); the ring chain is also ordered in {{fact:twin_chain_beyond_frequency.ring_chain}} (untrained) | correlation; cross-validated confound regression |
| Angles form a circle | yes | **specified prediction failed alongside both calendar controls**; ρ with the digit RDM = {{num:mvp.shapes.qwen3.5-2b.angles.beyond_reference.rho_fam_ref:.2f}} | correlation |
| Group-like axioms are consistent directions | yes | **passes the pre-registered test for associativity and commutativity** (Holm correction, 8 tests: {{fact:axiom_holm.associative}} and {{fact:axiom_holm.commutative}}), with large values also found for name-only representations (audit rows below). Divisibility is positive in {{fact:axiom_positive.divisible}} and identity in {{fact:axiom_positive.identity}}; significant before correction in {{fact:axiom_raw.divisible}} and {{fact:axiom_raw.identity}}, after Holm correction in {{fact:axiom_holm.divisible}} and {{fact:axiom_holm.identity}}. | correlation; paired control |
| Axiom offsets after removing a linear token-count direction | added (plan) | **yes**: with the token-count direction removed, the offsets stay significant (before correction) for associativity in {{fact:axiom_length_projected.associative}}, commutativity in {{fact:axiom_length_projected.commutative}}, divisibility in {{fact:axiom_length_projected.divisible}}, and identity in {{fact:axiom_length_projected.identity}} | correlation; distractor removal |
| "Associative quasigroup" collapses onto "group" (a non-empty one is a group) | added (plan; exploratory) | **no** (collapse in {{fact:aq_collapse}}): {{num:mvp.lattice.qwen3.5-2b.audit2.associative_quasigroup.ratio:.1f}}× farther from group than from quasigroup (Qwen3.5-2B) | correlation |
| Partial-operation family (semigroupoid, small category, groupoid); identity transfer to lattice-like pairs | added (plan; exploratory) | **no evidence** (partial-operation axes with p < .05: {{fact:partial_any}}; identity transfer with p < .05: {{fact:identity_lattice_transfer}}; 2–3 pairs per axis: weak tests) | correlation |
| Lie/topological/algebraic groups combine their parents (parallelograms) | yes (exploratory) | **passes its null** in {{fact:parallelograms}}, but also present in spelling-only vectors (audit): cos = {{num:mvp.structures.qwen3.5-2b.group_objects.parallelograms.cos:.2f}} (Qwen3.5-2B); twins weaker, but {{fact:twin_parallelograms}} also pass their own nulls (shared words) | correlation; paired control |
| Commutativity direction transfers from group-like to ring-like structures | yes (exploratory) | **not established**: weak and partly lexical | correlation |
| Axiom offsets beyond word form | audit (post-hoc) | **mostly no**: the names' letter triples alone pass the same test for all four axioms. Above every word-form baseline with lexically disjoint pairs passing the null: associativity in {{fact:axiom_beyond_lexical.associative}}, divisibility in {{fact:axiom_beyond_lexical.divisible}}, identity in {{fact:axiom_beyond_lexical.identity}}, commutativity in {{fact:axiom_beyond_lexical.commutative}} | baseline comparison |
| "commutative" is more than an added word | audit (post-hoc) | **mostly no**: X → commutative X beats X → wooden X and X → zorbic X in {{fact:nonce_above}}; the "commutative" direction predicts abelian group − group (no shared word) in {{fact:abelian_transfer}}, but zorbic or wooden group − group already reach {{fact:nonce_group_range}}, and abelian group exceeds them by {{fact:abelian_margin_range}} (second independent audit) | nonce control; held-out pair |
| Group objects beyond word form | audit (post-hoc) | **no**: models above every word-form baseline: {{fact:group_objects_beyond}} | baseline comparison |
| Field map without the concepts the flag rules should have excluded | second independent audit (post-hoc) | H-A1 holds in {{fact:strict_ha1.strict}} without {{num:mvp.recheck.n_named}} eponyms and non-concepts and {{num:mvp.recheck.n_compound}} field roots inside compounds ("subgroup"); ρ {{fact:strict_rho_range.strict}} | sensitivity analysis |
| The top principal axis correlates with abstraction (H-A4) | yes (secondary) | **supported** (LLM-judge ratings): PC1 ρ = {{num:mvp.axes.qwen3.5-2b.pcs.0.rho_abstraction:.2f}} vs twin {{num:mvp.axes.qwen3.5-2b__random.pcs.0.rho_abstraction:.2f}}; PC1 holds {{num:mvp.axes.qwen3.5-2b.explained_var.0:.1%}} of the variance, and the rank correlation measures association with the judges’ ratings | correlation |
| LLM-judge abstraction ratings agree with Mathlib module import depth | added (plan; specified before computing) | **positive association in the sense-reviewed subset**: ρ = {{num:mvp.mathlib.rho_mean_rating_depth:.2f}}, CI [{{num:mvp.mathlib.ci95.0:.2f}}, {{num:mvp.mathlib.ci95.1:.2f}}], but only {{num:mvp.mathlib.n_matched}} of {{num:mvp.mathlib.n_math_concepts}} concepts were retained after checking whether each declaration expressed the glossary meaning | correlation (external validity check) |
| Pure/applied label and the leading PCs (H-A4) | secondary, field-label sensitivity post-hoc | PC2 has Spearman ρ = {{num:mvp.axes.qwen3.5-2b.pcs.1.rho_applied:.2f}} with the pure/applied label in the saved axis orientation (PCA signs are arbitrary). Permuting whole fields gives exact p = {{num:mvp.science.checkpoints.qwen3.5-2b.applied_labels.pc_specific_exact_p.1:.4f}} and p = {{num:mvp.science.checkpoints.qwen3.5-2b.applied_labels.max_five_pc_p.1:.4f}} allowing selection among five PCs. | Conditional association on the specified fields |
| Chain geometry is used causally | no (plan item; gate fixed before it ran) | **inconclusive**: ring chain below the accuracy gate ({{num:mvp.causal.qwen3.5-2b.ring_chain.baseline_acc:.2f}} < {{num:mvp.causal.qwen3.5-2b.ring_chain.gate:.2f}}); for the space chain, noise in the chain subspace lowers accuracy more than random-subspace noise at s = 2 and s = 4 (s = 4: {{num:mvp.causal.qwen3.5-2b.space_chain.scales.4.0.acc_chain_subspace:.2f}} vs a random mean of {{num:mvp.causal.qwen3.5-2b.space_chain.scales.4.0.acc_random_subspace_mean:.2f}}) but not at s = 1; both candidates received separate noise draws and the five random bases give a descriptive comparison | intervention (noise injection) |
| Field map visible in SAE features | exploratory | **weak**: SAE-code ρ = {{num:mvp.sae.qwen3.5-2b.math.rsa_sae:.2f}}; in the feature-selection sample, {{fact:sae_example.game_theory}} | correlation |

## Figures, in plain words

The figures show what the model's internal vectors look like, squashed down to two or three dimensions. Blue always means a trained model, grey its untrained twin. Where both exist, the 3-D view comes first. The [interactive explorer](https://burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms/) lets you turn the 3-D views, move through the model's layers and switch between models.

![at a glance]({{fig:hero}})

**All results in one picture.**
- **Top row, the map of mathematics.** Left: every trained model has a map of mathematics; no twin has one, and neither does the spelling-only version (crosses); the model's own context-free input vectors (plus signs) show a weak one. Right: the map itself. On the left is how mathematicians combine fields on arXiv, in the middle the model's map, on the right the untrained twin's. Grey lines join fields that mathematicians often combine; they stay short in the model's map and cross the twin's.
- **Middle row, axioms as arrows.** Left: every pair of structures that differ only in commutativity, drawn as an arrow from one starting point. In the model the arrows point roughly the same way; in the untrained twin they point every way. Right: the same measurement for all four axioms in every model and twin. The orange crosses come from the spelling of the names alone, with no model, and they are about as parallel.
- **Bottom row, shapes, in 3-D.** The selected projection shows an ordered calendar path. The original full-space angle and calendar rules all failed. The space chain is laid out in order; the ring chain is grouped by the last word of its names.

![how the axiom test works]({{fig:axioms_explainer_qwen3.5-2b}})

**How we test whether an axiom is a direction.**
1. A class label lists the subset of four axioms it requires, giving a partial order on the sampled profiles.
2. Take every pair that differs in just one rule, here commutativity (whether a·b = b·a always holds), and draw an arrow from one to the other.
3. Move all these arrows to one starting point. In the model they point roughly the same way; in the untrained twin they point every way.
4. Check it properly, using all of the model's dimensions instead of three: measure each arrow's angle to the average of the others. Near 0° means "the same direction", 90° means "unrelated". Most of the model's arrows stay well below 90°, most clearly for commutativity and associativity; the twin's sit near 90°.

![axiom arrows, animated]({{fig:axiom_arrows_qwen3.5-2b.gif}})

**The same idea, animated.** One rule at a time, the arrows appear between the structures and slide to one starting point: the model on the left, its untrained twin on the right.

![axioms in 3-D]({{fig:lattice3d_qwen3.5-2b}})

**Axioms as arrows, in 3-D.** Each panel highlights all pairs of structures that differ by one axiom, in the three main directions of the model's internal space. In the trained model those arrows point roughly the same way; in the twin they do not.

![axioms in 2-D]({{fig:lattice_axes_qwen3.5-2b}})

**The same, flattened to two dimensions.** The leftmost panel shows the ideal picture, in which every axiom is the same step.

![arrow similarity]({{fig:lattice_cosines_qwen3.5-2b}})

**How parallel the arrows are.** Each diagonal entry compares an arrow with itself. Off-diagonal entries measure alignment between different arrows. It is strongest for associativity and commutativity. The orange crosses on the right show the same measurement on the names' letter triples, with no model: about as parallel.

![Lie groups]({{fig:group_objects}})

**Lie groups and their parents.** A Lie group is both a group and a smooth manifold, and the model places it near both. But the "parallelograms" (Lie group − topological group ≈ smooth manifold − topological space) are even more parallel for the names' letter triples (orange crosses), because both sides share a word such as "topological". The untrained twins place "Lie group" near "group" because the two names share a word (and in Gemma-4-E2B, the untrained twin also ranks "smooth manifold" closer than the trained model does: rank {{num:gemma.structures.gemma-4-e2b__random.group_objects.parent_ranks.Lie group.1}} vs {{num:gemma.structures.gemma-4-e2b.group_objects.parent_ranks.Lie group.1}}).

![partial operations]({{fig:partial_operation}})

**A test that found nothing.** Turning a "partial" structure (like a small category) into a "total" one (like a monoid) is not a consistent arrow. With so few examples, the test is weak.

![effect sizes]({{fig:forest}})

**How big the effects are.** Each line is a range of plausible values (95% confidence interval). A blue line does not cross zero, under the specified resampling scheme.

![field maps]({{fig:field_maps_qwen3.5-2b}})

**The map of mathematics.** Each dot is a field. The grey lines join fields that mathematicians often combine. In the trained model most of these lines stay short; in the untrained twin they cross the whole picture.

![distance matrices]({{fig:field_rdms_qwen3.5-2b}})

**The same map as a table of colours.** Each square shows how far apart two fields are; light means close. The model's table partly repeats the pattern of the mathematicians' table; the twin's is random.

![map across layers]({{fig:depth_curves}})

**When the map appears.** For each model, how well the map matches arXiv at every layer, from input to output. In {{fact:clears_null_every_layer}} it is above the significance line at every layer; Gemma is at or below it in {{fact:below_null_runs.gemma-4-e2b}}.

![3-D turntable]({{fig:turntable_qwen3.5-2b.gif}})

**Days, months and angles in 3-D.** The three families in their three main directions, turning once (model on top, untrained twin below). The displayed projection does not close the angle sequence. We checked this properly, not by eye: models with a significant closed loop of angles in some pair of the top five directions: {{fact:angles_closed_plane}}. The post-hoc rule was written after the original controls failed and before its own run.

![chains in 3-D]({{fig:chains3d_qwen3.5-2b}})

**Chains of definitions in 3-D.** Each chain runs from general to special (for example, rng → ring → commutative ring → … → field, or T0 → T1 → … → Hilbert space). In the trained model the ring and space chains run as paths; in the twin they bunch up.

![days, months, angles]({{fig:cyclic_qwen3.5-2b}})

**Circles, flattened to two dimensions.** Days and months go round in order; the untrained twin scrambles them. In this displayed plane, 330° lands far from 0°. In this flat view the months' loop is open between December and January; it closes in another pair of directions.

![circle forming]({{fig:circle_depth_qwen3.5-2b.gif}})

**The circle through the layers.** Days and months, layer by layer, in the model (top row) and in its untrained twin (bottom row). Angular order in PC1–2 appears in most intermediate layers and breaks near the output (in this plane months form an open arc, and the full-space circle rule failed); the twin stays tangled.

![angles]({{fig:angles_qwen3.5-2b}})

**Our failed prediction.** We expected a circle (left). The angle distances correlate more strongly with a line template, in the order of the plain numbers 0–330 (third panel), so "330 degrees" is far from "0 degrees". The untrained twin's angles are not in order (right).

![chains]({{fig:chains_qwen3.5-2b}})

**Chains of definitions, flattened.** The model lays them out in order; the twin does not. For the ring chain, much of that order comes from the last word of each name (ring, domain, field).

![abstraction]({{fig:abstraction_qwen3.5-2b}})

**Concrete to abstract.** The model's biggest axis runs roughly from concrete ideas to abstract ones, as the judges rate them, though the rank correlation measures association with the judges’ ratings (ρ = {{num:mvp.axes.qwen3.5-2b.pcs.0.rho_abstraction:.2f}}; the labelled examples are the judges' extremes, such as "bar chart" and "generalized cohomology theory", not necessarily the ends of the axis). On the right, the judges' abstraction ratings show a positive sample correlation with how deep each idea sits in a formal mathematics library ([Mathlib4](https://github.com/leanprover-community/mathlib4)), though only {{num:mvp.mathlib.n_matched}} of {{num:mvp.mathlib.n_math_concepts}} concepts matched after sense review (ρ = {{num:mvp.mathlib.rho_mean_rating_depth:.2f}}; retaining module-level `Schwarz lemma` gives ρ = 0.47 on 33 concepts, [6 Dec audit](reviews/2026-12-06_independent_audit.md)).

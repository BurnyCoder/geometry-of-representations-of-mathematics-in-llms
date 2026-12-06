# Scientific audit, 26 November 2026

The [independent review](reviews/2026-11-26_scientific_audit.md) records the disposition of each hypothesis. The [verification output](../results/scientific_audit/verification.json) contains the calculations, including the arXiv recount, the paired field-map comparison, exact chain counts and the Mathlib candidate decisions. The original protocol, extraction logs and result files retain their historical values.

The full numerical verification reproduced the stored calculations. The controls, corrected import depths and multiplicity sensitivity are now reflected in the publication templates and the explorer. The [release history](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/commits/master/) and [Pages workflow](https://github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms/actions/workflows/pages.yml) identify the public revision.

A [retention check](reviews/2026-11-26_scientific_audit.md#comparison-with-the-pre-audit-publications) compared the audit changes with the preceding revision. Restorations include the angle controls, the signed pure/applied effect, the historical decision table and the record layout in the dataset card. The explorer now gives the corresponding result for each chain.

## Publication comparison, 1 December 2026

The [second content comparison](reviews/2026-12-01_content_retention.md) tracks the original Mathlib table entries, the sparse-feature example, the angle and leading-component comparisons, the figure labels and the old report section links to their saved sources.

## Independent fact-check, citation, UI, and statistical sensitivity audit, 6 December 2026

An independent CPU-only audit ([`reviews/2026-12-06_independent_audit.md`](reviews/2026-12-06_independent_audit.md)) verified every archived activation array against `results/*/*.json`, every prompt log against the README table, all DOIs/arXiv IDs/URLs, all static figures, the interactive explorer (`site/`), and the Hugging Face dataset card and collection. Six minor implementation and curation sensitivities (including `Schwarz lemma` in `configs/mathlib_review.tsv` and five pipeline details) were quantified without altering archived `results/*/*.json`; figure labels, build-pipeline parity (`build_data_card()`, `reports/paper.pdf`), explorer UI bugs, broken links, and missing citations were fixed and verified end-to-end on CPU.

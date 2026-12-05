"""The report's decision rules must be the pre-registered ones (docs/prereg.md), and generated docs must
not repeat themselves. Global context: every ●/○ in the README, paper and site scorecard comes from
report/render.py, so a rule bug there silently changes headline claims; these tests pin the rules."""

import json
import re
import subprocess

import pytest

from mathgeom.config import ROOT
from mathgeom.report import render


def _results(cfg):
    return {n: json.loads((ROOT / "results" / cfg / f"{n}.json").read_text()) for n in ("map_fields", "shapes", "lattice")}


def test_chain_p_is_the_conjunction_of_robinson_and_loo():
    """prereg H-B: ordered only if Robinson p < .05 AND LOO order p < .05 → p of the conjunction = max."""
    assert render.chain_p({"robinson_p": 0.001, "loo_order_p": 0.08}) == 0.08
    assert render.chain_p({"robinson_p": 0.03, "loo_order_p": 0.0033}) == 0.03


@pytest.mark.skipif(not (ROOT / "results" / "robustness" / "shapes.json").exists(), reason="results not generated")
def test_holm_family_has_eight_tests_with_the_conjunctive_chain_p():
    r = _results("robustness")
    rows = render.holm_rows(r["map_fields"], r["shapes"], r["lattice"], "qwen3.5-0.8b")
    assert len(rows) == 8  # prereg §4 lists 8 tests; the deterministic angles slot is reserved for either outcome
    assert dict(rows)[render.ANGLES_ROW] == 1.0
    ring = dict(rows)["H-B ring chain (Robinson and LOO order)"]
    s = r["shapes"]["qwen3.5-0.8b"]["ring_chain"]
    assert ring == max(s["robinson_p"], s["loo_order_p"]) and ring > 0.05  # LOO order p = .074 in this model (10,000 permutations)
    assert 0 < dict(rows)["H-A1 Δρ trained − random-init ≤ 0 (bootstrap)"] <= 1 / 2001 + 1e-12  # +1 convention, never 0


@pytest.mark.skipif(not all((ROOT / "results" / c / "posthoc.json").exists() for c in ("mvp", "robustness", "gemma")), reason="results not generated")
def test_scorecard_ring_chain_fails_where_the_loo_condition_fails():
    from mathgeom.report.paper import _results as merged

    sc = render.scorecard_rows(merged("all"))
    ring = next(row for row in sc["rows"] if row["test"].startswith("Ring chain ordered"))
    cells = dict(zip(sc["models"], ring["cells"]))
    assert not cells["Qwen3.5-0.8B"].startswith("●") and not cells["Gemma-4-E2B"].startswith("●")
    assert cells["Qwen3.5-2B"].startswith("●")


def test_fact_helpers_count_and_name_the_exceptions():
    keys = ["qwen3.5-2b", "qwen3.5-0.8b", "qwen2.5-1.5b", "qwen2.5-math-1.5b", "gemma-4-e2b"]
    assert render._n_of(keys, lambda k: True) == "all 5 models"
    assert render._n_of(keys, lambda k: False, "twins") == "none of the 5 twins"
    assert render._n_of(keys, lambda k: k != "gemma-4-e2b") == "4 of 5 models (all but Gemma-4-E2B)"
    assert render._n_of(keys, lambda k: k == "qwen2.5-1.5b", "twins") == "1 of 5 twins (that of Qwen2.5-1.5B)"
    assert render._n_of(keys, lambda k: k.startswith("qwen2.5"), "twins") == "2 of 5 twins (those of Qwen2.5-1.5B and Qwen2.5-Math-1.5B)"
    assert render._runs([0, 1, 2, 3, 10, 11, 22]) == [(0, 3), (10, 11), (22, 22)]


def test_scorecard_applies_every_preregistered_condition():
    """docs/prereg.md H-A1 needs (a) Mantel p < .05 AND (b) a Δρ CI above 0; H-B2 needs the null (here Holm) AND
    trained > twin. Breaking only (a), or only trained > twin, must remove the ●."""
    import copy

    mp = {"m": {"math_primary": {"rsa_perm_p": 0.01, "rsa_boot": {"delta_vs_random_init": {"ci": [0.1, 0.5]}}}}}
    assert render.ha1_supported(mp, "m")
    bad = copy.deepcopy(mp)
    bad["m"]["math_primary"]["rsa_perm_p"] = 0.2
    assert not render.ha1_supported(bad, "m")
    offs = {a: {"consistency": 0.5, "p": 1e-4} for a in ("associative", "identity", "divisible", "commutative")}
    la = {"m": {"group_like": {"offsets": offs}}, "m__random": {"group_like": {"offsets": {a: {"consistency": 0.1} for a in offs}}}}
    sh = {"m": {s: {"robinson_p": 1e-4, "loo_order_p": 1e-4} for s in ("ring_chain", "space_chain")} | {"angles": {"closure": 3, "circle_rho": 0, "line_rho": 1}}}
    mp["m"]["math_primary"]["rsa_boot"]["delta_vs_random_init"]["p_le_0"] = 0.0
    assert render.axiom_holm_ok(mp, sh, la, "m", "commutative")
    la["m__random"]["group_like"]["offsets"]["commutative"]["consistency"] = 0.9  # the twin is more consistent
    assert not render.axiom_holm_ok(mp, sh, la, "m", "commutative")


def test_comparison_table_reads_saved_results():
    """README side-by-side table: method, controls, baselines and ablations come from results JSON; '—' marks a test
    that a system was not run on (the bag of words has no chain statistic)."""
    from mathgeom.report.paper import render_template

    if not (ROOT / "results/twin_seeds/twins.json").exists():
        pytest.skip("results not generated")
    rows = {line.split(" | ")[1].strip("* "): line.split(" | ")[2:] for line in render_template("{{table:comparison:all}}").splitlines() if line.startswith("| ") and " | " in line}
    load = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))  # noqa: E731
    mp, lx = load("results/mvp/map_fields.json")["qwen3.5-2b"]["math_primary"], load("results/mvp/lexical.json")["qwen3.5-2b"]
    method = next(v for k, v in rows.items() if k.startswith("Qwen3.5-2B-Base"))
    assert method[0] == f"{mp['rsa']['trained']:.2f}"
    assert rows["Names' character 3-grams (spelling; no model)"][0] == f"{lx['field_map']['rsa']['char3']:.2f}"
    bag = rows["Names' bag of words (no model)"]
    assert bag[1] == bag[2] == "—" and bag[4] == f"{lx['group_like']['offsets']['word_bag']['commutative']['consistency']:.2f}"
    abtt = next(v for k, v in rows.items() if k.startswith("All-but-the-top"))
    assert abtt[0] == f"{mp['variants']['abtt']:.2f}"


def test_readme_has_no_repeated_paragraph():
    paras = [p.strip() for p in re.split(r"\n\s*\n", (ROOT / "README.md").read_text(encoding="utf-8")) if p.strip()]
    repeated = [a for a, b in zip(paras, paras[1:]) if a == b]
    assert not repeated, repeated[:1]


def test_generated_reports_preserve_historical_section_links():
    # Fragments from GitHub's rendered pre-audit reports at 43dcda7.
    fragments = (
        "h-b2-axiom-lattices-offset-consistency--mean-cosine-of-same-axiom-difference-vectors",
        "h-b2-exploratory-second-audit-offset-variants-and-the-partial-operation-lattice",
        "multiplicity-holm-correction-over-the-8-pre-registered-confirmatory-tests-the-angles-prediction-is-a-"
        "decision-rule-without-a-p-and-enters-with-p--1-when-falsified-audit-d8-h-a1-bootstrap-p--1--"
        "resamples-with-δ--01--2000-chain-p--maxrobinson-p-loo-order-p",
    )
    for config in ("mvp", "mvp_variants", "gemma", "robustness"):
        report = (ROOT / "reports" / f"{config}_results.md").read_text(encoding="utf-8")
        for fragment in fragments:
            assert report.count(f'<a name="{fragment}"></a>') == 1, (config, fragment)


def test_mathlib_comparison_keeps_both_records_and_field_coverages():
    from mathgeom.report.paper import render_template

    original = json.loads((ROOT / "results/mvp/mathlib.json").read_text(encoding="utf-8"))
    reviewed = json.loads((ROOT / "results/scientific_audit/verification.json").read_text(encoding="utf-8"))["mathlib"]["reviewed"]
    table = render_template("{{table:mathlib:mvp}}")
    for record in (original, reviewed):
        assert f"{record['rho_partial_zipf']:+.3f}" in table
        assert f"{record['n_matched']} of {record['n_math_concepts']}" in table
        for judge, rho in record["rho_per_judge"].items():
            assert f"{judge.split('/')[-1]}: {rho:+.2f}" in table
    for field, coverage in original["coverage_by_field"].items():
        assert f"| {field} | {coverage:.3f} | {reviewed['coverage_by_field'][field]:.3f} |" in table
    for file in ("paper/paper.md", "reports/mvp_results.md"):
        assert table in (ROOT / file).read_text(encoding="utf-8")


def test_sae_example_reports_the_selection_sample():
    import csv

    from mathgeom.report.paper import render_template

    with (ROOT / "data/concepts.csv").open(encoding="utf-8") as file:
        sample = [r for r in csv.DictReader(file) if r["kind"] == "math" and r["primary"].lower() == "true" and r["split"] == "confirmatory"]
    n_field = sum(r["field"] == "game_theory" for r in sample)
    record = json.loads((ROOT / "results/mvp/sae.json").read_text(encoding="utf-8"))["qwen3.5-2b"]["math"]["selective"]["game_theory"][0]
    example = render_template("{{fact:sae_example.game_theory}}")
    assert str(record["feature"]) in example
    for rate, total in (("fire_rate_in", n_field), ("fire_rate_out", len(sample) - n_field)):
        count = round(record[rate] * total)
        assert count / total == pytest.approx(record[rate])
        assert f"{count} of {total}" in example
    assert example in (ROOT / "paper/paper.md").read_text(encoding="utf-8")


def test_original_illustrations_and_readme_examples_remain_available():
    from mathgeom.verification.coverage import BASE

    if subprocess.run(["git", "cat-file", "-e", BASE], cwd=ROOT, capture_output=True).returncode:
        pytest.skip("pre-audit Git history unavailable in this checkout")
    for path in ("README.md", "paper/paper.md", "reports/summary.md", "reports/mvp_results.md",
                 "reports/mvp_variants_results.md", "reports/robustness_results.md", "reports/gemma_results.md"):
        before = subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT).decode("utf-8")
        after = (ROOT / path).read_text(encoding="utf-8")
        images = r"!\[.*?\]\(([^ )]+)\)"
        present = set(re.findall(images, after))
        for target in re.findall(images, before):
            assert target in present, (path, target)
            if not target.startswith(("http:", "https:")):
                assert (ROOT / path).parent.joinpath(target).is_file()
        if path == "README.md":
            for block in re.findall(r"^```bash\n.*?^```", before, flags=re.M | re.S):
                assert block in after


def test_leading_pc_comparison_uses_corresponding_ranks():
    saved = json.loads((ROOT / "results/mvp/posthoc.json").read_text(encoding="utf-8"))
    trained = saved["qwen3.5-2b"]["eta2_field_pc1_20"][:10]
    twin = saved["qwen3.5-2b__random"]["eta2_field_pc1_20"][:10]
    assert len(trained) == len(twin) == 10
    assert all(a > b for a, b in zip(trained, twin))
    expected = f"For PC2 the fractions are {trained[1]:.2f} and {twin[1]:.2f}"
    assert expected in (ROOT / "paper/paper.md").read_text(encoding="utf-8")

"""Report phase: regenerate every table and figure from results/<cfg>/*.json (+ cached activations).

Global context: the project rule is "no hand-typed numbers". `run.py report` writes
reports/<cfg>_results.md, the per-model figures and site/data/{index,<model>}.json from the
analysis JSON; `run.py paper` then renders the README blocks, reports/summary.md and the paper
from templates whose placeholders call the table and fact functions defined here.
"""

from __future__ import annotations

import json
import logging

from mathgeom.config import ROOT, Config, load_yaml

log = logging.getLogger(__name__)


def _j(cfg: Config, name: str, *, original: bool = False) -> dict:
    if name == "mathlib.json" and cfg.name == "mvp" and not original:
        from mathgeom.report.paper import _results
        return _results("mvp")["mathlib"]
    p = cfg.results_dir / name
    return json.loads(p.read_text()) if p.exists() else {}


def _ci(c) -> str:
    return f"[{c[0]:.3f}, {c[1]:.3f}]"


def _p(p: float) -> str:
    # 4 decimals; the smallest permutation p here is 1/10001 (Mantel), which prints as 0.0001 as in the paper
    return "<0.0001" if p < 5e-5 else f"{p:.4f}"


# ------------------------------------------------------------------ tables
def table_field_map(mp: dict) -> str:
    rows = ["| Model | Concept set | n concepts / fields | ρ_field trained (perm p) [95% CI] | ρ random-init | ρ layer-0 | Δ trained − random-init [95% CI] | LOO field acc trained / random / layer-0 (chance) | split-half reliability |", "|---|---|---|---|---|---|---|---|---|"]
    for key, res in mp.items():
        for sub in ("math_primary", "math_all"):
            r = res[sub]
            b, a = r["rsa_boot"], r["loo_acc"]
            rows.append(
                f"| {key} | {sub} | {r['n']} / {r['n_fields']} | {r['rsa']['trained']:.3f} (p={_p(r['rsa_perm_p'])}) {_ci(b['trained']['ci'])} | {r['rsa']['random_init']:.3f} | {r['rsa']['layer0']:.3f} | "
                f"{r['rsa']['trained'] - r['rsa']['random_init']:+.3f} {_ci(b['delta_vs_random_init']['ci'])} | {a['trained']['acc']:.3f} / {a['random_init']['acc']:.3f} / {a['layer0']['acc']:.3f} ({a['chance']:.3f}) | {r['split_half']:.3f} |"
            )
    return "\n".join(rows)


def table_clustering(mp: dict) -> str:
    rows = ["| Model | Domain | n / fields | LOO acc trained [CI] | random-init | layer-0 | chance | Δ trained − random-init [CI] |", "|---|---|---|---|---|---|---|---|"]
    for key, res in mp.items():
        for dom in ("math", "control"):
            r = res[f"clustering_{dom}"]
            rows.append(f"| {key} | {dom} | {r['n']} / {r['n_fields']} | {r['trained']['acc']:.3f} {_ci(r['trained']['ci'])} | {r['random_init']['acc']:.3f} | {r['layer0']['acc']:.3f} | {r['chance']:.3f} | {r['trained']['acc'] - r['random_init']['acc']:+.3f} {_ci(r['delta_vs_random_init']['ci'])} |")
    return "\n".join(rows)


def table_shapes(sh: dict, fams: dict) -> str:
    rows = ["| Family | Expected | Model | line ρ | circle ρ | closure (d first-last / adjacent) | closure_far† (null 5%) | Robinson (p) | PCA order \\|ρ\\| (p) | LOO order ρ (p) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for name, f in fams["chains"].items():
        for key, res in sh.items():
            r = res[name]
            rows.append(f"| {name} | {f['expected']} | {key} | {r['line_rho']:.2f} | {r['circle_rho']:.2f} | {r['closure']:.2f} | {r['closure_far']:.2f} ({r['closure_far_null95']:.2f}) | {r['robinson']:.2f} ({_p(r['robinson_p'])}) | {r['pca_order']:.2f} ({_p(r['pca_order_p'])}) | {r['loo_order']:.2f} ({_p(r['loo_order_p'])}) |")
    return "\n".join(rows)


def table_negative_control(sh: dict) -> str:
    rows = ["| Model | Robinson reject rate | PCA-order reject rate | line-ρ reject rate | n lists |", "|---|---|---|---|---|"]
    for key, res in sh.items():
        nc = res["negative_control"]
        rows.append(f"| {key} | {nc['robinson_p']['reject_rate_0.05']:.2f} | {nc['pca_order_p']['reject_rate_0.05']:.2f} | {nc['line_rho_p']['reject_rate_0.05']:.2f} | {nc['robinson_p']['n_lists']} |")
    return "\n".join(rows)


def table_beyond_reference(sh: dict, fams: dict) -> str:
    rows = ["| Family | Model | ρ(family RDM, reference RDM) | template β beyond reference (p) |", "|---|---|---|---|"]
    for name, f in fams["chains"].items():
        if "reference" not in f:
            continue
        for key, res in sh.items():
            br = res[name]["beyond_reference"]
            rows.append(f"| {name} vs {f['reference']} | {key} | {br['rho_fam_ref']:.2f} | {br['beta_template']:+.3f} ({_p(br['p'])}) |")
    return "\n".join(rows)


def table_lattice(la: dict) -> str:
    rows = ["| Axiom family | Model | axiom-RDM β (p) | lexical β | offset consistency per axiom: obs / null95 (p) | analogy top-1 (chance) | mean rank (chance) |", "|---|---|---|---|---|---|---|"]
    for key, res in la.items():
        for name in ("group_like", "self_distributive"):
            r = res[name]
            offs = "; ".join(f"{a}: {o['consistency']:.2f}/{o['null95']:.2f} ({_p(o['p'])})" for a, o in r["offsets"].items())
            an = r["analogy"]
            rows.append(f"| {name} | {key} | {r['axiom_rdm_beta']:+.3f} ({_p(r['axiom_rdm_p'])}) | {r['lexical_beta']:+.3f} | {offs} | {an['top1']:.2f} ({an['chance_top1']:.2f}) | {an['mean_rank']:.1f} ({an['chance_mean_rank']:.1f}) |")
        ac = res["analogy_control"]
        rows.append(f"| gender control | {key} | — | — | gender: {ac['consistency']:.2f}/{ac['null95']:.2f} | king:queen rank {ac['king_queen_rank']} | — |")
    return "\n".join(rows)


def table_posthoc(ph: dict) -> str:
    ks = list(next(iter(ph.values()))["abtt_sweep"])
    rows = ["| Model | " + " | ".join(f"k={k}" for k in ks) + " | top-5 PC explained variance | field η² on PC1–10 |", "|---" * (len(ks) + 3) + "|"]
    for key, r in ph.items():
        rows.append(f"| {key} | " + " | ".join(f"{r['abtt_sweep'][k]:.3f}" for k in ks) + f" | {', '.join(f'{v:.3f}' for v in r['explained_var_top5'])} | {', '.join(f'{v:.2f}' for v in r['eta2_field_pc1_20'][:10])} |")
    return "\n".join(rows)


def table_cycles(ph: dict, layer_of: dict) -> str:
    fams = list(next(iter(ph.values()))["pc_plane_cycle"])
    rows = ["| Family | " + " | ".join(ph) + " |", "|---" * (len(ph) + 1) + "|"]
    for f in fams:
        cells = []
        for key, r in ph.items():
            e = r["pc_plane_cycle"][f][layer_of[key] - 1]
            cells.append(f"{e['score']:.2f} (p={_p(e['p'])})")
        rows.append(f"| {f} | " + " | ".join(cells) + " |")
    return "\n".join(rows)


PLANE_FAMS = ("days", "months", "angles", "digits_0_330")


def _plane(e: dict) -> str:
    return f"PC{e['plane'][0] + 1}–PC{e['plane'][1] + 1}"


def table_planes_cycle(ph: dict, layer_of: dict) -> str:
    """POST-HOC 4 (reports/prereg_addendum_3d.md): best closed-cycle score over the 10 planes of PC1–5 at
    the pre-registered layer, its plane and max-over-planes permutation p; the twin's score in brackets."""
    keys = [k for k in ph if not k.endswith("__random") and "pc_planes_cycle" in ph[k]]
    if not keys:
        return "*not run*"
    at = lambda k, f: ph[k]["pc_planes_cycle"][f][layer_of[k.replace("__random", "")] - 1]  # noqa: E731
    rows = ["| Family | " + " | ".join(keys) + " |", "|---" * (len(keys) + 1) + "|"]
    for f in PLANE_FAMS:
        rows.append(f"| {f} | " + " | ".join(f"{at(k, f)['score']:.2f} · {_plane(at(k, f))} · p={_p(at(k, f)['p'])} (twin {at(k + '__random', f)['score']:.2f})" for k in keys) + " |")
    return "\n".join(rows)


def planes_decision(ph: dict, layer_of: dict) -> dict:
    """The pre-specified rule for "angles have a circular component beyond PC1–2" (addendum, all four must
    hold at the pre-registered layer): Holm across models on the best-plane p; best plane ≠ PC1–2; trained
    score > twin's; and the bare numerals do not meet the first two conditions themselves."""
    from statsmodels.stats.multitest import multipletests

    keys = [k for k in ph if not k.endswith("__random") and "pc_planes_cycle" in ph[k]]
    at = lambda k, f: ph[k]["pc_planes_cycle"][f][layer_of[k.replace("__random", "")] - 1]  # noqa: E731
    holm = {f: dict(zip(keys, multipletests([at(k, f)["p"] for k in keys], alpha=0.05, method="holm")[0])) for f in ("angles", "digits_0_330")}
    out = {}
    for k in keys:
        a, d, tw = at(k, "angles"), at(k, "digits_0_330"), at(k + "__random", "angles")
        c = {"holm": bool(holm["angles"][k]), "not_pc12": a["plane"] != [0, 1], "beats_twin": a["score"] > tw["score"],
             "numerals_clear": not (bool(holm["digits_0_330"][k]) and d["plane"] != [0, 1])}
        out[k] = {"score": a["score"], "plane": _plane(a), "p": a["p"], **c, "accepted": all(c.values())}
    return out


def table_planes_decision(ph: dict, layer_of: dict) -> str:
    from mathgeom.report.style import MODEL

    d = planes_decision(ph, layer_of)
    yn = lambda b: "yes" if b else "no"  # noqa: E731
    rows = ["| Model | Angles: best closed plane | p (max over planes) | 1. Holm across models | 2. not PC1–PC2 | 3. > twin | 4. numerals do not cycle | Accepted |", "|---" * 8 + "|"]
    rows += [f"| {MODEL.get(k, k)} | {v['score']:.2f} · {v['plane']} | {_p(v['p'])} | {yn(v['holm'])} | {yn(v['not_pc12'])} | {yn(v['beats_twin'])} | {yn(v['numerals_clear'])} | **{yn(v['accepted'])}** |"
             for k, v in d.items()]
    met = [MODEL.get(k, k) for k, v in d.items() if v["accepted"]]
    verdict = (f"**The rule is met in {', '.join(met)}**: there, the post-hoc result is a circular component beyond PC1–2." if met else
               "*No checkpoint meets the post-hoc rule in the ten coordinate planes examined. Both calendar controls failed the original full-space rule. Other angle components remain unresolved.*")
    return "\n".join(rows + ["", verdict])


def chain_p(s: dict) -> float:
    """p of the pre-registered chain test (docs/prereg.md H-B: Robinson p < .05 AND LOO order p < .05):
    a conjunction of two tests is rejected at level α when both are, so its p is the larger of the two
    (intersection-union test; Berger 1982, Technometrics 24:295, https://doi.org/10.1080/00401706.1982.10487790)."""
    return max(s["robinson_p"], s["loo_order_p"])


def angles_met(a: dict) -> bool:
    """The two angle-side conditions in H-B. The protocol also describes a line-like bare-numeral reference."""
    return a["closure"] < 2 and a["circle_rho"] > a["line_rho"]


def calendar_met(family: dict) -> bool:
    """The original calendar control adds a Robinson permutation test to the two shape conditions."""
    return angles_met(family) and family["robinson_p"] < 0.05


ANGLES_ROW = "H-B angles circle prediction (descriptive rule)"
FIELD_ROW = "H-A1 Δρ trained − random-init ≤ 0 (bootstrap)"


def holm_rows(mp: dict, sh: dict, la: dict, key: str) -> list[tuple[str, float]]:
    """Replay the published family on observed data. Reserve the untested angle slot in every case."""
    n_boot = load_yaml("mvp.yaml")["n_boot"]
    tail = mp[key]["math_primary"]["rsa_boot"]["delta_vs_random_init"]["p_le_0"]
    rows = [(FIELD_ROW, (1 + n_boot * tail) / (1 + n_boot))]
    for family in ("ring_chain", "space_chain"):
        rows.append((f"H-B {family.replace('_', ' ')} (Robinson and LOO order)", chain_p(sh[key][family])))
    rows.extend((f"H-B2 {a} offset consistency", o["p"]) for a, o in la[key]["group_like"]["offsets"].items())
    return rows + [(ANGLES_ROW, 1.0)]


def holm_decisions(mp: dict, sh: dict, la: dict, key: str) -> list[dict]:
    """Published adjustment and sensitivity reserving both non-permutation slots (Holm 1979, https://www.jstor.org/stable/4615733)."""
    from statsmodels.stats.multitest import multipletests

    rows = holm_rows(mp, sh, la, key)
    published = multipletests([p for _, p in rows], method="holm")[1]
    reserved = multipletests([1.0 if n == FIELD_ROW else p for n, p in rows], method="holm")[1]
    return [{"name": n, "p": p, "p_holm": float(old), "reserved_holm": float(new), "reject": bool(old <= .05)}
            for (n, p), old, new in zip(rows, published, reserved)]


AX_NOUN = {"associative": "associativity", "identity": "identity", "divisible": "divisibility", "commutative": "commutativity"}


def axiom_holm_ok(mp: dict, sh: dict, la: dict, key: str, ax: str) -> bool:
    """docs/prereg.md H-B2 for one axiom: (a) above the random-pair null, here Holm-adjusted over the 8 confirmatory
    tests, AND (b) consistency greater in the trained model than in its random-init twin."""
    d = next(x for x in holm_decisions(mp, sh, la, key) if x["name"] == f"H-B2 {ax} offset consistency")
    return d["reject"] and la[key]["group_like"]["offsets"][ax]["consistency"] > la[key + "__random"]["group_like"]["offsets"][ax]["consistency"]


def _and(xs: list[str]) -> str:
    """'none' / 'a' / 'a and b' / 'a, b and c'."""
    return "none" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def table_holm(mp: dict, sh: dict, la: dict, *, historical: bool = False) -> str:
    """Display the as-published decisions or the side-by-side sensitivity on the same saved inputs."""
    columns = "Published rejection at .05" if historical else "Reserved-slot Holm"
    out = [f"| Test | Model | Original input | Published Holm | {columns} |", "|---|---|---:|---:|---:|"]
    notes = []
    for key in mp:
        for d in holm_decisions(mp, sh, la, key):
            if d["name"] == ANGLES_ROW:
                angle = sh[key]["angles"]
                status = "met" if angles_met(angle) else "failed"
                out.append(f"| Angles rule {status} | {key} | rule only | reserved | {'—' if historical else 'reserved'} |")
                cal = ["met" if calendar_met(sh[key][f]) else "failed" for f in ("days", "months")]
                notes.append(f"{key}: closure {angle['closure']:.2f}, circle ρ {angle['circle_rho']:.2f}, line ρ {angle['line_rho']:.2f}. "
                             f"Weekday control {cal[0]}, month control {cal[1]}.")
                continue
            if historical:
                last = "yes" if d["reject"] else "no"
            else:
                last = "reserved" if d["name"] == FIELD_ROW else _p(d["reserved_holm"])
            out.append(f"| {d['name']} | {key} | {_p(d['p'])} | {_p(d['p_holm'])} | {last} |")
    out.extend(["", "The published H-A1 input was (1 + paired bootstrap draws with Δρ ≤ 0) / (1 + total draws). "
                "Its prespecified decision uses the field-label permutation and paired confidence interval. "
                "Each chain uses the larger of its Robinson and leave-one-out permutation p-values. "
                "For a calibrated test, a Holm-adjusted p ≤ .05 rejects its null.", "",
                "The angle-side thresholds are closure < 2 and circle ρ > line ρ. The preregistration also expects a line-like bare-numeral reference. " + " ".join(notes)])
    return "\n".join(out)


SCORE_LEGEND = ("† changes at .05 when the field-map bootstrap slot is reserved. Only Qwen3.5-2B is confirmatory; other checkpoints are robustness comparisons on the same items. ● significant: Holm-adjusted over the 8 pre-registered confirmatory tests for the axiom and chain rows (the angles slot always reserved), "
                "with the trained value above the twin's; for Δ tests the 95% CI lies entirely above 0 (H-A1 also needs Mantel p < .05); for every other row p < .05, unadjusted · "
                "◐ raw p < .05 but not Holm-significant (axiom and chain rows) · ○ not significant · "
                "✗ observed criteria failed. Days and months also failed the full-space rule in every trained checkpoint; a circular angle component remains unresolved. The two angle-side thresholds are met by {twins}. The twins’ bare-numeral distances fit the circle template better than the line. "
                "Chains: p = max(Robinson p, LOO order p), the pre-registered conjunction. "
                "Numbers: the statistic for the trained model. Audit rows (post-hoc, reports/prereg_addendum_lexical.md): field map = lowest lower CI bound of "
                "Δρ against the three lexical baselines; ring chain = Robinson score within the “… domain” items; held-out pair = cosine of abelian group − group "
                "with the “commutative” direction; modifier and group-object rows = trained value vs the highest control; ● = the addendum's decision rule is met.")


def table_scorecard(r: dict) -> str:
    """Hypotheses × models at a glance (all configs merged), as a Markdown table."""
    sc = scorecard_rows(r)
    out = ["| Test | Status | " + " | ".join(sc["models"]) + " |", "|---" * (len(sc["models"]) + 2) + "|"]
    out += [f"| {row['test']} | {row['status']} | " + " | ".join(row["cells"]) + " |" for row in sc["rows"]]
    return "\n".join(out + ["\n" + sc["legend"]])


def scorecard_rows(r: dict) -> dict:
    """Hypotheses × models (shared by the Markdown table and the site). ● Holm-significant / CI excludes 0,
    ◐ raw p < .05 only, ○ not significant, ✗ pre-registered prediction falsified."""
    from mathgeom.report.style import MODEL

    mp, sh, la, st, hi, ph, cf = (r[k] for k in ("map_fields", "shapes", "lattice", "structures", "hierarchy", "posthoc", "chain_frequency"))
    keys = [k for k in MODEL if k in mp]
    ex = lambda ci: ci[0] > 0  # noqa: E731  (CI entirely above 0)

    def axiom(key, name):  # ● pre-registered H-B2 (axiom_holm_ok); ◐ raw p < .05 with trained > twin
        o, tw = la[key]["group_like"]["offsets"][name], la[key + "__random"]["group_like"]["offsets"][name]
        d = next(x for x in holm_decisions(mp, sh, la, key) if x["name"] == f"H-B2 {name} offset consistency")
        above = o["consistency"] > tw["consistency"]
        mark = "●" if d["reject"] and above else "◐" if o["p"] < 0.05 and above else "○"
        sensitive = "†" if above and d["reject"] != (d["reserved_holm"] <= 0.05) else ""
        return f"{mark}{sensitive} {o['consistency']:.2f}"

    def cyc(key):
        e = ph[key]["pc_plane_cycle"]["days"][mp[key]["primary_layer"] - 1]
        return f"{'●' if e['p'] < 0.05 else '○'} {e['score']:.2f}"

    def chain(key, f):  # pre-registered: Robinson p < .05 AND LOO order p < .05 (Holm on their max) AND trained > twin
        s, d = sh[key][f], next(x for x in holm_decisions(mp, sh, la, key) if x["name"].startswith(f"H-B {f.replace('_', ' ')}"))
        above = s["robinson"] > sh[key + "__random"][f]["robinson"]
        mark = '●' if d['reject'] and above else '◐' if d['p'] < 0.05 and above else '○'
        sensitive = '†' if above and d['reject'] != (d['reserved_holm'] <= .05) else ''
        return f"{mark}{sensitive} {s['robinson']:.2f}"

    def angles(key):
        return f"{'met' if angles_met(sh[key]['angles']) else '✗'} {sh[key]['angles']['closure']:.2f}"

    def h_a1(key):  # pre-registered H-A1: (a) Mantel p < .05 AND (b) the Δρ CI vs the twin excludes 0
        return ha1_supported(mp, key)

    conf_, pre, added = "MVP confirmatory; others robustness", "pre-registered", "added by plan audit"
    planes = planes_decision(ph, {k: mp[k]["primary_layer"] for k in keys}) if all("pc_planes_cycle" in ph.get(k, {}) for k in keys) else {}
    audit = {}
    if all(k in r.get("lexical", {}) for k in keys):  # independent audit (reports/prereg_addendum_lexical.md)
        from mathgeom.report.audit import scorecard_audit_rows

        audit = scorecard_audit_rows(r, keys)
    a_row = lambda *ids: [audit[i] for i in ids if i in audit]  # noqa: E731
    rows = [  # the results that survive the audit's word-form controls first, each followed by its audit row
        ("Field map tracks arXiv beyond the twin (H-A1; Mantel p and Δρ CI)", conf_, lambda k: f"{'●' if h_a1(k) else '○'} {mp[k]['math_primary']['rsa']['trained']:.2f}"),
        *a_row("field"),
        ("Hierarchy meets shuffled-tree and positive twin CI criteria (H-A2)", pre, lambda k: f"{'●' if hi[k]['coph_match_p_shuffled_tree'] < .05 and hi[k]['coph_match_delta_vs_random_ci'][0] > 0 else '○'} {hi[k]['coph_match']['trained']:.2f}"),
        ("Space chain ordered (Robinson and LOO order; Holm; > twin)", conf_, lambda k: chain(k, "space_chain")),
        *a_row("space"),
        ("Ring chain ordered (Robinson and LOO order; Holm; > twin)", conf_, lambda k: chain(k, "ring_chain")),
        *a_row("ring"),
        ("Ring / space order beyond frequency", added, lambda k: " / ".join("●" if cf[k][f]["p"] < 0.05 else "○" for f in ("ring_chain", "space_chain"))),
        *[(f"Axiom direction: {a} (offset consistency; Holm)", conf_, lambda k, a=a: axiom(k, a)) for a in la[keys[0]]["group_like"]["offsets"]],
        *a_row("axioms", "abelian", "nonce"),
        ("Lie / topological / algebraic groups as parallelograms", "pre-registered, exploratory", lambda k: f"{'●' if st[k]['group_objects']['parallelograms']['p'] < 0.05 else '○'} {st[k]['group_objects']['parallelograms']['cos']:.2f}"),
        *a_row("group_objects"),
        ("Days / months pass the original full-space circle control", "pre-registered control",
         lambda k: " / ".join("met" if calendar_met(sh[k][f]) else "failed" for f in ("days", "months"))),
        ("Days form a cycle (positive control; PC plane)", "positive control; post-hoc statistic", cyc),
        ("Angles form a circle (closure < 2 and circle ρ > line ρ)", conf_, angles),
        *([("Angles: closed cycle in any top-5 PC plane (addendum rule)", "post-hoc, pre-specified addendum", lambda k: f"{'●' if planes[k]['accepted'] else '○'} {planes[k]['score']:.2f}"),
           ("Days / months: a loop that closes in some top-5 PC plane (p < .05, unadjusted)", "post-hoc, descriptive",
            lambda k: " / ".join(("●" if e["p"] < 0.05 else "○") + f" {e['score']:.2f}" for e in (ph[k]["pc_planes_cycle"][f][mp[k]["primary_layer"] - 1] for f in ("days", "months"))))]
          if planes else []),
    ]
    return {"models": [MODEL[k] for k in keys], "rows": [{"test": name, "status": status, "cells": [fn(k) for k in keys]} for name, status, fn in rows],
            "legend": SCORE_LEGEND.format(twins=fact(r, "twins_meet_angles_rule"))}


def ha1_supported(mp: dict, key: str) -> bool:
    """docs/prereg.md H-A1: (a) Mantel p < .05 AND (b) the 95% bootstrap CI of Δ = ρ(trained) − ρ(twin) lies above 0."""
    m = mp[key]["math_primary"]
    return m["rsa_perm_p"] < 0.05 and m["rsa_boot"]["delta_vs_random_init"]["ci"][0] > 0


# ------------------------------------------------------------------ facts: counts in hand-written prose
def _n_of(keys: list[str], ok, noun: str = "models") -> str:
    """'all 5 models' / 'none of the 5 models' / '3 of 5 models (all but A and B)' / '2 of 5 models (A, B)'."""
    from mathgeom.report.style import MODEL

    yes, no = [MODEL[k] for k in keys if ok(k)], [MODEL[k] for k in keys if not ok(k)]
    join = lambda xs: (("that of " if len(xs) == 1 else "those of ") if noun == "twins" else "") + (xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1])  # noqa: E731
    if not no:
        return f"all {len(keys)} {noun}"
    if not yes:
        return f"none of the {len(keys)} {noun}"
    return f"{len(yes)} of {len(keys)} {noun} (" + (f"all but {join(no)}" if len(no) < len(yes) else join(yes)) + ")"


def _span(v: list[float]) -> str:
    """'0.03 to 0.13': the range of a statistic over models (no '-0.00', no en dash next to a minus sign)."""
    f = lambda x: f"{x + 0.0:.2f}".replace("-0.00", "0.00")  # noqa: E731
    return f"{f(min(v))} to {f(max(v))}"


def _nearest_fields(key: str | None, field: str, n: int = 1) -> list[str]:
    """The n fields nearest to `field`: in a trained model's field-centroid RDM at the preregistered layer
    (site/data/<key>.json, written by the report phase), or on arXiv (key None, data/field_distance.json).
    Rows of both matrices follow data/field_distance.json["names"]."""
    import numpy as np

    fd = json.loads((ROOT / "data" / "field_distance.json").read_text())
    names = fd["names"]
    if key is None:
        D = np.array(fd["distance"])
    else:
        s = json.loads((ROOT / "site" / "data" / f"{key}.json").read_text())
        D = np.array(s["fields"]["trained"]["rank"][s["primary_layer"] - 1])  # list index = layer − 1
    i = names.index(field)
    return [names[j] for j in sorted((j for j in range(len(names)) if j != i), key=lambda j: D[i, j])[:n]]


def _runs(idx: list[int]) -> list[tuple[int, int]]:
    """Contiguous runs of sorted integers: [1,2,3,7,8] → [(1,3),(7,8)]."""
    runs: list[list[int]] = []
    for i in idx:
        if runs and i == runs[-1][1] + 1:
            runs[-1][1] = i
        else:
            runs.append([i, i])
    return [tuple(r) for r in runs]


def _compound_share(rc: dict, field: str) -> str:
    """'12 of the 22': primary confirmatory concepts of `field` whose name has the field's root word inside a compound
    (recheck.json "compound_leaks"; second independent audit)."""
    import pandas as pd

    c = pd.read_csv(ROOT / "data" / "concepts.csv")
    c = c[(c.field == field) & c.primary & (c.split == "confirmatory")]
    return f"{int(c.concept.isin(rc['compound_leaks']).sum())} of the {len(c)}"


def _sae_example(r: dict, field: str) -> str:
    """Translate the saved best feature's firing rates into counts on the SAE selection sample."""
    best = r["sae"]["qwen3.5-2b"]["math"]["selective"][field][0]
    sample = r["science"]["sample"]
    inside = sample["fields"][field]
    outside = sample["n"] - inside
    return (f"feature {best['feature']} fired on {round(best['fire_rate_in'] * inside)} of {inside} "
            f"{field.replace('_', '-')} concepts and {round(best['fire_rate_out'] * outside)} of {outside} other math concepts")


def fact(r: dict, spec: str) -> str:
    """Resolve a {{fact:<name>[.<arg>]}} placeholder from the merged results r (paper._results("all")), so that
    counts such as "3 of 5 models" in hand-written prose are computed, not typed. Criteria mirror scorecard_rows."""
    from mathgeom.report.style import FIELD, MODEL

    name, _, arg = spec.partition(".")
    from mathgeom.report import audit as au

    mp, sh, la, st, hi, ph, cf = (r[k] for k in ("map_fields", "shapes", "lattice", "structures", "hierarchy", "posthoc", "chain_frequency"))
    lx, rc = r.get("lexical", {}), r.get("recheck", {})
    keys = [k for k in MODEL if k in mp]
    L = lambda k: mp[k.replace("__random", "")]["primary_layer"] - 1  # noqa: E731  (list index of the pre-registered layer)
    holm = lambda k, prefix: next(d for d in holm_decisions(mp, sh, la, k) if d["name"].startswith(prefix))  # noqa: E731
    closed = lambda k, f: ph[k]["pc_planes_cycle"][f][L(k)]  # noqa: E731
    ang = lambda k, s: sh[k]["angles"]["beyond_reference"][s] if s == "rho_fam_ref" else sh[k]["angles"][s]  # noqa: E731
    fn = {
        "sae_example": lambda: _sae_example(r, arg),
        # chains: the pre-registered conjunction (Holm on max(Robinson p, LOO p)) and trained > twin
        "chain_ordered": lambda: _n_of(keys, lambda k: holm(k, f"H-B {arg.replace('_', ' ')}")["reject"] and sh[k][arg]["robinson"] > sh[k + "__random"][arg]["robinson"]),
        "chain_beyond_frequency": lambda: _n_of(keys, lambda k: cf[k][arg]["p"] < 0.05),
        "twin_chain_beyond_frequency": lambda: _n_of(keys, lambda k: cf[k + "__random"][arg]["p"] < 0.05, "twins"),
        # axioms: Holm decision, raw p, and the token-count-projected variant
        "axiom_holm": lambda: _n_of(keys, lambda k: axiom_holm_ok(mp, sh, la, k, arg)),
        "axiom_raw": lambda: _n_of(keys, lambda k: la[k]["group_like"]["offsets"][arg]["p"] < 0.05),
        "axiom_length_projected": lambda: _n_of(keys, lambda k: la[k]["audit2"]["group_like_offsets"]["length_projected"][arg]["p"] < 0.05),
        "twins_any_offset": lambda: _n_of(keys, lambda k: any(o["p"] < 0.05 for o in la[k + "__random"]["group_like"]["offsets"].values()), "twins"),
        "parallelograms": lambda: _n_of(keys, lambda k: st[k]["group_objects"]["parallelograms"]["p"] < 0.05),
        "twin_parallelograms": lambda: _n_of(keys, lambda k: st[k + "__random"]["group_objects"]["parallelograms"]["p"] < 0.05, "twins"),
        # parent ranks of "Lie group" (arg: trained|random_init . 0 = "group" | 1 = "smooth manifold"), as "a–b" over models
        "parent_rank_range": lambda: (lambda who, i: (lambda v: f"{min(v)}–{max(v)}")([st[k + ("__random" if who == "random_init" else "")]["group_objects"]["parent_ranks"]["Lie group"][int(i)] for k in keys]))(*arg.split(".")),
        "axiom_positive": lambda: _n_of(keys, lambda k: la[k]["group_like"]["offsets"][arg]["consistency"] > 0),
        "twin_axiom_raw": lambda: _n_of(keys, lambda k: la[k + "__random"]["group_like"]["offsets"][arg]["p"] < 0.05, "twins"),
        "twin_offset_range": lambda: _span([o["consistency"] for o in la[arg + "__random"]["group_like"]["offsets"].values()]),
        "offset_null95_range": lambda: _span([o["null95"] for k in keys for o in la[k]["group_like"]["offsets"].values()]),
        # axioms that pass (or fail) the Holm-corrected H-B2 test with trained > twin, in one model (arg = model key)
        "holm_axioms": lambda: _and([AX_NOUN[a] for a in la[arg]["group_like"]["offsets"] if axiom_holm_ok(mp, sh, la, arg, a)]),
        "holm_axioms_not": lambda: _and([AX_NOUN[a] for a in la[arg]["group_like"]["offsets"] if not axiom_holm_ok(mp, sh, la, arg, a)]),
        "aq_collapse": lambda: _n_of(keys, lambda k: la[k]["audit2"]["associative_quasigroup"]["ratio"] < 1),
        "partial_any": lambda: _n_of(keys, lambda k: any(o["p"] < 0.05 for o in la[k]["audit2"]["partial_operation"]["offsets"].values())),
        "identity_lattice_transfer": lambda: _n_of(keys, lambda k: st[k]["transfer"]["identity_lattice"]["p"] < 0.05),
        "field_map_beats_twin": lambda: _n_of(keys, lambda k: ha1_supported(mp, k)),
        # nearest fields (arg "<field>.<target>": models whose nearest field is target; arg "<field>.<n>": arXiv's n nearest)
        "nearest_field": lambda: (lambda f, t: _n_of(keys, lambda k: _nearest_fields(k, f)[0] == t))(*arg.split(".")),
        "arxiv_neighbours": lambda: (lambda f, n: _and([FIELD.get(x, x) for x in _nearest_fields(None, f, int(n))]))(*arg.split(".")),
        "hierarchy_beats_twin": lambda: _n_of(keys, lambda k: hi[k]["coph_match_delta_vs_random_ci"][0] > 0),
        "delta_rel_range": lambda: _span([hi[k]["delta_rel"][arg] for k in keys]),
        "twin_delta_rel_lower": lambda: _n_of(keys, lambda k: hi[k]["delta_rel"]["random_init"] < hi[k]["delta_rel"]["trained"], "twins"),
        "loo_fails": lambda: _n_of(keys, lambda k: sh[k][arg]["loo_order_p"] >= 0.05),
        # angles (arg: line_rho | circle_rho | rho_fam_ref): ranges over trained models / twins, and why the twins meet the rule
        "angles_range": lambda: _span([ang(k, arg) for k in keys]),
        "twin_angles_range": lambda: _span([ang(k + "__random", arg) for k in keys]),
        "twin_circle_significant": lambda: _n_of(keys, lambda k: sh[k + "__random"]["angles"]["circle_rho_p"] < 0.05, "twins"),
        "twin_circle_p_max": lambda: _p(max(sh[k + "__random"]["angles"]["circle_rho_p"] for k in keys)),
        "angles_far": lambda: _n_of(keys, lambda k: sh[k]["angles"]["closure"] > 1),
        "angles_closed_plane": lambda: _n_of(keys, lambda k: planes_decision(ph, {m: mp[m]["primary_layer"] for m in keys})[k]["accepted"]),
        "lower_planes": lambda: " or ".join(sorted({_plane(closed(k, arg)) for k in keys if closed(k, arg)["p"] < 0.05 and closed(k, arg)["plane"] != [0, 1]})),
        "angles_closure_range": lambda: (lambda c: f"{min(c):.2f}–{max(c):.2f}")([sh[k]["angles"]["closure"] for k in keys]),
        # field map across depth: layers (1-based) at or below the max-over-layers null
        "below_null_runs": lambda: (lambda c: (lambda runs: f"{len(runs)} stretch{'es' if len(runs) != 1 else ''} (layers " + ", ".join(f"{a + 1}–{b + 1}" if b > a else f"{a + 1}" for a, b in runs)
                                    + f" of {len(c['trained'])})")(_runs([i for i, v in enumerate(c["trained"]) if v <= c["max_null95"]])))(mp[arg]["math_primary"]["layer_curve"]),
        "clears_null_every_layer": lambda: _n_of(keys, lambda k: min(mp[k]["math_primary"]["layer_curve"]["trained"]) > mp[k]["math_primary"]["layer_curve"]["max_null95"]),
        "twin_curve_max": lambda: f"{max(max(mp[k]['math_primary']['layer_curve']['random_init']) for k in keys):+.3f}",
        # specificity (post-hoc matched clustering): control fields beat most random 4-field math subsets
        "control_beats_most_math_subsets": lambda: _n_of(keys, lambda k: ph[k]["matched_clustering"]["frac_math_subsets_ge_control"] < 0.5),
        # hierarchy (H-A2) against shuffled trees and the spectrum-matched Gaussian, per tree measure
        "beats_shuffled_trees": lambda: _n_of(keys, lambda k: hi[k]["coph_match_p_shuffled_tree"] < 0.05),
        "gaussian_more_treelike": lambda: _n_of(keys, lambda k: hi[k]["gaussian_null"][f"{arg}_p"] < 0.05),
        # cycles: the PC1–2 cycle score, and the closed-cycle test over the top-5 PC planes (post-hoc 4)
        "top2_cycle_perfect": lambda: _n_of(keys, lambda k: ph[k]["pc_plane_cycle"][arg][L(k)]["score"] >= 0.999),
        "closes_top2": lambda: _n_of(keys, lambda k: closed(k, arg)["p"] < 0.05 and closed(k, arg)["plane"] == [0, 1]),
        "closes_lower_plane": lambda: _n_of(keys, lambda k: closed(k, arg)["p"] < 0.05 and closed(k, arg)["plane"] != [0, 1]),
        "twin_closes": lambda: _n_of(keys, lambda k: closed(k + "__random", arg)["p"] < 0.05, "twins"),
        "line_beats_circle": lambda: _n_of(keys, lambda k: sh[k][arg]["line_rho"] > sh[k][arg]["circle_rho"]),
        "twins_meet_angles_rule": lambda: _n_of(keys, lambda k: angles_met(sh[k + "__random"]["angles"]), "twins"),
        # independent audit (reports/prereg_addendum_lexical.md): decision rules D1–D6, D13 and ranges over models
        "field_beyond_lexical": lambda: _n_of(keys, lambda k: au.field_beyond_ok(lx, k)),
        "field_beats_baseline": lambda: _n_of(keys, lambda k: lx[k]["field_map"]["boot"][f"delta_vs_{arg}"]["ci"][0] > 0),
        # a baseline's own field map (arg: char3 | word_bag | layer0_bag): Mantel p < .05 and its ρ / p ranges
        "lexical_field_significant": lambda: _n_of(keys, lambda k: lx[k]["field_map"]["mantel_p"][arg] < 0.05),
        "lexical_field_range": lambda: _span([lx[k]["field_map"]["rsa"][arg] for k in keys]),
        "lexical_field_p_range": lambda: (lambda v: f"{_p(min(v))} to {_p(max(v))}")([lx[k]["field_map"]["mantel_p"][arg] for k in keys]),
        # how well each random-init twin keeps exact word composition: cosine of lexically duplicated pairs (range over axioms)
        "twin_dup_by_model": lambda: "; ".join(f"{MODEL[k]} {_span([d['dup_mean'] for d in lx[k]['group_like']['decomposition']['twin'].values() if d.get('dup_mean') is not None])}" for k in keys),
        "bca_twin_below_zero": lambda: _n_of(keys, lambda k: lx[k]["bootstrap"]["random_init"]["bca"][1] < 0, "twins"),
        "axiom_beyond_lexical": lambda: _n_of(keys, lambda k: au.axiom_beyond_ok(lx, la, k, arg)),
        "abelian_transfer": lambda: _n_of(keys, lambda k: au.abelian_ok(lx, k)),
        "nonce_above": lambda: _n_of(keys, lambda k: au.nonce_above_ok(lx, k)),
        "group_objects_beyond": lambda: _n_of(keys, lambda k: au.group_objects_ok(lx, st, k)),
        "ring_within": lambda: _n_of(keys, lambda k: au.ring_within_ok(lx, k)),
        "space_block": lambda: _n_of(keys, lambda k: au.space_blocks_ok(lx, k)[int(arg)]),
        "disjoint_range": lambda: _span([lx[k]["group_like"]["decomposition"]["trained"][arg]["disjoint_mean"] for k in keys]),
        "dup_range": lambda: _span([lx[k]["group_like"]["decomposition"]["trained"][arg]["dup_mean"] for k in keys]),
        "sublattice_beyond": lambda: _n_of(keys, lambda k: (lambda s: s["trained"][arg]["consistency"] > max(s[b][arg]["consistency"] for b in au.BASES))(lx[k]["group_like"]["sublattice"])),
        "sublattice_range": lambda: _span([lx[k]["group_like"]["sublattice"]["trained"][arg]["consistency"] for k in keys]),
        "abelian_range": lambda: _span([lx[k]["group_like"]["abelian_heldout"]["trained"]["cos"] for k in keys]),
        "nonce_range": lambda: _span([lx[k]["nonce_modifier"][arg]["trained"]["consistency"] for k in keys]),
        # second independent audit (recheck.json; docs/deviations.md 2026-11-22): H-A1 on stricter concept sets (arg = set name)
        "strict_ha1": lambda: _n_of(keys, lambda k: au.strict_ha1_ok(rc, k, arg)),
        "strict_beyond": lambda: _n_of(keys, lambda k: au.strict_beyond_ok(rc, k, arg)),
        "strict_rho_range": lambda: _span([rc[k]["flag_sensitivity"][arg]["rsa"]["trained"] for k in keys]),
        "strict_rho_change_range": lambda: _span([rc[k]["flag_sensitivity"][arg]["rsa"]["trained"] - rc[k]["flag_sensitivity"]["primary"]["rsa"]["trained"] for k in keys]),
        # ... and the matched-modifier control of the held-out abelian test
        "abelian_beats_nonce": lambda: _n_of(keys, lambda k: au.abelian_margin(rc, k) > 0),
        "abelian_margin_range": lambda: _span([au.abelian_margin(rc, k) for k in keys]),
        "nonce_group_range": lambda: _span([max(v for m, v in rc[k]["abelian_vs_modifiers"]["same_head"].items() if m != "commutative") for k in keys]),
        "abelian_beaten_by_null": lambda: _n_of(keys, lambda k: rc[k]["abelian_vs_modifiers"]["n_null_ge"] > 0),
        "abelian_null_top_pairs": lambda: _and(sorted({" → ".join(rc[k]["abelian_vs_modifiers"]["null_top"]["pair"]) for k in keys})),
        "abelian_null_top_range": lambda: _span([rc[k]["abelian_vs_modifiers"]["null_top"]["cos"] for k in keys]),
        # sizes of the hand-checked lists in configs/flag_audit.yaml (arg: people_and_places | adjectives | non_concepts)
        "flag_list_n": lambda: str(len((lambda fa: fa["missed_eponyms"].get(arg) or fa.get(arg))(load_yaml("flag_audit.yaml")))),
        # "12 of the 22": primary confirmatory concepts of one field (arg) whose name has the field's root inside a compound
        "compound_share": lambda: _compound_share(rc, arg),
    }[name]
    return fn()


def table_hierarchy(h: dict) -> str:
    rows = ["| Model | super-tree match (cophenetic ρ): trained / twin / layer-0 | shuffled-tree p (null95) | Δ trained − twin [95% CI] | cophenetic c trained / twin (Gaussian 95th pct) | relative Gromov δ trained / twin (Gaussian 5th pct) |", "|---|---|---|---|---|---|"]
    for key, r in h.items():
        cm, cc, dl, g = r["coph_match"], r["coph_c"], r["delta_rel"], r["gaussian_null"]
        rows.append(f"| {key} | {cm['trained']:.3f} / {cm['random_init']:.3f} / {cm['layer0']:.3f} | {_p(r['coph_match_p_shuffled_tree'])} ({r['coph_match_null95']:.3f}) | "
                    f"{_ci(r['coph_match_delta_vs_random_ci'])} | {cc['trained']:.3f} / {cc['random_init']:.3f} ({g['coph_c_95']:.3f}) | {dl['trained']:.3f} / {dl['random_init']:.3f} ({g['delta_rel_5']:.3f}) |")
    return "\n".join(rows)


def table_baselines(b: dict) -> str:
    rows = ["| Model | concept set | n | field ρ: LLM / Qwen3-Embedding / fastText | Δ LLM − Qwen3-Emb [CI] | Δ LLM − fastText [CI] | LOO acc: LLM / Qwen3-Emb / fastText |", "|---|---|---|---|---|---|---|"]
    for key, res in b.items():
        if key == "infinigram":
            continue
        for sub, r in res.items():
            rsa, bt, la = r["rsa"], r["boot"], r["loo_acc"]
            ft = f"{rsa['fasttext']:.3f}" if "fasttext" in rsa else "—"
            dft = _ci(bt["delta_vs_fasttext"]["ci"]) if "delta_vs_fasttext" in bt else "—"
            lft = f"{la['fasttext']['acc']:.3f}" if "fasttext" in la else "—"
            rows.append(f"| {key} | {sub} | {r['n']} | {rsa['llm_trained']:.3f} / {rsa['qwen3_embedding']:.3f} / {ft} | {_ci(bt['delta_vs_qwen3_embedding']['ci'])} | {dft} | "
                        f"{la['llm_trained']['acc']:.3f} / {la['qwen3_embedding']['acc']:.3f} / {lft} |")
    ig = b.get("infinigram", {})
    if ig:
        rows.append(f"\ninfini-gram ({ig['index']}): Spearman ρ(wordfreq Zipf, log count) = {ig['rho_zipf_vs_log_count']:.3f}; concepts with zero count: {ig['frac_zero']:.1%}.")
    return "\n".join(rows)


def table_comparison(r: dict, rv: dict, rt: dict, key: str = "qwen3.5-2b") -> str:
    """Systems × metrics for the confirmatory model at its pre-registered layer: the method (trained residual
    stream) beside its controls, name-only baselines and ablations, for the README's side-by-side comparison.

    Global context: r is the five-model merge (paper._results("all")), rv the mvp_variants results (other
    templates) and rt the twin_seeds results. Every cell is read from those JSON files, never typed; "—" marks a
    system that was not run on that test. Significance and Holm decisions stay in the scorecard."""
    sh, la, lx, mp = r["shapes"], r["lattice"], r["lexical"][key], r["map_fields"][key]["math_primary"]
    f = lambda x: "—" if x is None else x if isinstance(x, str) else f"{x + 0.0:.2f}".replace("-0.00", "0.00")  # noqa: E731
    span = lambda xs: f"{f(min(xs))} to {f(max(xs))}"  # noqa: E731  (range over the four extra twin seeds)

    def row(group, name, field=None, space=None, ring=None, assoc=None, comm=None, angles=None):
        return f"| {group} | {name} | " + " | ".join(map(f, (field, space, ring, assoc, comm, angles))) + " |"

    def checkpoint(k, group, name):  # a trained checkpoint or a twin, with every test (k ends in "__random" for a twin)
        g, base = la[k]["group_like"]["offsets"], k.replace("__random", "")
        field = r["map_fields"][base]["math_primary"]["rsa"]["random_init" if k != base else "trained"]
        return row(group, name, field, sh[k]["space_chain"]["robinson"], sh[k]["ring_chain"]["robinson"],
                   g["associative"]["consistency"], g["commutative"]["consistency"], sh[k]["angles"]["closure"])

    def offs(o):  # (associative, commutative) offset consistency
        return o["associative"]["consistency"], o["commutative"]["consistency"]

    seeds = [v for s, v in rt["twins"][key].items() if s.startswith("seed") and s != "seed0"]  # seed0 is the main twin
    null = la[key]["group_like"]["offsets"]
    ft, emb = r["baselines"][key]["fasttext_covered"], r["baselines"][key]["all_primary"]
    strict, primary = (r["recheck"][key]["flag_sensitivity"][s] for s in ("strict", "primary"))
    vs, vl = rv["shapes"][key], rv["lattice"][key]["group_like"]["offsets"]
    a2 = la[key]["audit2"]["group_like_offsets"]
    lex = lambda b, fam: lx["chains"][fam].get(b, {}).get("robinson" if fam != "angles" else "closure")  # noqa: E731
    rows = ["| Group | System | Field map ρ with arXiv ↑ | Space chain Robinson ↑ | Ring chain Robinson ↑ | Associative offsets ↑ | Commutative offsets ↑ | Angles closure (circle < 2) |",
            "|---|---|---|---|---|---|---|---|",
            checkpoint(key, "**Method**", "**Qwen3.5-2B-Base, residual stream at the concept's last token**"),
            checkpoint(key + "__random", "Control", "Random-init twin (same architecture and tokenizer, no learning)"),
            row("Control", f"{len(seeds)} more random-init twins (other seeds; range)", span([s["field_rho"] for s in seeds]),
                span([s["chains"]["space_chain"]["robinson"] for s in seeds]), span([s["chains"]["ring_chain"]["robinson"] for s in seeds]),
                span([s["offsets"]["associative"]["consistency"] for s in seeds]), span([s["offsets"]["commutative"]["consistency"] for s in seeds])),
            row("Control", "Null, 95th percentile (permutation for chains, random pairs for offsets)", None, sh[key]["space_chain"]["robinson_null95"],
                sh[key]["ring_chain"]["robinson_null95"], null["associative"]["null95"], null["commutative"]["null95"]),
            row("Baseline", "Names' character 3-grams (spelling; no model)", lx["field_map"]["rsa"]["char3"], lex("char3", "space_chain"),
                lex("char3", "ring_chain"), *offs(lx["group_like"]["offsets"]["char3"]), lex("char3", "angles")),
            row("Baseline", "Names' bag of words (no model)", lx["field_map"]["rsa"]["word_bag"], None, None, *offs(lx["group_like"]["offsets"]["word_bag"])),
            row("Baseline", "The model's own input embeddings, summed over the name's tokens (no context)", lx["field_map"]["rsa"]["layer0_bag"],
                lex("layer0_bag", "space_chain"), lex("layer0_bag", "ring_chain"), *offs(lx["group_like"]["offsets"]["layer0_bag"]), lex("layer0_bag", "angles")),
            row("Baseline", "Same model, layer 0 (embedding output in the prompt)", mp["rsa"]["layer0"]),
            row("Baseline", "Qwen3-Embedding-0.6B (text-embedding model)", emb["rsa"]["qwen3_embedding"]),
            row("Baseline", f"fastText word vectors, on the {ft['n']} concepts they cover (Qwen3.5-2B on the same concepts: {f(ft['rsa']['llm_trained'])})", ft["rsa"]["fasttext"]),
            row("Ablation", "Read-out: mean over the concept's tokens instead of its last token", mp["variants"]["pool"], None, None, *offs(a2["pool"])),
            row("Ablation", "All-but-the-top: the top d/100 principal components removed (pre-registered variant)", mp["variants"]["abtt"]),
            row("Ablation", "Token-count direction projected out", None, None, None, *offs(a2["length_projected"])),
            row("Ablation", f"Concepts the frozen flag rules missed removed ({strict['n']} of {primary['n']} concepts kept; second audit)", strict["rsa"]["trained"]),
            row("Ablation", "Templates that name the sub-field (leakage check)", rv["map_fields"][key]["math_primary"]["rsa"]["trained"]),
            row("Ablation", "Family templates without any domain context", None, vs["space_chain"]["robinson"], vs["ring_chain"]["robinson"], *offs(vl), vs["angles"]["closure"]),
            checkpoint("qwen2.5-1.5b", "Ablation: math training", "Qwen2.5-1.5B (base checkpoint)"),
            checkpoint("qwen2.5-math-1.5b", "Ablation: math training", "Qwen2.5-Math-1.5B (Qwen2.5-1.5B with continued math pretraining)")]
    legend = ("Qwen3.5-2B-Base at its pre-registered layer (relative depth 0.5) unless the row names another checkpoint. "
              "**Field map ρ:** Spearman correlation between the field-centroid distance matrix and arXiv cross-listing distance. "
              "**Robinson:** the fraction of ordered triples i < j < k whose outer distance is the largest (1 = perfectly ordered, about 1/3 for random labels). "
              "**Offsets:** mean cosine between the difference vectors of structure pairs that differ only in that axiom (1 = parallel). "
              "**Angles closure:** d(0°, 330°) divided by the mean neighbour step; the pre-registered circle needed < 2 together with circle ρ > line ρ. "
              "↑ higher means closer to the ground truth. — not run on that test: the bag of words gives one-word chain items a constant distance matrix; "
              "the extra twin seeds were not run on angles; the text-embedding baselines, layer 0, all-but-the-top and the concept-set and sub-field-template ablations "
              "are field-map analyses; the read-out and token-count ablations cover only the columns shown. "
              "Significance, Holm decisions and confidence intervals: the scorecard above and the results tables below.")
    return "\n".join(rows + ["", legend])


def table_smds(s: dict) -> str:
    rows = ["| Family | Model | SMDS line score (null95, p) | SMDS discrete-circle score (null95, p) | preferred (vs null) |", "|---|---|---|---|---|"]
    fams = [k for k in next(iter(s.values())) if k != "primary_layer"]
    for f in fams:
        for key, r in s.items():
            e, c = r[f]["euclidean"], r[f]["discrete_circular"]
            from mathgeom.analyses.smds_fit import preferred

            rows.append(f"| {f} | {key} | {e['score']:.3f} ({e['null95']:.3f}, {_p(e['p'])}) | {c['score']:.3f} ({c['null95']:.3f}, {_p(c['p'])}) | {preferred(r[f])} |")
    return "\n".join(rows)


def table_structures(s: dict) -> str:
    rows = ["| Model | commutativity transfer cos (null95, p) | identity transfer cos (p) | group-object parallelograms cos (null95, p) | parent ranks: topological / Lie / algebraic group |", "|---|---|---|---|---|"]
    for key, r in s.items():
        t, go = r["transfer"], r["group_objects"]
        pr = go["parent_ranks"]
        rows.append(f"| {key} | {t['commutative']['cos']:+.3f} ({t['commutative']['null95']:.3f}, {_p(t['commutative']['p'])}) | {t['identity']['cos']:+.3f} ({_p(t['identity']['p'])}) | "
                    f"{go['parallelograms']['cos']:+.3f} ({go['parallelograms']['null95']:.3f}, {_p(go['parallelograms']['p'])}) | "
                    f"{pr['topological group']} / {pr['Lie group']} / {pr['algebraic group']} (of {go['pool_size']}) |")
    return "\n".join(rows)


def table_mathlib(reviewed: dict, original: dict) -> str:
    """Compare the archived automatic matches and depths with the sense-reviewed validation."""
    rows = ["| Matches (curated YAML / CamelCase) | Median depth | ρ(mean rating, depth) [95% CI] (p) | ρ adjusting for Zipf | ρ per judge |",
            "|---|---|---|---|---|"]
    for label, record in (("Original automatic", original), ("Sense-reviewed", reviewed)):
        src = record["n_by_source"]
        judges = "; ".join(f"{j.split('/')[-1]}: {rho:+.2f}" for j, rho in record["rho_per_judge"].items())
        rows.append(f"| {label}, {record['n_matched']} of {record['n_math_concepts']} "
                    f"({src.get('mathlib_yaml', 0)} / {src.get('camelcase', 0)}) | {record['depth_median']:.0f} | "
                    f"{record['rho_mean_rating_depth']:+.3f} {_ci(record['ci95'])} ({_p(record['p'])}) | "
                    f"{record['rho_partial_zipf']:+.3f} | {judges} |")
    rows += ["", "Fraction of each field’s glossary concepts matched, before and after the declaration review.", "",
             "| Field | Original automatic | Sense-reviewed |", "|---|---|---|"]
    for field, coverage in original["coverage_by_field"].items():
        rows.append(f"| {field} | {coverage:.3f} | {reviewed['coverage_by_field'][field]:.3f} |")
    return "\n".join(rows)


def table_chain_frequency(cf: dict) -> str:
    """Plan H-B frequency control: chain order beyond log-frequency and token count (second audit)."""
    rows = ["| Chain | Model | ρ(order, Zipf) | ρ(order, token count) | LOO order beyond covariates (null95, p) |", "|---|---|---|---|---|"]
    for name in next(iter(cf.values())):
        for key, res in cf.items():
            b = res[name]
            rows.append(f"| {name} | {key} | {b['rho_rank_covariates'][0]:+.2f} | {b['rho_rank_covariates'][1]:+.2f} | {b['loo_order_beyond']:+.2f} ({b['null95']:.2f}, {_p(b['p'])}) |")
    return "\n".join(rows)


def table_lattice_probes(la: dict, st: dict) -> str:
    """Flagged lattice items and lattice-like identity transfer (second audit, exploratory)."""
    rows = ["| Model | associative quasigroup: d(·, group) / d(·, quasigroup) (3 nearest) | inverse semigroup: 3 nearest | identity direction → lattice-like pairs: cos (null95, p) |", "|---|---|---|---|"]
    for key, res in la.items():
        a, t = res["audit2"], st[key]["transfer"]["identity_lattice"]
        rows.append(f"| {key} | {a['associative_quasigroup']['ratio']:.2f} ({', '.join(a['associative_quasigroup']['nearest'])}) | {', '.join(a['inverse_semigroup']['nearest'])} | {t['cos']:+.3f} ({t['null95']:.3f}, {_p(t['p'])}) |")
    return "\n".join(rows)


def table_lattice_variants(la: dict) -> str:
    """Group-like offsets on mean-pooled tokens / with the token-count direction removed; partial-operation family."""
    rows = ["| Model | Variant | offset consistency per axiom: obs / null95 (p) |", "|---|---|---|"]
    for key, res in la.items():
        a = res["audit2"]
        for name, offs in (("group-like, mean-pooled tokens", a["group_like_offsets"]["pool"]), ("group-like, token-count direction removed", a["group_like_offsets"]["length_projected"]),
                           ("partial-operation family", a["partial_operation"]["offsets"])):
            rows.append(f"| {key} | {name} | " + "; ".join(f"{ax}: {o['consistency']:.2f} / {o['null95']:.2f} ({_p(o['p'])})" for ax, o in offs.items()) + " |")
    return "\n".join(rows)


def table_judges(j: dict) -> str:
    rows = ["| Judges | n concepts | mean pairwise Spearman | ICC(2,1) | ICC(2,k) |", "|---|---|---|---|---|",
            f"| {', '.join(j['judges'])} | {j['n']} | {j['mean_pairwise_spearman']:.3f} | {j['icc2_1']:.3f} | {j['icc2_k']:.3f} |"]
    return "\n".join(rows)


def table_axes(a: dict) -> str:
    rows = ["| Model | PC | explained var | ρ with applied (historical concept-level p) | ρ with abstraction (p) |", "|---|---|---|---|---|"]
    for key, r in a.items():
        for pc, ev in zip(r["pcs"], r["explained_var"]):
            rows.append(f"| {key} | {pc['pc']} | {ev:.3f} | {pc['rho_applied']:+.3f} ({_p(pc['p_applied'])}) | {pc['rho_abstraction']:+.3f} ({_p(pc['p_abstraction'])}) |")
        rows.append(f"| {key} | 5-fold CV ridge readout of abstraction | | | ρ = {r['cv_ridge_rho_abstraction']:+.3f} |")
        for pc in r.get("pcs_with_infinigram", []):
            rows.append(f"| {key} | {pc['pc']} (+ infini-gram covariate) | | {pc['rho_applied']:+.3f} | {pc['rho_abstraction']:+.3f} |")
    return "\n".join(rows)


def table_causal(c: dict) -> str:
    rows = ["| Model | Chain | baseline acc (gate) | noise scale | acc, chain-subspace noise | acc, random-subspace noise (mean of 5) |", "|---|---|---|---|---|---|"]
    for key, r in c.items():
        for name, v in r.items():
            if not isinstance(v, dict):
                continue
            if not v["scales"]:
                rows.append(f"| {key} | {name} | {v['baseline_acc']:.3f} ({v['gate']}) — gate not passed | — | — | — |")
            for s, sv in v["scales"].items():
                rows.append(f"| {key} | {name} | {v['baseline_acc']:.3f} ({v['gate']}) | {s} | {sv['acc_chain_subspace']:.3f} | {sv['acc_random_subspace_mean']:.3f} |")
    return "\n".join(rows)


def table_sae(s: dict) -> str:
    rows = ["| Model | SAE block | ρ field map (SAE code) | LOO acc math / control | features math-only / shared / control-only |", "|---|---|---|---|---|"]
    for key, r in s.items():
        rows.append(f"| {key} | {r['sae_block']} | {r['math']['rsa_sae']:.3f} | {r['math']['loo_acc_sae']:.3f} / {r['control']['loo_acc_sae']:.3f} | {r['features_math_only']} / {r['features_shared']} / {r['features_control_only']} |")
    return "\n".join(rows)


def table_calibration(cal: dict) -> str:
    desc = {
        "concept_linear_null": "concept level, nuisance correctly specified (null)",
        "concept_itemnoise_null": "concept level, item-level noise / nonlinear link (null)",
        "field_pure_null": "field level, representation unrelated to fields (null)",
        "field_confounded_null": "field level, nuisance = noisy proxy of a confounder (null)",
        "field_alternative": "field level, true field geometry present (power)",
    }
    rows = ["| Scenario | Rejection rate at α=0.05 (± SE) | n simulations |", "|---|---|---|"]
    for k, v in cal.items():
        rows.append(f"| {desc.get(k, k)} | {v['reject_rate_0.05']:.3f} ± {v['se']:.3f} | {v['n_sims']} |")
    return "\n".join(rows)


# ------------------------------------------------------------------ assemble
def build_model_figures(cfg: Config, outdir) -> list[str]:
    """Per-model static figures (report/figures/*) for every model of this config → file names."""
    from mathgeom.report import style
    from mathgeom.report.figures import axes, families, lattice, maps

    style.use_style()
    mp = _j(cfg, "map_fields.json")
    figs = maps.build(cfg, mp, outdir)
    figs += families.build(cfg, _j(cfg, "shapes.json"), _j(cfg, "posthoc.json"), _j(cfg, "chain_frequency.json"), outdir)
    figs += lattice.build(cfg, _j(cfg, "lattice.json"), outdir)
    if _j(cfg, "axes.json"):
        figs += axes.build(cfg, _j(cfg, "axes.json"), _j(cfg, "mathlib.json") or None, {k: v["primary_layer"] for k, v in mp.items()}, outdir)
    return [f if f.endswith(".gif") else f + ".png" for f in figs]


def audit_sections(cfg: Config, fams: dict, sh: dict, la: dict, st: dict) -> dict[str, str]:
    """Report sections of the independent audit (reports/prereg_addendum_lexical.md, post-hoc), where its results exist."""
    from mathgeom.report import audit

    out, A = {}, "AUDIT (post-hoc, reports/prereg_addendum_lexical.md) "
    lx = _j(cfg, "lexical.json")
    if lx:
        out[A + "D1: field map vs word-form baselines (character 3-grams, word bag, layer-0 token bag)"] = audit.table_field(lx)
        out[A + "D2: axiom offsets vs word-form baselines; lexically duplicated vs disjoint cosine pairs"] = audit.table_offsets(lx, la)
        out[A + "D2: axiom offsets on the 8 names without “commutative”"] = audit.table_sublattice(lx)
        out[A + "D3: does the “commutative” direction predict abelian group − group?"] = audit.table_abelian(lx)
        if all("nonce_modifier" in v for _, v in audit._models(lx)):
            out[A + "D13: X → m X for m = commutative / wooden / zorbic"] = audit.table_nonce(lx)
        if st:
            out[A + "D4: group-object parallelograms vs word-form baselines"] = audit.table_group_objects(lx, st)
        out[A + "D5–D6: order within the ring chain's “… domain” items and within the space chain's topical blocks"] = audit.table_blocks(lx)
        out[A + f"D5: ordered families on word-form baselines ({cfg.models[0]['key']} tokenizer)"] = audit.table_chains(lx, cfg.models[0]["key"])
        if "block_only_simulation" in lx:
            out[A + "D7: how often head-noun clusters alone pass the pre-registered chain test"] = audit.table_block_simulation(lx)
        out[A + "D11: bootstrap bias and BCa intervals of the field map"] = audit.table_bootstrap(lx)
    if any("loo_order_rel" in v.get(f, {}) for v in sh.values() for f in fams["chains"]):
        out[A + "D9–D10: LOO order with 10,000 permutations; pre-registered α = 10 vs a scale-relative α"] = audit.table_loo_alpha(sh, fams)
    tw = ROOT / "results" / "twin_seeds" / "twins.json"
    if cfg.name == "mvp" and tw.exists():
        out[A + "D12: twin statistics across random-init seeds (configs/twin_seeds.yaml)"] = audit.table_twins(json.loads(tw.read_text()))
    return out


# These three headings changed when the test accounting and the mathematical description were corrected.
# GitHub custom anchors keep links to the pre-audit reports usable: https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#custom-anchors
HOLM_HEADING = "Multiplicity: published eight-slot Holm and reserved-slot sensitivity. H-A1 uses a CI decision and the deterministic angle slot is always reserved"
PROFILES_HEADING = "H-B2 sampled axiom profiles (offset consistency = mean cosine of same-axiom difference vectors)"
VARIANTS_HEADING = "H-B2 exploratory (second audit): offset variants and the partial-operation family"
HISTORICAL_FRAGMENTS = {
    HOLM_HEADING: ("multiplicity-holm-correction-over-the-8-pre-registered-confirmatory-tests-the-angles-prediction-is-a-"
                   "decision-rule-without-a-p-and-enters-with-p--1-when-falsified-audit-d8-h-a1-bootstrap-p--1--"
                   "resamples-with-δ--01--2000-chain-p--maxrobinson-p-loo-order-p"),
    PROFILES_HEADING: "h-b2-axiom-lattices-offset-consistency--mean-cosine-of-same-axiom-difference-vectors",
    VARIANTS_HEADING: "h-b2-exploratory-second-audit-offset-variants-and-the-partial-operation-lattice",
}


def phase_report(cfg: Config, *, saved_figures: bool = False) -> None:
    sub = cfg.raw.get("figure_subdir", "")  # variant configs reuse model keys: keep their figures apart
    fams = load_yaml("families.yaml")
    mp, sh, la = _j(cfg, "map_fields.json"), _j(cfg, "shapes.json"), _j(cfg, "lattice.json")
    if saved_figures:
        import re
        existing = (ROOT / "reports" / f"{cfg.name}_results.md").read_text(encoding="utf-8")
        figs = re.findall(r"^!\[([^\]]+)\]\(figures/", existing, re.M)
        if not figs or any(not (ROOT / "reports/figures" / sub / f).is_file() for f in figs):
            raise ValueError(f"Incomplete saved figure set for {cfg.name}")
    else:
        figs = build_model_figures(cfg, ROOT / "reports" / "figures" / sub if sub else ROOT / "reports" / "figures")
    cal = _j(cfg, "calibration.json")
    sections = {
        "Method validation: calibration of partial RDM regression (Freedman–Lane), simulation study": table_calibration(cal) if cal else "*not run*",
        "H-A1 field map (field-centroid RSA vs arXiv cross-listing distance; LOO nearest-centroid field accuracy)": table_field_map(mp),
        "POST-HOC: field-map ρ after removing the top-k principal components (all-but-the-top sweep)": table_posthoc(_j(cfg, "posthoc.json")) if _j(cfg, "posthoc.json") else "*not run*",
        "POST-HOC: cyclic order in the top-2-PC plane at the pre-registered layer (1 = every item's angular neighbour is its true successor; an open arc also scores 1; positive-control debug)": table_cycles(_j(cfg, "posthoc.json"), {k: v["primary_layer"] for k, v in _j(cfg, "shapes.json").items()}) if _j(cfg, "posthoc.json") else "*not run*",
        "POST-HOC 4 (reports/prereg_addendum_3d.md): closed cycle in the best plane of PC1–5 at the pre-registered layer (score · plane · max-over-planes p; twin in brackets)": table_planes_cycle(_j(cfg, "posthoc.json"), {k: v["primary_layer"] for k, v in _j(cfg, "shapes.json").items()}) if _j(cfg, "posthoc.json") else "*not run*",
        HOLM_HEADING: table_holm(mp, sh, la),
        "H-A1c clustering specificity: math fields vs non-math control fields": table_clustering(mp),
        "H-B shape families (primary layer; permutation p-values; † = post-hoc statistic, see docs/deviations.md)": table_shapes(sh, fams),
        "H-B negative control: random 11-item lists of math concepts (should reject ≈5%)": table_negative_control(sh),
        "H-B number-coded families: structure beyond the number reference": table_beyond_reference(sh, fams),
        PROFILES_HEADING: table_lattice(la),
    }
    st = _j(cfg, "structures.json")
    if _j(cfg, "chain_frequency.json"):
        sections["H-B frequency control (plan; second audit): chain order beyond Zipf frequency and token count"] = table_chain_frequency(_j(cfg, "chain_frequency.json"))
    if all("audit2" in r for r in la.values()) and st:
        sections["H-B2 exploratory (second audit): flagged items and lattice-like identity transfer"] = table_lattice_probes(la, st)
        sections[VARIANTS_HEADING] = table_lattice_variants(la)
    for title, name, fn in (("H-A2 hierarchy as pre-registered: cophenetic correlation (UPGMA) vs super-tree; spectrum-matched Gaussian and Gromov δ (plan)", "hierarchy.json", table_hierarchy),
                            ("Baselines: field map from fastText and Qwen3-Embedding vs the LLM (paired bootstrap); infini-gram covariate", "baselines.json", table_baselines),
                            ("Secondary: SMDS line vs discrete-circle fits, each vs label-shuffled refits", "smds.json", table_smds),
                            ("H-B2 tests 4–5: axiom transfer to ring-like pairs; group objects (parent ranks = nearest-neighbour rank of [group, other parent])", "structures.json", table_structures),
                            ("H-A4 judges: agreement of LLM abstraction raters", "judges.json", table_judges),
                            ("H-A4 judge validation: mean rating vs Mathlib import depth; Mathlib coverage per field (plan; second audit)", "mathlib.json", lambda m: table_mathlib(m, _j(cfg, "mathlib.json", original=True))),
                            ("H-A4 axes: top PCs vs pure/applied and abstraction (residualized on frequency, token count)", "axes.json", table_axes),
                            ("H-B causal test (gated on baseline accuracy ≥ 0.70)", "causal.json", table_causal),
                            ("Exploratory: Qwen-Scope SAE codes", "sae.json", table_sae)):
        if _j(cfg, name):
            sections[title] = fn(_j(cfg, name))
    sections.update(audit_sections(cfg, fams, sh, la, st))
    md = f"# Results: `{cfg.name}` run\n\nGenerated by `python run.py report --config configs/{cfg.name}.yaml` from `results/{cfg.name}/*.json`. Do not edit by hand.\n\n"
    for title, tab in sections.items():
        if title in HISTORICAL_FRAGMENTS:
            md += f'<a name="{HISTORICAL_FRAGMENTS[title]}"></a>\n\n'
        md += f"## {title}\n\n{tab}\n\n"
    md += "## Figures\n\n" + "\n\n".join(f"![{f}](figures/{sub + '/' if sub else ''}{f})" for f in figs) + "\n"
    (ROOT / "reports" / f"{cfg.name}_results.md").write_text(md, encoding="utf-8")
    if saved_figures:
        return
    numbers = {"map_fields": mp, "shapes": sh, "lattice": la}
    (cfg.results_dir / "numbers.json").write_text(json.dumps(numbers, indent=1, default=float))
    # how much of each family's variance the 3-D views show (descriptive; read by captions through placeholders)
    from mathgeom.report import figdata

    (cfg.results_dir / "views.json").write_text(json.dumps(figdata.view_variance(cfg, [k for k in sh if not k.endswith("__random")]), indent=1))
    # README results block is rendered across all configs by `run.py paper` (report/paper.py)
    from mathgeom.report.site import export_site

    if cfg.raw.get("site", True):  # variant configs would overwrite the explorer entry of the same model key
        export_site(cfg, mp)
    log.info("report written: %d figures, reports/%s_results.md, site data", len(figs), cfg.name)

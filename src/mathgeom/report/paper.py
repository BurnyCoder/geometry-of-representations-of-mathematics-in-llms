"""Build paper/paper.md (+ PDF via pandoc) from paper/template.md and results JSON.

Global context: the paper's prose is hand-written, but every number in it is a placeholder
resolved here from results/<cfg>/*.json, and every table is rendered by report/render.py:
  {{num:<cfg>.<file>.<dotted.path>[:fmt]}}  e.g. {{num:mvp.map_fields.qwen3.5-2b.math_primary.rsa.trained:.3f}}
  {{table:<name>:<cfg>}}                    e.g. {{table:field_map:mvp}}
  {{fig:<file>}}                            figure in reports/figures/
  {{fact:<name>[.<arg>]}}                   a count in prose, e.g. {{fact:chain_ordered.ring_chain}} → "3 of 5 models (…)"
                                            (render.fact, over the five-model merge of the CROSS configs)
Unresolvable placeholders raise, so a stale paper cannot be built silently.
"""

from __future__ import annotations

import json
import logging
import re
from shutil import copyfile
import subprocess

import yaml

from mathgeom.config import ROOT, load_yaml

log = logging.getLogger(__name__)


CROSS = ("mvp", "robustness", "gemma")  # configs whose models make up the five-model comparison


def _results(cfg_name: str) -> dict:
    """results/<cfg>/*.json by file stem; "all" merges the per-model entries of the CROSS configs."""
    if cfg_name == "all":
        merged: dict = {}
        for c in CROSS:
            for stem, res in _results(c).items():
                if isinstance(res, dict):  # per-model files merge by model key; mvp-only files (mathlib, judges) pass through
                    merged.setdefault(stem, {}).update(res)
        return merged
    d = ROOT / "results" / cfg_name
    out = {p.stem: json.loads(p.read_text()) for p in d.glob("*.json") if p.stem != "numbers"}
    if cfg_name == "mvp":
        science = json.loads((ROOT / "results/scientific_audit/verification.json").read_text(encoding="utf-8"))
        if "mathlib" in out:
            out["mathlib_original"] = out["mathlib"]
        out.update(science=science, mathlib=science["mathlib"]["reviewed"])
    return out


def render_template(tpl: str, fig_prefix: str = "../reports/figures/", fig_ext: str = ".png") -> str:
    """Resolve {{num:..}}, {{fact:..}}, {{table:..}} and {{fig:..}} placeholders in a Markdown template."""
    from mathgeom.report import audit, render

    cache: dict[str, dict] = {}
    fams = load_yaml("families.yaml")

    def results(cfg):
        if cfg not in cache:
            cache[cfg] = _results(cfg)
        return cache[cfg]

    def num(m: re.Match) -> str:
        spec = m.group(1)
        path, _, fmt = spec.partition(":")
        # model keys contain dots (qwen3.5-2b), so split cfg.file first, then match the longest key prefix
        cfg_name, file, rest = path.split(".", 2)
        res = results(cfg_name)[file]
        obj, parts = res, rest.split(".")
        while parts:
            for j in range(len(parts), 0, -1):  # greedy: try the longest dotted key first
                key = ".".join(parts[:j])
                if isinstance(obj, dict) and key in obj:
                    obj, parts = obj[key], parts[j:]
                    break
                if isinstance(obj, list) and j == 1 and key.lstrip("-").isdigit():
                    obj, parts = obj[int(key)], parts[1:]
                    break
            else:
                raise KeyError(f"cannot resolve {spec!r} at {parts}")
        return format(obj, fmt) if fmt else str(obj)

    def table(m: re.Match) -> str:
        name, cfg_name = m.group(1), m.group(2)
        r = results(cfg_name)
        if name.startswith("science_"):
            from mathgeom.verification.tables import render_science
            return render_science(name, r["science"])
        fn = {
            "field_map": lambda: render.table_field_map(r["map_fields"]),
            "clustering": lambda: render.table_clustering(r["map_fields"]),
            "shapes": lambda: render.table_shapes(r["shapes"], fams),
            "negative_control": lambda: render.table_negative_control(r["shapes"]),
            "beyond_reference": lambda: render.table_beyond_reference(r["shapes"], fams),
            "lattice": lambda: render.table_lattice(r["lattice"]),
            "calibration": lambda: render.table_calibration(r["calibration"]),
            "holm": lambda: render.table_holm(r["map_fields"], r["shapes"], r["lattice"]),
            "published_holm": lambda: render.table_holm(r["map_fields"], r["shapes"], r["lattice"], historical=True),
            "structures": lambda: render.table_structures(r["structures"]),
            "hierarchy": lambda: render.table_hierarchy(r["hierarchy"]),
            "baselines": lambda: render.table_baselines(r["baselines"]),
            "smds": lambda: render.table_smds(r["smds"]),
            "posthoc": lambda: render.table_posthoc(r["posthoc"]),
            "cycles": lambda: render.table_cycles(r["posthoc"], {k: v["primary_layer"] for k, v in r["shapes"].items()}),
            "planes": lambda: render.table_planes_cycle(r["posthoc"], {k: v["primary_layer"] for k, v in r["shapes"].items()}),
            "planes_decision": lambda: render.table_planes_decision(r["posthoc"], {k: v["primary_layer"] for k, v in r["shapes"].items()}),
            "mathlib": lambda: render.table_mathlib(r["mathlib"], r["mathlib_original"]),
            "chain_frequency": lambda: render.table_chain_frequency(r["chain_frequency"]),
            "lattice_probes": lambda: render.table_lattice_probes(r["lattice"], r["structures"]),
            "lattice_variants": lambda: render.table_lattice_variants(r["lattice"]),
            "scorecard": lambda: render.table_scorecard(r),
            # method vs controls, baselines and ablations for the confirmatory model (README; needs the variants and twin seeds too)
            "comparison": lambda: render.table_comparison(r, results("mvp_variants"), results("twin_seeds")),
            # independent audit (reports/prereg_addendum_lexical.md)
            "lexical_field": lambda: audit.table_field(r["lexical"]),
            "lexical_offsets": lambda: audit.table_offsets(r["lexical"], r["lattice"]),
            "lexical_sublattice": lambda: audit.table_sublattice(r["lexical"]),
            "abelian": lambda: audit.table_abelian(r["lexical"]),
            "nonce": lambda: audit.table_nonce(r["lexical"]),
            "lexical_group_objects": lambda: audit.table_group_objects(r["lexical"], r["structures"]),
            "blocks": lambda: audit.table_blocks(r["lexical"]),
            "lexical_chains": lambda: audit.table_chains(r["lexical"], audit._models(r["lexical"])[0][0]),
            "block_simulation": lambda: audit.table_block_simulation(r["lexical"]),
            "bootstrap": lambda: audit.table_bootstrap(r["lexical"]),
            "loo_alpha": lambda: audit.table_loo_alpha(r["shapes"], fams),
            "twins": lambda: audit.table_twins(r["twins"]),
            # second independent audit (recheck.json; docs/deviations.md 2026-11-22)
            "flag_sensitivity": lambda: audit.table_flag_sensitivity(r["recheck"]),
            "abelian_modifiers": lambda: audit.table_abelian_modifiers(r["recheck"]),
        }[name]
        return fn()

    def fig(m: re.Match) -> str:
        name = m.group(1) if m.group(1).endswith((".png", ".pdf", ".gif")) else m.group(1) + fig_ext  # templates name figures without extension
        if not (ROOT / "reports" / "figures" / name).exists():
            raise FileNotFoundError(f"figure referenced by a template is missing: reports/figures/{name}")
        return f"{fig_prefix}{name}"

    out = re.sub(r"\{\{num:([^}]+)\}\}", num, tpl)
    out = re.sub(r"\{\{fact:([^}]+)\}\}", lambda m: render.fact(results("all"), m.group(1)), out)
    out = re.sub(r"\{\{table:(\w+):(\w+)\}\}", table, out)
    out = re.sub(r"\{\{fig:([^}]+)\}\}", fig, out)
    if "{{" in out:
        raise ValueError("unresolved placeholder: " + out[out.index("{{") : out.index("{{") + 80])
    return out


def build_cross_figures() -> None:
    """Hero, depth curves and forest plot need every config's results, so they are built here."""
    from mathgeom.config import load_config
    from mathgeom.report import style
    from mathgeom.report.figures import overview

    from mathgeom.prompts.templates import FIELD_NEUTRAL
    from mathgeom.report.figures import diagrams

    style.use_style()
    cfg = load_config(str(ROOT / "configs" / f"{CROSS[0]}.yaml"))
    overview.build(_results("all"), cfg, ROOT / "reports" / "figures")
    # README architecture figure, one-image paper card and conference poster; design constants come from the templates
    # and the config, the poster's title and date from the paper's YAML front matter, its table from the README's
    meta = yaml.safe_load((ROOT / "paper" / "template.md").read_text(encoding="utf-8").split("---")[1])
    diagrams.build(_results("all"), ROOT / "reports" / "figures", len(FIELD_NEUTRAL), cfg.primary_rel_depth,
                   render_template("{{table:comparison:all}}"), meta)


def build_summary() -> None:
    """reports/summary.md from reports/summary_template.md (layman summary + tables)."""
    tpl = (ROOT / "reports" / "summary_template.md").read_text(encoding="utf-8")
    (ROOT / "reports" / "summary.md").write_text(render_template(tpl, fig_prefix="figures/"), encoding="utf-8")


def build_audit() -> None:
    """reports/audit_lexical.md from reports/audit_template.md (the independent audit's report)."""
    tpl = (ROOT / "reports" / "audit_template.md").read_text(encoding="utf-8")
    (ROOT / "reports" / "audit_lexical.md").write_text(render_template(tpl, fig_prefix="figures/"), encoding="utf-8")


def build_reviews() -> None:
    """reports/reviews/<name>.md from every reports/reviews/<name>_template.md (independent reviews and audits whose
    numbers, like everything else here, come from results JSON)."""
    for tpl in sorted((ROOT / "reports" / "reviews").glob("*_template.md")):
        tpl.with_name(tpl.name.replace("_template.md", ".md")).write_text(render_template(tpl.read_text(encoding="utf-8"), fig_prefix="../figures/"), encoding="utf-8")


README_BLOCKS = {"TOP": "readme_top_template.md", "RESULTS": "readme_results_template.md"}  # marker → template in reports/


def build_readme_block() -> None:
    """Replace each README <!-- NAME:START/END --> block (scorecard + GIF at the top, results further down)
    with its rendered cross-model template."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name, tpl in README_BLOCKS.items():
        block = render_template((ROOT / "reports" / tpl).read_text(encoding="utf-8"), fig_prefix="reports/figures/")
        readme, n = re.subn(rf"<!-- {name}:START -->.*<!-- {name}:END -->", lambda _: f"<!-- {name}:START -->\n{block}\n<!-- {name}:END -->", readme, flags=re.S)
        if n != 1:
            raise ValueError(f"README.md needs exactly one <!-- {name}:START/END --> block, found {n}")
    (ROOT / "README.md").write_text(readme, encoding="utf-8")


def build_data_card() -> None:
    card = ROOT / "docs/data_card.md"
    template = (ROOT / "reports/data_card_results_template.md").read_text(encoding="utf-8")
    block = "<!-- VERIFIED:START -->\n" + render_template(template, fig_prefix="reports/figures/").strip() + "\n<!-- VERIFIED:END -->"
    content, n = re.subn(r"<!-- VERIFIED:START -->.*?<!-- VERIFIED:END -->", lambda _: block,
                         card.read_text(encoding="utf-8"), flags=re.S)
    if n != 1:
        raise ValueError("Missing or repeated dataset-card result block")
    card.write_text(content, encoding="utf-8")


def build_paper() -> None:
    build_data_card()
    out = render_template((ROOT / "paper" / "template.md").read_text(encoding="utf-8"), fig_ext=".pdf")  # vector figures in the PDF
    md = ROOT / "paper" / "paper.md"
    md.write_text(out, encoding="utf-8")
    pdf = ROOT / "paper" / "paper.pdf"
    cmd = ["pandoc", str(md), "-f", "markdown+lists_without_preceding_blankline", "-o", str(pdf), "--pdf-engine=xelatex",
           "--resource-path", str(ROOT / "paper"), "-V", "colorlinks=true", "--include-in-header", str(ROOT / "paper" / "header.tex"),
           "-V", "geometry:margin=2cm", "-V", "mainfont=Cambria Math", "-V", "monofont=Consolas", "-V", "fontsize=10pt",  # Cambria Math covers ρ Δ ⊃ ℕ ↔ …
           "-V", "mainfontoptions=Ligatures=NoCommon"]  # Cambria Math's fi/fl ligatures have no Unicode mapping, so they vanished from the PDF text layer (search, copy)
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT / "paper")
    if r.returncode != 0:
        raise RuntimeError(f"pandoc failed: {r.stderr[-2000:]}")
    copyfile(pdf, ROOT / "reports" / "paper.pdf")
    log.info("paper built: %s (copied to reports/paper.pdf)", pdf)

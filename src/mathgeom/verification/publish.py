"""Regenerate the corrected publications from saved statistics, arrays and existing display layouts."""
import json
from shutil import copyfile

import numpy as np
import yaml
from threadpoolctl import threadpool_limits

from mathgeom.config import ROOT, load_config
from mathgeom.prompts.templates import FIELD_NEUTRAL
from mathgeom.report import paper, render, site, style
from mathgeom.report.figures import axes, diagrams, families, lattice, maps, overview


def main():
    cfg = load_config(ROOT / "configs/mvp.yaml")
    all_results = paper._results("all")
    conf = cfg.models[0]["key"]
    folder = ROOT / "reports/figures"
    style.use_style()
    with threadpool_limits(limits=2):
        site.write_index(cfg, reuse_layout=True)
        reference = json.loads((site.SITE / "index.json").read_text())["fields"]
        saved = json.loads((site.SITE / (conf + ".json")).read_text())
        layer = saved["primary_layer"]
        p = {"arxiv": np.array(reference["arxiv_layout3"])}
        stress = {"arxiv": reference["arxiv_stress"][1]}
        for side in ("trained", "random_init"):
            p[side] = np.array(saved["fields"][side]["layout3"][layer-1])
            stress[side] = saved["fields"][side]["stress"][layer-1][1]
        overview.build(all_results, cfg, folder, saved_field_map=(p, stress))
        meta = yaml.safe_load((ROOT / "paper" / "template.md").read_text(encoding="utf-8").split("---")[1])
        diagrams.build(all_results, folder, len(FIELD_NEUTRAL), cfg.primary_rel_depth,
                       paper.render_template("{{table:comparison:all}}"), meta)
        axes.build(cfg, all_results["axes"], all_results["mathlib"], {conf: layer}, folder)
        for config in (*paper.CROSS, "mvp_variants"):
            current = load_config(ROOT / f"configs/{config}.yaml")
            mp = json.loads((current.results_dir / "map_fields.json").read_text())
            shapes = json.loads((current.results_dir / "shapes.json").read_text())
            posthoc = json.loads((current.results_dir / "posthoc.json").read_text())
            cf_path = current.results_dir / "chain_frequency.json"
            cf = json.loads(cf_path.read_text()) if cf_path.exists() else {}
            la = json.loads((current.results_dir / "lattice.json").read_text())
            out = folder / current.raw.get("figure_subdir", "")
            maps.build(current, mp, out)
            families.build(current, shapes, posthoc, cf, out, gif=False)
            lattice.build(current, la, out)
            render.phase_report(current, saved_figures=True)
        paper.build_summary()
        paper.build_audit()
        paper.build_reviews()
        paper.build_readme_block()
        paper.build_paper()
        copyfile(ROOT / "paper/paper.pdf", ROOT / "reports/paper.pdf")


if __name__ == "__main__":
    main()

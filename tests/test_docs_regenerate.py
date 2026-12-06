"""Lint: every number in the generated docs must come from results JSON (no hand edits).

README's generated blocks (TOP and RESULTS), reports/summary.md, reports/audit_lexical.md, reports/reviews/*.md and paper/paper.md
are re-rendered from their templates and the committed results; any hand-typed or stale number makes this
test fail.
"""

import re

import pytest

from mathgeom.config import ROOT


def _have_results():
    return all((ROOT / "results" / c / f).exists() for c in ("mvp", "robustness", "gemma") for f in ("map_fields.json", "lexical.json", "recheck.json")) and (ROOT / "results" / "twin_seeds" / "twins.json").exists()


@pytest.mark.skipif(not _have_results(), reason="results not generated")
def test_generated_docs_match_results():
    from mathgeom.report.paper import README_BLOCKS, render_template

    summary = render_template((ROOT / "reports" / "summary_template.md").read_text(encoding="utf-8"), fig_prefix="figures/")
    assert summary == (ROOT / "reports" / "summary.md").read_text(encoding="utf-8")
    audit = render_template((ROOT / "reports" / "audit_template.md").read_text(encoding="utf-8"), fig_prefix="figures/")
    assert audit == (ROOT / "reports" / "audit_lexical.md").read_text(encoding="utf-8")
    for tpl in sorted((ROOT / "reports" / "reviews").glob("*_template.md")):  # independent reviews (second audit onward)
        assert render_template(tpl.read_text(encoding="utf-8"), fig_prefix="../figures/") == tpl.with_name(tpl.name.replace("_template.md", ".md")).read_text(encoding="utf-8"), tpl.name
    paper = render_template((ROOT / "paper" / "template.md").read_text(encoding="utf-8"), fig_ext=".pdf")
    assert paper == (ROOT / "paper" / "paper.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name, tpl in README_BLOCKS.items():  # every generated README block (top: scorecard + GIF; results)
        block = render_template((ROOT / "reports" / tpl).read_text(encoding="utf-8"), fig_prefix="reports/figures/")
        m = re.search(rf"<!-- {name}:START -->\n(.*)\n<!-- {name}:END -->", readme, flags=re.S)
        assert m and m.group(1) == block, name
    card = (ROOT / "docs" / "data_card.md").read_text(encoding="utf-8")
    card_block = render_template((ROOT / "reports" / "data_card_results_template.md").read_text(encoding="utf-8"), fig_prefix="reports/figures/").strip()
    mc = re.search(r"<!-- VERIFIED:START -->\n(.*)\n<!-- VERIFIED:END -->", card, flags=re.S)
    assert mc and mc.group(1) == card_block, "docs/data_card.md VERIFIED block drift"
    if (ROOT / "paper" / "paper.pdf").exists() and (ROOT / "reports" / "paper.pdf").exists():
        assert (ROOT / "paper" / "paper.pdf").read_bytes() == (ROOT / "reports" / "paper.pdf").read_bytes(), "reports/paper.pdf out of sync with paper/paper.pdf"

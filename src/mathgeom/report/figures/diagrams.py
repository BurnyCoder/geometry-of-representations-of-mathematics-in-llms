"""Two explanatory diagrams for the README: a paper-style architecture figure and a one-image summary card.

Global context: the other figures plot measured geometry; these two explain the study. `save_architecture`
draws the method as boxes and arrows (inputs → prompts → trained model and random-init twin → residual stream →
geometry → tests with their controls and baselines → reports), in the style of method figures in ML papers.
`save_paper_card` condenses the whole paper into one 16:9 image that fits an X/Twitter post: the question, the
method in four steps, and one tile per hypothesis with its verdict. Every number on the card is read from the
merged results (paper._results("all")) and every "n of 5" count comes from render.fact / render._n_of, so the
card cannot drift from the README and paper. Design constants (template count, read-out depth) are read from the
code and config, not typed. Boxes and arrows use matplotlib patches:
https://matplotlib.org/stable/api/_as_gen/matplotlib.patches.FancyBboxPatch.html and
https://matplotlib.org/stable/api/_as_gen/matplotlib.patches.FancyArrowPatch.html
"""

from __future__ import annotations

import textwrap

import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from mathgeom.report import style as S


def _tint(color: str, k: float = 0.86) -> tuple:
    """Blend a palette colour with white (k = share of white): a light fill behind dark text."""
    return tuple(c + (1 - c) * k for c in to_rgb(color))


def _box(ax, x, y, w, h, title, body="", color=S.INK2, width=None, size=7.4):
    """A rounded box in axes coordinates: bold title on top, body text wrapped to the box width below it."""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.012", fc=_tint(color), ec=color, lw=1.1))
    ax.text(x + w / 2, y + h - 0.018, title, ha="center", va="top", fontsize=size + 1.2, weight="bold", color=S.INK)
    if body:
        wrapped = "\n".join(textwrap.fill(p, width or max(int(w * 200), 12), break_long_words=False) for p in body.split("\n"))
        ax.text(x + w / 2, y + h - 0.062, wrapped, ha="center", va="top", fontsize=size, color=S.INK2, linespacing=1.3)


def _arrow(ax, p, q, color=S.INK2, rad=0.0):
    """A filled arrow from p to q (axes coordinates); rad bends it."""
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=10, lw=1.0, color=color, shrinkA=1, shrinkB=1,
                                 connectionstyle=f"arc3,rad={rad}"))


def _canvas(w: float, h: float):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, 1), ax.set_ylim(0, 1), ax.axis("off")
    return fig, ax


def save_architecture(outdir, n_templates: int, rel_depth: float, n_models: int) -> str:
    """Method figure: inputs → prompts → model and twin (layer stacks tapped at the read-out depth) → residual stream
    → tests, with the ground truth entering the tests from above and the controls and baselines from below."""
    fig, ax = _canvas(12.5, 5.6)
    gt, me, ct = S.ORANGE, S.BLUE, S.TWIN  # ground truth / method / controls; every box is also titled, so colour is redundant
    # 1 · inputs (left column)
    _box(ax, 0.01, 0.70, 0.15, 0.25, "1 · arXiv metadata", "categories of every paper → field-to-field cross-listing distance (Ochiai)", gt)
    _box(ax, 0.01, 0.38, 0.15, 0.27, "1 · Wikipedia glossaries", "pinned revisions → concepts.csv, one field per term; flags for field-name leaks, eponyms, polysemy", me)
    _box(ax, 0.01, 0.04, 0.15, 0.29, "1 · families.yaml", "ordered chains, days, months, angles, axiom profiles of group-like structures, each with a source", me)
    # ground truth (top band) and controls (bottom band) both feed the tests
    _box(ax, 0.36, 0.80, 0.525, 0.15, "Ground truth and predictions",
         "arXiv field distances (field map) · prespecified orders (chains) · axiom bits (offsets) · predicted circles (angles; days and months as positive control)", gt, width=100)
    _box(ax, 0.36, 0.04, 0.525, 0.16, "Controls and baselines (same statistic, same null)",
         "random-init twin(s) · permutation and random-pair nulls · the names alone: character 3-grams, bag of words, the model's context-free token embeddings · "
         "fastText · Qwen3-Embedding · Holm correction over the confirmatory tests", ct, width=100)
    _arrow(ax, (0.16, 0.875), (0.36, 0.875), gt)
    # 2 · prompts
    _box(ax, 0.19, 0.27, 0.14, 0.49, f"2 · {n_templates} templates per item",
         "the item comes last, so its last token is the read-out point\n\n“A mathematics textbook defines point of closure”\n\n"
         "“In abstract algebra, consider commutative monoid”", me, width=30)
    _arrow(ax, (0.16, 0.52), (0.19, 0.52), me)
    _arrow(ax, (0.16, 0.20), (0.19, 0.32), me)
    # 3 · models: trained (blue) and twin (grey), each with a small layer stack tapped at the read-out depth
    for y0, color, title, body in ((0.525, me, f"3 · Trained base LLM ×{n_models}", "Qwen3.5, Qwen2.5, Qwen2.5-Math, Gemma 4"),
                                    (0.27, ct, "3 · Random-init twin", "same architecture and tokenizer, no learning")):
        _box(ax, 0.36, y0, 0.15, 0.235, title, body, color, width=32)
        n_layers, tap = 7, round(rel_depth * 6)
        for i in range(n_layers):  # bottom = embedding output, top = last layer
            ax.add_patch(FancyBboxPatch((0.385, y0 + 0.018 + i * 0.016), 0.08, 0.010, boxstyle="round,pad=0.001,rounding_size=0.003",
                                        fc=color if i == tap else _tint(color, 0.6), ec="none"))
        ax.text(0.47, y0 + 0.023 + tap * 0.016, f"depth {rel_depth:g}", fontsize=6.6, va="center", color=S.INK)
        _arrow(ax, (0.33, 0.52), (0.36, y0 + 0.12), color)
        _arrow(ax, (0.51, y0 + 0.12), (0.54, 0.52), color)
    # 4 · representation
    _box(ax, 0.54, 0.27, 0.15, 0.49, "4 · Residual stream",
         f"h at the item's last token, every layer; mean over the {n_templates} templates; tests read the pre-registered layer "
         f"(relative depth {rel_depth:g})\n\ncentre → distance matrices (RDMs), principal components, difference vectors", me, width=32)
    # 5 · tests (pre-registered hypotheses)
    tests = (("H-A1 field map", "centroid RDM vs arXiv: Spearman ρ, Mantel p, paired bootstrap Δ vs twin"),
             ("H-A2 hierarchy", "cophenetic fit to a super-tree of fields"),
             ("H-B shapes", "chains: Robinson + leave-one-out order; cycles: circle vs line"),
             ("H-B2 axiom offsets", "same-axiom difference vectors: mean cosine vs random pairs"))
    for i, (t, b) in enumerate(tests):
        y = 0.655 - i * 0.128
        _box(ax, 0.715, y, 0.17, 0.115, "5 · " + t, b, me, width=36, size=6.8)
        _arrow(ax, (0.69, 0.52), (0.715, y + 0.057), me)
        _arrow(ax, (0.885, y + 0.057), (0.9, 0.52), S.INK2)
    _arrow(ax, (0.80, 0.80), (0.80, 0.77), gt)
    _arrow(ax, (0.80, 0.20), (0.80, 0.27), ct)
    # 6 · outputs
    _box(ax, 0.9, 0.27, 0.095, 0.49, "6 · Reports", "JSON results → tables, figures, README blocks, paper and interactive site, all generated from the JSON", S.INK2, width=16, size=6.9)
    return S.save(fig, outdir, "architecture")


def _tile(ax, x, y, w, h, mark, title, value, verdict, color):
    """One hypothesis on the card: a verdict mark (symbol + colour), a title, the key number, a one-line verdict."""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.012", fc=_tint(color, 0.88), ec=color, lw=1.3))
    ax.text(x + 0.012, y + h - 0.03, mark, fontsize=19, weight="bold", color=color, va="top")
    ax.text(x + 0.05, y + h - 0.032, textwrap.fill(title, 40), fontsize=10.5, weight="bold", color=S.INK, va="top", linespacing=1.15)
    ax.text(x + 0.012, y + 0.105, textwrap.fill(value, 62), fontsize=8.6, color=S.INK, va="top", linespacing=1.25)
    ax.text(x + 0.012, y + 0.045, textwrap.fill(verdict, 72), fontsize=7.6, color=S.INK2, va="top", linespacing=1.25)


def card_tiles(r: dict, conf: str = "qwen3.5-2b") -> tuple:
    """One (verdict, title, key number, one-line verdict) per hypothesis for the paper card; numbers and counts from r.
    verdict is "yes" (supported), "mixed" (mixed or null) or "no" (failed)."""
    from mathgeom.report import render as R

    mp, sh, la, lx = r["map_fields"], r["shapes"], r["lattice"], r["lexical"]
    keys = [k for k in S.MODEL if k in mp]
    fact = lambda spec: R.fact(r, spec)  # noqa: E731
    yes, mixed, no = "yes", "mixed", "no"
    conf_mp, conf_sh, conf_la = mp[conf]["math_primary"], sh[conf], la[conf]["group_like"]["offsets"]
    twin_sh, twin_la = sh[conf + "__random"], la[conf + "__random"]["group_like"]["offsets"]
    ang_fail = R._n_of(keys, lambda k: not R.angles_met(sh[k]["angles"]))
    ci = r["compare"]["qwen2.5-math-1.5b_vs_qwen2.5-1.5b"]["boot"]["delta_vs_qwen2.5-1.5b"]["ci"]
    return (
        (yes, "Fields form a map like arXiv's", f"ρ = {conf_mp['rsa']['trained']:.2f}; twin {conf_mp['rsa']['random_init']:.2f}; spelling {lx[conf]['field_map']['rsa']['char3']:.2f}",
         f"beyond twin and name-only baselines in {fact('field_beyond_lexical')}"),
        (yes, "The space chain is ordered", f"Robinson {conf_sh['space_chain']['robinson']:.2f}; twin {twin_sh['space_chain']['robinson']:.2f}",
         f"T0 ⊃ T1 ⊃ … ⊃ Hilbert, preregistered test met in {fact('chain_ordered.space_chain')}"),
        (mixed, "Ring chain: head nouns", f"Robinson {conf_sh['ring_chain']['robinson']:.2f}; twin {twin_sh['ring_chain']['robinson']:.2f}",
         f"ordered within its “… domain” items in only {fact('ring_within')}"),
        (mixed, "Axiom offsets: mostly word form", f"commutative {conf_la['commutative']['consistency']:.2f}; twin {twin_la['commutative']['consistency']:.2f}; "
         f"spelling {lx[conf]['group_like']['offsets']['char3']['commutative']['consistency']:.2f}",
         f"associativity beyond word form in {fact('axiom_beyond_lexical.associative')}"),
        (no, "Angles do not form a circle", f"d(0°, 330°) = {conf_sh['angles']['closure']:.2f} × neighbour step (needed < 2)",
         f"preregistered rule failed in {ang_fail}"),
        (no, "Hierarchy not beyond the twin", "cophenetic fit to a super-tree of fields", f"beats its twin in {fact('hierarchy_beats_twin')}"),
        (mixed, "Math pretraining: no effect seen", f"Qwen2.5-Math − Qwen2.5 field ρ: 95% CI [{ci[0]:.3f}, {ci[1]:.3f}]",
         "two released checkpoints; the corpus effect is not isolated"),
        (no, "Calendar control fails (full space)", "days and months: line fits better than circle",
         f"days loop only in post-hoc PC planes, closing in {fact('closes_top2.days')}"),
    )


def save_paper_card(r: dict, outdir, n_templates: int, conf: str = "qwen3.5-2b") -> str:
    """The paper in one 16:9 image (X/Twitter): question, method, and a verdict tile per hypothesis, numbers from r."""
    n_models = len([k for k in S.MODEL if k in r["map_fields"]])
    marks = {"yes": ("✓", S.BLUE), "mixed": ("~", S.INK2), "no": ("✗", S.ORANGE)}  # symbol + colour, so colour is never the only cue
    fig, ax = _canvas(12, 6.75)
    ax.text(0.03, 0.94, "Do LLMs organize mathematical concepts geometrically?", fontsize=21, weight="bold", color=S.INK, va="center")
    ax.text(0.03, 0.875, f"Residual-stream geometry of mathematical concepts in {n_models} open base LLMs, each against its random-init twin "
            "and name-only baselines; preregistered hypotheses.", fontsize=10, color=S.INK2, va="center")
    # method, top to bottom
    steps = (("Prompt", f"{n_templates} templates, concept last:\n“A mathematics textbook defines point of closure”"),
             ("Model", "trained LLM and its random-init twin (no learning)"),
             ("Read-out", "residual stream at the concept's last token, middle layer"),
             ("Compare", "geometry vs ground truth: arXiv field map, ordered chains, axiom bits"))
    for i, (t, b) in enumerate(steps):
        y = 0.70 - i * 0.17
        _box(ax, 0.03, y, 0.25, 0.135, t, b, S.BLUE if i != 1 else S.INK2, width=44, size=8.0)
        if i:
            _arrow(ax, (0.155, y + 0.17), (0.155, y + 0.135))
    tiles = card_tiles(r, conf)
    for i, (mk, title, value, verdict) in enumerate(tiles):
        col, row = i % 2, i // 2
        _tile(ax, 0.31 + col * 0.345, 0.635 - row * 0.19, 0.33, 0.175, marks[mk][0], title, value, verdict, marks[mk][1])
    ax.text(0.03, 0.03, "✓ supported   ~ mixed or null   ✗ failed  ·  Libor “Burny” Burian, Hypercurious Lab  ·  "
            "github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms", fontsize=8.6, color=S.INK2, va="center")
    return S.save(fig, outdir, "paper_card")


def build(r: dict, outdir, n_templates: int, rel_depth: float) -> list[str]:
    """Both diagrams (called by paper.build_cross_figures)."""
    n_models = len([k for k in S.MODEL if k in r["map_fields"]])
    return [save_architecture(outdir, n_templates, rel_depth, n_models), save_paper_card(r, outdir, n_templates)]

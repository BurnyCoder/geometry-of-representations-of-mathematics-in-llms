"""Three explanatory images for the README: a paper-style architecture figure, a one-image summary card and a
conference poster.

Global context: the other figures plot measured geometry; these explain the study. `save_architecture`
draws the method as boxes and arrows (inputs → prompts → trained model and random-init twin → residual stream →
geometry → tests with their controls and baselines → reports), in the style of method figures in ML papers.
`save_paper_card` condenses the whole paper into one 16:9 image that fits an X/Twitter post: the question, the
method in four steps, and one tile per hypothesis with its verdict. `save_poster` lays the paper out as a NeurIPS
main-conference poster at print size (140 × 90 cm landscape): question, method (the architecture figure), setup,
the hero results figure, the README's method-vs-controls table, the card's verdict tiles, takeaways and
limitations. Every number is read from the merged results (paper._results("all")) or the rendered table, and every
"n of 5" count comes from render.fact / render._n_of, so neither image can drift from the README and paper. Design
constants (template count, read-out depth) are read from the code and config, not typed. Boxes and arrows use
matplotlib patches:
https://matplotlib.org/stable/api/_as_gen/matplotlib.patches.FancyBboxPatch.html and
https://matplotlib.org/stable/api/_as_gen/matplotlib.patches.FancyArrowPatch.html
"""

from __future__ import annotations

import re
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
    _box(ax, 0.01, 0.04, 0.15, 0.29, "1 · families.yaml", "ordered chains, days, months, angles, axiom profiles of group-like structures, most with a source", me)
    # ground truth (top band) and controls (bottom band) both feed the tests
    _box(ax, 0.36, 0.80, 0.525, 0.15, "Ground truth and predictions",
         "arXiv field distances (field map) · prespecified orders (chains) · axiom bits (offsets) · predicted circles (angles; days and months as positive control)", gt, width=100)
    _box(ax, 0.36, 0.04, 0.525, 0.16, "Controls and baselines (matched statistic and null where applicable)",
         "random-init twin(s) · permutation and random-pair nulls · the names alone: character 3-grams, bag of words, the model's context-free token embeddings · "
         "fastText & Qwen3-Embedding (field map) · Holm correction over the 8 confirmatory tests", ct, width=100)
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
    # 5 · tests (pre-registered hypotheses; plus H-A3 checkpoint contrast and H-A4 abstraction axes)
    tests = (("H-A1 / A3 field map", "centroid RDM vs arXiv: Spearman ρ, Mantel p, paired Δ vs twin & math checkpoint"),
             ("H-A2 / A4 tree & axes", "cophenetic fit to super-tree; PCs vs judged abstraction (Mathlib-checked)"),
             ("H-B shapes", "chains: Robinson + leave-one-out order; cycles: circle vs line"),
             ("H-B2 axiom offsets", "same-axiom difference vectors: mean cosine vs random pairs"))
    for i, (t, b) in enumerate(tests):
        y = 0.655 - i * 0.128
        _box(ax, 0.71, y, 0.168, 0.115, "5 · " + t, b, me, width=36, size=6.7)
        _arrow(ax, (0.69, 0.52), (0.71, y + 0.057), me)
        _arrow(ax, (0.878, y + 0.057), (0.898, 0.52), S.INK2)
    _arrow(ax, (0.794, 0.80), (0.794, 0.77), gt)
    _arrow(ax, (0.794, 0.20), (0.794, 0.27), ct)
    # 6 · outputs
    _box(ax, 0.902, 0.27, 0.092, 0.49, "6 · Reports", "JSON results → tables, figures, README blocks, paper and interactive site, all generated from the JSON", S.INK2, width=15, size=6.8)
    return S.save(fig, outdir, "architecture")


def _tile(ax, x, y, w, h, mark, title, value, verdict, color, canvas, fs=1.0, wrap=(40, 62, 72)):
    """One hypothesis: a verdict mark (symbol + colour), a title, the key number, a one-line verdict. Text is laid out
    top-down in points (canvas = figure size in inches), so the same tile serves the card (fs = 1) and the poster."""
    px, py = (lambda p: p * fs / 72 / canvas[0]), (lambda p: p * fs / 72 / canvas[1])  # points (× fs) → axes fraction
    pad, rnd = py(2), py(6)  # padding and corner radius scale with the tile, not with the canvas
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={pad},rounding_size={rnd}", fc=_tint(color, 0.88), ec=color, lw=1.3 * fs))
    ax.text(x + px(9), y + h - py(12), mark, fontsize=19 * fs, weight="bold", color=color, va="top")
    top = 14
    for text, size, ink, width, gap in ((title, 10.5, S.INK, wrap[0], 9), (value, 8.6, S.INK, wrap[1], 10), (verdict, 7.6, S.INK2, wrap[2], 0)):
        text = textwrap.fill(text, width)
        ax.text(x + px(43 if size == 10.5 else 9), y + h - py(top), text, fontsize=size * fs, weight="bold" if size == 10.5 else "normal",
                color=ink, va="top", linespacing=1.2)
        top += (text.count("\n") + 1) * size * 1.2 + gap


MARKS = {"yes": ("✓", S.BLUE), "mixed": ("~", S.INK2), "no": ("✗", S.ORANGE)}  # symbol + colour, so colour is never the only cue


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
        (yes, "Fields form a map like arXiv's", f"ρ = {conf_mp['rsa']['trained']:.2f}; twin {conf_mp['rsa']['random_init']:.2f}; spelling {lx[conf]['field_map']['rsa']['char3']:.2f}".replace("-", "−"),
         f"beyond twin and name-only baselines in {fact('field_beyond_lexical')}"),
        (yes, "The space chain is ordered", f"Robinson {conf_sh['space_chain']['robinson']:.2f}; twin {twin_sh['space_chain']['robinson']:.2f}",
         f"T0 → T1 → … → Hilbert, preregistered test met in {fact('chain_ordered.space_chain')}"),
        (mixed, "Ring chain: head nouns", f"Robinson {conf_sh['ring_chain']['robinson']:.2f}; twin {twin_sh['ring_chain']['robinson']:.2f}",
         f"ordered within its “… domain” items in only {fact('ring_within')}"),
        (mixed, "Axiom offsets: mostly word form", f"commutative {conf_la['commutative']['consistency']:.2f}; twin {twin_la['commutative']['consistency']:.2f}; "
         f"spelling {lx[conf]['group_like']['offsets']['char3']['commutative']['consistency']:.2f}",
         f"associativity beyond word form in {fact('axiom_beyond_lexical.associative')}"),
        (no, "Angles: full-space rule failed", f"d(0°, 330°) = {conf_sh['angles']['closure']:.2f} × neighbour step (needed < 2)",
         f"preregistered rule failed in {ang_fail}; other subspaces open"),
        (no, "Hierarchy not beyond the twin", "cophenetic fit to a super-tree of fields", f"beats its twin in {fact('hierarchy_beats_twin')}"),
        (mixed, "Math pretraining: no effect seen", f"Qwen2.5-Math − Qwen2.5 field ρ: 95% CI [{ci[0]:.3f}, {ci[1]:.3f}]".replace("-", "−"),
         "two released checkpoints; the corpus effect is not isolated"),
        (no, "Calendar control fails (full space)", "days and months: line fits better than circle",
         f"days loop only in post-hoc PC planes, closing in {fact('closes_top2.days')}"),
    )


def save_paper_card(r: dict, outdir, n_templates: int, conf: str = "qwen3.5-2b") -> str:
    """The paper in one 16:9 image (X/Twitter): question, method, and a verdict tile per hypothesis, numbers from r."""
    n_models = len([k for k in S.MODEL if k in r["map_fields"]])
    canvas = (12, 6.75)
    fig, ax = _canvas(*canvas)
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
        _tile(ax, 0.31 + col * 0.345, 0.635 - row * 0.19, 0.33, 0.175, MARKS[mk][0], title, value, verdict, MARKS[mk][1], canvas)
    ax.text(0.03, 0.03, f"{LEGEND}  ·  {AUTHOR}  ·  {REPO}", fontsize=8.6, color=S.INK2, va="center")
    return S.save(fig, outdir, "paper_card")


AUTHOR, REPO = "Libor “Burny” Burian, Hypercurious Lab", "github.com/BurnyCoder/geometry-of-representations-of-mathematics-in-llms"
SITE, LEGEND = "burnycoder.github.io/geometry-of-representations-of-mathematics-in-llms", "✓ supported   ~ mixed or null   ✗ failed"
# NeurIPS 2026 main-conference printed poster: 140 cm (W) × 90 cm (H), landscape, https://neurips.cc/Conferences/2026/PosterInstructions
POSTER_CM = (140, 90)


def _wrap(text: str, width_in: float, size: float, indent: str = "") -> str:
    """Wrap text to a width in inches at a font size in points (DejaVu Sans averages about 0.55 em per character)."""
    return textwrap.fill(text, max(int(width_in * 72 / (size * 0.55)), 10), subsequent_indent=indent, break_long_words=False)


def _md_table(md: str) -> tuple[list[list[str]], str]:
    """Rows of a generated markdown table (header first, separator row dropped, ** removed) and the note after it."""
    lines = md.strip().splitlines()
    rows = [[c.strip().strip("*") for c in s.strip().strip("|").split("|")] for s in lines if s.startswith("|") and not set(s) <= set("|-: ")]
    return rows, " ".join(s for s in lines if s and not s.startswith("|")).replace("**", "")


def save_poster(r: dict, outdir, figdir, n_templates: int, rel_depth: float, table_md: str, meta: dict, conf: str = "qwen3.5-2b") -> str:
    """The paper as a NeurIPS main-conference poster at print size (140 × 90 cm landscape): header; question, method
    and setup; the hero results figure; the method-vs-controls table (the README's, parsed from table_md); the verdict
    tiles of the card; takeaways, limitations and next steps. figdir holds architecture.png and hero.png; meta is the
    paper's front matter (title, date). Numbers come from r, table_md and the code, never typed here."""
    cw, ch = POSTER_CM[0] / 2.54 - 0.16, POSTER_CM[1] / 2.54 - 0.16  # inches, minus the 0.08 in pad S.save adds per side
    fig, ax = _canvas(cw, ch)
    X, Y = (lambda i: i / cw), (lambda i: 1 - i / ch)  # inches from the left / from the top → axes fraction

    def text(x, y, s, size, w=None, color=S.INK, weight="normal", ls=1.3, **kw):
        """Draw s with its top-left at (x, y) inches; return the y just below it."""
        s = "\n".join(_wrap(p, w, size) for p in s.split("\n")) if w else s
        ax.text(X(x), Y(y), s, fontsize=size, color=color, weight=weight, va="top", linespacing=ls, **kw)
        return y + (s.count("\n") + 1) * size * ls / 72

    def bullets(x, y, items, size, w):
        for item in items:
            y = text(x, y, _wrap("•  " + item, w, size, indent="    "), size) + size * 0.45 / 72
        return y

    def section(x, y, w, title):
        y = text(x, y, title, 40, color=S.BLUE, weight="bold")
        ax.plot([X(x), X(x + w)], [Y(y + 0.06)] * 2, color=S.BLUE, lw=2.5)
        return y + 0.4

    def image(x, y, w, stem, max_h=None):
        """Place figdir/<stem>.png at its aspect ratio, w wide (narrower and centred if it would exceed max_h)."""
        img = plt.imread(figdir / f"{stem}.png")
        h = min(w * img.shape[0] / img.shape[1], max_h or 1e9)
        x, w = x + (w - h * img.shape[1] / img.shape[0]) / 2, h * img.shape[1] / img.shape[0]
        sub = fig.add_axes((X(x), Y(y + h), w / cw, h / ch))
        sub.imshow(img, interpolation="antialiased"), sub.axis("off")
        return y + h

    # header band: title, subtitle, author and links
    ax.add_patch(FancyBboxPatch((0, Y(4.3)), 1, 4.3 / ch, boxstyle="square,pad=0", fc=_tint(S.BLUE, 0.9), ec="none"))
    head, _, sub = meta["title"].partition("? ")
    y = text(0.7, 0.55, head + "?" * bool(sub), 80, weight="bold")
    y = text(0.7, y + 0.05, sub, 46, color=S.INK2)
    text(0.7, y + 0.25, f"{AUTHOR}  ·  {meta['date']}", 32, color=S.INK2)
    text(cw - 0.7, y + 0.25, f"Paper, code, results: {REPO}\nInteractive 3-D explorer: {SITE}", 26, color=S.INK2, ha="right")

    top, bottom, gap = 4.9, ch - 1.0, 0.6
    c1, c2, c3 = (0.6, 16.4), (0.6 + 16.4 + gap, 22.0), (0.6 + 16.4 + 22.0 + 2 * gap, cw - 0.6 - (0.6 + 16.4 + 22.0 + 2 * gap))
    models = [S.MODEL[k] for k in S.MODEL if k in r["map_fields"]]
    mp = r["map_fields"][conf]["math_primary"]

    # column 1: question, method, setup
    x, w = c1
    y = section(x, top, w, "1 · Question")
    y = text(x, y, "LLMs encode days of the week on circles in selected models and subspaces (Engels et al. 2024, arXiv:2405.14860) and numbers on a helix (Kantamneni & Tegmark "
             "2025, arXiv:2502.00873). Do they also organize abstract mathematics geometrically? Preregistered tests:", 23, w)
    y = bullets(x, y + 0.12, ["Map: are fields closer when arXiv authors cross-list papers between them more often?",
                              "Chains: do the names in the ring and space chains follow the prespecified order?",
                              "Axioms: does adding the same axiom to different structures move them in a common direction?",
                              "Circles: do angles close into a loop, with days and months as a positive control?"], 23, w)
    y = section(x, y + 0.35, w, "2 · Method")
    y = image(x, y, w, "architecture")
    y = section(x, y + 0.35, w, "3 · Setup")
    col1_bottom = bullets(x, y, [f"Base models: {', '.join(models)} ({models[0]}: preregistered confirmatory model).",
                                 f"{mp['n']} primary confirmatory concepts across {mp['n_fields']} fields; {n_templates} templates each, concept last.",
                                 f"Read-out: residual stream at the concept's last token, relative depth {rel_depth:g}, mean over templates.",
                                 "Controls and statistics: a random-init twin per model, permutation and random-pair nulls, "
                                 "name-only baselines, Holm correction over the confirmatory tests."], 22, w)

    # column 2: the hero figure; the table spans columns 1 and 2 below it
    x, w = c2
    rows, note = _md_table(table_md)
    note = " ".join(s for s in re.split(r"(?<=\.) ", note) if not re.search(r"\b(above|below)\b", s))  # README cross-references
    note += " Confidence intervals and Holm-corrected decisions: the paper and the README scorecard."
    tw, size = c2[0] + c2[1] - c1[0], 17
    widths = [3.4, tw - 3.4 - 6 * 3.3] + [3.3] * 6
    header_h, row_h = 3 * size * 1.25 / 72, size * 1.6 / 72
    note = _wrap(note, tw, 13.5)
    table_top = bottom - (header_h + len(rows[1:]) * row_h + 0.2 + (note.count("\n") + 1) * 13.5 * 1.3 / 72) - (40 * 1.3 / 72 + 0.4)
    assert col1_bottom < table_top, "poster column 1 runs into the table"
    y = section(x, top, w, "4 · Results at a glance")
    image(x, y, w, "hero", max_h=table_top - 0.5 - y)  # as wide as column 2 allows above the table
    y = section(c1[0], table_top, tw, "5 · Method vs controls, baselines and ablations")
    edges = [c1[0] + sum(widths[:i]) for i in range(len(widths) + 1)]
    for j, cell in enumerate(rows[0]):  # bold is wider than the 0.55 em average, hence the extra margin
        text(edges[j] + 0.1 if j < 2 else (edges[j] + edges[j + 1]) / 2, y, _wrap(cell, widths[j] - 0.8, size), size, weight="bold",
             ls=1.25, ha="left" if j < 2 else "center", multialignment="left" if j < 2 else "center")
    y += header_h
    fills = {"Method": _tint(S.BLUE, 0.85), "Control": _tint(S.TWIN, 0.85), "Baseline": _tint(S.ORANGE, 0.92)}
    for row in rows[1:]:
        fc = next((c for g, c in fills.items() if row[0].startswith(g)), _tint(S.INK2, 0.94))
        ax.add_patch(FancyBboxPatch((X(edges[0]), Y(y + row_h)), tw / cw, row_h / ch, boxstyle="square,pad=0", fc=fc, ec="white", lw=1.5))
        for j, cell in enumerate(row):
            bold = "bold" if row[0] == "Method" else "normal"
            ax.text(X(edges[j] + 0.1) if j < 2 else X((edges[j] + edges[j + 1]) / 2), Y(y + row_h / 2), cell, fontsize=size,
                    weight=bold, va="center", ha="left" if j < 2 else "center", color=S.INK)
        y += row_h
    text(c1[0], y + 0.2, note, 13.5, color=S.INK2)

    # column 3: verdicts, takeaways, limitations and next steps
    x, w = c3
    y = section(x, top, w, "6 · Verdicts")
    for mk, title, value, verdict in card_tiles(r, conf):
        _tile(ax, X(x), Y(y + 2.2), w / cw, 2.2 / ch, MARKS[mk][0], title, value, verdict, MARKS[mk][1], (cw, ch), fs=2.25, wrap=(70, 92, 105))
        y += 2.2 + 0.18
    y = section(x, y + 0.3, w, "7 · Takeaways")
    y = bullets(x, y, ["Trained models place fields in a map that tracks arXiv cross-listing more closely than their untrained "
                       "twins and the name-only baselines; a dedicated text-embedding model does as well.",
                       "The space chain is ordered; the ring chain's order is not established beyond its head nouns (and sensitive to Holm slot choice).",
                       "Axiom offsets are mostly word form: the names' spelling is about as parallel, except for associativity.",
                       "A random-init twin does not control word form, so concept-geometry studies also need name-only baselines."], 22, w)
    y = section(x, y + 0.3, w, "8 · Limitations and next steps")
    bullets(x, y, ["Correlational: the only intervention is an inconclusive noise-injection test on the space chain. Small models (limited by "
                   "GPU memory), small families, one read-out point.",
                   "Next: do composed proof strategies form manifolds and circuits? Causal tests of the field map and axiom directions."], 22, w)
    text(0.6, ch - 0.75, f"{LEGEND}   ·   Every number on this poster is generated from results/*.json by `python run.py paper`.", 22, color=S.INK2)
    return S.save(fig, outdir, "poster", dpi={"png": 72, "pdf": 150})


def build(r: dict, outdir, n_templates: int, rel_depth: float, table_md: str, meta: dict) -> list[str]:
    """The three explanatory images (called by paper.build_cross_figures); the poster embeds the architecture figure
    built here and the hero figure that overview.build wrote to the same folder."""
    n_models = len([k for k in S.MODEL if k in r["map_fields"]])
    return [save_architecture(outdir, n_templates, rel_depth, n_models), save_paper_card(r, outdir, n_templates),
            save_poster(r, outdir, outdir, n_templates, rel_depth, table_md, meta)]

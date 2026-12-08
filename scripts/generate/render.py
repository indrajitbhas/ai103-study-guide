"""Renders chapter data into markdown files and SVG figures for the AI-103 book repo."""
import os
import html
import textwrap

LAST_UPDATED = "December 2026"
SKILLS_BASELINE = "April 16, 2026"

PALETTE = {
    "navy": "#0B2545", "blue": "#1368AA", "teal": "#13A89E", "sky": "#DCEFFB",
    "amber": "#F4A259", "ink": "#1D2433", "grey": "#5B6575", "paper": "#FFFFFF",
    "mint": "#E3F6F3", "sand": "#FFF4E6",
}


# ----------------------------------------------------------------- SVG helpers
def _wrap(label, width=18):
    return textwrap.wrap(label, width=width) or [label]


def _text_block(x, y, label, size=15, color=None, width=18, weight="600"):
    color = color or PALETTE["ink"]
    lines = _wrap(label, width)
    start = y - (len(lines) - 1) * size * 0.6
    out = []
    for i, line in enumerate(lines):
        out.append(
            f'<text x="{x}" y="{start + i * size * 1.2:.1f}" font-family="Segoe UI, Helvetica, Arial, sans-serif" '
            f'font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="middle" '
            f'dominant-baseline="middle">{html.escape(line)}</text>'
        )
    return "\n".join(out)


def _frame(width, height, title, body, fig_label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="t d">
<title id="t">{html.escape(fig_label)}: {html.escape(title)}</title>
<desc id="d">Diagram for {html.escape(fig_label)} — {html.escape(title)}. Independently created for the AI-103 study guide.</desc>
<defs>
<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="{PALETTE['blue']}"/></marker>
</defs>
<rect width="100%" height="100%" fill="{PALETTE['paper']}"/>
<rect x="0" y="0" width="{width}" height="54" fill="{PALETTE['navy']}"/>
<text x="24" y="34" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="20" font-weight="700" fill="#FFFFFF">{html.escape(fig_label)} · {html.escape(title)}</text>
{body}
<text x="{width - 16}" y="{height - 12}" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="11" fill="{PALETTE['grey']}" text-anchor="end">AI-103 Independent Study Guide · Last updated {LAST_UPDATED}</text>
</svg>
'''


def svg_flow(title, nodes, fig_label):
    per_row = 4 if len(nodes) > 5 else len(nodes)
    rows = (len(nodes) + per_row - 1) // per_row
    bw, bh, gap = 190, 96, 60
    width = max(per_row * bw + (per_row - 1) * gap + 80, 640)
    height = 54 + 50 + rows * (bh + 70) + 30
    x0 = (width - (per_row * bw + (per_row - 1) * gap)) / 2
    parts = []
    centers = []
    for i, label in enumerate(nodes):
        r, c = divmod(i, per_row)
        if r % 2 == 1:  # serpentine layout keeps arrows short
            c = per_row - 1 - c
        x = x0 + c * (bw + gap)
        y = 54 + 50 + r * (bh + 70)
        fill = PALETTE["sky"] if i % 2 == 0 else PALETTE["mint"]
        parts.append(f'<rect x="{x:.0f}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="{fill}" stroke="{PALETTE["blue"]}" stroke-width="2"/>')
        parts.append(f'<circle cx="{x + 20:.0f}" cy="{y + 20}" r="13" fill="{PALETTE["navy"]}"/>')
        parts.append(_text_block(x + 20, y + 20, str(i + 1), size=13, color="#FFFFFF", width=4))
        parts.append(_text_block(x + bw / 2, y + bh / 2 + 6, label, size=15))
        centers.append((x, y))
    for i in range(len(centers) - 1):
        (xa, ya), (xb, yb) = centers[i], centers[i + 1]
        if ya == yb:
            if xb > xa:
                parts.append(f'<line x1="{xa + bw + 4:.0f}" y1="{ya + bh / 2}" x2="{xb - 6:.0f}" y2="{yb + bh / 2}" stroke="{PALETTE["blue"]}" stroke-width="3" marker-end="url(#arrow)"/>')
            else:
                parts.append(f'<line x1="{xa - 4:.0f}" y1="{ya + bh / 2}" x2="{xb + bw + 6:.0f}" y2="{yb + bh / 2}" stroke="{PALETTE["blue"]}" stroke-width="3" marker-end="url(#arrow)"/>')
        else:
            parts.append(f'<line x1="{xa + bw / 2:.0f}" y1="{ya + bh + 4}" x2="{xb + bw / 2:.0f}" y2="{yb - 6}" stroke="{PALETTE["blue"]}" stroke-width="3" marker-end="url(#arrow)"/>')
    return _frame(width, height, title, "\n".join(parts), fig_label)


def svg_layers(title, nodes, fig_label):
    width, lh, gap = 760, 64, 14
    height = 54 + 40 + len(nodes) * (lh + gap) + 30
    parts = []
    for i, label in enumerate(nodes):
        y = 54 + 40 + i * (lh + gap)
        inset = i * 14
        fill = [PALETTE["sky"], PALETTE["mint"], PALETTE["sand"]][i % 3]
        parts.append(f'<rect x="{60 + inset}" y="{y}" width="{width - 120 - 2 * inset}" height="{lh}" rx="10" fill="{fill}" stroke="{PALETTE["navy"]}" stroke-width="1.5"/>')
        parts.append(_text_block(width / 2, y + lh / 2, label, size=16, width=60))
    return _frame(width, height, title, "\n".join(parts), fig_label)


def svg_hub(title, nodes, fig_label):
    import math
    center, spokes = nodes[0], nodes[1:]
    width, height = 820, 560
    cx, cy, radius = width / 2, 54 + (height - 54) / 2, 190
    parts = []
    for i, label in enumerate(spokes):
        ang = -math.pi / 2 + 2 * math.pi * i / len(spokes)
        x, y = cx + radius * 1.35 * math.cos(ang), cy + radius * math.sin(ang)
        parts.append(f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{x:.0f}" y2="{y:.0f}" stroke="{PALETTE["blue"]}" stroke-width="2.5" stroke-dasharray="6 4"/>')
        parts.append(f'<rect x="{x - 85:.0f}" y="{y - 36:.0f}" width="170" height="72" rx="12" fill="{PALETTE["mint"]}" stroke="{PALETTE["teal"]}" stroke-width="2"/>')
        parts.append(_text_block(x, y, label, size=14, width=20))
    parts.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="88" fill="{PALETTE["navy"]}"/>')
    parts.append(_text_block(cx, cy, center, size=17, color="#FFFFFF", width=14, weight="700"))
    return _frame(width, height, title, "\n".join(parts), fig_label)


def svg_nested(title, nodes, fig_label):
    """Container diagram. nodes[0] is the outer container label; each further node is
    "Box title|item; item; item" and is drawn as an inner box with a bullet list."""
    outer, boxes = nodes[0], [n.split("|", 1) for n in nodes[1:]]
    cols = min(len(boxes), 3)
    rows = (len(boxes) + cols - 1) // cols
    bw, gap = 250, 26
    max_items = max(len(b[1].split(";")) for b in boxes)
    bh = 64 + max_items * 26
    width = cols * bw + (cols - 1) * gap + 2 * 50
    height = 54 + 30 + 56 + rows * (bh + gap) + 30
    parts = [f'<rect x="24" y="78" width="{width - 48}" height="{height - 78 - 34}" rx="18" fill="{PALETTE["sand"]}" '
             f'stroke="{PALETTE["amber"]}" stroke-width="2.5"/>',
             _text_block(width / 2, 108, outer, size=18, color=PALETTE["navy"], width=80, weight="700")]
    for i, (head, items) in enumerate(boxes):
        r, c = divmod(i, cols)
        x, y = 50 + c * (bw + gap), 140 + r * (bh + gap)
        fill = [PALETTE["sky"], PALETTE["mint"]][i % 2]
        parts.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="12" fill="{fill}" stroke="{PALETTE["blue"]}" stroke-width="2"/>')
        parts.append(f'<rect x="{x}" y="{y}" width="{bw}" height="40" rx="12" fill="{PALETTE["navy"]}"/>')
        parts.append(_text_block(x + bw / 2, y + 21, head, size=15, color="#FFFFFF", width=30, weight="700"))
        for k, item in enumerate(s.strip() for s in items.split(";")):
            parts.append(f'<text x="{x + 16}" y="{y + 66 + k * 26}" font-family="Segoe UI, Helvetica, Arial, sans-serif" '
                         f'font-size="14" fill="{PALETTE["ink"]}">• {html.escape(item)}</text>')
    return _frame(width, height, title, "\n".join(parts), fig_label)


RENDERERS = {"flow": svg_flow, "layers": svg_layers, "hub": svg_hub, "nested": svg_nested}


# ------------------------------------------------------------ markdown helpers
def nn(n):
    return f"{n:02d}"


def figure_md(ch, idx, fig):
    label = f"Figure {ch['num']}.{idx}"
    return f"![{label}: {fig['caption']}](images/{fig['file']})\n\n*{label}: {fig['caption']}*\n"


def render_chapter(ch, part_title):
    n = ch["num"]
    out = [
        "---",
        f"chapter: {n}",
        f'title: "{ch["title"]}"',
        f'part: "{part_title}"',
        f'exam_domains: [{", ".join(repr(d) for d in ch["domains"])}]',
        f'last_updated: "{LAST_UPDATED}"',
        f'skills_baseline: "{SKILLS_BASELINE}"',
        "---",
        "",
        f"# Chapter {n}: {ch['title']}",
        "",
        f"> **Exam domain(s):** {'; '.join(ch['domains'])}  ",
        f"> **Skills baseline:** Microsoft AI-103 skills measured as of {SKILLS_BASELINE}  ",
        f"> **Last updated:** {LAST_UPDATED}",
        "",
        " ".join(ch["intro"].split()),
        "",
        "## Learning Objectives",
        "",
        "By the end of this chapter, you will be able to:",
        "",
    ]
    out += [f"{i}. {o}" for i, o in enumerate(ch["objectives"], 1)]
    out += ["", "## Exam Objectives in Focus", "",
            "This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):", ""]
    out += [f"- {o}" for o in ch["exam_refs"]]
    out += ["", "## What You Will Build", "", " ".join(ch["scenario"].split()), ""]
    figs = ch.get("figures", [])
    if figs:
        out.append(figure_md(ch, 1, figs[0]))
    for i, sec in enumerate(ch["sections"], 1):
        heading, *paras = sec
        out += [f"## {n}.{i} {heading}", ""]
        for p in paras:
            out += [" ".join(p.split()), ""]
        if i == 2 and len(figs) > 1:
            out.append(figure_md(ch, 2, figs[1]))
        if i == 4 and len(figs) > 2:
            out.append(figure_md(ch, 3, figs[2]))
    if ch.get("extra"):
        out += [ch["extra"].strip(), ""]
    if ch.get("tips"):
        out += ["## Exam Tips", ""]
        out += [f"> **Tip:** {t}\n" for t in ch["tips"]]
    out += ["## Key Takeaways", ""]
    out += [f"- {t}" for t in ch["takeaways"]]
    out += ["", "## Further Reading", ""]
    out += [f"- [{t}]({u})" for t, u in ch["reading"]]
    nxt = ch.get("next")
    out += ["", "---", "",
            f"*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, "
            f"Python listings, and screenshots are written progressively and verified against the service versions in "
            f"Appendix G. Last updated {LAST_UPDATED}.*", ""]
    if nxt:
        out += [f"**Next:** {nxt}", ""]
    return "\n".join(out)


def render_exercises(ch):
    n = ch["num"]
    out = [f"# Chapter {n} Exercises: {ch['title']}", "",
           f"> **Last updated:** {LAST_UPDATED} · Labs use Python 3.11+ and the package versions listed in Appendix G.",
           "",
           "These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single "
           "operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless "
           "(Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.", ""]
    for i, ex in enumerate(ch["exercises"], 1):
        out += [f"## Exercise {n}.{i}: {ex['title']}", "",
                f"**Objective:** {ex['objective']}", "",
                f"**Estimated time:** {ex['time']}", "",
                "**Prerequisites:**", ""]
        out += [f"- {p}" for p in ex["prereq"]]
        out += ["", "### Steps", ""]
        for j, s in enumerate(ex["steps"], 1):
            if isinstance(s, tuple):
                text, code = s
                out += [f"{j}. {text}", "", textwrap.indent(f"```{code[0]}\n{code[1].strip()}\n```", "   "), ""]
            else:
                out.append(f"{j}. {s}")
        out += ["", "### Expected Results", ""]
        out += [f"- {e}" for e in ex["expected"]]
        out += ["", "### Cleanup", ""]
        out += [f"- {c}" for c in ex["cleanup"]]
        if ex.get("stretch"):
            out += ["", f"**Stretch goal:** {ex['stretch']}"]
        out.append("")
    return "\n".join(out)


def place_answer(opts, ans, target):
    """Moves the correct option to position `target` so answer letters are balanced across A-D."""
    opts = list(opts)
    correct = opts.pop(ord(ans) - 65)
    opts.insert(min(target, len(opts)), correct)
    return opts, chr(65 + opts.index(correct))


def render_review(ch):
    n = ch["num"]
    out = [f"# Chapter {n} Review Questions: {ch['title']}", "",
           f"> **Last updated:** {LAST_UPDATED} · Questions are original, written by the author, and are not taken from any exam.", "",
           "Answer each question before you check the answer key at the end of this file. Treat any question you miss, "
           "or guess correctly, as a signal to revisit the referenced section.", ""]
    qs = []
    for i, (stem, opts, ans, why) in enumerate(ch["questions"], 1):
        o2, a2 = place_answer(opts, ans, (n + i * 3) % 4)
        qs.append((stem, o2, a2, why))
    for i, (stem, opts, _, _) in enumerate(qs, 1):
        out += [f"### Question {n}.{i}", "", stem, ""]
        out += [f"- **{chr(65 + k)}.** {o}" for k, o in enumerate(opts)]
        out.append("")
    out += ["---", "", "## Answer Key and Explanations", ""]
    for i, (_, opts, ans, why) in enumerate(qs, 1):
        out += [f"**{n}.{i} — Correct answer: {ans}.** {why}", ""]
    return "\n".join(out)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text if text.endswith("\n") else text + "\n")


def build_chapter(root, part_dir, part_title, ch):
    d = os.path.join(root, part_dir, f"chapter-{nn(ch['num'])}")
    # Chapters marked manual=True have hand-written prose; only their figures are regenerated so that
    # re-running the generator never overwrites finished manuscript text.
    if not ch.get("manual"):
        write(os.path.join(d, f"chapter-{nn(ch['num'])}.md"), render_chapter(ch, part_title))
        if ch.get("exercises"):
            write(os.path.join(d, "exercises.md"), render_exercises(ch))
        if ch.get("questions"):
            write(os.path.join(d, "review-questions.md"), render_review(ch))
    os.makedirs(os.path.join(d, "images"), exist_ok=True)
    for i, fig in enumerate(ch.get("figures", []), 1):
        label = f"Figure {ch['num']}.{i}"
        svg = RENDERERS[fig["kind"]](fig["title"], fig["nodes"], label)
        write(os.path.join(d, "images", fig["file"]), svg)
    return [(f"{ch['num']}.{i}", f["caption"], ch["num"]) for i, f in enumerate(ch.get("figures", []), 1)]

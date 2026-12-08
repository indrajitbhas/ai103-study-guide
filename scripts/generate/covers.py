"""Generate original cover artwork (front, back, spine) and the author-photo placeholder.

No Microsoft logos or third-party imagery are used. All shapes are drawn from primitives.
"""
import math
import random
from pathlib import Path

import cairosvg

from render import PALETTE as P, LAST_UPDATED, SKILLS_BASELINE

REPO = Path(__file__).resolve().parents[2]
COVER = REPO / "assets/images/cover"
AUTHOR = REPO / "assets/images/author"
FONT = "DejaVu Sans, Arial, Helvetica, sans-serif"

TITLE = ["Developing AI Apps", "and Agents on Azure"]
SUBTITLE = ["An Independent AI-103 Study Guide", "with Python Labs and Practice Questions"]
AUTHOR_NAME = "Indrajit Bhaskaran"


def network(cx, cy, r, seed=103, n=26):
    """Abstract agent/knowledge network: nodes on concentric rings joined by edges."""
    rnd = random.Random(seed)
    pts = [(cx, cy, 34)]
    for ring, count in ((0.45, 7), (0.75, 9), (1.0, 10)):
        off = rnd.random() * math.pi
        for i in range(count):
            a = off + 2 * math.pi * i / count
            pts.append((cx + r * ring * math.cos(a), cy + r * ring * math.sin(a), rnd.choice((9, 12, 16, 20))))
    out = []
    for i, (x1, y1, _) in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda j: (pts[j][0] - x1) ** 2 + (pts[j][1] - y1) ** 2)[1:4]
        for j in near:
            if j > i:
                x2, y2, _ = pts[j]
                out.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
                           f'stroke="{P["sky"]}" stroke-opacity="0.35" stroke-width="3"/>')
    for i in range(1, 8):
        x2, y2, _ = pts[i]
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{P["teal"]}" '
                   f'stroke-opacity="0.8" stroke-width="5"/>')
    colours = [P["teal"], P["amber"], P["sky"], P["blue"]]
    for k, (x, y, s) in enumerate(pts):
        if k == 0:
            out.append(f'<circle cx="{x}" cy="{y}" r="70" fill="{P["teal"]}" fill-opacity="0.18"/>')
            out.append(f'<circle cx="{x}" cy="{y}" r="{s}" fill="{P["amber"]}"/>')
        else:
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s}" fill="{colours[k % 4]}" fill-opacity="0.9"/>')
    return "\n".join(out)


def front_cover():
    w, h = 1600, 2560
    t = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{P["navy"]}"/><stop offset="1" stop-color="#06162B"/></linearGradient></defs>',
         f'<rect width="{w}" height="{h}" fill="url(#bg)"/>',
         f'<rect x="0" y="0" width="{w}" height="22" fill="{P["teal"]}"/>',
         # Exam badge
         f'<rect x="110" y="150" width="330" height="96" rx="48" fill="none" stroke="{P["amber"]}" stroke-width="5"/>',
         f'<text x="275" y="214" text-anchor="middle" font-family="{FONT}" font-size="52" font-weight="bold" '
         f'fill="{P["amber"]}">AI-103</text>',
         f'<text x="470" y="212" font-family="{FONT}" font-size="38" fill="{P["sky"]}">Exam Study Guide</text>']
    y = 470
    for line in TITLE:
        t.append(f'<text x="110" y="{y}" font-family="{FONT}" font-size="118" font-weight="bold" fill="#FFFFFF">{line}</text>')
        y += 140
    t.append(f'<rect x="110" y="{y - 40}" width="260" height="10" fill="{P["teal"]}"/>')
    y += 60
    for line in SUBTITLE:
        t.append(f'<text x="110" y="{y}" font-family="{FONT}" font-size="54" fill="{P["sky"]}">{line}</text>')
        y += 72
    t.append(network(800, 1560, 470))
    # Feature strip
    feats = ["Foundry projects", "RAG + AI Search", "Agents + tools", "Vision · Text · Speech", "Doc extraction"]
    x = 110
    for f in feats[:3]:
        t.append(f'<text x="{x}" y="2140" font-family="{FONT}" font-size="34" fill="{P["mint"]}">■ {f}</text>')
        x += 470
    x = 110
    for f in feats[3:]:
        t.append(f'<text x="{x}" y="2195" font-family="{FONT}" font-size="34" fill="{P["mint"]}">■ {f}</text>')
        x += 470
    # Last-updated badge
    t += [f'<rect x="900" y="2240" width="590" height="80" rx="16" fill="{P["amber"]}"/>',
          f'<text x="1195" y="2292" text-anchor="middle" font-family="{FONT}" font-size="34" font-weight="bold" '
          f'fill="{P["navy"]}">Last updated {LAST_UPDATED}</text>',
          f'<text x="110" y="2300" font-family="{FONT}" font-size="64" font-weight="bold" fill="#FFFFFF">{AUTHOR_NAME}</text>',
          f'<text x="110" y="2440" font-family="{FONT}" font-size="26" fill="{P["sky"]}" fill-opacity="0.75">'
          f'Independent publication · Not affiliated with or endorsed by Microsoft · Skills measured as of {SKILLS_BASELINE}</text>',
          '</svg>']
    return "\n".join(t)


def back_cover():
    # Paperback back panel at 300 dpi incl. bleed: (7.5 + 0.125) x (9.25 + 0.25) in
    w, h = 2288, 2850
    blurb = [
        "Build the skills Exam AI-103 measures",
        "by building a real system.",
        "",
        "Across 22 chapters you design, secure, and ship an AI platform for",
        "Tidewater Logistics, a fictional shipping company: a grounded RAG",
        "assistant, controlled agents with approvals, vision, text, and speech",
        "features, and document extraction pipelines, all on Microsoft Foundry",
        "and Azure AI services, all in Python.",
        "",
        "Inside you will find:",
        "  ■  Hands-on Python labs with expected results and cleanup steps",
        "  ■  Architecture decisions explained under cost, security, and latency",
        "  ■  95 original review questions with full explanations",
        "  ■  A 20-question practice assessment and remediation plan",
        "  ■  An exam-skill coverage map aligned to the April 16, 2026 outline",
    ]
    bio = [
        "Indrajit Bhaskaran is a Bangalore-based Principal Software Engineer",
        "with two decades in software and more than six years leading product",
        "architecture. He focuses on generative AI on Azure: agent workflows,",
        "RAG with Azure AI Search, and prompt engineering in Microsoft Foundry.",
    ]
    t = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         f'<rect width="{w}" height="{h}" fill="{P["navy"]}"/>',
         f'<rect x="0" y="0" width="{w}" height="30" fill="{P["teal"]}"/>']
    y = 330
    for i, line in enumerate(blurb):
        size, weight, col = (64, "bold", "#FFFFFF") if i < 2 else (46, "normal", P["sky"])
        if line.startswith("Inside"):
            weight, col = "bold", P["amber"]
        t.append(f'<text x="220" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
                 f'fill="{col}" xml:space="preserve">{line}</text>')
        y += 92 if i < 2 else 66
    y += 60
    t.append(f'<rect x="220" y="{y}" width="1850" height="4" fill="{P["teal"]}"/>')
    y += 100
    t.append(f'<text x="220" y="{y}" font-family="{FONT}" font-size="44" font-weight="bold" fill="#FFFFFF">About the author</text>')
    y += 70
    for line in bio:
        t.append(f'<text x="220" y="{y}" font-family="{FONT}" font-size="40" fill="{P["sky"]}">{line}</text>')
        y += 58
    # Barcode keep-out area required by KDP (2.0 x 1.2 in at 300 dpi) bottom-right, inside safe margins
    bx, by, bw, bh = w - 220 - 600, h - 200 - 360, 600, 360
    t += [f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#FFFFFF"/>',
          f'<text x="{bx + bw / 2}" y="{by + bh / 2}" text-anchor="middle" font-family="{FONT}" font-size="30" '
          f'fill="{P["grey"]}">ISBN barcode area</text>',
          f'<text x="{bx + bw / 2}" y="{by + bh / 2 + 44}" text-anchor="middle" font-family="{FONT}" font-size="26" '
          f'fill="{P["grey"]}">(left blank for KDP)</text>',
          f'<text x="220" y="{h - 330}" font-family="{FONT}" font-size="38" fill="#FFFFFF">Computers / Cloud Computing</text>',
          f'<text x="220" y="{h - 270}" font-family="{FONT}" font-size="38" fill="#FFFFFF">Computers / Artificial Intelligence</text>',
          f'<text x="220" y="{h - 200}" font-family="{FONT}" font-size="30" fill="{P["amber"]}">Last updated {LAST_UPDATED} · '
          f'github.com/indrajitbhas/ai103-study-guide</text>',
          '</svg>']
    return "\n".join(t)


def spine():
    # Estimated 480 pages on white paper: 480 x 0.002252 in = 1.08 in; recompute with KDP calculator before upload.
    w, h = 324, 2850
    cx = w / 2
    t = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         f'<rect width="{w}" height="{h}" fill="{P["navy"]}"/>',
         f'<rect x="0" y="0" width="{w}" height="30" fill="{P["teal"]}"/>',
         f'<g transform="translate({cx},{h / 2}) rotate(90)">',
         f'<text x="-1180" y="16" font-family="{FONT}" font-size="52" font-weight="bold" fill="{P["amber"]}">AI-103</text>',
         f'<text x="-940" y="16" font-family="{FONT}" font-size="58" font-weight="bold" fill="#FFFFFF">'
         'Developing AI Apps and Agents on Azure</text>',
         f'<text x="760" y="16" font-family="{FONT}" font-size="44" fill="{P["sky"]}">Bhaskaran</text>',
         '</g></svg>']
    return "\n".join(t)


def author_placeholder():
    w = h = 600
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" rx="24" fill="{P["sky"]}"/>',
        f'<circle cx="300" cy="230" r="110" fill="{P["blue"]}" fill-opacity="0.55"/>',
        f'<path d="M110 520 C130 380 470 380 490 520 Z" fill="{P["blue"]}" fill-opacity="0.55"/>',
        f'<text x="300" y="570" text-anchor="middle" font-family="{FONT}" font-size="26" fill="{P["navy"]}">'
        'Replace with author photo (min. 1200 px)</text>',
        '</svg>'])


def main():
    COVER.mkdir(parents=True, exist_ok=True)
    AUTHOR.mkdir(parents=True, exist_ok=True)
    jobs = {
        COVER / "front-cover.svg": front_cover(),
        COVER / "back-cover.svg": back_cover(),
        COVER / "spine.svg": spine(),
        AUTHOR / "author-photo-placeholder.svg": author_placeholder(),
    }
    for path, svg in jobs.items():
        path.write_text(svg + "\n", encoding="utf-8")
    # Kindle eBook cover must be a JPEG/TIFF; we ship a PNG master, converted to JPEG at build time.
    cairosvg.svg2png(url=str(COVER / "front-cover.svg"), write_to=str(COVER / "front-cover.png"),
                     output_width=1600, output_height=2560)
    print("covers written:", ", ".join(p.name for p in jobs))


if __name__ == "__main__":
    main()

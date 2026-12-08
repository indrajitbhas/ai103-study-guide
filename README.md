# Developing AI Apps and Agents on Azure

### An Independent AI-103 Study Guide with Python Labs and Practice Questions

**Author:** Indrajit Bhaskaran · **Edition:** First Edition (manuscript `1.0.0-draft`)
**Last updated: December 2026** · **Skills baseline:** Microsoft Exam AI-103 skills measured as of **April 16, 2026**

<img src="assets/images/cover/front-cover.png" alt="Front cover of Developing AI Apps and Agents on Azure" width="260" align="right">

This repository contains the complete manuscript project for an Amazon KDP paperback and Kindle eBook that prepares
developers for **Microsoft Exam AI-103: Developing AI Apps and Agents on Azure**. The book teaches through one continuous
project: designing, securing, and shipping an AI platform for **Tidewater Logistics**, a fictional freight company, using
Microsoft Foundry, Azure AI Search, and Azure AI services, all in Python.

> **Independence notice.** This is an independent publication. It is not affiliated with, sponsored by, or endorsed by
> Microsoft. All review and practice questions are original and do not reproduce exam content. Microsoft, Azure, and
> related names are trademarks of the Microsoft group of companies.

## What Is Inside

| Part | Chapters | Exam domain focus |
|---|---|---|
| I — Design a Dependable AI Application | 1–4 | Plan and manage an Azure AI solution (25–30%) |
| II — Build Grounded Generative Applications | 5–8 | Implement generative AI and agentic solutions (30–35%) |
| III — Develop Controlled Agent Workflows | 9–12 | Implement generative AI and agentic solutions (30–35%) |
| IV — Work with Images, Video, Text, and Speech | 13–16 | Computer vision (10–15%) and text analysis (10–15%) |
| V — Extract Information and Govern the Complete System | 17–18 | Information extraction (10–15%) and responsible AI |
| VI — Prepare for the Exam | 19–22 | Capstone, decision drills, practice assessment, final review |

- **22 chapters**, each with learning objectives, exam objectives in focus, "What You Will Build", numbered sections,
  exam tips, key takeaways, and further reading
- **Hands-on exercises** (Chapters 1–21) with objectives, prerequisites, time estimates, steps, expected results, and cleanup
- **95 review questions** with answer keys and explanations, plus a **20-question practice assessment** (Chapter 21)
- **43 original diagrams**, 6 part openers, and original cover artwork (SVG masters)
- **Appendices A–G**: exam coverage map, prerequisites, lab operations, glossary, resources, rights and permissions, versions

## Repository Structure

```
ai103-study-guide/
├── README.md                     Project overview (this file)
├── CHANGELOG.md                  Version history
├── LICENSE.md                    Text all rights reserved; code and templates MIT
├── book.yaml                     Metadata: title, author, ISBN placeholders, KDP categories/keywords, trim size
├── assets/
│   ├── images/
│   │   ├── cover/                front-cover.svg/.png, back-cover.svg, spine.svg
│   │   ├── chapters/             Figure conventions (per-chapter figures live in each chapter's images/)
│   │   ├── parts/                Part opener graphics
│   │   └── author/               Author photo placeholder
│   └── templates/                ADR, case-study brief, RAI impact assessment, study plan, chapter/exercise/question templates
├── front-matter/                 00-half-title … 11-about-the-author (12 files)
├── part-01-design/               part-01-introduction.md + chapter-01 … chapter-04
├── part-02-generative/           part-02-introduction.md + chapter-05 … chapter-08
├── part-03-agents/               part-03-introduction.md + chapter-09 … chapter-12
├── part-04-multimodal/           part-04-introduction.md + chapter-13 … chapter-16
├── part-05-extraction/           part-05-introduction.md + chapter-17 … chapter-18
├── part-06-exam-prep/            part-06-introduction.md + chapter-19 … chapter-22
│   └── chapter-NN/
│       ├── chapter-NN.md         Chapter text
│       ├── exercises.md          Hands-on labs (not in Chapter 22)
│       ├── review-questions.md   Five questions with answers (not in Chapters 19, 21, 22)
│       └── images/               Chapter figures (SVG)
├── back-matter/                  appendix-a … appendix-g, bibliography.md, index.md, colophon.md
├── labs/                         Companion Python lab workspace (requirements, .env.example)
├── kdp/amazon-listing.md         KDP description, keywords, categories, print/Kindle settings, checklist
└── scripts/
    ├── build.sh                  Pandoc build: EPUB (Kindle), PDF (paperback interior), DOCX (review)
    └── generate/                 Python generators that produced the chapters, figures, and covers
```

## Building the Book

**Requirements:** [Pandoc](https://pandoc.org/) 2.17 or later, Python 3.10+ with `cairosvg`, and a TeX Live
installation with `xelatex` for the print PDF. `epubcheck` is optional.

```bash
pip install cairosvg
scripts/build.sh check   # validate structure, file sizes, and every image link
scripts/build.sh epub    # build/ai103-study-guide.epub          → Kindle eBook
scripts/build.sh pdf     # build/ai103-study-guide-interior.pdf  → paperback interior (7.5 × 9.25 in)
scripts/build.sh docx    # build/ai103-study-guide-review.docx   → copy for reviewers
scripts/build.sh         # all of the above
```

The build stages the manuscript, converts SVG figures to high-resolution PNG (KDP and many e-readers render SVG
inconsistently), and concatenates files in reading order: front matter → part introduction → chapter → exercises →
review questions → back matter.

To regenerate chapters, figures, and covers from their source data:

```bash
cd scripts/generate
python3 build.py && python3 front.py && python3 back.py && python3 covers.py
```

## Amazon KDP Best Practices Applied

- **Accurate, non-misleading metadata:** "Independent" in the subtitle; no "official" claims; no Microsoft logos on the cover.
- **Front-matter order** follows trade-publishing convention: half title, title, copyright, dedication, epigraph, contents,
  lists, foreword, preface, acknowledgements, about the author.
- **Copyright page** with edition, ISBN placeholders, disclaimers, trademark notice, and the **last-updated date**.
- **Kindle cover** at 1600 × 2560 px (1:1.6); print cover pieces at 300 DPI with a clear barcode area.
- **Seven keywords and three categories** prepared in `book.yaml` and `kdp/amazon-listing.md`.
- **Alt text** on every figure; grayscale-safe palette for the black-and-white paperback.
- **Versioning:** every update changes the date on the copyright page, preface, chapter headers, CHANGELOG, and Appendix G.

## Manuscript Status

| Item | Status |
|---|---|
| Structure, chapter outlines, section summaries | Complete (draft) |
| Exercises and review questions | Complete (draft); labs pending technical verification |
| Figures and cover | Complete (draft) |
| Foreword | Placeholder awaiting the contributed foreword |
| ISBN, final page count, spine width | Pending |
| Technical review and copy-edit | Pending |

## Errata and Feedback

Open an issue at <https://github.com/indrajitbhas/ai103-study-guide/issues> with the chapter, section, and a description.
Confirmed errata are recorded in `CHANGELOG.md` and fixed in the next KDP revision.

## About the Author

Indrajit Bhaskaran is a Bangalore-based Principal Software Engineer focused on generative AI on Azure: agent workflows,
retrieval-augmented generation with Azure AI Search, and prompt engineering in Microsoft Foundry.
GitHub: [@indrajitbhas](https://github.com/indrajitbhas)

## License

Book text, questions, and artwork © 2026 Indrajit Bhaskaran, all rights reserved. Code, scripts, and templates are released
under the MIT License. See [LICENSE.md](LICENSE.md).

# Chapter Images

> **Last updated:** December 2026

Per-chapter figures live **next to the chapter that uses them**, in each chapter's own `images/` folder (for example,
`part-02-generative/chapter-07/images/`). This keeps relative links such as `images/fig-07-1-rag-lifecycle.svg` working
in GitHub previews, Pandoc builds, and Markdown editors. This folder holds conventions and any figures shared by several
chapters.

## Naming Convention

```
fig-<chapter>-<sequence>-<short-slug>.<ext>
fig-07-1-rag-lifecycle.svg
scr-02-3-foundry-project-overview.png     # screenshots use the scr- prefix
```

- Two-digit chapter number, figure sequence within the chapter, lowercase hyphenated slug.
- Captions in the Markdown follow the pattern `*Figure 7.1: Caption in sentence case*`.

## Formats and Quality (Amazon KDP)

| Use | Master format | Delivered format | Minimum quality |
|---|---|---|---|
| Diagrams | SVG (vector) | PNG via `scripts/build.sh` | 300 DPI at printed size |
| Screenshots | PNG | PNG/JPEG | 300 DPI at printed size; crop to the relevant UI area |
| Kindle eBook | — | PNG/JPEG inside EPUB | At least 1,200 px on the long edge for full-width figures |

- Keep important content at least 0.25 in (6 mm) from the page edge; this book does not use bleed for interior figures.
- The diagram palette is colour-blind-friendly and remains legible in grayscale for the black-and-white paperback.
- Every figure must have **alt text** (the Markdown image description) for Kindle accessibility.
- Do not use Microsoft product logos or icons; diagrams use neutral, original shapes. Record every image in Appendix F.

## Current Inventory

All 43 chapter diagrams and 6 part openers were generated from the scripts in `scripts/generate/` and are listed in
`front-matter/06-list-of-figures.md`. Regenerate them with:

```bash
cd scripts/generate && python3 build.py
```

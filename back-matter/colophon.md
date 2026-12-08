# Colophon

> **Last updated:** December 2026

This book was written in Markdown and maintained in a Git repository so that every change—from a corrected command to an
updated exam objective—is versioned, reviewed, and traceable.

## Production Tools

- **Manuscript:** Markdown (CommonMark with Pandoc extensions), one file per chapter section.
- **Conversion:** Pandoc produces the EPUB 3 edition for Kindle and a print-ready PDF via a LaTeX template; see `scripts/build.sh`.
- **Diagrams:** Original SVG diagrams generated with Python scripts using a consistent palette and accessible titles and
  descriptions; converted to 300-DPI PNG for print.
- **Code listings:** Python 3.11+, formatted with Black and linted with Ruff.
- **Version control:** Git and GitHub, with tagged releases for each published edition.

## Typography

- **Body text:** Source Serif 4, 10.5 pt on 14 pt leading (print).
- **Headings:** Source Sans 3 Semibold.
- **Code:** JetBrains Mono, 8.5 pt.
All fonts are licensed under the SIL Open Font License, which permits embedding in eBooks and PDFs.

## Print Specifications (KDP)

- **Trim size:** 7.5 × 9.25 in (19.05 × 23.5 cm), a common size for technical books that keeps code listings readable.
- **Interior:** Black-and-white or premium colour; diagrams are designed to remain legible in greyscale.
- **Paper:** White.
- **Margins:** Inside 0.875 in (gutter scales with page count per KDP guidance), outside 0.625 in, top and bottom 0.75 in.
- **Cover:** Full-wrap PDF with spine width calculated from final page count using the KDP cover calculator.

## eBook Specifications

- **Format:** EPUB 3 with reflowable text, navigation document, and alt text on every image.
- **Kindle cover:** 1600 × 2560 px JPEG (1.6:1 ratio), RGB.

Composed in Bangalore, India. Last updated December 2026.

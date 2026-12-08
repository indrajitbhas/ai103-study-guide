# Changelog

All notable changes to this manuscript are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/)
and versions follow semantic versioning adapted for books:

- **MAJOR**: new edition (for example, a new exam version or a re-baselined skills outline)
- **MINOR**: new or substantially rewritten chapters, labs, or question sets
- **PATCH**: corrections, errata, link fixes, and service-name updates

> **Last updated:** December 2026 · **Skills baseline:** AI-103 skills measured as of April 16, 2026

## [Unreleased]

### Planned
- Verify every lab against current SDK versions and complete the "Verified on" column in Appendix G.
- Replace the foreword placeholder with the final contributed foreword.
- Add screenshots (`scr-` prefix) for portal-based steps in Chapters 2, 3, and 12.
- Technical review by two independent reviewers; copy-edit pass; final index generation.
- Assign ISBNs and finalise the spine width after the page count is known.

## [1.0.0-draft] — December 2026

### Added
- Repository structure for an Amazon KDP paperback and Kindle eBook (`book.yaml`, `scripts/build.sh`).
- Front matter: half title, title page, copyright with independence notice and "Last updated: December 2026", dedication,
  epigraph, table of contents, lists of figures and tables, foreword placeholder, preface, acknowledgements, about the author.
- Six parts with introductions and 22 chapters, each with learning objectives, exam objectives in focus, "What You Will
  Build", sections, exam tips, key takeaways, and further reading.
- Hands-on exercises for Chapters 1–21 with objectives, prerequisites, time estimates, steps, expected results, and cleanup.
- 95 original chapter review questions with answer keys and explanations (answer letters balanced across A–D).
- A 20-question practice assessment with a domain-based remediation map (Chapter 21).
- 43 original chapter diagrams, 6 part openers, front/back cover, and spine artwork (SVG masters).
- Back matter: Appendices A–G (exam coverage map, prerequisites, lab operations, glossary, resources, rights and
  permissions, versions), bibliography, index, and colophon.
- Templates: ADR, case-study brief, responsible-AI impact assessment, study plan, chapter, exercise, and review questions.
- Reproducible content generators in `scripts/generate/`.

### Notes
- Content aligns with the AI-103 skills outline measured as of April 16, 2026. The official study guide page showed
  "Last updated on 10/31/2026" when checked in December 2026.

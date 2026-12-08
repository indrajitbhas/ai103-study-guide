#!/usr/bin/env bash
# Build the manuscript into KDP-ready formats.
#
#   scripts/build.sh            # EPUB (Kindle) + PDF (paperback interior) + DOCX (review copy)
#   scripts/build.sh epub       # only EPUB
#   scripts/build.sh pdf        # only PDF (requires a LaTeX engine, e.g. xelatex)
#   scripts/build.sh docx       # only DOCX
#   scripts/build.sh check      # validate structure, links, and images without building
#
# Requirements: pandoc >= 2.17, python3 with cairosvg (pip install cairosvg pyyaml),
#               xelatex (TeX Live) for PDF, epubcheck (optional) for EPUB validation.
# Last updated: December 2026
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BUILD="$ROOT/build"
STAGE="$BUILD/stage"
TARGET="${1:-all}"
NAME="ai103-study-guide"

log() { printf '\033[1;34m[build]\033[0m %s\n' "$*"; }
die() { printf '\033[1;31m[error]\033[0m %s\n' "$*" >&2; exit 1; }

command -v pandoc >/dev/null || die "pandoc not found (https://pandoc.org/installing.html)"
command -v python3 >/dev/null || die "python3 not found"

# ---------------------------------------------------------------------------------------------
# 1. Collect manuscript files in reading order.
# ---------------------------------------------------------------------------------------------
collect_files() {
  local files=()
  files+=("$ROOT"/front-matter/[0-9][0-9]-*.md)
  for part in "$ROOT"/part-0[1-6]-*/; do
    files+=("$part"part-*-introduction.md)
    for chapter in "$part"chapter-*/; do
      local n; n="$(basename "$chapter" | sed 's/chapter-//')"
      files+=("$chapter/chapter-$n.md")
      [[ -f "$chapter/exercises.md" ]] && files+=("$chapter/exercises.md")
      [[ -f "$chapter/review-questions.md" ]] && files+=("$chapter/review-questions.md")
    done
  done
  files+=("$ROOT"/back-matter/appendix-[a-g]-*.md)
  files+=("$ROOT/back-matter/bibliography.md" "$ROOT/back-matter/index.md" "$ROOT/back-matter/colophon.md")
  printf '%s\n' "${files[@]}"
}

# ---------------------------------------------------------------------------------------------
# 2. Validate: every file exists, is non-trivial, and every referenced image resolves.
# ---------------------------------------------------------------------------------------------
check() {
  log "Checking manuscript structure"
  local missing=0 count=0
  while IFS= read -r f; do
    count=$((count + 1))
    [[ -f "$f" ]] || { echo "  missing: ${f#$ROOT/}"; missing=$((missing + 1)); continue; }
    case "$(basename "$f")" in 00-half-title.md|03-dedication.md|04-epigraph.md) ;;  # short by design
      *) [[ $(wc -w < "$f") -ge 40 ]] || echo "  warning: very short file ${f#$ROOT/}" ;; esac
    grep -qiE '^\s*TODO\s*$' "$f" && echo "  warning: bare TODO in ${f#$ROOT/}"
    # Resolve relative image links
    while IFS= read -r img; do
      [[ "$img" =~ ^https?:// ]] && continue
      [[ -f "$(dirname "$f")/$img" ]] || { echo "  broken image: $img in ${f#$ROOT/}"; missing=$((missing + 1)); }
    done < <(grep -oE '!\[[^]]*\]\([^)]+\)' "$f" | sed -E 's/.*\(([^)]+)\)/\1/')
  done < <(collect_files)
  grep -q 'Last updated: December 2026' "$ROOT/front-matter/02-copyright.md" || die "copyright page lacks last-updated date"
  [[ $missing -eq 0 ]] || die "$missing problem(s) found"
  log "OK: $count manuscript files, all images resolve"
}

# ---------------------------------------------------------------------------------------------
# 3. Stage: copy files, convert SVG masters to 300-DPI PNGs, and rewrite image links.
#    KDP and many e-readers render SVG inconsistently, so PNG is delivered.
# ---------------------------------------------------------------------------------------------
stage() {
  log "Staging manuscript in $STAGE"
  rm -rf "$STAGE" && mkdir -p "$STAGE"
  (cd "$ROOT" && find front-matter part-0* back-matter assets -type f \( -name '*.md' -o -name '*.svg' -o -name '*.png' -o -name '*.jpg' \) \
     -exec install -D -m 0644 {} "$STAGE/{}" \;)
  python3 - "$STAGE" <<'PY'
import pathlib, re, sys
import cairosvg
stage = pathlib.Path(sys.argv[1])
for svg in stage.rglob("*.svg"):
    png = svg.with_suffix(".png")
    if svg.parent.name == "cover":
        continue  # covers are uploaded separately to KDP
    # Diagrams are 1200 px wide masters; render at 2x for ~300 DPI at a 5.5 in text width.
    cairosvg.svg2png(url=str(svg), write_to=str(png), scale=2.0)
def relink(md):
    # Pandoc resolves images against --resource-path, not the Markdown file's folder, so make every link
    # relative to the stage root and point it at the PNG rendition.
    def fix(m):
        alt, target = m.group(1), m.group(2)
        if re.match(r"https?://", target):
            return m.group(0)
        path = (md.parent / target).resolve().relative_to(stage.resolve())
        if path.suffix == ".svg" and path.parent.name != "cover":
            path = path.with_suffix(".png")
        return f"![{alt}]({path.as_posix()})"
    return re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", fix, md.read_text(encoding="utf-8"))
for md in stage.rglob("*.md"):
    md.write_text(relink(md), encoding="utf-8")
print("staged", sum(1 for _ in stage.rglob("*.png")), "PNG images")
PY
  collect_files | sed "s#^$ROOT/#$STAGE/#" > "$BUILD/files.txt"
}

PANDOC_COMMON=(
  # implicit_figures is off because each figure already has an italic caption line below it in the manuscript.
  --from=markdown+yaml_metadata_block+pipe_tables+fenced_code_blocks-implicit_figures
  # -M values override the per-chapter YAML front matter (chapter, title, part, ...), which would otherwise
  # replace the book title. Keep these in sync with book.yaml.
  -M title="Developing AI Apps and Agents on Azure"
  -M subtitle="An Independent AI-103 Study Guide with Python Labs and Practice Questions"
  -M author="Indrajit Bhaskaran"
  -M date="Last updated: December 2026"
  -M rights="© 2026 Indrajit Bhaskaran. All rights reserved."
  -M lang=en-US
  --toc --toc-depth=2
  --resource-path="$STAGE"
  --highlight-style=tango
)

build_epub() {
  log "Building EPUB 3 for Kindle"
  python3 -c "import cairosvg; cairosvg.svg2png(url='$ROOT/assets/images/cover/front-cover.svg', write_to='$BUILD/cover.png', output_width=1600, output_height=2560)"
  # shellcheck disable=SC2046
  local split="--split-level=1"
  [[ "$(pandoc --version | head -1 | awk '{print $2}' | cut -d. -f1)" -ge 3 ]] || split="--epub-chapter-level=1"
  pandoc "${PANDOC_COMMON[@]}" --to=epub3 "$split" \
    --epub-cover-image="$BUILD/cover.png" \
    -o "$BUILD/$NAME.epub" $(cat "$BUILD/files.txt")
  if command -v epubcheck >/dev/null; then epubcheck "$BUILD/$NAME.epub"; else log "epubcheck not installed; skipping validation"; fi
  log "EPUB: build/$NAME.epub (upload to KDP or preview in Kindle Previewer)"
}

build_pdf() {
  command -v xelatex >/dev/null || die "xelatex not found; install TeX Live to build the print PDF"
  log "Building print PDF (7.5 x 9.25 in, no bleed)"
  # shellcheck disable=SC2046
  pandoc "${PANDOC_COMMON[@]}" --pdf-engine=xelatex \
    -V documentclass=book -V classoption=openright \
    -V geometry:paperwidth=7.5in -V geometry:paperheight=9.25in \
    -V geometry:inner=0.875in -V geometry:outer=0.625in -V geometry:top=0.75in -V geometry:bottom=0.75in \
    -V mainfont="DejaVu Serif" -V monofont="DejaVu Sans Mono" -V fontsize=10pt -V linkcolor=black \
    -o "$BUILD/$NAME-interior.pdf" $(cat "$BUILD/files.txt")
  log "PDF: build/$NAME-interior.pdf (embed fonts; check in KDP Print Previewer)"
}

build_docx() {
  log "Building DOCX review copy"
  # shellcheck disable=SC2046
  pandoc "${PANDOC_COMMON[@]}" -o "$BUILD/$NAME-review.docx" $(cat "$BUILD/files.txt")
  log "DOCX: build/$NAME-review.docx"
}

mkdir -p "$BUILD"
case "$TARGET" in
  check) check ;;
  epub)  check; stage; build_epub ;;
  pdf)   check; stage; build_pdf ;;
  docx)  check; stage; build_docx ;;
  all)   check; stage; build_epub; build_docx; if command -v xelatex >/dev/null; then build_pdf; else log "xelatex missing: skipped PDF"; fi ;;
  *) die "unknown target '$TARGET' (use: all | epub | pdf | docx | check)" ;;
esac
log "Done."

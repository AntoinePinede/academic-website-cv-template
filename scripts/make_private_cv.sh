#!/usr/bin/env bash
# Render the PERSONAL academic CV (full version, for job applications) to
# cv/CV_Private.pdf, from the source of truth (cv/cv-private.md).
#
#   - keeps everything between <!--PRIVATE--> and <!--/PRIVATE--> markers
#   - strips everything between <!--PUBLIC--> and <!--/PUBLIC--> markers
#   - strips everything between <!--WEB--> and <!--/WEB--> markers
#   - keeps the content between <!--PDF--> and <!--/PDF--> markers
#     (CV-PDF-only lines); removes just the marker lines themselves
#   - strips the invisible <!-- web-meta --> website-metadata comments
#
# Run locally from the repository root; requires Quarto with TinyTeX
# (quarto install tinytex). NEVER commit or publish the resulting PDF: it
# contains personal data and must not reach the public gh-pages branch.
# In CI, .github/workflows/personal-cv.yml runs this same script and attaches
# the PDF to the Actions run as a private artifact instead.
# NOTE: the tight list and section-title spacing needs the enumitem LaTeX
# package; the workflow installs it into TinyTeX before rendering.

# --- EDIT ME: your name as it should appear in the PDF footer ---------------
OWNER="Your Name"
# ----------------------------------------------------------------------------

set -euo pipefail

src="cv/cv-private.md"
tmp="cv/CV_Private.qmd"
out="cv/CV_Private.pdf"

if [ ! -f "$src" ]; then
  echo "ERROR: CV source not found: $src" >&2
  exit 1
fi
if ! command -v quarto >/dev/null 2>&1; then
  echo "ERROR: Quarto is required (https://quarto.org/docs/get-started/)" >&2
  exit 1
fi

opens=$(grep -c '^<!--PUBLIC-->$' "$src" || true)
closes=$(grep -c '^<!--/PUBLIC-->$' "$src" || true)
if [ "$opens" != "$closes" ]; then
  echo "ERROR: unbalanced PUBLIC markers in $src ($opens open / $closes close)" >&2
  exit 1
fi

{
  cat <<YAML
---
format:
  pdf:
    geometry:
      - top=20mm
      - bottom=22mm
      - left=20mm
      - right=20mm
    include-in-header:
      text: |
        \usepackage{fontawesome6}
        \usepackage{enumitem}
        \setlist[itemize]{topsep=2pt,itemsep=1pt,parsep=0pt,partopsep=0pt}
        \setlist[itemize,2]{topsep=2pt,after=\vspace{4pt}}
        \makeatletter
        \renewcommand\section{\@startsection{section}{1}{\z@}{3.5ex plus 1ex minus .2ex}{1.5ex plus .15ex}{\normalfont\Large\bfseries}}
        \renewcommand\subsection{\@startsection{subsection}{2}{\z@}{3.25ex plus 1ex minus .2ex}{1ex plus .15ex}{\normalfont\large\bfseries}}
        \makeatother
        \usepackage{fancyhdr}
        \pagestyle{fancy}
        \fancyhf{}
        \fancyfoot[L]{$OWNER}
        \fancyfoot[R]{\thepage}
        \renewcommand{\headrulewidth}{0pt}
---

YAML
  sed -e '/^<!--PUBLIC-->$/,/^<!--\/PUBLIC-->$/d' \
      -e '/^<!--WEB-->$/,/^<!--\/WEB-->$/d' \
      -e '/^<!--\/*PRIVATE-->$/d' \
      -e '/^<!--\/*PDF-->$/d' \
      -e '/^  <!-- web-meta$/,/^  -->$/d' \
      "$src"
} > "$tmp"

# Render without --output: current Quarto versions reject paths in --output.
# Quarto writes the PDF next to the input with the same stem, which is
# exactly $out thanks to the temp-file name above.
quarto render "$tmp" --to pdf
rm -f "$tmp"

echo "Personal CV rendered: $out"
echo "Keep this file local - do not commit or publish it."

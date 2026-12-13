#!/bin/sh
# Produce local copies in tex/.aux. The archived PDFs are never overwritten.
set -eu
cd "$(dirname "$0")/tex"
export SOURCE_DATE_EPOCH=1797033600
export TZ=UTC
if [ "$#" -eq 0 ]; then
    set -- paper-en paper-zh significance-zh
fi
for document do
    case "$document" in
        paper-en|paper-zh|significance-zh) ;;
        *) printf 'Unknown document %s\n' "$document" >&2; exit 2 ;;
    esac
    latexmk -xelatex -outdir=.aux -interaction=nonstopmode \
        -file-line-error -halt-on-error "$document.tex"
done

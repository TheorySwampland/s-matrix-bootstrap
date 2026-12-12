#!/bin/sh
# Produce local copies in tex/.aux. The archived PDFs are never overwritten.
set -eu
cd "$(dirname "$0")/tex"
export SOURCE_DATE_EPOCH=1797033600
export TZ=UTC
if [ "$#" -eq 0 ]; then
    set -- paper-en paper-zh significance-en significance-zh
fi
for document do
    case "$document" in
        paper-en|paper-zh|significance-en|significance-zh) ;;
        *) printf 'Unknown document %s\n' "$document" >&2; exit 2 ;;
    esac
    if [ -n "${TEX_LOCK:-}" ]; then
        /usr/bin/lockf -k "$TEX_LOCK" /usr/bin/nice -n 12 latexmk -xelatex -outdir=.aux \
            -interaction=nonstopmode -file-line-error -halt-on-error "$document.tex"
    else
        latexmk -xelatex -outdir=.aux -interaction=nonstopmode \
            -file-line-error -halt-on-error "$document.tex"
    fi
done

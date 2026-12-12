# Froissart growth with exact elastic unitarity

Anonymous review edition of Problem 61 of the *Theoretical Physics Research Atlas*. The English paper is the reference text. The Chinese paper contains the complete argument and bibliography. The significance note is supplied in Chinese.

| Document | Review PDF | TeX entry |
| --- | --- | --- |
| English paper | [38 pages](output/pdf/paper-en.pdf) | [paper-en.tex](tex/paper-en.tex) |
| Chinese paper | [36 pages](output/pdf/paper-zh.pdf) | [paper-zh.tex](tex/paper-zh.tex) |
| Chinese significance note | [2 pages](output/pdf/significance-zh.pdf) | [significance-zh.tex](tex/significance-zh.tex) and [note.tex](tex/note.tex) |

## Result

[Theorem 2.2](tex/setting.tex) gives a single crossing-symmetric four-point amplitude with all the boundary and threshold conditions of Definition 2.1. Every partial wave satisfies exact elastic unitarity for $4<s\le16$ and the closed disk condition for $s>16$. The forward cross section of the same amplitude lies between two positive multiples of $(\log s)^2$ for every sufficiently large real $s$.

The [Lean proof](lean/Froissart/Solution.lean#L12-L19) at `be6f0d33eabd18599f75b857cf39426b74192dc1` proves this exact statement without extra assumptions. The [archived Comparator report](lean/audit/Comparator.json) records **accepted** for one theorem. Statement comparison, the permitted-axiom check and the Lean default kernel succeeded. The macOS run used two [separate exports](lean/audit/Export.json) without a sandbox. Internal dependency resolution, both builds and both exports were skipped. The [record](lean/README.md) details the incremental build and the scope of the checks. The review edition was prepared without running Lean, Lake or Comparator.

The proof uses a background with threshold $17$ and an optical component with threshold $19$. It obtains a positive ordinary limit before deducing the two-sided bounds. [Lemma 2.3 and Theorem 2.4](tex/setting.tex) give further analytic results, including the upper order for the class and a small interval of limiting coefficients for each fixed $16\le T\le17$. [Appendix A](tex/alternate.tex) gives the earlier secant construction separately. The comparison judgment is confined to Theorem 2.2. The optimal coefficient and multiparticle completion remain open here.

## Reading guide

* [Proof review](REVIEW.md) identifies the revisions and compares the two optical inputs. It follows the proof from the normalization and joint bank limits to the last choice of coupling.
* [Source and attribution](PRIOR.md) distinguishes prior constructions, corrected exponents, integrated upper bounds, numerical evidence and the limits of the catalogue search. The problem is stated in full without requiring access to the private catalogue.
* [Formal correspondence](lean/README.md) maps the argument to the source, [independent import](lean/audit/Target.log), [comparison sequence](lean/audit/Compare.tsv) and [verdict](lean/audit/Comparator.json). Optional independent Lean reproduction is described there.
* [Permission and adaptation](lean/NOTICE.md) and the [dependency table](lean/vendor/README.md) cover attribution and third-party licenses.

## Reproduction

The private review copy `output/review.zip` contains the [manifest](MANIFEST.sha256) and every file listed in it, under one directory `froissart-elastic/`. It has no dependency on parent Git history, a sibling checkout or a private link. After extraction run these commands in that directory.

```sh
shasum -a 256 -c MANIFEST.sha256
uv run --no-project python -B check.py --pdf
uv run --no-project python -B pack.py
```

The [checker](check.py) uses the Python 3.9+ standard library and, with `--pdf`, Poppler's `pdfinfo` and `pdftotext`. The Python commands also work with `python3 -B` in place of `uv run --no-project python -B`. Omit `--pdf` when Poppler is unavailable. It checks the file identities, mathematical constants, sample filter identities, bilingual formula and citation targets, and the existing proof records. It launches no theorem prover and makes no network requests.

The [packaging script](pack.py) uses only the manifest and its listed files, a common timestamp and relative paths. It writes `output/review.zip` or compares an existing archive byte for byte. The [PDF checksums](output/pdf/SHA256SUMS) identify the three reference files independently. TeX build logs, SyncTeX files, package caches and compiled proof objects are excluded.

## Typesetting

The [typesetting script](typeset.sh) builds one document at a time using XeLaTeX and latexmk. Choose one name, such as `sh typeset.sh paper-zh`, or omit the name to compile all three in sequence. Output goes to `tex/.aux/`. The reference PDFs are preserved. On a shared macOS system, set `TEX_LOCK` to the absolute filename of the shared lock. The script then takes and releases the lock separately for each document at nice level 12. Use this setting without a second enclosing lock.

```sh
sh typeset.sh
uv run --no-project python -B check.py --pdf --logs
```

The two paper entries select the language of the shared [body](tex/paper.tex) and [bibliography](tex/reference.tex). The note has its own Chinese [body](tex/note.tex). All three use the same [style](tex/style.tex). The optional log check compares both papers' equation, theorem and citation numbers and checks the three final logs for warnings and missing glyphs.

A standard TeX Live installation with XeTeX, STIX Two Text and Math, Libertinus Sans, Inconsolata, Fandol, xeCJK, unicode-math, mathtools and the usual article packages suffices. The style uses `yurie-thm` when available and provides a stock `amsthm` fallback. No bibliography processor, downloaded figure or private font path is required. The reference files used TeX Live 2025 and `SOURCE_DATE_EPOCH=1797033600`. Toolchain differences can change binary digests and pagination.

## Permission

The original manuscript and local proof material are supplied for private review. No public release or additional distribution license is implied. Third-party credits and applicable licenses are retained.

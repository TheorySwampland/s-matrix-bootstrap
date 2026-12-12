"""Offline review checks. No compiler, network access, or filesystem writes."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from math import factorial
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
PDF = ROOT / "output" / "pdf"
LEAN = ROOT / "lean"
DOCS = [f"{kind}-{language}" for kind in ("paper", "significance") for language in ("en", "zh")]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_digest(listing, base):
    names = set()
    for row in listing.read_text(encoding="utf-8").splitlines():
        value, name = row.split("  ", 1)
        path = base / name
        require(not Path(name).is_absolute() and ".." not in Path(name).parts, name)
        require(path.resolve().is_relative_to(base) and not path.is_symlink(), name)
        require(name not in names and re.fullmatch("[0-9a-f]{64}", value), name)
        require(sha256(path.read_bytes()).hexdigest() == value, f"Digest mismatch in {name}")
        names.add(name)
    return names


def check_archive():
    names = check_digest(ROOT / "MANIFEST.sha256", ROOT)
    require({f"tex/{doc}.tex" for doc in DOCS} <= names, "TeX entry")
    require({f"output/pdf/{doc}.pdf" for doc in DOCS} <= names, "PDF entry")
    pdfs = check_digest(PDF / "SHA256SUMS", PDF)
    require(pdfs == {f"{doc}.pdf" for doc in DOCS}, "PDF digest list")
    require(len(check_digest(LEAN / "vendor" / "TauCeti.sha256", LEAN)) == 29, "Vendor list")
    print(f"Archive: {len(names)} files, 4 PDFs, 29 TauCeti source hashes")


def check_constants():
    c, d, q, k = Q(77, 4), Q(3, 4), Q(49, 50), Q(1, 10)
    H, L, Y = Q(35, 2), Q(18), Q(144, 7)
    g, b, bp, tau = Q(1, 2000), Q(41, 10), Q(83, 20), Q(21, 20)
    YH = 16 * H / (H - 4)
    require(17 < H < L < c - d < c + d < Y < (Y + YH) / 2 < YH < 22, "Support")
    require(YH == Q(560, 27) and Y == 16 * L / (L - 4), "Landau onsets")
    require(Y - L - 1 == Q(11, 7), "Seed constant term")
    require(q + k * (2 / c + 2 / (c - 2)) > 1 + 2 * g, "Seed growth")
    require(2 * c / d < sum(Q(4**n, factorial(n)) for n in range(10)), "Log bound")
    require(q + 4 * k < Q(3, 2), "Global power")
    for x, lower in [(tau, 18), (2, 17), (b, 15)]:
        require((c - x)**2 - d**2 > lower**2, "Conformal derivative")
    require(q + 2 * k / 17 < 1, "Split energy kernel")
    gap = 2 * (q - 1) + k * (2 * tau / 18 + b / 15)
    require(gap == -Q(1, 1000), "Strict power gap comparison")
    h1, h2 = Q(18, 5), Q(399, 100)
    require(4 * h1 + 4 * h1**2 / 18 == Q(432, 25) > Q(171, 10) > 17, "Short interval")
    require(h2 < 4 and 4 * h2 > Q(63, 4) > Q(31, 2), "Compact interval")
    require(4 * tau > bp > b * Q(201, 200)**2, "High-energy ellipse")
    y = Q(201, 50)
    require(4 * y + 4 * y**2 / 11 < 22, "Low-transfer cell")
    require(Q(4, 20) == Q(1, 5) and Q(4, 20**2) / Q(1, 20) == Q(1, 5), "High cell")
    print("Exact comparisons: support, growth, two cells, three ellipse gaps, power gap < -1/1000")


def check_filter():
    """Finite rational spot checks of the three presentations of K_j in §5."""
    d, c = Q(3, 4), Q(77, 4)

    def inv(a):
        return c - d * (a + 1 / a) / 2

    count = 0
    for a in (Q(1, 40), Q(1, 20), Q(1, 10), Q(1, 4)):
        x = inv(a)
        require(4 < x < 18, "Light transfer")
        for w in (Q(1, 60), Q(1, 80), Q(1, 200)):
            t = inv(w)
            require(t < 0, "Physical transfer")
            for j in (0, 1, 2, 6, 7, 19, 37):
                factor = (2 / d) / (1 / a - a)
                kernel = 1 / (x - t) - factor * sum(
                    (a**(-n) - a**n) * w**n for n in range(1, j + 1)
                )
                tail = factor * (
                    (w / a)**(j + 1) / (1 - w / a)
                    - (w * a)**(j + 1) / (1 - w * a)
                )
                regular = 2 * a**2 / d * w / (1 - w * a) * sum(
                    a**(2 * n) for n in range(j)
                )
                positive = (w / a)**j * (1 / (x - t) + regular)
                require(kernel == tail == positive > 0, "Filter factorization")
                count += 1
    print(f"Filter: {count} exact rational examples (illustrations only)")


def argument(text, start):
    require(text[start] == "{", "Expected a braced language branch")
    i, depth = start + 1, 1
    while depth:
        if text[i] == "\\":
            i += 2
            continue
        depth += (text[i] == "{") - (text[i] == "}")
        i += 1
    return text[start + 1:i - 1], i


def proof_symbols(branch):
    formulas = Counter(re.findall(r"\$([^$]+?)\$", branch))
    references = Counter(re.findall(r"\\(?:eqref|ref|href|cite)(?:\[[^]]*\])?\{([^}]+)\}", branch))
    return formulas, references


def check_text():
    count = 0
    sources = []
    for p in sorted(TEX.glob("*.tex")):
        if p.name == "style.tex":
            continue
        text = p.read_text(encoding="utf-8")
        sources.append(text)
        for pair in re.finditer(r"\\bi\{", text):
            en, i = argument(text, pair.end() - 1)
            zh, _ = argument(text, i)
            line = text.count("\n", 0, pair.start()) + 1
            require(en and zh and proof_symbols(en) == proof_symbols(zh),
                    f"Language fragments in {p.name} line {line}")
            count += 1
    text = "\n".join(sources)
    labels = re.findall(r"\\label\{([^}]+)\}", text)
    refs = set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", text))
    citations = set(x for group in re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}", text)
                    for x in group.split(","))
    bibliography = re.findall(r"\\bibitem\{([^}]+)\}", text)
    require(len(set(labels)) == len(labels) and refs <= set(labels), "Cross-references")
    require(len(bibliography) == len(set(bibliography)) and citations == set(bibliography),
            "Bibliography")
    print(f"TeX: {count} bilingual fragments, {len(labels)} labels, {len(bibliography)} references")
    return set(labels)


def check_evidence():
    """Read archived declarations and logs. Do not invoke Lean or its package manager."""
    src = (LEAN / "ResearchAtlas" / "Atlas0061FroissartGrowthElasticUnitarity" / "Definition.lean")
    require(sha256(src.read_bytes()).hexdigest() ==
            "3716bf8158169aa813ed1ea9b17e4764f88d9032194f547780aaf32eac42b407", "Definitions")
    builds = (LEAN / "audit" / "Build.tsv").read_text().splitlines()[1:]
    success = {s.split("\t")[2] for s in builds if s.split("\t")[1] == "0"}
    modules = {p.relative_to(LEAN).as_posix() for p in (LEAN / "Froissart").glob("*.lean")}
    require(len(modules) == 54 and modules <= success, "Module record")
    for name in success:
        require((LEAN / name).is_file(), f"Missing recorded source {name}")
    distinct = set()
    for group, expected in (("Core", (184, 177)), ("Transfer", (35, 35)), ("Compact", (111, 111))):
        require(f"audit/{group}.lean" in success, f"Missing import check {group}")
        query = (LEAN / "audit" / (group + ".lean")).read_text(encoding="utf-8")
        require(len(re.findall(r"^#print axioms ", query, re.M)) == expected[0], "Query count")
        record = (LEAN / "audit" / (group + ".log")).read_text(encoding="utf-8")
        reports = re.findall(r"^'([^']+)' depends on axioms: \[([^\]]*)\]", record, re.M)
        require((len(reports), len({n for n, _ in reports})) == expected, "Recorded counts")
        require({a for _, a in reports} == {"propext, Classical.choice, Quot.sound"}, "Recorded axioms")
        distinct.update(name for name, _ in reports)
    require(len(distinct) == 304, "Distinct declarations in recorded logs")
    print("Recorded evidence: 54 modules, 330 reports for 304 declarations. No Lean replay.")


def check_import_paths():
    """Check the inventory of local imports in the anonymous copy by filename only."""
    sources = {}
    for category in ("Froissart", "TauCeti", "ResearchAtlas"):
        for path in (LEAN / category).rglob("*.lean"):
            sources[".".join(path.relative_to(LEAN).with_suffix("").parts)] = path
    visited = set()

    def visit(path):
        if path in visited:
            return
        visited.add(path)
        source = path.read_text(encoding="utf-8")
        for key in re.findall(r"^(?:public )?import ([\w.]+)", source, re.M):
            if key.startswith("Mathlib."):
                continue
            require(key in sources, f"Local import path missing for {key}")
            visit(sources[key])

    visit(LEAN / "Froissart.lean")
    require(set(sources.values()) <= visited, "Unreferenced local source")
    for file in (LEAN / "audit").glob("*.lean"):
        visit(file)
    print(f"Source inventory: {len(sources)} local import paths, plus the entry and three query files")


def check_pdf():
    def output(*args):
        return subprocess.check_output(args, text=True, encoding="utf-8")

    groups = {}
    private = re.compile(r"(?:file:/{2,}|/(?:Users|home)/|[A-Za-z]:\\(?:Users|Documents)\\|"
                         r"[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}|\.lock\b|\\Users\\|\.local/)", re.I)
    for doc in DOCS:
        path = PDF / (doc + ".pdf")
        meta = output("pdfinfo", path)
        urls = sorted(set(re.findall(r"https?://\S+", output("pdfinfo", "-url", path))))
        text = output("pdftotext", "-layout", path, "-")
        require(not re.search(r"^Author:\s*\S", meta, re.M), f"Author in {doc}")
        require(not private.search(meta + "\n" + text + "\n" + "\n".join(urls)), f"Private string in {doc}")
        require("??" not in text and "\ufffd" not in text, f"Text extraction in {doc}")
        require("Froissart" in meta and "Comparator" in text, f"Identification of {doc}")
        domains = ("https://doi.org/", "https://dlmf.nist.gov/", "https://arxiv.org/")
        require(urls and all(u.startswith(domains) for u in urls), f"External URLs in {doc}")
        require(len(urls) == (20 if doc.startswith("paper-") else 6), f"URL count in {doc}")
        require("a722fedb" in text, f"Statement revision in {doc}")
        kind = doc.rsplit("-", 1)[0]
        require(groups.setdefault(kind, urls) == urls, f"Language URL mismatch {doc}")
        pages = int(re.search(r"^Pages:\s+(\d+)", meta, re.M).group(1))
        print(f"{doc}: {pages} pages, {len(urls)} distinct external URLs, empty author")


def check_build(labels):
    """Inspect a recent local typesetting run, when its logs are present."""
    compare = []
    for doc in DOCS:
        log = (TEX / ".aux" / (doc + ".log")).read_text(encoding="utf-8", errors="replace")
        require(not re.search(r"Overfull|Underfull|Missing character|Warning:|^! |undefined references"
                              r"|Rerun to get|Undefined control sequence|multiply defined", log, re.M),
                f"Inspect {doc}.log")
        require("Output written on" in log, f"Incomplete log {doc}")
        if doc.startswith("paper-"):
            aux = (TEX / ".aux" / (doc + ".aux")).read_text(encoding="utf-8")
            refs = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux, re.M))
            bib = dict(re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux, re.M))
            require(set(refs) == labels and refs["thm:main"] == "2.2" and refs["lem:upper"] == "2.3",
                    f"Label set {doc}")
            compare.append((refs, bib))
    require(compare[0] == compare[1], "Bilingual numbering")
    print("Typesetting: clean logs and matching article numbering")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", action="store_true", help="inspect the review PDFs with Poppler")
    parser.add_argument("--logs", action="store_true", help="also inspect local files in tex/.aux")
    args = parser.parse_args()
    check_archive()
    check_constants()
    check_filter()
    identifiers = check_text()
    check_evidence()
    check_import_paths()
    if args.pdf:
        check_pdf()
    if args.logs:
        check_build(identifiers)

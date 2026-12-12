"""Offline review checks. No compiler, network access, or filesystem writes."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from math import factorial
from pathlib import Path
import csv
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
PDF = ROOT / "output" / "pdf"
LEAN = ROOT / "lean"
DOCS = ["paper-en", "paper-zh", "significance-zh"]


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
    print(f"Archive: {len(names)} files, 3 PDFs, 29 TauCeti source hashes")


def check_links():
    """Check relative links and the source ranges in the reading guide."""
    count = 0
    for doc in sorted(ROOT.glob("*.md")) + sorted(LEAN.glob("**/*.md")):
        if ".lake" in doc.parts:
            continue
        text = doc.read_text(encoding="utf-8")
        for link in re.finditer(r"\]\((?!https?://)([^)\s#]+)(?:#L(\d+)(?:-L(\d+))?)?\)", text):
            dest = (doc.parent / link[1]).resolve()
            require(dest.is_relative_to(ROOT) and dest.exists(), f"Missing link {doc}: {link[1]}")
            if link[2]:
                lines = dest.read_text(encoding="utf-8").splitlines()
                first, last = int(link[2]), int(link[3] or link[2])
                require(1 <= first <= last <= len(lines) and lines[first-1].strip(),
                        f"Source range {doc}: {link[0]}")
            count += 1
    print(f"Reading guide: {count} relative links and source ranges")


def check_constants():
    c, d, q, k = Q(77, 4), Q(3, 4), Q(49, 50), Q(1, 10)
    H, L, Y = Q(35, 2), Q(18), Q(144, 7)
    old_g, b, bp, tau = Q(1, 2000), Q(41, 10), Q(83, 20), Q(21, 20)
    g, w = Q(1, 10**6), Q(1, 50000)
    require(1 + 6 * g < Q(2001, 2000) < 1 + 2 * old_g, "Optical normalization")
    require(12 * g <= w and 600 * (1 / (1 - w)**2 - 1) < Q(1, 2), "Signed series bound")
    require(17 < Q(1701, 100) < Q(1702, 100) and
            Q(1001, 1000)**2 * Q(1702, 100) < Q(171, 10) < 19, "Background interval")
    require(H < Q(141, 8) == Q(282, 16) < Q(283, 16) < Q(285, 16) < Q(286, 16) < L,
            "Separated cutoff and buffer")
    require(H + Q(1, 4) == Q(71, 4) < L and Q(31, 2) * Q(201, 200)**2 < Q(63, 4),
            "Scalar cutoff and compact Heine interval")
    require(2 - Q(1, 16) / 2 == Q(63, 32) and Q(1, 8) * 2 == Q(1, 4), "Holder exponents")
    YH = 16 * H / (H - 4)
    require(17 < H < L < c - d < c + d < Y < (Y + YH) / 2 < YH < 22, "Support")
    require(YH == Q(560, 27) and Y == 16 * L / (L - 4), "Landau onsets")
    require(Y - L - 1 == Q(11, 7), "Seed constant term")
    require(q + k * (2 / c + 2 / (c - 2)) > 1 + 2 * old_g, "Growth of both seeds")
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


AUDIT = LEAN / "audit"
STATEMENT = "ResearchAtlas.Atlas0061FroissartGrowthElasticUnitarity"
TARGET = STATEMENT + ".exists_froissart_amplitude"
PERMITTED = ["propext", "Quot.sound", "Classical.choice"]


def file_hash(path):
    return sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_table(name):
    with (AUDIT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def read_hashes(name):
    pairs = [line.split("  ", 1) for line in (AUDIT / name).read_text(encoding="utf-8").splitlines()]
    records = {path: digest for digest, path in pairs}
    require(len(pairs) == len(records), f"Duplicate path in {name}")
    return records


def declaration(path):
    raw = path.read_bytes()
    start = raw.index(b"theorem exists_froissart_amplitude :")
    return raw[start:raw.index(b":= by", start)]


def check_evidence():
    """Read the archived files only. No invocation of a theorem prover or comparator."""
    recorded = {
        "Target.log": "89f3e21929b4332d52f7fc00fa83555c33632f4fe46d8bf22ff3850886c8b8c1",
        "Comparator.json": "0721200a76e2882d4f62fab349df91dea6ca812fcb66dee9b48f6dac3b1a9114",
        "Export.json": "02a12c78f1a94060bdab5b3f02661124768fde083303012d11b9fbaa569d8da6",
        "Compare.tsv": "6a7a1d7c61d38166e91a54514961f56653142535110a0735d7148e5ac50fd198",
        "Source.sha256": "21343020502965148b1d05a18627b1dedfbab695757d6d01c4e9fc334c0043aa",
        "Build.tsv": "314cae8214ff023960b22d28e385dd42a01142f77652ec232b380dbc07c3574d",
        "Project.toml": "3f294d446ab960b11cac9b027f259cedded0a891caf58dd7fe17de065a954585",
        "Input.sha256": "5bd2931b50adc23529e4360ef939f4bfc3655823487e5592f2f7a121053a3e96",
    }
    for file, value in recorded.items():
        require(file_hash(AUDIT / file) == value, f"Recorded digest {file}")
    require((LEAN / "lean-toolchain").read_text().strip() == "leanprover/lean4:v4.37.0-rc1",
            "Lean version")
    packages = read_json(LEAN / "lake-manifest.json")["packages"]
    libraries = {p["name"]: p["rev"] for p in packages}
    require(libraries.get("mathlib") == "31ce06eaadf4a200c0e1407c5f10953cf606b8f8", "Mathlib")
    project = (AUDIT / "Project.toml").read_bytes()
    require(project.replace(b'srcDir = "../input/atlas"', b'srcDir = "comparison"') ==
            (LEAN / "lakefile.toml").read_bytes(), "Relocated challenge root")
    challenge = LEAN / "comparison" / "Challenge.lean"
    solution = LEAN / "Froissart" / "Solution.lean"
    definition = LEAN / Path(*STATEMENT.split(".")) / "Definition.lean"
    inputs = read_hashes("Input.sha256")
    exports = read_json(AUDIT / "Export.json")
    require(len(inputs) == 39 and file_hash(challenge) == inputs["input/atlas/Challenge.lean"],
            "Challenge identity")
    require(file_hash(definition) == inputs["input/atlas/Definition.lean"] == exports["definition_sha256"],
            "Definition identity")
    stmt = declaration(challenge)
    require(stmt == declaration(solution) and sha256(stmt).hexdigest() == exports["statement_sha256"],
            "Declaration bytes")
    require(b"  sorry" in challenge.read_bytes() and b"sorry" not in solution.read_bytes(),
            "Placeholder confined to the comparison input")
    cfg = {"challenge_module": "Challenge", "solution_module": "Froissart.Solution",
           "theorem_names": [TARGET], "permitted_axioms": PERMITTED}
    require(read_json(LEAN / "comparator.json") == cfg, "Target configuration")
    comparison = read_json(AUDIT / "Comparator.json")
    report = comparison["report"]
    require(comparison["judgement"] == "accepted" and comparison["sandboxed"] is False, "Verdict")
    require(report["config"] == dict(cfg, definition_names=None), "Reported configuration")
    require(set(report["kernel_reports"]) == {"Lean default"}, "Kernel list")
    require(report["kernel_reports"]["Lean default"]["judgement"] == "success", "Kernel verdict")
    skipped = {"resolve_dependencies", "build_challenge", "build_solution",
               "export_challenge", "export_solution"}
    passed = {"compare_statements", "check_axioms"}
    require(set(report) == skipped | passed | {"kernel_reports", "config"}, "Report structure")
    for step in skipped | passed:
        require(report[step]["judgement"] == ("success" if step in passed else "skipped"), step)
    stages = read_table("Compare.tsv")
    order = ["export Froissart.Solution", "compile Challenge", "export Challenge", "compare"]
    require([s["stage"] for s in stages] == order and all(s["exit"] == "0" for s in stages),
            "Split comparison order")
    times = [s["end_utc"] for s in stages]
    require(times == sorted(set(times)), "Recorded stage times")
    commands = {s["stage"]: s["checker_arguments"].split() for s in stages}
    require(commands["compare"] == exports["command"] == [
        "lake", "comparator", "--inadvisably-no-sandbox", "--json",
        "--challenge-from-export", "../.cache/compare/Challenge.ndjson",
        "--solution-from-export", "../.cache/compare/Solution.ndjson"], "Separate exports")
    require(commands["compile Challenge"][-1] == "../input/atlas/Challenge.lean", "Challenge compile")
    require(len(exports["exports"]) == 2 and TARGET in exports["roots"], "Export scope")
    for item in exports["exports"]:
        module = item["module"]
        require(commands["export " + module] == ["lake", "env", "leanexport", module, "--",
                                                 *exports["roots"]], f"Roots for {module}")
        src = {"Challenge": challenge, "Froissart.Solution": solution}[module]
        require(file_hash(src) == item["source_sha256"], f"Entry hash for {module}")
    print("Target: identical declaration, one theorem, no definition holes, archived verdict accepted")
    print("Success: statement, axioms, Lean default. Five internal stages skipped. Unsandboxed.")
    print("Two separate export records. Binary exports and compiled objects are not bundled.")
    print("No Lean, Lake, kernel or comparator execution in this check.")


def check_import_paths():
    """Compare file identities, local import paths, build rows and saved console output."""
    sources = {}
    for category in ("Froissart", "TauCeti", "ResearchAtlas"):
        for path in (LEAN / category).rglob("*.lean"):
            sources[".".join(path.relative_to(LEAN).with_suffix("").parts)] = path
    root = LEAN / "Froissart.lean"
    project = set(sources.values()) | {root}
    names = {p.relative_to(LEAN).as_posix() for p in project}
    original = read_hashes("Source.sha256")
    require(len(names) == 217 and names == set(original), "Original source inventory")
    for path in project:
        content = path.read_text(encoding="utf-8")
        require(not re.search(r"\b(?:sorry|admit|native_decide)\b|^axiom\s", content, re.M),
                f"Unexpected proof marker in {path}")
    require(sum(n.startswith("Froissart/") for n in names) == 186, "Proof module count")
    changed = {n for n in names if file_hash(LEAN / n) != original[n]}
    require(changed == {"Froissart/RatePositive.lean"}, "Expected one credit edit")
    raw = (LEAN / "Froissart" / "RatePositive.lean").read_bytes()
    require(file_hash(LEAN / "Froissart" / "RatePositive.lean") ==
            "afd9d10b27039a759df4e6ba5b1e38d4f270d35c850bc3b5ac507cb7132b1c33",
            "Edited credit")
    require(sha256(raw[raw.index(b"module\n"):]).hexdigest() ==
            "893e274518c4d7543f29c30e999ece1992184ca26f2bd5794fcc32b7465012f1",
            "Recorded source after the credit comment")
    visited = set()

    def visit(path):
        if path in visited:
            return
        visited.add(path)
        source = path.read_text(encoding="utf-8")
        for key in re.findall(r"^(?:public )?import ([\w.]+)", source, re.M):
            if key.startswith("Mathlib."):
                continue
            require(key in sources, f"Local import missing or outside proof tree: {key}")
            visit(sources[key])

    visit(sources["Froissart.Solution"])
    require(visited == set(sources.values()), "Solution import inventory")
    visit(root)
    require(visited == project, "Library inventory")
    builds = read_table("Build.tsv")
    success = {row["source_relative_to_output"] for row in builds if row["exit"] == "0"}
    reused = names - success
    require(len(reused) == 27 and all(p.startswith("TauCeti/") for p in reused),
            "Incremental record and cache use")
    queries = sorted(AUDIT.glob("*.lean"))
    require(len(queries) == 12, "Number of import checks")
    hits = Counter()
    for query in queries:
        visit(query)
        require("../work/verification/" + query.name in success, f"Build record for {query.name}")
        text = query.read_text(encoding="utf-8")
        log = query.with_suffix(".log").read_text(encoding="utf-8")
        reports = re.findall(r"^'([^']+)' depends on axioms: \[([^\]]*)\]", log, re.M)
        require(len(reports) == len(re.findall(r"^#print axioms ", text, re.M)), query.name)
        for theorem, axioms in reports:
            require({name.strip() for name in axioms.split(",")} == set(PERMITTED), theorem)
            hits[theorem] += 1
    require(len(hits) == 2058 and sum(hits.values()) == 2088 and hits[TARGET] >= 2,
            "Axiom record coverage")
    require((AUDIT / "Target.lean").read_text().splitlines()[0] == "import Froissart.Solution",
            "Independent target import")
    print("Source: 217 paths, 216 original file hashes, one edited credit, 27 reused imports")
    print("Archived imports: 12 logs, 2088 axiom reports, 2058 distinct declarations")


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
        chinese = len(re.findall(r"[\u3400-\u9fff]", text))
        require((chinese == 0 if doc.endswith("-en") else chinese > 1000), f"Language in {doc}")
        require("Froissart" in meta and "Comparator" in text, f"Identification of {doc}")
        domains = ("https://doi.org/", "https://dlmf.nist.gov/", "https://arxiv.org/")
        require(urls and all(u.startswith(domains) for u in urls), f"External URLs in {doc}")
        require(len(urls) == (20 if doc.startswith("paper-") else 6), f"URL count in {doc}")
        require("accepted" in text and "macOS" in text, f"Verification scope in {doc}")
        require(all(revision in text for revision in ("a722fedb", "72201c4d", "be6f0d33")),
                f"Entry, challenge and proof revisions in {doc}")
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
            require(set(refs) == labels and refs["thm:main"] == "2.2" and refs["lem:upper"] == "2.3"
                    and refs["thm:refined"] == "2.4" and refs["sec:alternate"] == "A" and len(bib) == 15,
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
    check_links()
    check_constants()
    check_filter()
    identifiers = check_text()
    check_evidence()
    check_import_paths()
    if args.pdf:
        check_pdf()
    if args.logs:
        check_build(identifiers)

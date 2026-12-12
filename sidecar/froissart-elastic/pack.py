"""Build the private review ZIP from the manifest, without repository metadata."""
from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile, ZipInfo

from check import ROOT, check_digest, require


def assemble():
    listing = ROOT / "MANIFEST.sha256"
    entries = check_digest(listing, ROOT) | {listing.name}
    payload = BytesIO()
    with ZipFile(payload, "w") as archive:
        for path in sorted(entries):
            require("\\" not in path and ":" not in path, path)
            member = ZipInfo("froissart-elastic/" + path, (2026, 12, 12, 0, 0, 0))
            member.create_system = 3
            member.external_attr = (0o100755 if path == "typeset.sh" else 0o100644) << 16
            archive.writestr(member, (ROOT / path).read_bytes())
    return payload.getvalue()


if __name__ == "__main__":
    destination = ROOT / "output" / "review.zip"
    require(not destination.is_symlink() and destination.resolve().is_relative_to(ROOT),
            "Unexpected archive target")
    data = assemble()
    if destination.exists():
        require(destination.read_bytes() == data, "A different review.zip already exists")
    else:
        with destination.open("xb") as handle:
            handle.write(data)
    print(f"{sha256(data).hexdigest()}  output/review.zip")

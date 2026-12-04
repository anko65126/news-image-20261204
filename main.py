"""Ship the painted front page to the place the judge reads.

make_front_page.py paints entry.png next to this file. This
program only carries those bytes to /output/entry.png: it loads
the sheet, insists the first eight bytes are the PNG signature,
writes the copy, then loads the copy and checks the two digests
agree before saying anything. Pass a path as the only argument
to aim the copy elsewhere for a local trial run.
"""

import hashlib
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"
DST = Path("/output/entry.png")
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def ship(where):
    raw = SRC.read_bytes()
    if raw[:8] != PNG_SIG:
        raise SystemExit("entry.png is not a PNG; paint it with make_front_page.py first")
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_bytes(raw)
    back = where.read_bytes()
    if len(back) != len(raw) or sha(back) != sha(raw):
        raise SystemExit("the copy does not match entry.png byte for byte")
    print(f"shipped {where} ({len(raw)} bytes, sha256 {sha(raw)[:8]})")


if __name__ == "__main__":
    ship(Path(sys.argv[1]) if len(sys.argv) > 1 else DST)

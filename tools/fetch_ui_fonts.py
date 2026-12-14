"""Download the two M PLUS 1p faces used by Henkan FE.

The font is provided by Google Fonts under SIL Open Font License 1.1.
The pinned Git blob IDs below make the build fail rather than silently accepting
an unexpected replacement. Run this before launching from source or packaging.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = ROOT / "assets" / "fonts"
FILES = {
    "MPLUS1p-Regular.ttf": "e16cd93613c26bb9d66d2060d6fd491c7222689f",
    "MPLUS1p-Bold.ttf": "5abdf40d8a48036dbdf5ee3986cea69adf839976",
    "OFL.txt": "c173f0d8c43767c1e65b336d46a95c27b61bde92",
}
BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl/mplus1p/"


def git_blob_sha1(data: bytes) -> str:
    header = ("blob %d\0" % len(data)).encode("ascii")
    return hashlib.sha1(header + data).hexdigest()


def fetch(name: str, expected_sha: str) -> bytes:
    request = urllib.request.Request(BASE + name, headers={"User-Agent": "Henkan-FE-font-fetcher/1.0"})
    with urllib.request.urlopen(request, timeout=25) as response:
        data = response.read()
    actual = git_blob_sha1(data)
    if actual != expected_sha:
        raise RuntimeError("Google Fonts file %s failed its pinned Git blob check (%s)." % (name, actual))
    return data


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--required", action="store_true", help="fail if a font cannot be downloaded")
    args = parser.parse_args()
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    try:
        for name, expected in FILES.items():
            target = FONT_DIR / name
            if target.is_file() and git_blob_sha1(target.read_bytes()) == expected:
                continue
            data = fetch(name, expected)
            temporary = target.with_suffix(target.suffix + ".tmp")
            temporary.write_bytes(data)
            os.replace(temporary, target)
            print("Fetched %s (%d bytes)" % (name, len(data)))
        return 0
    except (OSError, urllib.error.URLError, RuntimeError) as exc:
        print("Could not prepare the M PLUS 1p UI font: %s" % exc, file=sys.stderr)
        return 1 if args.required else 0


if __name__ == "__main__":
    raise SystemExit(main())

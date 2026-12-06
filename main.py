#!/usr/bin/env python3
"""Entrypoint for the news-image-20261205 make.fun bounty entry.

Stdlib-only: copies the pre-rendered entry.png into the output directory
given by $MAKEFUN_OUTPUT_DIR (falling back to /output), creating it if
needed, then byte-verifies the copy. No rendering happens here, so both
runs write identical bytes.

Revision fix (2026-12-06): entry.png re-rendered — map caption moved clear
of the DATE CHECK border, brief 26 trimmed to one line, hero suns/flag and
the Riyadh burst unclipped from their pills/circles. Behaviour unchanged.

v2 (2026-12-06): entry.png re-rendered again — facts updated to the final
Dec 5 outcomes (Fort Hood execution carried out, Reko Diq siege ended, Kyiv
toll 12, F-16 friendly-fire probe, Gambia count under way), sports briefs
upgraded to results, new brief 36 (SpaceX NROL-132). Behaviour unchanged.
"""
import hashlib
import os
import shutil
import sys


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if _sha256(src) != _sha256(dst):
        print("error: byte verification failed", file=sys.stderr)
        return 1
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
